[中文](compliance.zh-CN.md) | English

# Compliance: state the risks first

This page states facts and risks only. It gives no promise of the form "doing it this way is safe". Platform rules change — while reading this page, go re-check Xiaohongshu's official rules pages yourself.

## The platform's stance on AI hosting

Xiaohongshu has issued governance notices aimed at exactly this kind of thing: handing an account fully to AI for writing, posting, and interacting is a direction the platform actively acts against, with cases going as far as bans. This is not a scare line. It is this workflow's biggest risk, bar none.

So this workflow's default recommendation is semi-auto: prepare the content, a person looks at it, a person presses publish. That full-auto runs does not mean the platform accepts it. Before running full-auto, think hard about whether the account is one you can afford to lose.

## Other platforms have their own bans — read them too

- **LinkedIn** bans bots and unauthorised automation in its user agreement
  (§8.2): no bot access, no auto contacts, messages, posts, comments, likes,
  or shares, no scraping, no shared logins or copied cookies, no getting
  around access controls or use caps. Breaking it can mean limits, suspension,
  or the account being ended. The LinkedIn module therefore ships with acting
  for you off, and draft-only is the default.
- **Reddit** bans spam, vote and karma manipulation, and getting around bans,
  and each sub adds its own rules. New accounts trip the filters long before
  they break a written rule, so the Reddit module adds community-wisdom caps
  (comments first, daily caps, 10% self-promo cap) on top — those caps are
  not Reddit policy and are not a free pass.

## The AI declaration must be picked

At publish time, the content declaration must pick the "post contains AI-generated content" category. This is a required step for every post, written into the publish checklist. Skipping it is not just an unfinished step — if the platform finds AI content unmarked, the consequences are yours to carry.

## Diversion red line

Notes, body text, comments, DMs, and bio — nowhere may carry contact details, outside links, or QR codes, and no homophone variants to get around it. Lines like "DM me and I'll send the link" count too. Platform penalties for diversion run from point deductions to bans. This rule is one item in the pre-publish self-check, checked item by item.

## A few more hard lines

- Financial content gives no buy or sell advice, and no virtual-currency trading advice.
- No flame-bait confrontation, no cracking or payment-bypass content.
- No wholesale copying of other people's scripts and images. Facts can be retold, but in your own structure.
- Absolute words down to zero: "most", "number one", "100%" and the like appear nowhere — not in titles, body, voiceover, subtitles, or covers.

The detailed sensitive-words rules live in `core/`'s sensitive-words appendix. This page doesn't repeat them.

## Hands-on practices, not official interfaces

A few steps in the publish flow are hands-on experience, not official Xiaohongshu capabilities. Stated up front:

- Topics must be tapped one by one until blue. Pasted plain-text topics don't count. That is how the editor actually behaves, not something the official docs promise.
- Confirming login state on the main site first and entering through the on-site entry is the route learned from hitting problems.
- Web-version details (for example, drafts live only in the browser that created them, and the web side has no comment pinning entry) are how things looked when tested.

Once the platform redesigns, these practices can stop working. Auto publishing stopping with them is normal — it doesn't mean this workflow is broken. When it breaks, fall back to semi-auto and publish by hand. Nothing is lost.

## If something goes wrong

- Stop the damage first: set the problem post to visible-to-self only. Don't keep editing and reposting the same copy.
- For wording false hits (absolute words, for example): fix them, then appeal inside the app's post appeal, stating only facts and what changed.
- For sensitive-topic cases: delete it, don't appeal, and check the whole account's similar content in passing.
- Don't buy any "remove limits" or "guaranteed approval" service. Most of these just take your money, and boosting numbers is itself against the rules.

## Last line

This workflow can guarantee only one thing: before each piece of content goes out, the checks were run, the labels were picked, and the evidence was kept. The account's safety is the platform's call — outside what this workflow guarantees.
