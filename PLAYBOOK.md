# PLAYBOOK — AntiGod NotGod Rhizombics

Standing rule: Real-Time Tri-Platform Direct Podcast Publishing (Spotify + YouTube + Apple Podcasts independent direct upload, sequential 100 → 001, no Spotify-RSS dependency).

1. `./run.exe podcast-plan` (or `python3 app.py plan`) — plan the next sequential episode.
2. Do the Spotify, YouTube and Apple direct-upload steps in the approved flows; read back each platform.
3. `python3 scripts/podcast_tri_publish_ollama.py --mark <ep> <spotify|youtube|apple_direct> <status>` after each verified result.
4. Ledger block, `python3 app.py sums`, `python3 app.py scan`, `python3 app.py check`, commit.
Gates: Apple Podcasters Program + sign-in are Edgar's; never click YouTube Verify; never bypass caps; plan-only without Edgar's go on external acts.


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
