[中文](02-script.zh-CN.md) | English

# Stage guide 02 · Writing

> When to read: when the manager dispatches the writing task. Read the constitution page first, then this guide. Constitution core standard 3 (details, the four product questions) runs together with writing.
> All numbers come from the constitution page's numbers table. This guide only cites them, never writes its own.

## Input

- The settled topic, checking sources, and heat signal handed back by the topic stage.
- The day's material folder and `post.md` (the topic section is already written).

## Output

- The day's `post.md` written in full: title versions with reasons for picking, the settled title, the body, the topic-tag list, the first-comment draft, the material needs list, and publish settings (the "AI content declaration" is a fixed line — see the ready-to-post pack list; it must be there every time).
- The voiceover script on disk as `scripts.txt`.
- One more line in the run log: the "稿定" (script settled) stamp, stating key numbers like the voiceover word count.

## Evidence list to hand back to the manager

- Writing acceptance, item by item: the voiceover script's actual word count and its word-count declaration (see below), the estimated voiceover length in seconds, the body's actual word count, each title version with its reason for picking (each version carrying its formula number, hook type, and weighted character count; the settled-title reason leads with the resonance point, then asset signals and body type), where each of the four product questions lands, where the clear judgment sits, where at least one comparison or turn sits. A title record missing any piece gets sent back for completion by the manager — no waving it through.
- The hook list (section "## 钩子清单" in `post.md` — the section name stays in Chinese in both language versions), with every item typed, plus the `hook_check.py` estimate-mode result.
- The segment table (segment number, voiceover line, word count, estimated length at about 5.0 words per second; video work fills in the measured lengths).
- The performance-style line in `post.md`: "演绎风格：有趣风趣型" (this line stays in Chinese in both language versions).
- The pre-analysis file `SCRIPT-METHOD.md`, handed back with `post.md`.
- The topic-tag list (count per the table).
- The four elements for problems (write "none" when there are none).

## Script structure

Write in this order:

1. **Hook.** The first sentence of the open segment is the fixed opening line, read word for word: "[your show name], today let's talk about: <the settled title in full>". Read the title in full, exactly as settled, with no words changed. The first content line after it must land a hook within 10 seconds — reading the title out loud does not count as the hook.
2. **Pain point and who it's for.** For a product, answer the four questions first: who it's for, who has this need, what exactly the need is, and at least one use case from real life. Then add one line on who it's not for.
3. **Steps or points in detail.** Steps, numbers, entry points, prices — all the hard details must be there. Conclusions alone, without these, don't pass.
4. **Judgment.** Every script needs a clear judgment: worth it or not, don't rush, who it's for and who it's not for. Plus at least one comparison or turn. Flat fact-reporting with no shape gets sent back.
5. **Ending.** A fixed ending: a short saveable list (settings path, check steps, or trap-avoidance steps), one line that can be quoted, and one question that can be checked ("Which step would you check first?" or "Which one should the next episode cover?" — a this-or-that question still works as the question form).

## Titles

**Check the viral knowledge base before writing** (`core/viral-playbook.md`): pick a formula for the title there first, settle the body type (save-type or comment-type), then write.

- Write as many versions as the table says, then pick — never pass on one version alone. Every version keeps its proof: which knowledge-base formula it came from (with its number, like F2), what kind of hook, and its weighted character count — all three marked beside that version.
- **One formula per version at most.** Three versions must not be the same formula with swapped words.
- **Every version must have a hook.** Five qualifying hook kinds, any one counts: questioning tone, personification, an emotion word, an expectation-breaking conflict, a strong promise tone. A "manual-style" title — just category words plus numbers plus list nouns, no tone at all — gets cut on the spot and never becomes a finalist.
- **Trade-off order is fixed: resonance first, assets second, search terms third.** The settled-title reason leads with the resonance point (which emotion it hits, where the conflict sits), then asset signals (numbers, lists, things to take away) and body type (save-type or comment-type). When hook and assets don't both fit in 20 characters, sacrifice assets to save resonance — assets fall back to the cover subtitle and the body's first sentence.
- **Count characters by the weighted rule** (see the table's hard-cap row). The number written beside a title is the weighted count, never the raw character count. Target range, hard cap, and core search term position all follow the table; a version over the cap gets cut directly.
- **Title anchor (step 0 of writing — settle the anchor before starting titles).** The anchor is this episode's single most striking concrete point (a concrete fact, number, scene, or contrast), written as a machine-readable line in `post.md`: "标题锚点：「…」" (Title anchor: "…"). Its keyword is 4+ characters and must appear word for word in the settled title. The 3 candidate versions must be three different angles on the same anchor (number impact, contrast, scene immersion, consequence warning, counter-intuitive — pick any three) — never three versions that only swap emotion words over the same facts. Mark each version's angle. Besides resonance and asset signals, the settled-title reason adds one line, "reasons for rejecting": why each of the other two versions fits the anchor worse than the settled one (one sentence each). After settling, polish once more before saving: cut empty words, land concrete nouns and numbers in the title, read it through to check it sounds human; write one sentence on what changed.
- **Order rule: anchor → format → emotional tone.** Never pick emotion words first and then find facts to fit them. The tone follows the format and the content, written fresh each time — no word list covers the rear.
- **Emotion wording is free — no word pool.** Write the feeling fresh from this episode's sharpest fact; never pick from a fixed list, because a fixed list is where repeats come from. Positive first: surprise, delight, relief, a bargain found (examples only, not a list). Negative sparingly: scared, panicked, aching, angry, numb, breaking down — only when the content itself is a risk, a loss, or a trap, and a negative phrase must not repeat within 2 weeks. Two opposite feelings can share one title (it hurts but it's worth it; scared into laughing) when the body backs both with facts — a clash is seasoning, not a per-episode must. Lukewarm wording (a bit panicked, pretty torn) still doesn't pass. Exaggeration applies to feelings only — facts, numbers, and product conclusions must never be exaggerated.
- **Emotion-carrying words (machine-readable line).** The settled-title reason carries its own line, "情绪承载字：「XX」" (Emotion-carrying words: "XX"), where XX must be an emotion phrase lifted character for character from the settled title's own text, carrying a body or emotion reaction. Words that only state the event's facts don't count (a news fact on its own has no feeling layer). When writing the carrying words, ask first: do these words contain an "I got hit how" body or emotion reaction? If not, change the title.
- **Cumulative no-repeat, 2-week window.** The same carrying phrase must not repeat within 2 weeks (ledger main-table dates: this episode's date back 14 days, today included; `validate.py` checks it). Before writing, scan the last 2 weeks of titles for carrying phrases already used and steer clear of them. 赚翻了 and 血赚 (made a killing / earned big) only pair with a savings number actually worked out in this episode (the body must carry the math) — never on finance or investment-return topics. 真香 (actually great after all) only pairs with a real reversal from disliking to can't-live-without-it (both attitudes must appear in the body).
- **Emotion can sit anywhere.** The emotion phrase can sit anywhere in the title — front, middle, or end. Do not force every title to open with emotion. Three lines still hold: the carrying words must appear word for word in the title; the first 10 characters must carry a hook (emotion, number, question, conflict, or suspense); when the emotion sits in the back half, the front half's hook must stand on its own and cannot lean on the back-half emotion to save it.
- **Title subject.** The settled title must name this episode's core subject — the product or topic it is about. A title with only a price or a number and no subject fails. Leave a machine-readable line in `post.md`: "标题主体：「…」" (this line stays in Chinese in both language versions; the subject is at least 2 characters and must appear word for word in the settled title).
- **Life translation hook.** The hook in the settled title must come from a life contrast — a scene, a cost, or a gap an ordinary person can picture. A product name plus a feature line is not enough. Carry the "knowledge × life" translation line from the topic stage into the settled-title reason unchanged, as the machine-readable line "生活翻译：「…」" (this line stays in Chinese in both language versions; the manager checks it by hand, and the title must deliver on it).
- **Title format rules.** The 3 candidate titles must use 3 different formats; mark each version with its format ("标题格式：「X」"). The settled-title reason carries the machine-readable line "标题格式：「X」" (this line stays in Chinese in both language versions). The settled format must differ from the last episode's.
- **Emotion must fit the content.** Find this episode's most striking concrete fact first, then decide the exaggerated wording — never a universal word that would fit any episode. The settled-title reason carries its own machine-readable line, "情绪关联：「<this episode's concrete fact> → <the exaggerated phrase in the title>」" (Emotion link: "<fact> → <phrase>"). Variety means more than swapping words — rotate reaction mechanisms and sentence shapes too (body reactions, impulsive actions, rhetorical questions, self-mockery, expectation breaks, clashing feelings).
- **Resonance self-check.** A resonance point claimed in the settled-title reason must be pointable to the exact words in the title text that carry the emotion. If you can't point to them, the resonance doesn't hold. Pure tool-at-work personification ("XX finished X for me" style: the pain point isn't in the title, the result is already done, no unresolved tension) doesn't count as an emotion hook.
- Foreign product names stay — they are search terms themselves — followed at once by one plain-words Chinese sentence explaining what the thing is.

**Title acceptance order.** Check titles item by item in this order, and cut a version at the first item it fails — do not move on to the next item: 1. Hook (emotion or conflict, any form, any position) 2. Character count at most 20 3. Formula number, format label, and body-type label.

## Hook density

Write to this density first, then check it. Do not write first and patch hooks in later, and never leave the check until after the video is made.

1. At least 1 hook inside the first 10 seconds (the first content line must land a hook within 10 seconds; reading the title out loud does not count).
2. At least 1 hook every 25 seconds across the whole video.
3. At least 1 punch point every 40 seconds. Punch points needed: at least the video length divided by 40 (about 4 for 150 seconds). End-of-segment suspense and closing questions do not count as punch points.

Hand back a hook list with every item typed. Section name: "## 钩子清单" (this section name stays in Chinese in both language versions). Format per line: "N. Line X — content (type)". Punch point = type holds contrast, number, correction, scale, scene, or price. Suspense = type holds suspense, wrap-up, or preview (suspense wins over punch point). Any other type, or no type, counts as a plain hook, not a punch point, and earns a warning. Check with `hook_check.py` in estimate mode before the script leaves this stage — any item failed means rewrite, no pass into video work.

Density must never push information out:
1. The subject stays in — open by naming the brand, the product or thing, and what it is, and never lose it mid-video.
2. Every question a hook asks gets answered in this episode (conclusion, why, and how).
3. Segments join by cause and effect. Hooks grow out of facts — never wedge in an unrelated hook just to hit the count.
Break any of the three and the script goes back for a rewrite, same as missing the density itself.

## Performance style: light and funny

Tell the whole script in a light, funny voice — easy teasing, everyday comparisons, a few jokes, like chatting with a friend. Four hard lines: jokes change the wording, never the facts (dates, numbers, triggers, and limits stay exact); the asset core stays (lists, check steps, clear judgment, comparisons); plain words stay the rule; everything else stays as is. Manager check: the opening paragraph must already be fun; every body paragraph needs at least one light touch with the fact in the same paragraph; one lone joke does not pass. Leave a line in `post.md`: "演绎风格：有趣风趣型" (this line stays in Chinese in both language versions).

## Thorough, not thin (one or two core points)

One or two core points per episode, no more. Each point must answer four things: the scene, the concrete steps, numbers, or entry points, why it works, and the traps to avoid. Miss two or more and it goes back. Each point must answer the question it raises (conclusion, why, and how or where to do it). A question with no answer fails. A hook that says "wait for next time" fails.

Shape (150-second frame): conflict inside the first 15 seconds — title plus first line throw the contrast, background at most 1 line, setup squeezed to 3–4 lines, payoff inside 30 seconds. At most 2 sections in the middle (one comparison plus one fresh picture each). The last 20 seconds give a saveable list (settings path, check steps, or trap-avoidance steps), one line that can be quoted, and one question that can be checked ("Which step would you check first?").

Say each fact, each conclusion, and each step only once in the whole piece — saying it again in different words still counts as a repeat. The ending gets one short list-style wrap-up, never a retelling of the body. Cut every line that adds no new information. If the material cannot fill 130 seconds, go back and gather more (more sources, deeper digging, more numbers, steps, and entry points) — never pad the length with repeats, stock phrases, or empty talk.

Every number, price, or risk chance needs a life-scale comparison ("about the same as …", with room left — use "about", never absolutes).

## Interesting and coherent copy, told as stories

Every paragraph needs a hook, a conflict, a contrast, suspense, or a concrete detail, and paragraphs must join by cause and effect. Listing facts flat, like a ledger, fails and goes back. Keep few points and make each one a small story — a scene, a person in a fix, a conflict, concrete details, and an emotional landing. Liveliness comes only from three sources: a typical second-person scene, the drama already inside the real facts, and comparisons and contrasts. Never invent a specific person, conversation, or event and tell it as a true story. A reading or interpretation sentence must stand alone and labelled — cut it and the facts still stand whole.

## Spoken fillers

The voiceover must sound like a person talking, not a machine reading. Every voiceover paragraph needs at least one spoken filler or emotion word (ah, hey, wow, well, and the like), placed naturally, never piled on. Feelings follow concrete facts — never empty cheering. Ban announcer voice: "first, second, finally" officialese, "it is worth noting" book talk, and flat all-the-way narration all go back. The manager reads a passage out loud — if it trips the tongue or sounds machine-read, it goes back; if fillers are jammed into every line, it goes back too. The fixed opening line stays word for word; fillers go in the body paragraphs.

## Production order (iron rule — 7 steps)

Work in this order, never shuffled, never in parallel, never upside down:
1. Gather deep material before you pick a topic.
2. Research the settled topic in depth — facts and wording settled — before you write.
3. Write first: lively, gripping copy, every paragraph with a hook or a concrete detail, segments joined by cause and effect.
4. Record voice and subtitles from the copy; each voice line at most 10 seconds (split longer lines at meaning edges into lines of at most 10 seconds; split the subtitles with them).
5. Write the detailed video script only after the voice and subtitles are set, following the measured voice and subtitle track — picture, length, and subtitle breaks all follow the voice. Each voice line gets: the line itself, the information point, the scene (place, time, mood), the subject and action, the shot (scale, angle, move), the element motion (which element moves how, start and end states), the device or hook, the emotion job and tone, the colors and light (inside the paper-craft board), the composition (subject spot, quiet zone kept clear at the bottom for subtitles), a scene that can actually be shot (draw the real scene for the topic), and the taboos (zero text inside the picture, and the like).
6. Generate the video from the script, one look and one visual bible for the whole piece.
7. Join the brand outro last.

## Script method: pre-analysis first (step 0.5)

Before writing the script, do the pre-analysis only — narrative and emotion-turn analysis: split the facts by emotion direction, information type, viewpoint, and rhetoric pattern; then split the visual paragraphs by the turns, settling seven elements per paragraph (voiceover line, information point, visible image and action, device or hook, emotion job, a scene that can actually be shot, and where the copy leaves room). Write it down in `SCRIPT-METHOD.md` (pre-analysis plus the seven elements per paragraph plus what changed and why) and hand it back with `post.md`. The detailed video script is not written at the writing stage — write it only after the voice and subtitles are set, per step 5 of the production order above.

## Segment units: follow the voiceover and subtitles

A segment lasts as long as its voiceover or subtitle line lasts — no fixed 10-second length. Each segment is one video paragraph. Hand back a segment table with the writing (segment number, voiceover line, word count, estimated length at about 5.0 words per second; video work fills in the measured lengths).

## Body

- Length cap per the table. Everyday writing follows the slim rule: details go to the video; the body only carries the hook sentence, the core conclusion, the takeaway list points, the judgment, and the this-or-that question — judged by whether it fits one screen in the publish editor with the ending visible at a glance (slim target per the table). A body too long isn't just hard to read: when you add topic tags in the editor, the cursor can't anchor to the end of the text, and things go wrong easily.
- Never allowed: clickbait wording (shocking, you'll regret missing this, and the like), absolute words (list in the sensitive appendix), diversion wording (contact info, DM-for-link, and the like), stock tips and virtual currency content, fake first-hand testing (never write "tested it myself" for something untested).

## Topic tags

- Prepare the count the table sets: big terms, niche terms, and long-tail terms all present. This step only prepares the list — how to tap each one blue at publish time is in guide 04.

## Voiceover script

- Word-count declaration: strip segment-name prefixes, strip blank space from the count (count punctuation, do not count spaces), and state the count in `post.md`. A gap over 2% against the `scripts.txt` measured count means FAIL — count by this rule when writing, never by a no-punctuation count.
- Estimated voiceover length (about 5.0 words per second, measured time wins) must sit in 100–150 seconds at normal speed (target 130–150 seconds of voiceover; the finished video including the outro must be at most 156 seconds). Under 100 seconds means add information points; over 150 seconds means cut to the cap. Hand back the segment table with it.
- Save format: `scripts.txt`, one segment per line, each line `segment name|that segment's voiceover text`. Segment names in short English or pinyin, so video work can match segments easily.
- **Break lines to the subtitle rhythm when saving: no single subtitle over the table's character count** (one sentence per break, breaking at punctuation), so that every subtitle fits in at most 2 lines on screen. Never leave an over-long sentence for the video stage — discovering a 3-line squeeze at video time and going back to re-break lines wastes a whole burn round.
- No fixed closing line. The ending is the fixed list plus quotable line plus checkable question (see script structure step 5). The brand outro already asks viewers to like and follow — do not ask twice.

## Writing acceptance (after saving, self-check before video work)

- `post.md` must contain: each title version with its reason for picking (including the machine-readable lines: title anchor, emotion-carrying words, emotion link, title subject, title format, life translation), the voiceover script's actual word count and its word-count declaration, the estimated voiceover length (100–150 seconds, target 130–150 seconds; finished video including the outro at most 156 seconds) plus the segment table, the body's actual word count, the topic-tag list, the first-comment draft, the material needs list, the hook list ("## 钩子清单"), the performance-style line ("演绎风格：有趣风趣型"), and publish settings (including the fixed AI content declaration line). All machine-readable lines above stay in Chinese in both language versions — copy them exactly, do not translate them.
- Check item by item against core standard 3: enough detail, the four product questions answered or not.
- Word count short, conclusions only with no steps, numbers, or entry points, no clear judgment or comparison, hook density failed, a hook's question left unanswered, or a fact/conclusion/step repeated — send back for rewrite, never into video work.
