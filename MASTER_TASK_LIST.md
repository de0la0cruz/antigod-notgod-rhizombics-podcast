# Master Task List — AntiGod NotGod Rhizombics

Updated Thu Dec 3, 2026, 7:05 PM (America/Detroit). Machine-readable copy: [`TASKS.json`](TASKS.json).
Status keys: `done` · `in_progress` · `blocked` · `waiting_owner` · `queued` · `routine`.

## P0 — Top priority
| ID | Task | Status |
|---|---|---|
| RP-P0 | **Apple Podcasts independent direct-upload channel & real-time tri-platform sync**: create the independent show ("Add a show without an RSS feed"), then upload 100 → 001 sequentially, each episode in step with Spotify and YouTube. No Spotify-RSS dependency. | in_progress (planner live; show not yet created) |
| RP-P0a | Edgar: confirm Apple Podcasters Program enrollment (paid) and complete the Apple sign-in in his 1:1 chat | waiting_owner |
| RP-P0b | Extract audio (m4a/mp3) from each staged `video.mp4` locally for Apple | queued |

## Platform work
| ID | Task | Status |
|---|---|---|
| RP-01 | Spotify show created; **100–076 live (25/100)** | done |
| RP-02 | Spotify **075–001** sequentially (34 staged on box: 055–047, 025–001) | in_progress |
| RP-03 | **P0** Locate (Mini `~/tmp/rhizome100` unzip; iCloud `AGNG-Rhizome-100-Videos-17-Folders.zip`) or **remake the 41 missing MP4s**: **075–056** (20) and **046–026** (21) | queued |
| RP-04 | YouTube Podcast playlist on `@Daidalos_Zeus`; **100, 099 public** | done |
| RP-05 | YouTube **098–001** via daily 4:00 PM ET routine (24-hour cap; self-removes at 100/100) | routine |
| RP-06 | Legacy RSS-based Apple draft: leave untouched, never publish | done (policy) |
| RP-07 | Keep `EPISODES_100_001.md` + `state/tri_platform_state.json` current after every batch | routine |
| RP-09 | **Voice quality upgrade:** multilingual AI voice **including French** at **<= $10/month**. Local/free first (edge-tts, open-source local TTS), compare samples, Edgar approves any spend. Applies to the remake of the 41 missing MP4s and any revoice of 075–001. | queued |
| RP-10 | **Tooling policy:** use **local Ollama, Grok TUI and Cursor** as much as possible (planning, scripts, remakes, checks); cloud/paid only with Edgar's approval | routine |
| RP-08 | Decide narration for 075–001: original vs. revoice (edge-tts Ava) | waiting_owner |

## App and sync
| ID | Task | Status |
|---|---|---|
| AP-01 | Standalone repo `antigod-notgod-rhizombics-podcast`, ledger `antigod-notgod-rhizombics-podcast-ledger-1` VALID, scan CLEAN, SHA256SUMS OK | done (local commit) |
| AP-02 | Hub folder `GbotAR0/apps/antigod-notgod-rhizombics-podcast/` staged (README, RHIZOME_BRIDGE.json, standalone.manifest.json, playcard.json, run.exe) | done (staged; GbotAR0 · Agentastic Relay pushes) |
| AP-03 | Create GitHub repo `de0la0cruz/antigod-notgod-rhizombics-podcast` and push (needs Edgar's OK) | waiting_owner |
| AP-04 | Wire into `RHIZOME-BRIDGE.json` and registry; sync Studio, Mini, Air, iCloud | queued (GbotAR0 · Agentastic Relay) |

### P0 — ElevenLabs Creator Voice Pipeline (`RP-P0-ELEVENLABS`)
- Generate all video and podcast narration moving forward via **ElevenLabs AI (Creator subscription)** in Chrome on the box using female or male voices in **French or English** as specified.
- Apply across all 100 **AntiGod NotGod Rhizombics** episodes and future podcast/video series.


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
