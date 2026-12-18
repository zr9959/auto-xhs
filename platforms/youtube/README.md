[中文](README.zh-CN.md) | English

# YouTube module: English channel operation

> New here? Start with Steps 1–5 in the root [SETUP.md](../../SETUP.md) first — pick your language, this platform, and your automation level, log in yourself, and answer the setup questions. Then come back here and continue with this module.

For a US audience, all in English. Topics are rethought around what US viewers care about — money, subscriptions, accounts, privacy, devices, services — not translated from Chinese scripts.

## Three standards (all three must pass)

1. **Why does this matter to me**: open on the viewer's money, account, device, or a service they use.
2. **Plain words**: short, everyday sentences; explain any term in the same sentence.
3. **Real interfaces and concrete details**: real screenshots, concrete numbers, concrete steps — no empty concept talk.

## Titles and thumbnails

- **Titles**: conflict up front, concrete numbers, suspense without clickbait. A strong formula is question + action + specific result — name the device, system, or version and the outcome, for example `Is Someone Tracking Your Phone? How to Check and Stop Them`. Keep long-video titles under 55 characters, with the product or scene word in the first 35. Title and thumbnail say different things: **no word on the thumbnail appears in the title**. Shorts titles stay under 40 characters — in the feed only one line shows.
- **Thumbnails: one fixed template.** Long-video thumbnails match the video's own style — if the video is 3D animation, the thumbnail anchor is a 3D render, not paper craft and not flat clip-art icons. Fix the background color, layout, font, and corner label once; each episode swaps only the picture and the words. At most 3 words, no small text anywhere in the image, and add the words yourself in an editor — never let the image model draw text, it comes out blurred or wrong. Characters side-on or from behind, no fake faces. People, scenes, and objects must be there — a thumbnail can't be just big text. Export as 1280×720, 2560×1440, or 3840×2160, under 5 MB. Line up your last few thumbnails side by side: if the template drifts, redo. Then check readability shrunk to phone size, and run the 1-second glance test: a stranger must be able to say what the video is about.
- Production decisions like titles, thumbnails, and scripts are settled from the knowledge base and executed — not brought back one by one for approval. Only account-verification steps that need the owner go back to a person.

## Picking topics

A topic needs proof before you make it. Two kinds count: an **outlier** — a video from a channel in your space that got at least 3 times that channel's recent average, at least 100,000 views, within the last year — or **search demand** checked in Studio's Research tab. A topic with neither doesn't get made. Rework the angle, don't copy the title and structure. When your queue runs low (3 or fewer pieces left to make), refill it and attach the proof line to each new item. A useful starting mix is 40% AI tools for ordinary people, 25% saving money on phones and subscriptions, 20% scams, privacy, and account safety, 15% smart home and devices — adjust it to your channel.

**Search-first main videos.** Build the main long video around one question a viewer would type into search. Check the demand in Studio Research before you commit, and write the title in the searcher's own words. When you change format, run a small batch first (about four videos), then judge by impressions and search CTR against your old baseline — not by one video.

## Retention and pacing

- **First 5 seconds act out the title's conflict**: no self-introduction first, no background first — play the conflict from the title straight away.
- **First 30 seconds, three beats.** 0–5 seconds: say the title's promise out loud and show visual proof at the same time (the scam text, the setting switched off, the before/after price). 5–15 seconds: say what this costs the viewer — money, account, phone — if they don't watch. 15–30 seconds: the roadmap ('this video covers 3 things, the last one is the easiest to miss').
- **Hook again at 2:30–3:00.** Before any background section, add a second hook — a new twist, a worse consequence, a result that goes against common sense. If there is no second hook, cut the background section.
- **Main body in plain words + viral pacing**: one turn every 20–30 seconds; every key point gets a strong visual, lit up one by one.
- **The picture must have something in it**: every video needs rich visuals tied to the content (people, scenes, objects) — no big-text screens carrying the whole video. An official picture counts as one qualifying element, but on its own it's not enough.
- **Numbers to aim for.** 30-second retention at or above 60%. For a 6–9 minute video, average view percentage around 30% is good — longer videos read lower, don't grade them by the same bar. Shorts live or die by Viewed vs Swiped Away: 70–90% is good, under 60% usually can't move. A Short's sweet spot is 25–45 seconds, one point per Short, and the core message lands in the first third; up to about 60 seconds works if the core point still lands in the first third. First frame is the hook: result, amount, or warning on screen, first spoken line is the conclusion. End so the last line loops back into the first.

## Production standards

- **Voice roles.** The narrator uses one fixed voice, and that voice is never used for any character line. AI clips show no on-screen people, so voice is the only signal that tells characters apart: different characters in the same scene must sound different. If you have more characters than voices, merge characters or tell them apart another way (for example a phone-effect treatment) — never let two characters share one clean voice. Once the narrator voice is set, don't change it: a new voice reads as a new host. If your main text-to-speech service fails, fall back to a second TTS engine. Never ship silent, and never mix in an old voice. For a US audience, pick an American-accent voice and check American spelling in the script (-ize, behavior, customize).
- **Assets first.** Before you generate any clip, make a still reference image for each key person, key scene, and key object. Keep one folder per person — `characters/<name>/` — with the reference image, one fixed look description (hair, glasses, clothes, marks), and that person's voice mapping. Scenes and key objects live in the episode folder. Every clip is image-to-video from its reference image, never text-only. Promo Shorts reuse the same assets. Check frames against the reference image: if the face, clothes, or key object drift, regenerate that clip. If your video is about a country, the people on screen must look like they are from that country — say so in the prompt, and check faces when you review frames.
- **Clip length.** Cut the voiceover into units of 30 seconds or less, at its turning points. If one unit says it clearly, don't split it into two. State the target length on every generation — some generators default to a short clip (often 10 seconds) when you don't, and you only find out after. Need longer than one clip allows? Extend from the last frame so the picture carries on. Shots may change inside one clip, but the rules don't relax: real element motion, no single composition sitting still past 15 seconds, same frame checks. Give the generator several reference images per person or scene if it takes them — more anchors, less drift. If generation quota runs out mid-episode, stop. Don't retry in a loop and don't downgrade to still pictures to fill the slot — resume when quota returns and let the slot move.
- **Ship in 1080p.** Long videos are 1920×1080, Shorts are 1080×1920. Don't render in 1440p: it costs render time and file size for no visible gain on this kind of video. AI clips may come out at 720p from the generator — upscale them to the 1080p canvas when you assemble, and never ship a 720p master. Upscaling adds no new detail; that is a known limit, not a fix.
- **Sound first, picture follows.** Time the whole video to the measured voiceover file, not the other way around. A clip is never shorter than its audio, and never longer than its audio plus 0.5 seconds. Don't speed up the voice or stretch the picture to make them fit — if the timing is off, rewrite the line or re-cut the clip.
- **Acceptance gates, every episode.** Loudness −14 LUFS. Similarity scan: one frame every 5 seconds, perceptual hash — near-duplicate frames more than 30 seconds apart fail. Motion check per segment: take frame pairs 2 seconds apart in 6 scenes; the change must sit on an element (blinking, lip sync, a moving arm, a shifting object), not on a global zoom. Subtitles uploaded as a real caption track, never auto-captions only. Every episode also records two lines: the originality self-check (own script, own screenshots or self-test, real structural difference from last episode) and the AI disclosure call (disclose when the content looks real and could mislead; plain TTS over your own script needs no disclosure).
- **Sensitive-content gate.** Before upload, scan the script text once. If it carries political or sensitive lines, the video does not go up and does not get scheduled — cut those lines when you adapt the material, then scan again on receipt. No exceptions for a slot that is already booked.
- **Music.** Use a licensed music source you have the rights to. If a service needs a paid plan for commercial use, generate and download inside the paid period — otherwise the license doesn't count. If the login expires, ask the owner to log in again. Don't create accounts, subscribe, or pay on your own.
- **Paper puppets (standalone Shorts only).** Cut people out with AI background removal, not color keying — color keying pulls paper-texture specks into the outline. Before cutting, check the source art at 100% zoom around the head and neck: a visible seam, tone break, or misaligned neck means regenerate the person, don't patch it. The head stays locked to the body — no nodding, no head tilts; expression comes from blinking (every 2–5 seconds) and mouth shapes driven by the real voice waveform. Backgrounds stay alive too: curtains and leaves sway, sunbeams drift, clock hands move.
- **No repeats, keep it moving**: no single composition runs longer than 15 seconds; picture elements must really move (blinking, lip sync, limbs, movement) — not a whole image sliding around to fake it.
- **People extraction**: a person is one whole source image — never cut the head out separately. Only eyes, mouth, arms, and legs may move, taken as patches from that same source. If the source head-neck is broken, regenerate the person — no cutting the head to patch it.
- **Text style**: on-video text uses a cream-paper background with dark text, no flashy backgrounds.
- **Production log**: every episode logs start, end, and time per stage; a long video must be finished two nights before its publish date, leaving one night of buffer. Budget one long video at 3–4 hours from zero, including render time. A new character costs about 30–40 minutes (art plus cutting plus alignment).

## Visual style

**Two routes, split by format.** Long videos use AI clips plus real interface cards: story parts are AI clips of 30 seconds or less, cut at the voiceover's turning points (see Clip length above), steps and prices use real interface cards. Standalone Shorts still use the paper-puppet route below. Recap Shorts are cut from the long video and keep its style. A long video is finished in one session, not split across days. If you run out of generation quota mid-way, that is the one exception: stop, and pick up where you stopped when quota returns.

Paper craft is the style for standalone Shorts. Long-video thumbnails use the fixed template above, in the video's own style. Long-video story parts use 3D animation (Pixar-style). Real interface cards keep their paper frame. Pick one 3D look, fix it as the visual anchor for the first batch, and keep using it — don't let the look drift from clip to clip. Color board, prompt prefix, and guardrails are in `core/paper-style.md` (the Xiaohongshu appendix — same source shared by both sides, not written twice). When the style rules change, both sides check against each other.

## Shorts playbook

Two kinds run on the schedule: recaps of the main long video, and the second series' own Shorts. Shorts are not the long video's leftovers: a standalone mini-topic (one answer plus a question for the comments) gets its opening and ending rewritten to Shorts pacing.

**Recap Shorts.** Cut the strongest 30–60 seconds from that week's long video, result included in full. End by naming the long video's full title out loud, with the words on screen for the last 3–5 seconds. Links in Shorts descriptions and comments are not clickable, so the spoken title is the bridge — don't rely on a pasted URL. Teaser Shorts (suspense with no result) tested poorly as a habit; skip them unless you have proof they work for your channel. **Copyright line:** a Short over 60 seconds with any live copyright claim gets blocked worldwide (a long video in the same spot is only claimed). Check Content ID before you publish any Short over 60 seconds. Shorts watch time doesn't count toward the 4,000-hour long-video monetization bar.

## Publish schedule (US Eastern Time — all audience-facing times are ET; internal work keeps local time)

- **Schedule (ET).** Two long videos a week: the main one Sunday 10:00 AM, the second series Saturday 10:00 AM. Four Shorts: a recap of the main long video Monday 7:00 PM, and second-series Shorts Wednesday, Thursday, Friday 9:00 PM. Keep at least 4 hours between any two posts. News pieces don't wait for the schedule. Keep a schedule for at least 12 weeks before you judge it, and convert ET by the actual date — never hard-code the offset.
- **If a slot is missed**, the piece moves to the next open slot of the same type. Don't post late, don't skip it, and don't move other scheduled pieces. A timely swap must never eat a long video's two-night buffer.

## SEO and discovery

Build playlists by problem, not by format: one problem is one playlist, and the playlist title is written like a search term. A long video goes into its playlist at publish time. End screens point to the next video in the same series, not the newest video. Titles, descriptions, tags, playlists, end screens, and cards all get done. Descriptions carry timestamp chapters. If end screens and playlists are not done yet, say so in the checklist and set a date — don't leave them hanging with no owner.

## API first

Upload, scheduling, thumbnails, subtitles, playlists, comments, and data all go through the official API first. The browser only handles what the API doesn't have: end screens, cards, premiere settings, copyright appeals. **Do not set a Related video on Shorts.** It needs advanced-feature verification, and the call is to skip it: send viewers to the next video in the series with the end screen and the playlist instead.

End screens run in the last 10 seconds: the next video in the same series plus a subscribe element. Cards: at most 5 per video, and use them sparingly on explainers.

Known API gotchas: a video update can report success without changing tags — change tags with a direct Data API call and re-read a few minutes later (propagation delay). Captions insert only accepts videoId, language, name, and isDraft — passing anything else returns 400 invalidMetadata. If the caption insert hangs, upload subtitles with the resumable protocol instead. Some upload CLIs add their own tag automatically — check the tag list after upload and remove it. A `>` in the description can be rejected as invalidDescription — use → instead. Check the access token refreshes before you call the tool; if refresh fails, fix the token first or the tool may hang on interactive auth. Daily quota is 10,000 points; one upload costs 1,600.

## Monetization and policy notes

- Originality: reposts, repeated content, and low-quality AI stitching fail monetization review.
- **Inauthentic content** is the current name for the old repetitious-content rule, and it is judged at channel level: your own script, your own research, your own screenshots pass; a template with only the topic word swapped does not. Don't invent an AI expert persona to give money advice — present your own research and skip firm financial advice. Mid-roll ads need 8 minutes or more; don't pad a video to 8 minutes while retention is your bottleneck.
- Label AI content as the platform requires; no AI visuals involving real people or real events.
- **Pinned comments.** Pin the ending question at publish time. Advanced features can unlock on channel history alone, with no ID check — try pinning once and look for the pinned badge before you assume you need verification. Related video, Test & Compare, and community posts may still need it; if a feature is locked, leave it and move on. The pinned comment is the same specific question the video ends with, not a link (links in Shorts comments don't work, and a pinned comment is a poor place to send traffic). Action steps and corrections don't go in the pin; they go in the description or chapters. Only use them as the pin when the episode has no good ending question. In the first 48 hours, heart and reply to the first 5–10 comments; the best reply can become the hook of the next video.
- **Comments, first 48 hours.** Scan comments daily for the first 48 hours and reply to every real question. Keep a blocklist of common scam words (chat apps, crypto, recovery, fake support) and hold those for review. Hide users who only insult or bait; report and delete spam and fake support. If a viewer shares a real experience ('this happened to me too'), reply fast — with names removed, it is your most honest source of next topics.
- Account abilities like phone verification and custom thumbnails should be done early, once and for all.

## Data review

**Weekly review (Monday, around 10:30).** Once a week, go through every video published last week, one by one: impressions, click-through rate by traffic source, 30-second retention, average view percentage, subscriber conversion, New / Casual / Regular viewers. Run the 7-day diagnosis on any video that hits 7 days old: low exposure means a topic or new-channel problem; low CTR means packaging; bad retention means the opening or a dead middle section; good numbers but no subscribers means no reason to come back. Change one variable at a time. Judge by the median video, not the average. A video at 2–3× your median with CTR at 4%+ and retention at 35%+ is a candidate to double down on — same topic or format, new angle. Keep Shorts and long videos in separate 28-day windows; never add their views together. Write one lesson learned and the next changes back into the module.

**Weekly full check (Friday, around 17:18).** Once a week, audit the whole system — docs, scripts, queue, links — and fix drift and broken links on the spot. Rule changes the owner must decide go back to the owner; the rest gets fixed.

**Studio bell.** Read Studio notifications in the weekly review. Copyright claims: record only, don't appeal on your own. Warnings or strikes: record and report, let the owner decide.

**48-hour check.** Look once a day at videos published in the last 48 hours; stay silent unless a trigger fires. Under 500 impressions means observe only — new packaging can't revive a video nobody was shown. Rework packaging only at 500+ impressions with CTR under 2%: change the title or the thumbnail, never both, note the date, and compare the next 48 hours. Judge CTR only at 500–1,000 impressions or more.

**When to judge.** Day 7 is the full diagnosis. Day 28 is the long tail (search videos often start moving in week 3–4). CTR only means something split by source (Browse 2–5%, overall 3–6% is normal). Never delete and repost a flop.

## Runnable code (`scripts/check_upload.py`)

Check an upload package before uploading. FAIL items must be fixed.

```bash
# The package directory holds: title.txt, description.txt, thumbnail.jpg/png, video.mp4, tags.txt (optional), captions.srt/vtt
python3 scripts/check_upload.py --dir <package directory>          # long video
python3 scripts/check_upload.py --dir <package directory> --shorts # Short
```

Checks: title missing or over 100 characters (FAIL); long-video title over 55 characters, or Shorts title over 40 characters with `--shorts` (WARN); thumbnail missing or not 1280×720, 2560×1440, or 3840×2160 (FAIL), thumbnail file over 5 MB (WARN); video missing or undecodable (FAIL); video at 720p (FAIL — ship in 1080p); video at any other size than 1920×1080 or 1080×1920 (WARN); with `--shorts`, video over 60 seconds (WARN, copyright claims can block it) and over 180 seconds (FAIL, not a Short); long video under 8 minutes prints one INFO line (no mid-roll ads, not an error); captions file missing, empty, or unparseable (WARN); description missing (WARN), description containing `>` (WARN, can be rejected as invalidDescription); chapters not starting at 0:00 (FAIL), fewer than 3 chapters (WARN), two chapters under 10 seconds apart (WARN), no chapters (WARN, long videos only); tags over 500 characters total (WARN).

Test record (2026-12-18, self-made packages): good long package (32-character title, 3840×2160 thumbnail, 1920×1080 video at 481 seconds, valid captions, 3 chapters) 0 FAIL 0 WARN, exit 0; warn long package (61-character title, 1280×720 thumbnail, 120-second video, `>` in the description) 0 FAIL 2 WARN plus the under-8-minutes INFO line, exit 0; good Shorts package with `--shorts` (24-character title, 2560×1440 thumbnail, 1080×1920 video at 30 seconds, no chapters) 0 FAIL 0 WARN, exit 0; warn Shorts package (44-character title, 61-second video, `>` in the description) 0 FAIL 3 WARN, exit 0; bad Shorts package (640×360 thumbnail, 181-second video) 2 FAIL 0 WARN, exit 1.

Earlier test record (2026-11-06): good package (2560×1440 thumbnail, 1920×1080 video, valid captions, 3 chapters) 0 FAIL 0 WARN; bad package (160-character title + 640×360 thumbnail + chapters starting at 2:00) 3 FAIL 2 WARN, exit code 1. Also verified that day: 1280×720 thumbnail passes; 720p video (1280×720 and 720×1280) fails; 1080×1920 Shorts video passes; 640×360 video warns; missing or empty captions warn; fewer than 3 chapters warns; chapters under 10 seconds apart warn; thumbnail over 5 MB warns.

Uploading itself has no separate script: use the official API route in the "API first" section above (needs your own OAuth credentials — the repo carries no credential examples).
