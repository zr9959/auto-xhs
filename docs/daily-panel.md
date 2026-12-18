[中文](daily-panel.zh-CN.md) | English

# Daily report

> A generic daily report doc: how to collect the numbers, write the report, and keep it. The default is a local record — one file per day in your own data folder. Pushing to a panel is optional; if you run one, its address, tokens, and source ids are your own setup and don't belong in this repo.

## Steps

1. **Collect data.** Gather the day's verified numbers per source. Use only numbers checked today — a number that wasn't re-checked goes into the text with its basis stated, never passed off as today's number.
2. **Write the report.** Write one report per source (see "Report standards" below).
3. **Keep it locally.** Save the day's report in your own data folder, one file per day, named by date. That file is the record — nothing has to leave the machine.
4. **Optional: push to a panel.** If you run a panel, push each report there and read it back: check the title is today's real draft, not a sample, before calling the push done. A failed push gets fixed and re-pushed the same day (a same-day re-push overwrites). No panel, no push — the local file already counts as done.

## Report standards

- **Keep detailed reports short and sharp.** Lead with the key points, add your read on the numbers and a next step. Cut running commentary, repeats, and empty filler.
- **Grouped data goes in tables.** Account overviews, per-post data, per-day data, channel comparisons, metric comparisons — any set of numbers that belongs together is a Markdown table, never a plain-text list of numbers. Words carry only conclusions, reads on changes, and insight.
- **Every report carries its own insight and next step:** what the numbers mean, plus what to do next.
- **Sources that didn't update show their most recent old report.** Only mark a card with a yellow band saying "超过 24 小时未更新" (not updated for over 24 hours) when it really has gone over 24 hours without an update — and put the data date after the card name.
- **Publish-version metrics carry the most recent verified follower count**, with the verification date stated in the text. A delta goes in when it can be computed against the previous verified value; when it can't be computed, leave the delta out. With no verified value at all, don't write the item — never invent one.

## When

- **Morning, [your morning time]:** collect and write the first version.
- **Evening, [your evening time]:** the day's final complete version overwrites the morning one.

(Times are placeholders — set them to your own schedule.)
