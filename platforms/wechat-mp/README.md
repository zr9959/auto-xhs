[中文](README.zh-CN.md) | English

# WeChat Official Accounts module: drafts + manual final publish

> New here? Start with Steps 1–5 in the root [SETUP.md](../../SETUP.md) first — pick your language, this platform, and your automation level, log in yourself, and answer the setup questions. Then come back here and continue with this module.

## Limits, stated first (must read)

- **Personal uncertified accounts cannot publish through the API**: publish, mass-send, custom menu read, and tag read endpoints all return unauthorized (48001). This is not a credential problem — it is an account-type limit. Changing credentials or retrying will not fix it. What does work, tested live: draft add, draft count, and draft delete.
- So this module only goes as far as the draft box: articles get built in drafts, and final publish and mass-send happen manually in the web backend. Only enterprise certified accounts get the full API set.
- **Caller IP allowlist**: the official account API only accepts calls from allowlisted fixed egress IPs. A different egress IP gets an allowlist error. Confirm the call really goes out from an allowlisted address before checking anything else.

## Draft box operations

1. **Probe first**: before every call, run the probe — token exchange works, draft count and material count read back — only then is the call chain proven live.
2. **Create a draft**: title, summary, cover, body, and source link filled in one pass; AI-generated content labeled as the platform requires.
3. **Count drafts**: read the count after creating, and only count it as created when the number matches.
4. **Delete drafts**: delete test drafts right after creating them, then read the count again to confirm it went back.
5. **Reuse materials**: upload pictures and audio into the material library first, then reference them; check the material is in the library before publishing — don't upload on the spot and hit the rate limit.
6. **Normalize before you check the read-back**: after you save, read the draft back with `draft/batchget` and check the title is right, the body picture count fits the formula, and the first picture is the set header banner. Count pictures by formula, never hard-code it: body pictures = sections + 3 (1 banner + 1 picture per section + 1 QR code + 1 like banner). A 5-section main piece has 8; a 3-section light piece has 6. At least half the section pictures must be real pictures, not a fixed number. Normalize first: the read-back rewrites the first picture URL size suffix from `/0` to `/640`, rewrites body `<img src>` to `<img data-src>`, and rewrites the scheme from `http` to `https` — a strict compare will cry false. In each `batchget` item, `news_item` sits inside `content`, not at the top level.

## Topic picking

- **Sources**: official blogs and product pages of US AI companies, mainstream tech press, hot posts on X and Reddit. If the hosted browser cannot reach X or Reddit, use a read-only browser on a fixed-egress server instead.
- **Freshness**: cover the last 48 hours (US time), with a focus on what is new since the last round; 7 days is the outer limit.
- **Two gates, both must pass**: (1) it is hot (views, likes, shares, comments, a second outlet following up); (2) it matters to ordinary readers in China (they can use it, it costs money, or it touches work and study).
- Check every item against at least two independent sources. Check prices, dates, counts, and version numbers against the original page. If a fact is unsure, leave it out.
- One point per article, no roundups. Do not rewrite the same product and the same event. A major new step forward can earn a second article, with a title that shows what is new.
- Keep a topic log to stop repeats. After each article, add one line (date and time | topic in one sentence | title | first and last part of the draft media_id), and check the log before you write. Keep the log local; never publish it with the repo.

## Writing

- Three posts a day, split by weight: one main deep piece (2,000–3,000 characters) and two light pieces (800–1,200 characters: quick news, checklists, comparisons). Longer is not deeper; padding only hurts finish rate. Body runs 3–5 sections, not a fixed count. A weekly recap piece can tie the week's main pieces together.
- Open with the conclusion inside the first 200 characters: sentence one is the conclusion, paragraph two says what it means for the reader, paragraph three is a 3-point summary. Every piece needs one core conclusion that fits in one sentence. Subheadings are conclusions themselves. Each section ends with one closing line. End the piece with a checklist, a comparison table, or steps worth saving.
- One word-count rule only: body = opening + sections (subheading lines included) + closing line, characters with spaces removed. Captions, sources, and the end summary table do not count. Record that one number only.
- For software, say where to download it, how to run it, and how to sign up, step by step (step one, step two), with matching interface shots. For news, give the full backstory, the key numbers, and how hot the original post ran.
- Write each subheading fresh from what that section says, in plain spoken words. Never use set phrases like "what happened", "what it is", "how it works", "how to see it", or "why it matters", and never reuse the same kind of subheading across two articles. Each subheading must carry one concrete fact from its section, or one plain spoken judgment.
- Keep the whole piece in short, plain sentences. Cut stock lines like "first, the conclusion", "all in one place", "note that", and "this means", and cut neat parallel lines. Write it the way you would tell a friend about something new.
- Add one layer of judgment to each piece: what it means for ordinary readers in China, and how they can use it. Rewrite in your own words — never translate or lift one source wholesale. List sources at the end.
- Titles run 15–25 characters, hook inside the first 15, core search words (company + product + the change) inside the first 10–15. No emoji by default, no shock words, no exclamation marks. Write 3 candidates, then pick 1. Three checks: can a stranger tell what they get by opening it? Does the body keep every promise? Is every number and claim in the title backed in the text? Never fake the hook, never use ad superlatives.

## Content structure template

- **Title**: one sentence saying what the reader gets from this piece, no clickbait.
- **Summary**: two or three sentences with the core conclusion, without spoiling everything. Keep it short: a 181-character summary was refused with 45004, while 64–75 characters passed first time. Safe practice is to keep the summary under 100 characters.
- **Cover**: one picture that matches the content, not a wordless pure video frame.
- **Layout (example template — swap in your own colors and style)**: a header banner first; subheadings start with ✦, white bold text on coral red #ef7060, with a 2px border below in the same color; key numbers and conclusions bolded, closing lines bolded in coral red; steps as lists; long paragraphs split short so they read well on a phone. Coral red #ef7060 and the ✦ ribbon style are an example template — swap in your own colors and style.
- **Fixed three-part ending, always in this order**: a follow line, then the QR code image, then the like banner ("tap like at the bottom right").
- **Source link**: include it when there is one, never invent one.

## One source per piece (no copy drift)

- Never copy last episode's publish script and edit the numbers — image-count checks, paragraph indexes, and table data all drift with the copy. Keep one marked plain-text source per piece (fixed markers: opening, section X, conclusion, 3-minute summary, sources, captions) and generate the publish script from it with one fixed generator. Assert every template substitution actually matched; a silent no-op must fail loud. Emit data blocks as native literals, never through a JSON round-trip (tuples come back as lists). Keep one canonical copy of each tool; old per-episode copies no longer count.
- The generator itself is tied to your own layout template and does not ship with this repo. Write your own against the markers above, and follow this rule.

## Cover and pictures

- The cover carries the title text inside the image (the title may be cut down to one headline line). The picture must match this article's title and content so closely that one look tells you what the piece is about. Never use a generic tech-feel image.
- Do not use a formal bold black font. The text must be part of the scene when the image is made, so it reads as one picture — never like words pasted on top later. Check every character after it is made. Any wrong, extra, or missing character means a redo. Only use it after the check passes.
- Make the cover and every AI-made picture look like a real photo: natural light and shadow, skin texture, pores and hair, normal hands, and a lived-in feel. Say no to illustration, anime, 3D render, oil-painting feel, and plastic smoothed faces. Any person in the picture must have a Chinese face, a natural look, and no influencer styling. When you check a picture, ask first "does it look like a photo?" — if not, redo it. Do not check the words only.
- **Keep covers from repeating**: before you make a cover, look at the last 3 covers and write one sentence saying how this one differs from them in person, scene, composition, tone, and text carrier. File that sentence in the run record. Across 3 covers in a row, never repeat the same kind of person, the same scene, the same prop set, the same tone, or the same text carrier.
- Glowing text (neon signs, hologram words, and the like) is no longer the default choice, and never use it twice in a row. First choice for the title text is something that already belongs in the photo: a newspaper headline, handwriting on a whiteboard, real words on a phone or computer screen, a street sign, a book cover, packaging, or a shop sign. If the plan clashes with the last 3 covers, change the plan and redo it. Never settle.
- **Body pictures**: at least one picture per section, matching what that section says; the section-picture count follows the section count (body runs 3–5 sections). Order of choice: the original or official picture (credit the source, keep the count low) first, then your own screenshot of a real interface, then a model-made picture.
- **Hard rule for real pictures**: at least half the section pictures must be real and tied to the story, not a fixed number — official blog, press, or product page pictures, pictures from the original article, or your own screenshots of public pages (only shoot what is really there in public; never fake a logged-in state or a fake interface). Credit the source in every caption. Look in this order: official pictures first, then watermark-free on-site photos from trusted press (never use a watermarked press photo), then your own screenshots. Only use an AI picture to fill a gap all three routes could not cover, and write down why in the run record.
- AI-made pictures are only stand-ins: never pass one off as a news scene, never make a fake photo of a real person, mark the caption as an AI-made illustration, and keep any mark or watermark on it. Count the real pictures before you save the draft. If the count is short, swap pictures. Never settle.

## Safety gate

- After picking the topic, run a semantic pre-check first (veto categories are dropped outright). After the draft is final, run the machine scan plus semantic review (a person reads the context and judges whether the text reports or discusses something, or teaches, diverts, or promises it). For the machine scan you can use `scripts/scan_sensitive.py`: its wordlist is an example list, not official, and you maintain it yourself. The machine only flags candidates; a person does the semantic review, and technical terms do not count as hits.
- **Stop the whole topic when it hits a veto**: China-related political topics (sovereignty and territory, leader appraisal, ethnic or religious strife), crypto and Web3, VPN and overseas account sign-up or top-up tutorials, cracking and freebie-hunting tutorials. The risk sits in the act itself (giving a method, a link, a price, or contact details). Swapping in synonyms, homophones, or split characters does not lower it, and dodging review with odd symbols or pictures is itself a violation.
- Rewrite superlatives (most, first, national-level, and the like) under the official enforcement guide. The law never published a full superlative list — it only gives examples ("national-level", "highest-level", "best") plus "and the like". Self-comparison inside one brand when true, use tips, and claims tied to a set time and place with proof do not apply. Ordinal numbers, step numbers, and everyday uses of "most" or "first" are not ad superlatives, but every hit must note its context in the review.
- Mark AI-made content: AI-made or AI-synthesized pictures, captions, translated pictures, and voice must be declared at publish time with the platform mark. Never strip a watermark or crop a mark away.
- For the general self-check template, see `core/sensitive-words.template.md` in this repo. This section only adds the veto list for this platform — it does not copy a second word list. The platform never published a full sensitive-word list, so third-party "banned word" lists work only as reminder clues, never as an official standard.

## Publish checklist (manual final publish)

1. Build the article in the draft box and confirm by count.
2. Open the draft in the web backend and check item by item: title, summary, cover, body, links, AI label. Check the read-back the same way as draft box item 6 — normalize first, or the check will cry false.
3. Publish by hand; record the link, and fill in readership data the next day.
4. After publishing, if you find a typo or factual error: follow the platform's edit rules for changing a draft and republishing — don't quietly swap the link.

## Daily report (no push by default)

- No daily push by default: keep the topic log and production records locally. Wire up a panel yourself if you want one; the content rules stay the same — key points and key numbers only, insights and next steps, grouped data in tables. Draft backlog is whatever a live read-back says right now; counts written in production records are snapshots from save time, not backlog evidence.
- The source is the topic log entries for that day. Keep it short and sharp, with no step-by-step process and no filler. The "Insights and next steps" part covers what today's topics say about the trend, which lines are worth following, and what to do next.
- Show grouped numbers (today's articles side by side, metrics side by side, day-by-day numbers) as Markdown tables, never as plain lines of numbers. Keep words for conclusions, change notes, and insight only. Do not put icons in subsection titles.

## Records and report self-check

- Keep production records short: topic, title, word count, picture count and real-picture share, sensitivity-gate result, one line on how the cover differs from recent ones, and verification notes. One topic-log line is one sentence. Before reporting done, check three things exist: the source text, the production record, and the new log line. If a report and the record disagree, the record wins.

## Error code quick reference

- **Allowlist error**: the calling address is not on the allowlist. Confirm which egress the call goes out from first, then change the allowlist — don't suspect the credentials first.
- **Token invalid or expired**: exchange a fresh token on every call; if it still reports invalid, it's a credential or account problem — check the credential file is there and the permissions are right.
- **Unauthorized**: the fixed answer for personal uncertified accounts calling publish, mass-send, menu, or tag endpoints. Don't retry, don't swap credentials — switch to manual final publish.
- **45004 summary too long**: cut the summary short and save again (181 characters was refused; 64–75 characters passed).

## Growth playbook

The playbook in one line: a new account's first fight is not collecting followers, it is getting one piece recommended, finished, and saved. Weekly review tracks three numbers only: recommendation share, finish rate, and follow conversion (new follows divided by reads). Finish rate 40% passes, 60% and up is strong; follow conversion of 0.5%–1% is already decent. Two straight weeks at zero recommendation share means check title risk words and sameness first, not more volume. At most 5 topic tags per piece, 3 is the sweet spot (company + product + scene); file old pieces into collections by theme. Pin one author comment with real added information per piece, answer real comments within 24 hours where you can, and end with a question readers can actually answer. The follow call-to-action states a concrete promise, audience, and frequency, never a bare 'please follow'. Red lines: no follow-to-claim, no share-to-see-the-answer, no group QR code at the end of every piece, no bought or swapped followers; merge the day's pieces into one mass send. Paid boosting only as a small test on a piece that already finishes well, never on news rewrites.

This module only does drafts + manual final publish for now, and doesn't promise fully automated publishing.

## Runnable code (`scripts/`)

```bash
# 1. Turn a Markdown draft into a draft package (offline, no API calls)
python3 scripts/build_draft.py --md draft.md --title "Title" --author "Author" \
    --digest "Summary" --cover-media-id MEDIA_ID --out draft.json

# 2. Before calling the API, dry-run first (only prints which endpoint it would call and which fields it carries — no requests sent, no credentials printed)
MP_APPID=your-appid MP_SECRET=your-secret python3 scripts/mp_api.py --action probe --dry-run
MP_APPID=your-appid MP_SECRET=your-secret python3 scripts/mp_api.py --action draft-add \
    --draft-json draft.json --dry-run

# 3. Dry run looks good — drop --dry-run to really call
MP_APPID=your-appid MP_SECRET=your-secret python3 scripts/mp_api.py --action probe
MP_APPID=your-appid MP_SECRET=your-secret python3 scripts/mp_api.py --action draft-add \
    --draft-json draft.json

# 4. Read a draft back and check it (title, picture count, first picture;
#    --sections N expects N + 3 pictures, or pass --expected-images N directly;
#    with neither, it only reports the actual count and does not judge it)
MP_APPID=your-appid MP_SECRET=your-secret python3 scripts/mp_api.py --action verify \
    --media-id MEDIA_ID --title "Title" --sections 5

# 5. Word-count check (body = opening + sections + closing line, spaces removed;
#    captions, sources, and the end summary table do not count)
python3 scripts/count_words.py draft.txt

# 6. Sensitive-word machine scan (example wordlist, not official, maintain it
#    yourself; the machine only flags candidates, a person reviews them)
python3 scripts/scan_sensitive.py draft.txt
```

Credentials only come from environment variables, never from files. When the script errors, it says directly which case it is (40164 allowlist, 48001 unauthorized, 45004 summary too long, token invalid) — no need to suspect the credentials first.

`build_draft.py` only does the smallest conversion: title, summary, body HTML, cover media_id, and comment switches. The example template's ribbon subheadings (coral red #ef7060 — swap in your own colors and style), the header banner, the three-part ending, and captions are outside its scope — adjust rich layout in the web backend. A summary over 100 characters fails fast (see 45004 in the error code list).

Test record (2026-11-06): Markdown-to-draft-package fields all present (title, author, summary, body HTML, cover media_id, comment switches); a summary over 100 characters fails fast with exit code 2, exactly 100 characters passes; probe, draft-add, and verify dry-run steps all passed without printing credentials (probe dry-run now lists draft count and material count); with no credentials given, exit code 2 with a prompt to set environment variables; verify without --media-id exits 2. The read-back check was tested offline with a stubbed batchget reply: title match, picture count (hard-coded at 9 then; now the sections + 3 formula — see the 2026-12-18 record), and first-picture match all passed after normalizing (/0 to /640, data-src, http to https); a wrong title and a wrong picture count correctly failed. Live API calls were not testable — they need your own official-account credentials + an allowlisted egress IP, so confirm both before running.

Test record (2026-12-18): after the picture-count check moved to the formula, it was tested offline with stubbed read-back data — 3 sections expecting 6 pictures and 5 sections expecting 8 both passed (title and first-picture checks passed with them, after normalizing); 6 pictures against a 5-section expectation correctly failed; with no section count given it only reported the actual count (7 pictures) and did not judge it; a `--sections 3` dry run showed an expectation of 6 pictures, and conflicting `--sections` / `--expected-images` values exit with code 2. `count_words.py` was tested on home-made samples: a clean 3-section sample counted 225 body characters (opening 59 + sections 55/46/49 + closing 16, and the parts add up to the total), with empty stock-phrase and set-phrase-subheading checks; a bad sample counted 113, hit all four stock phrases, hit the set-phrase subheading, and listed each superlative with context. `scan_sensitive.py` on the same two samples: the clean one had no veto hits (two "free" mentions flagged as candidates for a person to review); the bad one had 7 veto hits and 4 high-risk hits. Both new scripts exit with code 2 and print usage when given no argument.
