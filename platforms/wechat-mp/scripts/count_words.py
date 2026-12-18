#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Word-count check for one marked plain-text draft.

One word-count rule only: body = opening + sections (subheading lines
included) + closing line, characters with spaces removed. Captions, sources,
and the end summary table do not count. Record that one number only.

The draft is one marked plain-text file. Fixed markers:
    == 开头 ==        opening
    == 第X节 ==       section X (3-5 sections, not a fixed count)
    == 结论 ==        closing line
    == 三分钟看懂 ==   end summary table (not counted)
    == 来源 ==        sources (not counted)
    == 图注 ==        captions (not counted)
Optional header lines "标题：..." and "摘要：..." are measured too when present.

Also flags stock phrases and set-phrase subheadings, and lists every 最 / 第一
with context so a person can judge whether it is an ad superlative or plain
everyday wording. The machine only flags candidates; a person decides.

Usage: python3 count_words.py <draft.txt>
"""
import re
import sys

SECTION_RE = re.compile(r"^== (第.+节) ==$", re.M)
MARKER_RE = re.compile(r"^== .+ ==$", re.M)


def nospace(s):
    return len(re.sub(r"\s", "", s))


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 count_words.py <draft.txt>", file=sys.stderr)
        return 2
    t = open(sys.argv[1], encoding="utf-8").read()
    if "== 开头 ==" not in t:
        print("No '== 开头 ==' marker found — this script expects the marked "
              "plain-text format described at the top of the file.", file=sys.stderr)
        return 2
    # Body runs from the opening marker to the first non-counted part.
    body = t.split("== 开头 ==", 1)[1]
    for stop in ("== 三分钟看懂 ==", "== 来源 ==", "== 图注 =="):
        if stop in body:
            body = body.split(stop, 1)[0]
            break
    print("body chars (no spaces):", nospace(MARKER_RE.sub("", body)))
    parts = ["开头"] + SECTION_RE.findall(t) + ["结论"]
    for part in parts:
        marker = "== " + part + " =="
        if marker not in t:
            continue
        seg = t.split(marker, 1)[1].split("==", 1)[0]
        print(part, nospace(seg))
    if "标题：" in t:
        title = t.split("标题：", 1)[1].split("\n", 1)[0].strip()
        print("title chars:", len(title), title)
    if "摘要：" in t:
        digest = t.split("摘要：", 1)[1].split("\n", 1)[0].strip()
        print("digest chars:", len(digest))
    # Marker lines are format, not body text — keep them out of the checks
    # below, or every 第一节 marker would flag itself.
    plain = MARKER_RE.sub("", t)
    print("banned-phrase check:",
          [w for w in ["先说结论", "一次讲清", "值得注意的是", "这意味着"] if w in plain])
    print("formatted-subtitle check:",
          [w for w in ["发生了什么", "它是个什么东西", "怎么工作", "怎么看",
                       "为什么值得关注"] if w in plain])
    print("most-check:",
          [(m.start(), plain[max(0, m.start() - 6):m.start() + 6])
           for m in re.finditer("最", plain)])
    print("first-check:",
          [(m.start(), plain[max(0, m.start() - 6):m.start() + 6])
           for m in re.finditer("第一", plain)])
    return 0


if __name__ == "__main__":
    sys.exit(main())
