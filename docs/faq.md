[中文](faq.zh-CN.md) | English

# Frequently asked questions

## Does it cost money?

The tool chain costs nothing: ffmpeg and free voiceover are free, and the legacy web-page pipeline's libraries are free too. Whether the agent platform itself costs money depends on which one you use and what plan — that bill is not in this repo. There is one more cost, in time: clips generate in batches and each batch gets watched through, so one video takes a while.

## Can I use it without knowing code?

You don't need to write code, on any path. Setting up the environment and building schedules means typing a few commands by following the guide, and the guide is written so you can copy every command as-is. If a script fails, paste the error's original wording back to the assistant and it will tell you the next step. If that still doesn't work, use `orchestration/scheduling/manual-checklist.md` — fully manual, slower, but it runs.

## Can the account get banned?

Nobody can promise it won't. The platform governs AI hosting explicitly, and fully automated posting and interacting is the highest-risk tier. If you fear a ban, go semi-auto: prepare the ready-to-post pack, look at it yourself, and press publish yourself. Details are in `compliance.md`.

## Which of the three should I pick?

All three are cloud agents. The differences are approval rules and whether you can use them. For full-auto that already works, pick Muse — an account already posts daily with it. With ChatGPT Pro or Business Premium in hand, Dots is worth trying: capability matches Muse, but we haven't tested it, so set publishing to ask-for-approval in its rules first. Grok Bot is still in beta, only open to some SuperGrok Heavy users, and by default it stops before publishing and waits for approval — also untested by us. The full table is in `capability-matrix.md`.

## Why generate the picture clip by clip?

Because the picture then follows the script segment by segment: one prompt per segment (at most 30 seconds, target length stated every time), batches of at most 6 good clips, each batch watched through before the next. A wrong scene means remaking one clip, not re-cutting the whole video. The old web-page route — HTML layout, GSAP animation, frame-by-frame screenshots — is still in the repo as a legacy fallback.

## Can I switch categories and stop doing tech?

Yes. Only three places in the rules tie to a category: the category list in config, the source list, and the examples in the topic-picking guide. Swap those three for your field, and the rest of the flow — writing standards, video making, acceptance, publishing gates — works unchanged. The sensitive-words appendix follows platform rules, so keep it even after switching categories.

## Must I post every day?

No. Frequency lives in config — three posts a week works too. The daily-post times are only recommended values. Posting less often doesn't break the watchdogs or follow-up — just line their trigger times up with your publishing rhythm.

## What if publishing fails, or topics won't turn blue?

Stop first. Don't force it. Topics not turning blue is a publishing gate — deleting topics and publishing bare is not allowed. Save the ready-to-post pack, re-enter the creator platform from the main site by the checklist, and try again, at most twice. If it still fails, publish by hand in the app — nothing in the ready-to-post pack goes missing. For how to write the error into a report, see the four elements in `orchestration/orchestrator.md`.

## Can it post to LinkedIn or Reddit?

Yes, with limits. [LinkedIn](../platforms/linkedin/) is draft-only by default: the platform's rules ban bots acting for you, so the module warms the account in stages, drafts posts, and leaves publishing, invites, and DMs to you. [Reddit](../platforms/reddit/) is comments-first warming: no posts in week 1, at most 2–3 comments per round, self-promotion capped at 10% of all past activity, and a stop-at-once rule on any rate-limit notice. Neither module auto-posts.
