[中文](README.zh-CN.md) | English

# Douyin module: original history stories

> New here? Start with Steps 1–5 in the root [SETUP.md](../../SETUP.md) first — pick your language, this platform, and your automation level, log in yourself, and answer the setup questions. Then come back here and continue with this module.

This module makes original history stories: in dynasty order, one person per episode. No downloads. No reposts of other people's videos. No shared topics or pipeline with other platforms.

## Archived: the old direction

The old direction (daily hot videos plus subtitles: find the hottest video, download it, add Chinese subtitles, post it; this covers the download routes, the old voiceover and specs, the old brand ending, the old schedule and time slots, the old topics, the old four gates, and the old length rules) was archived on 2026-10-30 when the direction changed. Do not use it. This section is only a record. Do not make new episodes from it. The old three-direction rotation test is archived too.

## How one episode is made (7 steps)

Each episode follows seven steps, in order:

1. **Pick the topic** (next person in checklist order, check for repeats).
2. **Research** (keep facts, myths, and folk tales apart, note sources, invent nothing).
3. **Write** (follow the script standard, self-check, then move on).
4. **Voice and subtitles** (each part 10 seconds or less, subtitles follow the recorded voice).
5. **Video script** (length follows the voice, state the era background and clothing).
6. **Make the video** (follow the script, keep one style).
7. **Join the full piece** (opening first, main part in the middle, ending last).

## Script standard

- One point in three to five parts: a hook plus a few lines that explain one point well. Do not cram in more.
- Each part is 30–40 characters and 10 seconds or less. Total length follows the content. No fixed total length.
- Tell a vivid story, not a plain list of events: hook, real detail, explanation, and clear links between parts.
- Details come from research. Mark myths and folk tales as such. Never pass them off as fact. Mark legends per episode.

## Length rules

- Each part follows its voiceover and subtitles. Never shorter than the voiceover. Never longer by more than 0.5 seconds.
- Each part is 10 seconds or less. The opening and ending follow the voiceover too. No fixed length.
- "Each part is exactly 10 seconds" is an old rule. It is archived. Do not use it.

## Era rule

For each dynasty, the video script must state that era's background and clothing. A script without this must not go to generation.

## Voiceover and style

- **Voiceover**: one fixed Chinese male voice for the whole account. Use it for all history narration. (Fill in the voice name yourself. Do not put it in the public repo.)
- **Style**: classical painting feel — ink brush strokes, rice-paper texture, restrained color, calm and solemn mood. Not photo-like. Not 3D.
- **Frame check**: keep the lead in frame at the tail frames. Avoid the green halo seen in the sample's tail frame.
- **Text from the model**: palace, tower, inner hall, and market scenes often get extra text from the model (plaques, hanging scrolls, round fans, titles, shop signs). Writing "no text" does not stop it. To redo, remove the text-bearing props and switch to open fields, farmland, forest, or empty streets.

## Video batches

- At most 6 clips per message, about 10 seconds each. If more are needed, make the next clips in the next message, in order, then join them in order.
- Batches run in a queue, one after another. Do not split them across agents to get around the limit.
- **Script first**: make video from the script. Do not make video first and add words later.
- In each part, the picture, the subtitles, and the voice say the same thing. Subtitles match the voiceover words, or a short version of them.
- **One look for the whole piece**: all batches share one visual guide. Later batches keep the first batch's style anchors. If the style drifts, remake it. Check frames batch by batch.

## Fixed opening and ending lines

- **Fixed opening line**: "Welcome to [your show name]. Today we tell the story of {person}."
- **Fixed ending line**: "If you liked this story, tap like and follow [your show name]. Next time we tell the story of {next person}."
- The history seal in the opening and ending is added in post. The model does not draw it.

## Cover

- Make the cover image with the model from the title. Add the title text later by editing. The model does not draw the text. This stops the model from making blurry or wrong text.
- Size follows Douyin: vertical 1080×1440 (3:4), horizontal 1440×1080 (4:3).
- Make the title text stand out: bigger size, backing or outline, clear from the picture. Put it in the empty space at the top. Not over a face. Not near the bottom (the app's info area covers the bottom).
- Upload the horizontal cover on its own: the vertical and horizontal pictures differ, and their CDN links differ. Check both (CDN link plus a screenshot check).

## Title

- The current rules have no viral title formula bank and no "never spoil the ending in the title" rule. The old title section is removed.
- Posts no longer have to carry an account-name topic. Pick topics from the episode's content.
- For the fixed opening and ending lines, see the section above.

## Old sensitivity gates (archived)

The old four gates (topic filter, full-video frame check, subtitle scan in both languages, title and cover final review) were archived when the direction changed. Do not use them. The fact guard for new episodes is step 2 of the seven steps: keep facts, myths, and folk tales apart, note sources, and invent nothing.

The scan script and wordlist template go with the old gates. See the scripts section.

## Publish

- **Entry rule**: always start at the Douyin main site. Use the entry inside the main site to reach publish and creator tools. Do not open the creator site URL directly. Only use the main-site login popup to scan a code when the main site shows you are logged out. Judge a dead login only by the main site.
- **Flow**: main-site entry, upload, cover, copy and topics, check the AI declaration, preview and check once, publish, then re-check that it plays.
- **AI declaration hard gate**: you must check "made by AI". If it cannot be checked, save a draft and report it. Never publish without it. Never use one line in the title in place of the check. Never remove or change the labels the platform adds.
- **Upload limits from live tests**: 1 hour / 16 GB. A 6 minute 24 second upload went through with no length error. Quick check only works for videos under 5 minutes. A longer video cannot use quick check. That is not a publish block.
- **Publish channel**: publish from one signed-in browser on a fixed egress. If the main channel fails, switch to a backup browser. Do not hop between egresses. If a hosted browser gets blocked at the upload entry (a 403 there has been seen in live tests), do not publish from it; browsing and profile edits still work.
- **SMS check**: the get-code and confirm buttons are DIVs. Click them by real mouse position. If the code expires, get a new one. If the check pops up, stop at that step and wait for the user to send the code. Do not get around it. Do not retry it again and again.
- The old 2-hour scheduling rule is not in the current rules. Remove it. Follow this section instead.
- **Stop at once if any of these happen, and report it**: violation notice, health score cut, throttling or takedown, copyright complaint, repeated captcha, login problem or remote-location alert, or the platform acting on the AI label or music rights. After stopping, review first. Do not post again to test.
- If a post performs poorly, hide it or set it private first. Do not delete it and repost it. Do not post low-quality filler to keep a streak.
- **Pre-publish draft check (must pass, or do not publish)**: video length, title, description, cover CDN link plus screenshot, frame version vs 1080 version, AI declaration, publish settings. If any item does not match this episode's final copy, stop. Find which draft and which item is wrong, then restart with a clean flow.

## Schedule and repeat guard

- **One post a day**. Start making it at 00:30. When done, upload it and set it to go out at 08:00. (Times are recommended defaults. Change them to your own schedule.)
- If making runs past 06:00 and cannot meet 08:00, or the platform turns down the time, publish at once and report why. Never publish a draft that was not checked. Never rush to meet 08:00.
- **Before making, check for repeats**: look at the checklist, the publish log, and the last episode's files (does a finished piece exist, when was it last changed). Make sure the next episode is truly unpublished. If it is published, skip to the one after. If it is unpublished but a finished piece already exists (another task is making it, or it waits to publish), do not remake it. Make the episode after it instead, hold it back, and publish it only after the earlier one is out and logged (at least 30 minutes later). Only make the earlier episode if it truly has no file and no log. Never publish two episodes on the same person. Never publish out of order.
- **Draft the next copy ahead**: after this episode is out, draft the next episode's copy (research plus writing, per the script standard, self-checked, saved as a draft in the next episode's file for the next run to use or rewrite).
- **No background image**: do not make one, do not upload one.
- **Leave the browser as it is**: close only your own tabs, keep at least 1 blank tab, do not touch other tabs, do not stop the service, do not touch the config folder. Before publishing, check that the browser is free. If another task is using it, wait, or use the backup browser. Do not force-close other tabs.

## Content order

- Start from the Shang dynasty, in dynasty order, one person per episode. Finish one dynasty before the next. Inside a dynasty, go in time order, starting with the founding ruler.
- Figures from parallel regimes in the Song section are done one by one, one person per episode, in time order, and stay inside the Song section (after the Southern Song, before the Yuan). Do not mix them in time order with Song figures.
- Mark legends per episode. Keep facts and legends apart.
- The series ends at the end of the Qing dynasty (follow the checklist's end rule; figures after the end are not made).

## Review check and daily report data

- **Review check**: when a post shows "under review", write the view and the count state apart, in three parts: author view (can the author see it), stranger view (can a stranger see it), and count state (are the counts out yet). A "-" count does not mean it is hidden. It only means the count is not out yet. Never use it to claim the post is hidden.
- After review passes, re-check three things: when the counts came out, when strangers could see it, and who confirmed it. Only when all three are on file is the episode closed.
- **Data rules**: numbers come only from the creator center pages and that day's run notes. Copy them as they are. Do not work them out. If one metric shows two different values in two places, write both down with their source pages. Do not blend them. If a value cannot be found, leave it out. Never invent a number, reuse an old one, or fill in 0. Use Markdown tables for grouped data.
- **Home card metrics are 9 fixed keys, in this order**: followers / posts posted today / plays7d plays in the last 7 days / finish7d finish rate in the last 7 days (%) / avgwatch7d mean watch time in the last 7 days (seconds) / interact7d interaction rate in the last 7 days (%) / netfans7d net new followers in the last 7 days / likes likes today / comments comments today. Window values are rolling snapshots, not sums. Posts, likes, and comments sum by day.
- For locked detail items, note the bar: fan portrait 300 followers, single-video retention plays over 200, audience hot words 1000 followers.
- **Daily report**: keep it local by default — one local record a day with the latest creator center data. Wire up a panel yourself only if you want one. On success send no chat message. Report only failures.
- The recommendation system weighs many goals at once. No official traffic-pool numbers or metric weights exist. Do not trust any exact numbers.

## Copyright

This module does not say "no copyright gate by default". A copyright complaint is a stop-at-once condition (see the publish section). If one comes in, stop and review. Do not post again to test. The safe path is to post only content you own or have licensed.

## Cost rule

If any step costs money, stop. Find a free way first. If there is none, report it. Never pay first and tell later. Never top up or renew without asking.

## Runnable code (`scripts/`)

Only the subtitle burn-in script still runs for new episodes. The rest are archived with the old direction — see the notes below.

```bash
# Burn in subtitles: bottom edge 24% up from the bottom (1080×1920 = 460px)
# NOTE: 24% / 460px is a value from the old module's tests. The current rules
# do not state this number. Check it with a live test before use.
python3 scripts/burn_subtitles.py --video original.mp4 --srt subtitles.srt --out finished.mp4
```

Archived scripts — old direction only, do not use for new episodes:

- `scripts/fetch_video.sh` — download wrapper for other people's videos. Archived.
- `scripts/scan_subtitles.py` — subtitle scan for the old four gates. Archived.
- `scripts/append_outro.py` — brand outro join. Archived. New episodes join opening, main part, and ending with no brand outro.
- `sensitive-words.template.txt` — wordlist format template for the old gates. Archived. The wordlist content was never in the repo.

Test record (2026-10-25, old direction): subtitle burn-in with 2 lines, bottom edge 460px; outro 640×360 normalized to 1080×1920, 3s + 1s = 4.04s; sensitivity scan correct on hit, no-hit, and empty wordlist; the download wrapper correctly reported that yt-dlp was not installed. This record is for the old direction only. Add a new test record after the new flow runs.

Not yet code, still needs a person or another tool: speech transcription, voiceover synthesis, cover generation, final publish (through the Douyin creator center in the browser).
