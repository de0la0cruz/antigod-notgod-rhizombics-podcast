# PLAYBOOK — AntiGod NotGod Rhizombics

Standing rule: Real-Time Tri-Platform Direct Podcast Publishing (Spotify + YouTube + Apple Podcasts independent direct upload, sequential 100 → 001, no Spotify-RSS dependency).

1. `./run.exe podcast-plan` (or `python3 app.py plan`) — plan the next sequential episode.
2. Do the Spotify, YouTube and Apple direct-upload steps in the approved flows; read back each platform.
3. `python3 scripts/podcast_tri_publish_ollama.py --mark <ep> <spotify|youtube|apple_direct> <status>` after each verified result.
4. Ledger block, `python3 app.py sums`, `python3 app.py scan`, `python3 app.py check`, commit.
Gates: Apple Podcasters Program + sign-in are Edgar's; never click YouTube Verify; never bypass caps; plan-only without Edgar's go on external acts.
