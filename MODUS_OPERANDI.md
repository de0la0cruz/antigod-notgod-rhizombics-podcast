# Modus Operandi — AntiGod NotGod Rhizombics

## 1. Mission
Publish all 100 episodes of **AntiGod NotGod Rhizombics** to Spotify, YouTube Podcasts and Apple Podcasts, each by independent direct upload, sequentially 100 → 001, and keep the status honest.

## 2. Laws (non-negotiable)
1. **Real-Time Tri-Platform Direct Publishing**: Apple Podcasts gets every episode by direct upload to its own independent show (no RSS feed), in step with Spotify and YouTube. Never rely on the Spotify RSS feed.
2. Sequential order 100 → 001 everywhere.
3. Plan, then act only inside approved flows; never claim an upload happened without a read-back on the platform.
4. Zero secrets, passwords, emails or personal data in this repo; sign-ins happen only in Edgar's 1:1 chat. Never click YouTube "Verify".
5. Zero deletions, no force-push, never bypass a platform cap.
6. Purchases (e.g. Apple Podcasters Program) need Edgar's explicit approval.
7. Media (`*.mp4`, `*.m4a`, `*.mp3`) never enters git.
8. Use local Ollama, Grok TUI and Cursor as much as possible; paid/cloud only with Edgar's approval (voice upgrade <= $10/mo incl. French is task RP-09; the 41 missing MP4s 075–056 and 046–026 are task RP-03).

## 3. Workflow
1. `python3 app.py plan` → next sequential episode checklist from local Ollama (validated against a deterministic checklist).
2. Execute the Spotify, YouTube and Apple steps in the browser/connector flows; Apple through "Add a show without an RSS feed".
3. Read back each platform, `--mark` the verified status, update `EPISODES_100_001.md` / `MASTER_TASK_LIST.md`.
4. Append one ledger block, `app.py sums`, `app.py scan`, commit; hub pointer in `GbotAR0/apps/antigod-notgod-rhizombics-podcast/`.
5. After the podcast finishes, the social rollout (owned elsewhere) resumes.

## 4. Routing
Canonical host: Mac Studio + Linux box; mirrors Mac Mini, MacBook Air. Git writes go through GbotAR0 · Agentastic Relay. This app never pushes `GbotAR0` itself.

## Standing Voice Rule — ElevenLabs Creator (Locked 2026-12-03)
- **Standard voice engine (all videos & podcasts moving forward):** Use **ElevenLabs AI** (owner's **Creator** subscription) via Chrome on the box.
- **Voice selection:** Use female or male ElevenLabs voices in **French or English** as specified per project/episode.
- **Auth boundary:** Any ElevenLabs Chrome sign-in happens only in a 1:1 owner chat, never in a group room; zero credentials or emails stored in public repos.
