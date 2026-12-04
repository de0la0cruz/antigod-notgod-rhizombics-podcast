#!/usr/bin/env python3
"""Real-Time Tri-Platform Direct Podcast Publishing planner (Spotify + YouTube + Apple Podcasts direct upload).

Standing rule (Owner, Dec 3, 2026): whenever an episode goes up on Spotify and YouTube it also goes up on Apple
Podcasts through Apple's independent "Add a show without an RSS feed" channel (direct audio upload), in
SEQUENTIAL order (100 -> 001), with NO dependence on the Spotify RSS feed.

This script is plan/validate only. It never uploads, never signs in, never reads secrets or .env files, and
never calls any external API: it reads state/tri_platform_state.json, asks LOCAL Ollama
(http://127.0.0.1:11434, auto-detected model) for a short advisory brief on the next sequential episode. The step-by-step
checklist is deterministic ground truth (always printed); the model brief is appended only if it does not contradict the
standing rule, and the checklist stands alone if Ollama is down or slow. A receipt is appended to
private/receipts/tri_publish_receipts.jsonl (git-ignored).

Usage:
  python3 scripts/podcast_tri_publish_ollama.py                  # next sequential episode (highest Apple-pending)
  python3 scripts/podcast_tri_publish_ollama.py --episode 100    # plan one episode
  python3 scripts/podcast_tri_publish_ollama.py --count 3        # plan the next 3 sequential episodes
  python3 scripts/podcast_tri_publish_ollama.py --summary        # per-platform counts only (no model call)
  python3 scripts/podcast_tri_publish_ollama.py --no-llm         # deterministic checklist only
  python3 scripts/podcast_tri_publish_ollama.py --mark 100 apple_direct uploaded   # record a verified result
Env: OLLAMA_HOST (default http://127.0.0.1:11434)  OLLAMA_MODEL (override)  OLLAMA_TIMEOUT (secs, default 900)
Exit: 0 ok · 2 bad args/state · 3 Ollama failed (deterministic fallback still written)
"""
import argparse
import datetime
import json
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATE = os.path.join(HERE, "state", "tri_platform_state.json")
RECEIPTS = os.path.join(HERE, "private", "receipts", "tri_publish_receipts.jsonl")
HOST = (os.environ.get("OLLAMA_HOST") or "http://127.0.0.1:11434")
if "://" not in HOST:
    HOST = "http://" + HOST
HOST = HOST.rstrip("/")
PREF = ["qwen3-coder:30b", "qwen2.5:7b-instruct", "qwen2.5-coder:7b", "qwen2.5:1.5b-instruct", "qwen2.5:0.5b"]
ALLOWED = {"spotify": ("pending", "live"), "youtube": ("pending", "public"),
           "apple_direct": ("pending", "uploaded", "published")}


def load():
    with open(STATE, encoding="utf-8") as fh:
        return json.load(fh)


def now():
    return datetime.datetime.now().astimezone().isoformat(timespec="seconds")


def pick_model(host=HOST):
    if os.environ.get("OLLAMA_MODEL"):
        return os.environ["OLLAMA_MODEL"]
    names = [m["name"] for m in json.load(urllib.request.urlopen(host + "/api/tags", timeout=5)).get("models", [])]
    for p in PREF:
        if p in names:
            return p
    for pat in ("qwen3", "qwen2.5", "qwen", "llama", "gemma"):
        for n in names:
            if n.lower().startswith(pat):
                return n
    if names:
        return names[0]
    raise RuntimeError("no models installed in Ollama")


def next_episodes(state, count):
    """Sequential: highest-numbered episode that Apple direct has not yet received."""
    todo = [e for e in state["episodes"] if e["apple_direct"] == "pending"]
    return sorted(todo, key=lambda e: -e["ep"])[:count]


def checklist(state, e):
    """Deterministic ground-truth checklist for one episode."""
    n = "%03d" % e["ep"]
    steps = []
    if not e["staged_on_box"]:
        steps.append("BLOCKED: episode %s media not staged on the box; pull video.mp4 from the Mini/iCloud zip first (never commit media)." % n)
    steps.append("Confirm the pack %s/{video.mp4,title.txt,description.txt,caption.txt} is staged; extract an audio-only m4a/mp3 locally from video.mp4." % n)
    steps.append("Spotify: %s." % ("already LIVE, verify on the show page" if e["spotify"] == "live" else "upload episode %s in series order and confirm it is public" % n))
    steps.append("YouTube Podcast: %s." % ("already Public, verify in the playlist" if e["youtube"] == "public" else
                 "upload episode %s through the 4:00 PM ET daily routine (respect the 24-hour cap; never click Verify)" % n))
    steps.append("Apple Podcasts DIRECT upload (independent show, no RSS): Podcasts Connect > show 'without an RSS feed' > Episodes > Add (+) > upload episode %s audio, title, description > Save > Publish." % n)
    steps.append("Do NOT depend on the Spotify RSS feed and do NOT add the episode to any RSS feed; keep sequential order (%s before %03d)." % (n, max(e["ep"] - 1, 1)))
    steps.append("Read back: Spotify / YouTube / Apple each show episode %s publicly; then run --mark %d <platform> <status> for each verified platform." % (n, e["ep"]))
    steps.append("Update EPISODES_100_001.md + MASTER_TASK_LIST.md and append one ledger block.")
    return steps


def prompt_for(state, e, steps):
    return (
        "Podcast '%s', episode %03d '%s'. Rule: Spotify, YouTube and Apple Podcasts each get the episode by independent direct upload, "
        "in sequential order; Apple uses a show without an RSS feed and never depends on the Spotify RSS feed. "
        "Status: spotify=%s, youtube=%s, apple_direct=%s, staged_on_box=%s.\n"
        "Required Apple step: %s\n"
        "In at most 3 short lines, restate that Apple direct-upload step for this episode in your own words, then name the one main risk "
        "(for example: Apple Podcasters Program sign-in, audio extraction, or the YouTube 24-hour cap). Never mention feeds. Do not claim anything was done."
    ) % (state["show"], e["ep"], e["title"], e["spotify"], e["youtube"], e["apple_direct"], e["staged_on_box"], steps[-4] if len(steps) > 4 else steps[0])


def validate(text):
    """Advisory check of the model's brief: it must not contradict the standing rule (e.g. suggest relying on the RSS feed)."""
    t = text.lower()
    problems = []
    if not t.strip():
        problems.append("empty model output")
    for bad in ("random order", "shuffle", "use the rss", "via the spotify rss", "sync from rss", "rely on the rss", "apple podcasts feed", "apple feed", "update the feed"):
        if bad in t:
            problems.append("contradicts standing rule: '%s'" % bad)
    return problems


def ask(model, prompt, timeout):
    body = json.dumps({"model": model, "prompt": prompt, "stream": False,
                       "options": {"num_ctx": 4096, "temperature": 0.2, "num_predict": 90}}).encode()
    req = urllib.request.Request(HOST + "/api/generate", body, {"Content-Type": "application/json"})
    out = json.load(urllib.request.urlopen(req, timeout=timeout))
    return (out.get("response") or "").strip(), out.get("model", model)


def append_receipt(rec):
    os.makedirs(os.path.dirname(RECEIPTS), exist_ok=True)
    with open(RECEIPTS, "a", encoding="utf-8") as fh:
        fh.write(json.dumps(rec, ensure_ascii=False, sort_keys=True) + "\n")


def summary(state):
    eps = state["episodes"]
    return {"show": state["show"], "total": len(eps),
            "spotify_live": sum(e["spotify"] == "live" for e in eps),
            "youtube_public": sum(e["youtube"] == "public" for e in eps),
            "apple_direct_uploaded": sum(e["apple_direct"] in ("uploaded", "published") for e in eps),
            "apple_direct_published": sum(e["apple_direct"] == "published" for e in eps),
            "staged_on_box": sum(e["staged_on_box"] for e in eps),
            "apple_independent_show_created": state["apple_channel"]["independent_show_created"],
            "next_apple_episode": (next_episodes(state, 1) or [{"ep": None}])[0]["ep"]}


def main():
    ap = argparse.ArgumentParser(description="Tri-platform podcast publish planner (local Ollama, no secrets)")
    ap.add_argument("--episode", type=int)
    ap.add_argument("--count", type=int, default=1)
    ap.add_argument("--summary", action="store_true")
    ap.add_argument("--no-llm", action="store_true")
    ap.add_argument("--mark", nargs=3, metavar=("EP", "PLATFORM", "STATUS"))
    ap.add_argument("--timeout", type=int, default=int(os.environ.get("OLLAMA_TIMEOUT", "900")))
    a = ap.parse_args()
    try:
        state = load()
    except Exception as ex:
        print("state error: %s" % ex, file=sys.stderr)
        return 2
    if a.mark:
        ep, plat, st = int(a.mark[0]), a.mark[1], a.mark[2]
        if plat not in ALLOWED or st not in ALLOWED[plat]:
            print("bad platform/status; allowed: %s" % json.dumps(ALLOWED), file=sys.stderr)
            return 2
        hit = [e for e in state["episodes"] if e["ep"] == ep]
        if not hit:
            print("unknown episode %d" % ep, file=sys.stderr)
            return 2
        hit[0][plat] = st
        state["updated"] = now()
        with open(STATE, "w", encoding="utf-8") as fh:
            json.dump(state, fh, indent=1, ensure_ascii=False)
        append_receipt({"ts": now(), "kind": "mark", "ep": ep, "platform": plat, "status": st})
        print("marked episode %03d %s=%s" % (ep, plat, st))
        return 0
    if a.summary:
        print(json.dumps(summary(state), indent=1))
        return 0
    if a.episode is not None:
        eps = [e for e in state["episodes"] if e["ep"] == a.episode]
        if not eps:
            print("unknown episode %d" % a.episode, file=sys.stderr)
            return 2
    else:
        eps = next_episodes(state, max(a.count, 1))
        if not eps:
            print("Nothing pending: every episode is on Apple direct upload.")
            return 0
    model, rc = None, 0
    if not a.no_llm:
        try:
            model = pick_model()
        except Exception as ex:
            print("Ollama unavailable at %s: %s (using deterministic checklist)" % (HOST, ex), file=sys.stderr)
            rc = 3
    print("Show: %s | host: %s | model: %s" % (state["show"], HOST, model or "(none)"))
    print(json.dumps(summary(state)))
    for e in eps:
        steps = checklist(state, e)
        base = "\n".join("%d. %s" % (i + 1, st) for i, st in enumerate(steps))
        source, brief, secs, problems = "deterministic", "", 0.0, []
        if model:
            import time
            t0 = time.time()
            try:
                out, used = ask(model, prompt_for(state, e, steps), a.timeout)
                secs = time.time() - t0
                problems = validate(out)
                if out and not problems:
                    source, brief, model = "ollama:" + used, out, used
                else:
                    print("model brief rejected (%s); checklist stays deterministic" % ", ".join(problems), file=sys.stderr)
            except Exception as ex:
                secs = time.time() - t0
                problems = ["ollama error: %s" % ex]
                print("Ollama call failed: %s; using deterministic checklist" % ex, file=sys.stderr)
                rc = 3
        text = base + ("\n\nOllama brief (%s):\n%s" % (model, brief) if brief else "")
        print("\n=== Episode %03d: %s  [spotify=%s youtube=%s apple_direct=%s staged=%s] (%s, %.1fs) ===" % (
            e["ep"], e["title"], e["spotify"], e["youtube"], e["apple_direct"], e["staged_on_box"], source, secs))
        print(text)
        append_receipt({"ts": now(), "kind": "plan", "ep": e["ep"], "source": source, "model": model, "host": HOST,
                        "secs": round(secs, 1), "validation_problems": problems, "checklist": text,
                        "performed_actions": []})
    print("\nReceipt appended: %s (git-ignored). Plan only; no upload was performed." % os.path.relpath(RECEIPTS, HERE))
    return rc


if __name__ == "__main__":
    sys.exit(main())
