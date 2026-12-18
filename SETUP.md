[中文](SETUP.zh-CN.md) | English

# First-time setup, step by step

No code knowledge needed, and you do not edit config files yourself. First-time setup is split into 11 steps (Step 0 to Step 10). Copy the ready-made paragraph from the README to your AI assistant, and it walks you through these steps.

- **How long**: answering questions and logging in takes about 30 to 60 minutes. Step 7, the trial post, takes extra time to make — it depends on the platform you pick and how long the video is.
- **What you need ready**: an AI assistant account that can use a computer and browser and run on a schedule (Muse, Dots, or Grok Bot); your own account on the platform you want to run; a machine that can stay on (a cloud assistant uses its own cloud computer).
- **What you get at the end**: one platform running — settings filled in, tools installed, one trial post made, the first post published, the daily schedule on. Then Step 10 adds a second platform.
- **You only do three things**: answer questions, log in yourself, and confirm before publishing (in semi-auto). The assistant does the rest.

**Rule for the assistant**: one step at a time. At the end of each step, stop and report what "done" looks like; move on only after the user confirms. Do not do everything in one go, and do not skip steps. When the user cannot answer a question, give a sample answer to edit instead of getting stuck.

## For the assistant: how to walk the user through this, step by step

This SETUP is a flow for you to run, not just text for a person to read. Use the same loop for all 11 steps:

1. **Ask first**: say in one sentence what this step does, then ask this step's question. One question at a time.
2. **Wait for the answer**: stop and wait. Do not answer for the user, and do not ask every step's questions in one go. If the user cannot answer, offer this step's recommended default and say "start with this; you can change it any time" — use the default once the user agrees.
3. **Then act**: write the answer into the config or do this step's action, and report the result.
4. **Confirm done**: check each point under "Done looks like" for this step and report it for the user's confirmation. If the user says something is wrong, fix it inside this step and confirm again.
5. **Record progress, then move on**: after the user confirms, write progress to the local file `data/setup-progress.md` (inside the gitignored `data/` folder; it never goes into the repo), then start the next step.

The progress file holds four things, updated after every finished step:

```
Language: English
Platform: [the platform the user picked]
Current step: Step 5 (in progress)
Finished: Steps 0, 1, 2, 3, 4
Key choices: automation level semi; direction in one sentence ...; publish time ...
```

**If it gets interrupted**: before starting again, read `data/setup-progress.md` first. If it exists, repeat back "last time we reached Step X and settled these choices", then continue from the unfinished step — do not start over and do not re-ask answered questions. Only with no progress file do you start at Step 0. If the user wants to change an earlier choice mid-way, change it, update the progress file and the config, then return to the current step.

**Default rule**: where a step lists a recommended default, use it when the user cannot answer; where it does not, use the sample answer. Every default can change later; changing one needs no reinstall and no rerun of the flow.

---

## Step 0: Before you start, get the basics straight

**What this step does**: checks you have an assistant and an account that can do this job, and that you know what it costs, so nothing is missing halfway through.

**The assistant does**: asks three things — which assistant you use, whether you have an account on the platform you want to run, and whether you know the cost. It states the cost plainly: the tools are all free (the video libraries, ffmpeg for joining, voiceover); the only cost is the AI assistant itself, subscription or usage, and this project connects to no paid interface. The three assistants' bars: Dots needs ChatGPT Pro or Business Premium, and we have not tested it running this system yet; Grok Bot is still in beta, open only to some SuperGrok Heavy users, also untested; Muse is the one currently running and verified.

**You do**: answer the three questions. No platform account yet? Register on that platform first, then come back.

**Done looks like**: the assistant repeats back — which assistant, which platform account, roughly what it costs — and you confirm.

**If you get stuck**: with none of the three assistants, open one first. This system needs an assistant that can use a browser and run on a schedule; a plain chatbot cannot do it.

**Assistant, run it like this**: ask the three things one by one (which assistant, platform account or not, cost understood or not) and wait for each answer. Then repeat all three back, wait for confirmation, record progress, and go to Step 1. Default: with no platform account, stop at this step until the user registers; do not skip ahead.

## Step 1: Pick your language

**What this step does**: sets the language for everything after.

**The assistant does**: asks whether you want Chinese or English first, then uses that language for setup, daily runs, and reports. The repo docs come in both languages; it reads the version you pick. (Standing rule: `core/CONSTITUTION.md`.)

**You do**: reply with one word: Chinese, or English.

**Done looks like**: the assistant replies in your language and says the next step is picking a platform.

**Assistant, run it like this**: ask one question only — "Chinese or English?" — and wait. Switch to that language at once, record progress, go to Step 2. Default: no answer means use the language the user is speaking, and say it can change any time.

## Step 2: Pick a platform (one first)

**What this step does**: picks one of the seven platforms to get running first. Do not start all seven at once — once one runs steady, Step 10 adds the next.

**The assistant does**: explains the seven platforms in one line each and helps you pick. Xiaohongshu uses the complete pipeline in `core/`; the other six use their module in `platforms/`. Steps 3 to 9 work the same way after that; the details live in the module you picked.

- **Xiaohongshu**: Chinese audience, portrait video plus posts, voiceover needed, no face on camera. Medium difficulty, and the most complete line in this repo.
- **Douyin**: Chinese audience, portrait video (the current playbook is original history storytelling), voiceover needed, no face on camera. Medium difficulty.
- **X**: international audience, English short posts and short videos, voiceover not required. Low-to-medium difficulty, but a new account warms up slowly first.
- **YouTube**: English audience, long videos plus Shorts, voiceover needed, no face on camera. Harder; making the videos takes the most time.
- **WeChat Official Accounts**: Chinese audience, written articles, no video and no voiceover. Easy, but a personal account publishes the final step by hand.
- **LinkedIn**: English professional audience, text posts and carousels, no voiceover. Easy, but draft-only by default — you publish yourself — and growth is slow.
- **Reddit**: English communities, comments first and posts later, no voiceover. Easy, but subreddit rules are strict and warming takes a long time.

**You do**: pick one. Not sure? Pick the one where you already have an account and spend the most time.

**Done looks like**: the assistant states which platform you picked, which module guide it will read, and moves to Step 3.

**If you get stuck**: want two at once? Start with the one whose audience is clearer, and put the other on the Step 10 list.

**Assistant, run it like this**: ask "which platforms do you already have an account on, and which do you use most", and wait. Recommend one platform from the answer, say why, and wait for a yes. Record the platform in the progress file, go to Step 3. Default: if everything fits, recommend Xiaohongshu (the most complete pipeline) and note more can be added later.

## Step 3: Pick your automation level

**What this step does**: sets how far the assistant goes on its own, in `automation.mode`. You pick this one yourself; the assistant must not decide for you.

**The assistant does**: explains the three levels and recommends semi-auto, with the reason:

- **Full-auto (`full`)**: sourcing, writing, video, publishing — the whole package, you only look at results. Easiest, but the account is yours, and platforms watch fully automated hosting closely — a new account should not start on this level.
- **Semi-auto (`semi`)**: everything automatic up to publishing, where it stops with a ready-to-post pack — you look it over and press publish yourself. **Start on this level**, and talk about moving up after a steady week or two.
- **Manual (`manual`)**: it only helps you source topics and write scripts; video and publishing are yours. Fits trying out script quality first.

**You do**: pick one level. You can change it any time; changing needs no reinstall.

**Done looks like**: the assistant writes your level into the config and reads it back, and you confirm.

**Assistant, run it like this**: explain the three levels, ask "which one", and wait — never decide for the user. Write it into the config, read it back for confirmation, record progress, go to Step 4. Recommended default: semi-auto, if the user cannot decide.

## Step 4: Log in (only you can do this)

**What this step does**: logs your platform account into the browser the assistant can use. Once only; after that it works from the saved login.

**The assistant does**: opens the login page, tells you how to log in, then checks it is really your account. It never asks for your password or verification codes, and passwords go into no file.

**You do**: log in yourself, by QR code or password. For Xiaohongshu: open the main site `www.xiaohongshu.com`, scan the code with the app, widen the window, and confirm the top-right shows your own avatar. From then on, enter the creator platform through the main site's own entry point — never type the creator platform URL directly, because that pops a standalone login page that looks like an expired login but is not. Judge logged-in or not by the main site only. Other platforms work the same way: after logging in, open your profile page and confirm it shows your account name.

**Done looks like**: your profile page shows your own account name or avatar, and the assistant confirms it.

**If you get stuck**: whenever it shows logged out, log in once more. Scripts and finished videos stay saved waiting for you. If the platform asks for a security check, stop and let you pass it yourself; do not keep retrying.

**Assistant, run it like this**: open the login page, explain how to log in, then stop and wait for the user to say "logged in". Open the profile page, check the account name, report it for confirmation, record progress, go to Step 5. Default: if login fails, stay on this step and sort it out; never skip login.

## Step 5: Answer the setup questions

**What this step does**: settles direction, audience, timing, and the rest. The assistant asks one question at a time, each with a sample answer; you answer or edit the sample. You never open the config file yourself. When all answers are in, the assistant fills in `config.yaml` and reads the whole thing back for your confirmation. (No `config.yaml` yet? The assistant prepares it in Step 6 while installing.)

**The assistant does**: asks in this order, one at a time:

1. **Direction**: one sentence — who it is for, what it covers, what it never covers. Sample: "For office workers: how to stop overpaying for memberships and subscriptions. No investing advice." Without that sentence, topic picking cannot judge what a topic has to do with the viewer. It also fills in `account.name` (nickname, as the account shows it) and `account.channel_name` (what you call yourself at the start of videos; blank if none).
2. **Audience**: how old, in what situation they need what you cover, what hurts most — the more concrete, the better. Sample: "office workers, scrolling on the commute, hurting over membership fees" beats "young people".
3. **Categories and rotation**: fills in `content.categories` with your own categories instead of the samples; rotation differs from yesterday where possible; a weekly cap for the category that piles up (`content.category_weekly_cap`); the week's news-to-tutorial ratio (`content.weekly_mix`) — tutorials get searched for, so keep that share up. On non-video platforms, read "categories" as your content columns.
4. **Source list**: fills in `sources` — four things per source: name, URL, what to watch, max minutes. Four to six sources is enough to start. Two reminders: comment sections only show heat, never facts; before covering something, have the official word plus one unrelated source that matches, or it does not count as checked.
5. **When to post, and how often**: fills in `schedule`. Start with one post a day; set your own start time and publish deadline. Check progress halfway to the deadline, again 30 minutes before it, and once more after publishing. Still unpublished at your stop line with nothing moved for over 75 minutes means save a ready-to-post pack and report. Add a second daily slot only after the first runs steady. Do not turn the watchdogs off: they check real work started and the post went out. Keep one weekly review: `schedule.review_weekday` and `review_time`.
6. **Voiceover** (video platforms only): fills in `tts.provider` and `tts.voice`. Both routes are free — edge-tts needs internet, has many voices, and is fastest to start, so use it first; sherpa-onnx plus MeloTTS runs on your own machine with no internet, after a one-time model download. Voiceover runs at natural speed; there is no fixed closing line in the script.
7. **What videos look like** (video platforms only): fills in `video`; the recommended values work as-is. Frame direction in `video.orientation`: portrait 1080×1920 by default (Xiaohongshu and Douyin both push portrait); landscape 1920×1080 for screen recordings and tutorials, with width and height matched. Do not move the subtitle position: the bottom edge sits at 80% of frame height, measured from real phone viewer screens — move it and avatars and titles cover the subtitles. Aim for 130 to 150 seconds of voiceover, about 750 words; one generated segment runs at most 30 seconds, with its target length stated every time. Make the cover as its own 3:4 big-text picture, never the first frame.
8. **Sensitivity and compliance**: fills in `compliance.sensitive_review`; a monthly re-read is recommended. Three rules first: pick the AI content declaration at publish time; no diversion wording in the script (contact info, outside links, QR codes); the sensitive word list lives in `core/sensitive-words.template.md` — run it before picking topics, and drop any topic it touches. Details in `docs/compliance.md`, in plain words.
9. **Where your data goes**: fills in `paths`; the default is the repo's `data/` folder — each day's material, topic and publish records, handled comment and DM records. This is your own data: never send it to a public repo. The `.gitignore` already blocks it; do not hand-edit that file.

**You do**: answer one by one. Cannot answer one? Edit the sample a little and start; tune it once things run.

**Done looks like**: the assistant reads the filled config back in full; you confirm or correct each item, and it reads back again after corrections.

**Assistant, run it like this**: ask the nine items one at a time, sample answer first, then wait for the user to answer or edit. Fill the config, read it back in full, wait for item-by-item confirmation, record progress, go to Step 6. Default: use the sample or recommended value for any item the user cannot answer, marked as changeable later. If interrupted, write finished items into the progress file and resume from the first unanswered item.

## Step 6: Install the tools and self-check

**What this step does**: installs everything the work needs and proves the setup runs.

**The assistant does**: installs the tools, prepares the config file, runs the self-check, and reports the result: what passed, what is missing, and how to fix what is missing. The check covers the environment plus the repo's sample run through the acceptance script — voiceover word count and structure PASS is the expected result; video and cover items reporting FAIL is normal, because the sample ships with no real video.

**You do**: read the result. If something is missing, the assistant tells you what to install; install it and say "done".

**Done looks like**: nothing marked missing in the self-check, and the sample result matches the description above.

**If you get stuck**: a failed download is usually the network — fix it and rerun this step; finished parts are not wasted. If a hash does not match, stop and check the download source; do not edit the hash written in the script.

**Assistant, run it like this**: install and self-check yourself, report the result item by item, and wait for confirmation. If something is missing, name it and wait for the user to install it and say "done", then rerun this step. Record progress, go to Step 7. Default: on a failed download, fix the network and rerun; never skip the self-check.

## Step 7: Trial run — make one, do not publish

**What this step does**: runs the whole chain once — topic, script, video (or layout), acceptance check — and stops at a ready-to-post pack. Nothing goes public. You see what the finished thing looks like first.

**The assistant does**: makes one real piece for your platform and direction, runs the acceptance script, and shows you the piece plus the report: title, text or script, cover, where the video file is, and which checks passed or failed.

**You do**: look at the piece. Say plainly what is not what you want — direction, tone, picture, voice can all change here; then it remakes this one piece.

**Done looks like**: you have seen the piece and say "good, publish it like this", or keep adjusting until you can.

**If you get stuck**: the assistant fixes failed checks itself first. What it cannot fix, it lays out with options for you to decide. It does not move on with a failed check.

**Assistant, run it like this**: before making anything, repeat back "this piece covers X and looks like Y" and wait for a yes. Show the finished piece and the acceptance report together; wait for changes or "good". Remake and confirm again after changes. Record progress, go to Step 8. Default: no objection is not a yes — ask once more instead of assuming approval.

## Step 8: Publish the first one

**What this step does**: publishes the Step 7 piece for real, and checks it really went up.

**The assistant does**: in semi-auto, stops before publishing and shows you the ready-to-post pack; after your go-ahead it publishes (or you press publish). Then it opens your profile page and checks: the post is there, title, cover, and text are right, topic tags and the AI declaration are set. After posting it watches comments and replies by the rules, asking you first when unsure.

**You do**: confirm the pack, press publish (semi-auto), then look at your own profile page with your own eyes.

**Done looks like**: the post shows on your profile, and the link the assistant sends you opens the right post.

**If you get stuck**: if the platform blocks the post or asks for verification, stop and report what the page shows. Do not keep clicking, and do not switch accounts to get around it. The script and pack stay saved; publish after it is sorted.

**Assistant, run it like this**: show the ready-to-post pack and wait for a clear "publish" before publishing (in semi-auto, wait for the user to press it). After posting, open the profile page, check, and send the link for confirmation. Record progress, go to Step 9. Default: no confirmation, no publish; the pack stays saved.

## Step 9: Turn on the daily rhythm

**What this step does**: sets the daily start, reporting, and review rhythm, so after this you only read reports.

**The assistant does**: creates the scheduled tasks from the times set in Step 5, and states plainly: what time work starts each day, the publish deadline, where the report goes, and what is in it (what went out, how it did, anything that needs you). One review a week writes what was learned back into the rules. On a verification check or a rate limit: stop, save the ready-to-post pack, and report to you — never push through.

**You do**: confirm the schedule and how reports reach you. After that, glance at the daily report and act only on items marked as needing you.

**Done looks like**: the scheduled tasks exist, the assistant states the next start time, and you confirm.

**Assistant, run it like this**: state the schedule, report route, and review time item by item; create the scheduled tasks only after confirmation, then state the next start time. Record progress, go to Step 10. Default: one report a day into this conversation and one review a week, if the user cannot decide.

## Step 10: Add a second platform

**What this step does**: connects a second platform once the first runs steady.

**The assistant does**: first judges "steady" — publishing on time for a week or two, acceptance checks passing first try most of the time, and you not rescuing it every day. When steady, go back to Step 2 to pick the second platform, then Step 4 to log in, Step 5 for that platform's settings, Step 7 for a trial, and Step 8 for its first post. The platform list and module entries are in [platforms/README.md](platforms/README.md).

**You do**: pick the second platform and repeat the login and confirmations.

**Done looks like**: the second platform's first post is up and checked. Add the third and fourth the same way, one at a time.

---

All steps done means one platform is running on its own. After that, changing direction, automation level, or timing is one sentence to the assistant — no reinstall.

**Assistant, run it like this**: ask one question only — "Chinese or English?" — and wait. Switch to that language at once, record progress, go to Step 2. Default: no answer means use the language the user is speaking, and say it can change any time.
