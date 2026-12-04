# SOP — AntiGod NotGod Rhizombics (`antigod-notgod-rhizombics-podcast`)

Show: **AntiGod NotGod Rhizombics** · 100 episodes · sequential order **100 → 001** on every platform.
Authorized by owner messages t157u, t158u, t159u, t160u, t161u. Zero PII, zero emails, zero secrets in this repo.

## STANDING RULE — Real-Time Tri-Platform Direct Podcast Publishing
**Spotify + YouTube + Apple Podcasts, each an independent direct per-episode upload.**
- Whenever an episode goes up on Spotify and YouTube, it is uploaded **directly to Apple Podcasts in real time** through Apple's
  independent channel/show: Apple Podcasts Connect → **New Show → "Add a show without an RSS feed"** → Episodes → **Add (+)** → upload audio → Save → Publish.
- **Sequential order** (100 → 001) on Apple, same as Spotify and YouTube. No random-order complication.
- **No dependence on the Spotify RSS feed.** Apple is never fed by any RSS feed, so an RSS lapse can never break Apple's sync, and nobody has to
  re-check feed sync across our many podcasts.
- The legacy RSS-based Apple draft is left untouched (zero deletions) and is **not published**.
- Real-time means per episode: when episode N is confirmed live on Spotify (and YouTube when its daily cap allows), episode N goes to Apple
  in the same working window. YouTube's 24-hour cap never blocks Spotify or Apple; YouTube catches up via its routine. Never skip an order step.

## Tooling policy (Owner t163u)
Use **local Ollama, Grok TUI and Cursor as much as possible** for planning, scripting, media remakes and checks. Cloud or paid services only with Edgar's explicit approval.

## Media and voice work items
- **Missing MP4s:** 41 episodes have no `video.mp4` on the box: **075–056** and **046–026**. First locate them (Mini `~/tmp/rhizome100` unzip; iCloud zip `AGNG-Rhizome-100-Videos-17-Folders.zip`); if not recoverable, **remake** them locally (narration + visuals), then stage and re-run the planner.
- **Voice upgrade (task RP-09):** find a multilingual AI voice, **including French**, at **<= $10/month**. Evaluate local/free first (edge-tts voices already in use, open-source local TTS), produce short samples, report cost and quality; Edgar approves any subscription before it is bought. Decide revoice of 075–001 (RP-08) with this.

## Gates (ask Edgar before crossing; never bypass)
1. Apple direct upload needs the **Apple Podcasters Program** (paid enrollment) and a sign-in only Edgar can complete (his 1:1 chat). Any purchase needs his explicit approval.
2. Apple takes **audio** files: extract an m4a/mp3 locally from each `video.mp4` (media is never committed).
3. Apple review/Publish clicks and any YouTube "Verify" click: never click Verify; Publish only inside the approved flow.
4. Rate caps (YouTube 24-hour) wait for the next window; never bypass a cap.

## Per-episode procedure (what `scripts/podcast_tri_publish_ollama.py` plans)
1. Pack present: `NNN/{video.mp4,title.txt,description.txt,caption.txt}`; audio extracted locally.
2. Spotify: upload in series order; confirm public on the show page.
3. YouTube Podcast (`@Daidalos_Zeus`, playlist in `CHANNELS_AND_LINKS.md`): daily routine at 4:00 PM ET uploads the next missing episodes.
4. Apple Podcasts direct upload of the same episode (title, description, audio), Save, Publish.
5. Read back each platform; record with `--mark <ep> <platform> <status>`; update `EPISODES_100_001.md` and `MASTER_TASK_LIST.md`; append one ledger block.

## Ollama-runnable
- `python3 app.py plan [--episode N] [--count K]` or `python3 scripts/podcast_tri_publish_ollama.py` → plan/validate against local Ollama
  (`http://127.0.0.1:11434`, auto-detected model, zero external keys). Plan only: it never uploads, signs in or reads secrets.
- `./run.exe podcast-plan` → shared GbotAR0 launcher plans the same task through Ollama and appends `execution-log.md` (git-ignored).
- Receipts: `private/receipts/tri_publish_receipts.jsonl` (git-ignored).

## App, sync and ledger
- Verify before and after: `python3 ledger/chain_cli.py verify` (VALID), `python3 app.py scan` (CLEAN), `python3 app.py check` (SHA256SUMS OK).
- One dated sentence per real action in `ledger/cosmos_chain.jsonl` (`antigod-notgod-rhizombics-podcast-ledger-1`). No force-push, zero deletions.
- Hub pointer: `GbotAR0/apps/antigod-notgod-rhizombics-podcast/`. Bridge pointers only (`RHIZOME_BRIDGE.json`); no history merged.
- This app is separate from `latest-in-ai` (frontier AI research only); podcast work never goes there.

## Standing Voice Rule — ElevenLabs Creator (Locked 2026-12-03)
- **Standard voice engine (all videos & podcasts moving forward):** Use **ElevenLabs AI** (owner's **Creator** subscription) via Chrome on the box.
- **Voice selection:** Use female or male ElevenLabs voices in **French or English** as specified per project/episode.
- **Auth boundary:** Any ElevenLabs Chrome sign-in happens only in a 1:1 owner chat, never in a group room; zero credentials or emails stored in public repos.


## WRITE_FORWARD — ElevenLabs narration v1.0.0 (2026-12-03)

All new video/podcast narration follows [the versioned Chrome playbook](docs/NARRATION_POLICY.v1.md).
Use ElevenLabs through **Google Chrome**, natural synthetic AI female/male voices,
French or English as requested; **both female and male for each two-voice episode**.
Creator subscription is **user-reported** until the main agent checks the existing UI;
quota remains unknown until observed. Optional API disabled, no API engine claimed,
no unapproved/local voice substitution, purchases, or cloned-human claims.

Record actual provider, voice IDs/names, language, model/version/settings (explicit
unknowns allowed only where unavailable), script SHA-256, output audio SHA-256,
consent/AI disclosure, quota observation and generation evidence. A specification is
not generation. This supersedes earlier future-narration local/free TTS defaults;
other local planning tools retain their roles. Existing approved French Anna + Richie
Tekan cuts and all earlier approved assets remain valid, untouched and not rerendered.

Mini adoption here is **guidance/config only**, not verified engine enforcement or
four-host deployment. See `docs/narration-policy.v1.json` at this tree root. Main agent
retains browser/publication ownership. No publication ledger, receipt, account-status,
current pointer, running service, active media or queue is changed by this amendment.


## WRITE_FORWARD — Creator account evidence, 2026-12-04 ~00:55 UTC

Creator plan is now **VERIFIED_UI**, based on Edgar's direct observation reported
in this chat of the existing ElevenLabs Chrome `/app/home` profile menu:
**My Workspace; total 131,000 credits; remaining 121,721 credits**. This supersedes
the earlier user-reported plan status above. [Dated evidence](docs/narration-account-observation.20261204T0055Z.json) records
the attribution; this sidecar did not inspect or control the browser. No email,
OAuth URL/token or credential is retained. The credit count is a snapshot only:
**refresh the balance before every future generation**, never reuse it as a live
entitlement. No generation, credit use, upgrade, API call or voice cloning occurred
in the reported sign-in. Existing approved cuts, Chrome ownership and all production
guards remain unchanged. Blank per-production specifications still require a fresh
observation and actual generated audio; this evidence does not complete them.
