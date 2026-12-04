#!/usr/bin/env python3
"""AntiGod NotGod Rhizombics — standalone app. Zero dependencies, Python 3.9+.

Real-Time Tri-Platform Direct Podcast Publishing: Spotify + YouTube + Apple Podcasts independent direct upload,
sequential 100 -> 001, no Spotify-RSS dependency.

Usage:
  python3 app.py status                 # version, ledger tip, platform counts, task counts
  python3 app.py plan [planner args]    # Ollama planner (scripts/podcast_tri_publish_ollama.py): --episode N --count K --no-llm --summary
  python3 app.py docs                   # list linked documents
  python3 app.py tasks [GROUP]          # master tasks (apple-direct|rhizombics-100|app-ledger)
  python3 app.py verify                 # ledger hash-chain verify (VALID / INVALID)
  python3 app.py check                  # verify SHA256SUMS
  python3 app.py sums                   # regenerate SHA256SUMS
  python3 app.py scan                   # secret / personal-data scan of public files
"""
import hashlib
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "ledger"))
import chain_cli  # noqa: E402

DOCS = ["README.md", "SOP.md", "MODUS_OPERANDI.md", "MASTER_TASK_LIST.md", "CHANNELS_AND_LINKS.md",
        "EPISODES_100_001.md", "PLAYBOOK.md", "TASKS.json", "RHIZOME_BRIDGE.json"]
SKIP_DIRS = {".git", "private", "__pycache__"}
SKIP_FILES = {"claude-backend.json", "execution-log.md", ".DS_Store"}
SUMS = "SHA256SUMS"
PLANNER = os.path.join(HERE, "scripts", "podcast_tri_publish_ollama.py")


def tracked_files():
    out = []
    for root, dirs, files in os.walk(HERE):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
        for f in sorted(files):
            rel = os.path.relpath(os.path.join(root, f), HERE)
            if rel == SUMS or f.endswith(".pyc") or f in SKIP_FILES:
                continue
            out.append(rel)
    return sorted(out)


def sha(path):
    h = hashlib.sha256()
    with open(os.path.join(HERE, path), "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def cmd_sums():
    lines = ["%s  %s" % (sha(p), p) for p in tracked_files()]
    with open(os.path.join(HERE, SUMS), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print("wrote %s (%d files)" % (SUMS, len(lines)))
    return 0


def cmd_check():
    bad, n = [], 0
    with open(os.path.join(HERE, SUMS), encoding="utf-8") as fh:
        for line in fh:
            if not line.strip():
                continue
            digest, path = line.rstrip("\n").split("  ", 1)
            n += 1
            if not os.path.exists(os.path.join(HERE, path)) or sha(path) != digest:
                bad.append(path)
    print(json.dumps({"status": "OK" if not bad else "MISMATCH", "files": n, "mismatches": bad}, indent=2))
    return 0 if not bad else 1


def cmd_verify():
    blocks = chain_cli.load()
    ok, problems = chain_cli.verify(blocks)
    tip = blocks[-1] if blocks else {}
    print(json.dumps({"chain_id": chain_cli.CHAIN_ID, "status": "VALID" if ok and blocks else "INVALID",
                      "height": tip.get("height"), "tip_hash": tip.get("hash"), "problems": problems}, indent=2))
    return 0 if ok and blocks else 1


EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PHONE = re.compile(r"(?<![\w/.-])\+?1?[\s.-]?\(?\d{3}\)?[\s.-]\d{3}[\s.-]\d{4}(?![\w/])")
SECRET = re.compile(r"(ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-[A-Za-z0-9_-]{20,}|xai-[A-Za-z0-9]{20,}"
                    r"|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----|AG_NG_GITHUB_TOKEN\s*=)")


def cmd_scan():
    hits, n = [], 0
    for p in tracked_files():
        if p == "app.py":
            continue
        try:
            text = open(os.path.join(HERE, p), encoding="utf-8").read()
        except (UnicodeDecodeError, OSError):
            continue
        n += 1
        for kind, rx in (("email", EMAIL), ("phone", PHONE), ("secret", SECRET)):
            for m in rx.finditer(text):
                hits.append({"file": p, "kind": kind, "match": m.group(0)[:12] + "…"})
    print(json.dumps({"status": "CLEAN" if not hits else "FOUND", "files_scanned": n, "hits": hits}, indent=2))
    return 0 if not hits else 1


def load_tasks():
    with open(os.path.join(HERE, "TASKS.json"), encoding="utf-8") as fh:
        return json.load(fh)


def cmd_tasks(group=None):
    for t in load_tasks().get("master_tasks", []):
        if group and t["group"] != group:
            continue
        print("%-7s %-3s %-13s %-26s %s" % (t["id"], t["priority"], t["group"], t["status"], t["title"]))
    return 0


def git_head():
    try:
        return subprocess.check_output(["git", "-C", HERE, "rev-parse", "--short", "HEAD"],
                                       stderr=subprocess.DEVNULL).decode().strip()
    except Exception:
        return None


def status():
    blocks = chain_cli.load()
    ok, _ = chain_cli.verify(blocks)
    t = load_tasks()
    counts = {}
    for x in t.get("master_tasks", []):
        k = x["status"].split(" ")[0]
        counts[k] = counts.get(k, 0) + 1
    with open(os.path.join(HERE, "state", "tri_platform_state.json"), encoding="utf-8") as fh:
        eps = json.load(fh)["episodes"]
    return {"app": t["title"], "version": t["version"], "git_head": git_head(),
            "standing_rule": t["standing_rule"],
            "platforms": {"spotify_live": sum(e["spotify"] == "live" for e in eps),
                          "youtube_public": sum(e["youtube"] == "public" for e in eps),
                          "apple_direct_uploaded": sum(e["apple_direct"] != "pending" for e in eps), "total": len(eps)},
            "ledger": {"chain_id": chain_cli.CHAIN_ID, "status": "VALID" if ok and blocks else "INVALID",
                       "height": blocks[-1]["height"] if blocks else None},
            "tasks": counts}


def main(argv):
    cmd = argv[1] if len(argv) > 1 else "status"
    if cmd == "status":
        print(json.dumps(status(), indent=2))
        return 0
    if cmd == "plan":
        return subprocess.call([sys.executable, PLANNER] + argv[2:])
    if cmd == "docs":
        for d in DOCS:
            print(("ok   " if os.path.exists(os.path.join(HERE, d)) else "MISS ") + d)
        return 0
    if cmd == "tasks":
        return cmd_tasks(argv[2] if len(argv) > 2 else None)
    if cmd == "verify":
        return cmd_verify()
    if cmd == "check":
        return cmd_check()
    if cmd == "sums":
        return cmd_sums()
    if cmd == "scan":
        return cmd_scan()
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
