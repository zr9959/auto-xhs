<p align="center">
  <img src="docs/assets/banner-en.png" alt="Auto-xhs" width="760">
</p>

<h1 align="center">auto-xhs: automated operation and publishing for seven platforms</h1>

<p align="center"><strong>Xiaohongshu / Douyin / X / YouTube / WeChat Official Accounts / LinkedIn / Reddit — for Muse, Dots, and Grok Bot. Cloud AI agents run your accounts end to end: Xiaohongshu is the default complete pipeline, the other six are separate modules.</strong></p>

<p align="center">
  <img src="https://img.shields.io/github/license/zr9959/auto-xhs" alt="MIT license">
  <img src="https://img.shields.io/github/stars/zr9959/auto-xhs" alt="GitHub stars">
  <img src="https://img.shields.io/github/forks/zr9959/auto-xhs" alt="GitHub forks">
</p>

<p align="center">English (default) | <a href="README.zh-CN.md">中文</a> · <a href="https://auto-xhs.tiybai.com">Landing page</a></p>

Auto-xhs is an open-source system that runs a Xiaohongshu (RedNote) account end to end — finding topics, writing scripts, making videos, posting, and replying to comments — through an AI agent's own browser, with no unofficial APIs and no paid tools.

Repository name: Auto-xhs

**Key facts**

- Free. MIT license. Every tool in the chain is free; there are no paid APIs.
- Works with three cloud AI agents: Muse, Dots, and Grok Bot. All three work in their own cloud computer and browser. Muse is the one we run every day and have tested end to end; Dots and Grok Bot are not tested by us yet.
- Recommended start: semi-auto. The agent prepares everything, you look at it, then it posts.
- Videos are portrait 1080×1920 by default; landscape 1920×1080 is an option you can pick in the config.
- Videos are generated clip by clip with a video model, then joined — not edited in a video editor. One generated segment runs at most 30 seconds, and every generation states its target length.
- Nothing goes out until it passes an acceptance script: word count, length, resolution, silence, cover, issue number.

## More than Xiaohongshu

Xiaohongshu is still this repo's default, complete pipeline (everything in `core/`, from topics to posting and replies). `platforms/` holds six more platform modules, each independent — enable only the ones you need:

- **Douyin**: original history storytelling — one person per episode, in dynasty order (script, voiceover, cover, title, publish).
- **X**: account warming, posting, replies (five-stage warming, human-like writing rules, cold-start rules, video rule for main posts).
- **YouTube**: English-channel playbook (titles, thumbnails, retention, Shorts, SEO, production standards, API-first workflow, asset-first 3D long videos, weekly review and audit).
- **WeChat Official Accounts**: drafts + manual final publish (personal uncertified accounts cannot publish via API; topic picking, writing, layout, covers, and the safety gate now have a full playbook, follower growth still to come).
- **LinkedIn**: warming, posting, invites, DMs (staged warming, phase-1 to phase-2 triggers, invite safety envelope, draft-only automation — the platform bans acting for you).
- **Reddit**: honest account warming (comments first, 10% self-promo cap, daily caps, stop-at-once limit rule, real-comment writing rules).

Each module states its own limits and risks up front — read those before you use it. Each module's README ends with a "Runnable code" section: the scripts that are actually tested, and the parts that are still manual. Index: [platforms/README.md](platforms/README.md).

Note on language: the platform modules, the Xiaohongshu core guides (`core/`, `adapters/`, `docs/`, `SETUP.md`), and the scripts' output messages are all in English now, each with a Chinese version linked at the top of the file. Still in Chinese on purpose: this CHANGELOG (a history record), the example data in `data/`, and the weather-forecast example pack — the Chinese version of this README is [README.zh-CN.md](README.zh-CN.md).

## What this project does

You log your own Xiaohongshu account into the browser your AI agent can use, once. After that, the agent takes over the whole job: every day it searches for fresh material, turns it into a script, builds a video, posts it, and follows up on comments. Everything happens inside the browser, clicked and typed the way a person would. No unofficial APIs. The posting pace is a normal person's pace.

It solves one problem: the slow part of running a Xiaohongshu account is the whole chain — searching, sorting material, making videos, posting, replying to comments. This project automates that whole chain. You only do three things: pick a direction, scan a QR code once, and (in semi-auto mode) take a look before each post goes out.

**Our motto: free, safe, efficient, simple.**

The honest part, up front: "safe" comes from acting like a person in the browser, plus a normal posting pace. It is not a guarantee for any account. Platforms watch fully automated accounts closely, so we recommend new accounts start in semi-auto and check each post before it goes out. The details are in [docs/compliance.md](docs/compliance.md).

## See it first

This is a weather forecast the system made by itself — the official example scenario pack in this repository. The data came live from the free Open-Meteo service; the script, the voice and the visuals were all generated automatically, and the validation checks passed. As required, it stopped at a ready-to-post pack and was never posted.

<p align="center">
  <img src="docs/assets/demo.gif" alt="Animated frames from the weather example" width="300">
  <img src="docs/assets/weather-cover.jpg" alt="Cover of the weather example" width="300">
</p>

Left: animated frames from the finished video. Right: its cover.

## How the videos are made

The picture comes from a video model, segment by segment. That is the part that makes this project different.

The script is cut at content turns into segments of at most 30 seconds. Each segment gets one prompt — scene, element motion, paper-craft look, zero text inside the picture, portrait — and every generation states its target length in plain words, because the default can come out shorter. Clips are generated in batches of at most 6 good clips; a batch is watched through before the next one starts. At the end, ffmpeg joins the clips in voiceover order, adds the voiceover at natural speed, and joins the brand outro.

Why do it this way: the picture follows the script segment by segment, so a wrong scene means remaking one clip, not re-editing a whole video. The old web-page pipeline (HTML and CSS layout, GSAP animation, frame-by-frame screenshots) is still in the repo as a legacy fallback — it is no longer the main method.

## The three assistants — differences, stated plainly

The rules, the acceptance checks, and the ready-to-post package format are the same for all three. The only difference is who presses the buttons.

One thing to get right first: Dots is not the regular ChatGPT chat. Dots is OpenAI's always-on cloud agent, launched on September 29, 2026. Each Dot has its own cloud computer and its own browser, can run on a schedule, can hand work to sub-agents, and can be told to ask for your approval before it acts. It needs a ChatGPT Pro or Business Premium plan. Grok Bot is xAI's cloud virtual-machine agent; it is still in beta, and by default it pauses before posting and waits for approval. Muse is the setup we run ourselves every day — that one is tested end to end. Dots and Grok Bot follow the same files and rules, but we have not tested them ourselves yet.

| What it can do | Muse | Dots | Grok Bot |
|---|---|---|---|
| Search for material, write scripts | Yes | Yes | Yes |
| Make the video (run the scripts) | Yes | Yes, on its own cloud computer | Yes |
| Split the work step by step | Smoothest — this is how it runs here | Yes — a Dot can hand work to sub-agents | Yes — a Bot can hand work to sub-agents |
| Start on its own every day | Yes | Yes — Dots can run on a schedule | Yes — Bots can run on a schedule |
| Publish in the browser by itself | Yes | Yes — and you can set it to ask you first | Yes — asking first or going ahead is your setting; by default it asks |
| Reply to comments after posting | Yes | Yes — on a schedule or when you ask | Yes — on a schedule |
| Weekly review | Yes | On a schedule or when you ask | Yes — on a schedule |

The full table is in [docs/capability-matrix.md](docs/capability-matrix.md). Read the guide for the assistant you use: [Muse](adapters/claude/README.md), [Dots](adapters/dots/README.md), [Grok Bot](adapters/grok/README.md).

## Three automation levels — you pick

- **Full-auto**: the agent does everything, including pressing publish.
- **Semi-auto** (recommended): the agent prepares a ready-to-post package — video, cover, text — and you look at it before it goes out.
- **Manual**: the agent only picks topics and writes scripts. You make and post the videos yourself.

During setup you choose the level yourself. The setup explains the three, recommends semi-auto to start, and does not decide for you.

## Quick start: three steps

New here? This is the whole install. The assistant walks you through setup step by step — you only answer questions and log in yourself.

**Step 1: Copy this paragraph to your AI assistant.** The repository address is already in it:

```
Set up auto-xhs for me. The repository is https://github.com/zr9959/auto-xhs — follow the instructions in it.
It covers seven platforms: Xiaohongshu, Douyin, X, YouTube, WeChat Official Accounts, LinkedIn, and Reddit.
First, ask me whether I want to work in Chinese or English, and use that language for everything after — setup, daily runs, and reports. The repo docs come in both languages; read the version in the language I pick.
Then open SETUP.md (or SETUP.zh-CN.md) and walk me through it one step at a time, Step 0 to Step 10. One step at a time: at the end of each step, stop and let me confirm before you go on. Do not do everything in one go.
In Step 2, help me pick ONE platform to start with. In Step 3, let me choose the automation level myself — full-auto, semi-auto, or manual — explain the difference, recommend semi-auto, but do not decide for me.
Download the repository and install what is needed yourself (Step 6). If something is missing, tell me and I will install it.
Stop at the login step (Step 4) and tell me how to log in; I log in myself. Never ask for my password or verification codes.
Keep progress in data/setup-progress.md as SETUP.md says; if we stop halfway, read it next time and continue from the unfinished step instead of starting over.
In Step 7, make one trial post and show it to me without publishing. Only after I say it looks right, publish the first one (Step 8) and check on my profile page that it really went up.
```

**Step 2: Answer its questions and log in yourself.** It asks, one at a time: language, platform, automation level, direction, audience, timing, voice. You answer or edit its sample answers — you never edit config files yourself. The one thing only you can do is log in to your platform account (Step 4 of SETUP). Full walkthrough: [SETUP.md](SETUP.md).

**Step 3: Trial first, then publish.** It makes one trial post and shows you the finished piece and its acceptance report, without publishing. You say what to change, or say it looks right — then the first post goes out and it checks your profile page to prove it is up.

## Installing by hand (for people who like doing it themselves)

Most people should use the three-step quick start above. This section is for doing it yourself. Six steps; run every command from the repository root. It lines up with SETUP.md Steps 5 to 8.

**Step 1: Install these first.** The video pipeline needs them; all are free:

- `ffmpeg` (with `ffprobe`, which normally comes with it): ffmpeg stitches frames and sound into the final video; ffprobe reads durations and dimensions.
- Node.js: get the long-term support version from nodejs.org. The legacy frame-by-frame capture scripts run on it.
- `python3`: the acceptance checker and the voiceover examples run on it.
- `curl` and `tar`: the third-party libraries are downloaded with these. Most systems already have them.

You do not have to guess whether they are all there: after downloading the repository in Step 2, run `bash scripts/check-env.sh`. It names each item one by one and says in plain words what a missing one is for. The one-command script in Step 3 runs this same check first.

**Step 2: Download the repository.** With git:

```
git clone https://github.com/zr9959/auto-xhs
```

Without git, use the green Code button on the repository page to download the archive, then unzip it. Then go into the root — every command below runs from there:

```
cd auto-xhs
```

**Step 3: Run the setup script.**

```
bash scripts/setup.sh
```

It does three things, in order:

1. Checks the environment — the same check from Step 1. If a hard requirement is missing, it stops and tells you to install what is marked missing and run it again. Nothing already done is wasted.
2. Downloads the third-party libraries: GSAP 3.15.0, lottie-web 5.13.0, and canvas-confetti 1.9.4, into `motion-lib/vendor/`. Each package's hash is verified before it is installed. If the network is down, it says the download is where it stopped — fix the connection and run it again. If a hash does not match, it discards the file and stops, and it will tell you not to edit the hash written in the script; check the download source first.
3. Prepares your config file: it copies `config.example.yaml` to `config.yaml`, and you edit that copy. It never overwrites an existing `config.yaml`.

When it finishes by printing that everything is ready, plus the three next steps, this step is done.

**Step 4: Fill in config.yaml, following SETUP.md step by step.** Open [SETUP.md](SETUP.md) and go from Step 0 to Step 5 first: language (Step 1), pick one platform (Step 2), automation level (Step 3), log in yourself (Step 4), then answer the setup questions (Step 5) and write the answers into `config.yaml`. Two things to know up front:

- The automation level is yours to pick: full-auto (`full`), semi-auto (`semi`), or manual (`manual`). SETUP.md Step 3 explains the difference. Semi-auto is the recommended start, and you can change it any time.
- Login (SETUP Step 4) is yours alone. For Xiaohongshu: open the home page, `www.xiaohongshu.com`, in a browser and log in by scanning the QR code with the app. Never give your password or verification codes to any assistant, and never write them into any file.

**Step 5: Check the install with two commands (SETUP Step 6).**

```
bash scripts/check-env.sh
python3 core/validate.py examples/example-issue
```

First command: it passes when nothing is marked missing (exit code 0; if something is missing the exit code is 1 — install it and run again). Second command: the voiceover word count and the post.md structure should both say PASS. The video, silence, and cover items reporting FAIL is expected — the example ships without a real video. Ignore those.

**Step 6: Trial first, then publish the first post (SETUP Steps 7 and 8).** Make one trial post without publishing and look at the finished piece. When it looks right, publish it in semi-auto and check your profile page to prove it went up.

## How a day's work runs

There is one manager that hands out work and checks it. Workers go one at a time, and the next step only starts after the previous one passes its check:

1. **Pick a topic.** Scan the sources and pick something from the last 48 hours, in a different category from yesterday's post. Check the sensitive list first — anything that touches it is dropped on the spot. Key facts need an official source, plus one unrelated source that says the same thing.
2. **Write the script.** Write the title three ways and pick one. There is no fixed word-count cap: the voiceover aims for 130 to 150 seconds, about 750 words, and the finished video runs 60 to 156 seconds at normal speed. It opens with why this matters to the viewer. Numbers like prices are worked out in full — unit price, subscription, yearly total — and compared with at least one similar product.
3. **Make the video.** Record the voiceover, generate the picture clip by clip from the script (one segment at most 30 seconds, target length stated every time), then join it all together. Product images must be pictures of the actual product, and software must show its real interface. A logo image dressed up as a screenshot does not pass.
4. **Check it.** Run `core/validate.py`. It checks word count, length, resolution, silence, cover, and issue number, one by one. The person who made the video fills in a checklist, and the manager checks it again. If anything fails, it goes back to be redone.
5. **Publish.** Enter from the Xiaohongshu home page — do not open the creator platform address directly. Before posting, tap each topic tag until it turns blue; the count has to match before posting is allowed. Select the AI content declaration. Right after posting, post the first comment as the account owner.
6. **Follow up and review.** For two hours after posting, check every half hour for new comments and reply to them. Once a week, review the week and write what was learned back into the rules.

Every step has to leave evidence: where the file is, what the numbers are, what was checked. A claim of "done" with no source does not count. The details are in [orchestration/orchestrator.md](orchestration/orchestrator.md).

## What is in the repository

- [core/](core/): all the rules, in one place only. A constitution page sets the overall standards, six stage guides explain each step, and there is a sensitive-words template and the acceptance script.
- [motion-lib/](motion-lib/): the web motion library for the legacy frame-capture pipeline. How titles come in, how numbers count up, how cards flip — it is all here.
- [pipeline/](pipeline/): the video-making scripts. Joining, the cover template, how to plug in a voice, and the legacy frame-by-frame capture.
- [orchestration/](orchestration/): how the manager hands out work, how to write the scheduled tasks, and a checklist for running a round by hand.
- [platforms/](platforms/): six more platform modules — Douyin, X, YouTube, WeChat Official Accounts, LinkedIn, Reddit — each with its own guide and runnable scripts.
- [adapters/](adapters/): how each of the three assistants connects to the system.
- [examples/](examples/): one complete made-up example, from topic to checklist, so you can see what every step produces.
- [docs/](docs/): how the system is put together, the full three-assistant comparison, compliance notes, and common questions.
- [scenarios/](scenarios/): add-on uses ("scenario packs") — a daily weather forecast is the worked example — plus the template for making your own.

## Does it cost anything?

No. The video libraries, the stitching tools, and both voiceover routes are free. The only money involved is your own AI assistant account, which is between you and that service — and note that Dots needs a Pro or Business Premium plan. This project connects to no paid API.

## FAQ

**Is it free?**
Yes. The project is MIT-licensed and every tool it uses is free. The only cost is the AI assistant account you already pay for, if you pay for one.

**Is it safe for my account?**
It is built to be careful: it works inside a browser the way a person would, at a normal pace, and uses no unofficial APIs. That lowers the risk, but it is not a guarantee — no honest project can promise that. Platforms are strict with fully automated accounts, so start in semi-auto and look at each post before it goes out.

**Which AI assistant do I need?**
Any one of the three cloud agents: Muse, Dots, or Grok Bot. All three have their own cloud computer and browser; the difference is their approval rules and how open they are. Muse is the one we run and have tested. Dots needs a ChatGPT Pro or Business Premium plan and is not tested by us yet. Grok Bot is still in beta and is not tested by us yet.

**Can it post to Douyin?**
Yes — [platforms/douyin/](platforms/douyin/) is for Douyin only: original history storytelling, one person per episode, in dynasty order. The module scripts, voices, covers, titles, and publishes the episode through Douyin's creator center. TikTok is not in the current rules.

**Can it post to LinkedIn or Reddit?**
Yes, with limits. [LinkedIn](platforms/linkedin/) is draft-only by default: the platform's rules ban bots acting for you, so the module warms the account in stages, drafts posts, and leaves publishing, invites, and DMs to you. [Reddit](platforms/reddit/) is comments-first warming: no posts in week 1, at most 2–3 comments per round, self-promotion capped at 10% of all past activity, and a stop-at-once rule on any rate-limit notice. Neither module auto-posts.

**Do I need to know how to code?**
No. The normal way to install is to paste one paragraph (the one above) to your assistant and answer its questions. Reading the guides helps you understand what it is doing, but you do not have to write code.

## Add your own uses — and ports to other platforms

This system is not only for tech news. The chain — search, sort, make a video, post, follow up — is general. Point it somewhere else and it can post a daily weather forecast, a short calming animation, local reminders, and so on. If you build a new use, add it back and the library grows for everyone.

New uses have a fixed format: one use is one "scenario pack". Fill in the template in [scenarios/_template/](scenarios/_template/) and you are done. The weather forecast in [scenarios/weather-forecast/](scenarios/weather-forecast/) was made exactly that way. All packs are listed in [scenarios/README.md](scenarios/README.md) — if you come back looking for new features, check that list first.

Ports to other platforms are welcome too. Topic picking, script writing, video making, and the checks are all general, so one piece of material can become a ready-to-post package for several platforms — one for Xiaohongshu, another for Douyin. Six platform modules already live in [platforms/](platforms/) (Douyin, X, YouTube, WeChat Official Accounts, LinkedIn, Reddit). What you need to hand in for a new port is listed in [docs/platform-targets.md](docs/platform-targets.md).

To add a pack, ask for a new use, or change a shared rule, read [CONTRIBUTING.md](CONTRIBUTING.md) first — it fits on one page.

## License

MIT. Use it freely; just keep the copyright notice. The third-party libraries have their own licenses, listed in [motion-lib/vendor/README.md](motion-lib/vendor/README.md).
