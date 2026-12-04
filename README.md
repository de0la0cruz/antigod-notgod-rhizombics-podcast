# AntiGod NotGod Rhizombics — podcast publishing app (`antigod-notgod-rhizombics-podcast`)

Standalone mini-app (own Git tree) for publishing the 100-episode podcast **AntiGod NotGod Rhizombics** to Spotify, YouTube Podcasts and Apple Podcasts.
Sibling of `latest-in-ai` (frontier AI research only), `pornotheologist`, `agng2-maintainer`, `chaucer-archive`; hub folder `GbotAR0/apps/antigod-notgod-rhizombics-podcast/`.

**Standing rule — Real-Time Tri-Platform Direct Podcast Publishing:** every episode goes up on Spotify, YouTube and Apple Podcasts by independent direct upload (Apple: "Add a show without an RSS feed"), sequential 100 → 001, with no dependence on the Spotify RSS feed.

```bash
python3 app.py status            # state, ledger, task counts
python3 app.py plan [--episode N] [--count K] [--no-llm]   # Ollama planner (http://127.0.0.1:11434)
./run.exe --list                 # shared GbotAR0 launcher; try ./run.exe podcast-plan
python3 ledger/chain_cli.py verify
python3 app.py scan              # PII / secret scan
python3 app.py check             # SHA256SUMS
```

Docs: `SOP.md`, `MODUS_OPERANDI.md`, `MASTER_TASK_LIST.md`, `TASKS.json`, `CHANNELS_AND_LINKS.md`, `EPISODES_100_001.md`, `PLAYBOOK.md`, `RHIZOME_BRIDGE.json`.
Ledger: `antigod-notgod-rhizombics-podcast-ledger-1` (`ledger/cosmos_chain.jsonl`, local hash chain; not a running validator).
Rules: zero secrets/PII/emails; media never committed; zero deletions; no force-push; purchases and sign-ins are Edgar's.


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
