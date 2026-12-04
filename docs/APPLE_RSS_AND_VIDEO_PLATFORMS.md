# Apple via RSS + video podcast platforms (research, 2026-12-04)

Research only. Nothing published, submitted, or changed on any account.

## 1. Spotify for Creators RSS -> Apple
- Find/enable: creators.spotify.com > Settings > Availability > RSS Distribution (visible after first episode). Enabling makes the account email public in the feed. Source: https://support.spotify.com/us/creators/article/finding-and-enabling-your-rss-feed/
- Submit to Apple yourself (Spotify doesn't auto-distribute): https://support.spotify.com/us/creators/article/distributing-your-show-to-other-platforms/
- **Video: audio only.** "Videos and video episodes are only available on Spotify ... audio-only on other platforms." The RSS carries the video's audio. Source: https://support.spotify.com/us/creators/article/publishing-videos/
- Spotify says Spotify for Creators will support Apple HLS video "starting this year"; as of May 14, 2026 it was "coming soon" with no date: https://creators.spotify.com/resources/expanding-video-partners-and-platforms
- Existing Apple RSS draft 6842649119 already points at the Spotify/Anchor feed (`anchor.fm/s/11aec97ec/podcast/rss`, 25 visible episodes) per local receipt capp0/receipts/APPLE_FRENCH_SHOW_CREATED.20261203T2115Z.json. Publishing it = audio-only Rhizombics on Apple.

## 2. Video to Apple by RSS (free)
Apple supports video in standard RSS: MOV/MP4/M4V enclosures, ideally in a dedicated video feed/show (HLS is preferred but not required). https://podcasters.apple.com/support/3684-video-podcasts , https://podcasters.apple.com/support/825-how-to-create-an-episode
Feed requirements (https://podcasters.apple.com/support/823-podcast-requirements , https://help.apple.com/itc/podcasts_connect/en.lproj/itcb54353390.html):
- RSS 2.0, public, XML declaration; server must support HTTP HEAD + byte-range requests.
- Each item: unique `<enclosure url length type>` (`video/mp4`), permanent GUID, ASCII-only file names/URLs.
- Artwork 1400-3000 px square, JPEG/PNG, RGB, no alpha, 72 dpi.
- Encode: MP4, H.264 + AAC stereo 44.1/48 kHz, 1920x1080, constant 24-60 fps, ~6-8 Mbps (RSS.com guide citing Apple's recommendation: https://learn.rss.com/record/video-podcasting/publish-a-video-episode-on-rss-com/).

Options:
- **Self-host (free, fastest under our control):** feed.xml + MP4s on Cloudflare R2 (public bucket/custom domain on edgaraiapps.com, supports range requests; free tier ~10 GB storage, no egress fees, unverified today). Do NOT serve MP4s as Workers static assets (25 MiB per-file limit). Submit new feed URL in Apple Podcasts Connect as a new RSS show ("Rhizombics (Video)"). Feed must not contain personal email unless intended; Apple verifies ownership via Connect account, not feed email.
- RSS.com: video is Max plan only (not free) since Aug 2026.
- Hosts with free tiers and video (verify before use): Fountain/others; not checked in depth.

## 3. Direct video upload
- Spotify for Creators: video upload on web only; account must be verified; goes live instantly. https://support.spotify.com/us/creators/article/publishing-videos/ (size/length caps not stated on that page; not verified).
- YouTube: direct upload (already used). RSS ingestion makes static-image videos only, not video enclosures. https://support.google.com/youtube/answer/13525207 . Default upload limits: 15 min unless channel verified, then up to 12 h / 256 GB; daily cap not published (from general YouTube help, not re-checked today).

## 4. Other free platforms (all RSS-only submission)
| Platform | Upload | Video plays? |
|---|---|---|
| Apple Podcasts | RSS (free) or direct ($19.99/yr program) | Yes (RSS MP4 or HLS) |
| Amazon Music / Audible | RSS | Audio only for RSS feeds (assumed; verify) |
| iHeartRadio | RSS | Audio only |
| Pocket Casts | RSS | Yes, plays video enclosures |
| Castbox | RSS | Plays video enclosures (unverified) |
| Podcast Index -> Fountain, Podverse, etc. | RSS | Yes; Podcasting 2.0 `podcast:alternateEnclosure` video |
| Goodpods | RSS | Audio-focused |
| Overcast, RadioPublic | RSS | Overcast audio only |
Spotify's list of RSS-submit platforms: Amazon Music, Apple, Castbox, Goodpods, iHeartRadio, Overcast, Pocket Casts, RadioPublic.

## 5. REGEX/GbotR1 and draft 6842649119
SearchTranscripts returned no records in this session. Local receipt shows 6842649119 is the English Rhizombics RSS show on the Spotify/Anchor feed, preserved untouched on 2026-12-03 when the French show 6842675274 was created. Held because Edgar first chose the paid direct-upload route (no RSS); now reversed (pt175u).

## Recommendation
Fastest working: (a) today, finish/publish RSS draft 6842649119 from the Spotify feed = audio on Apple within hours-days of review; (b) in parallel, build a self-hosted video feed (R2 on edgaraiapps.com, MP4 H.264 1080p) and submit as a separate Apple video show. Both need Edgar's sign-in/OK to submit.
