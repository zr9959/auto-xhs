#!/usr/bin/env python3
"""Pre-comment check for Reddit: run through the module README's writing rules item by item.

Usage:
    python3 check_comment.py --text "comment text"
    python3 check_comment.py --file draft.txt
    python3 check_comment.py --kind dense --file draft.txt
    python3 check_comment.py --kind reply --text "short nested reply"

Kinds (length tiers from the README):
  main   main comment: 15-40 words. Under 15 WARN, over 40 WARN, over 60 FAIL.
  dense  detail-heavy answer: up to 60 words with no WARN, over 60 FAIL.
         Under 15 still WARN — a dense answer that short is not dense.
  reply  short nested reply: no floor. Over 40 WARN, over 60 FAIL.

Other checks (FAIL = hard rule, WARN = heads-up):
  FAIL  banned words (see BANNED below)
  FAIL  links in the comment
  FAIL  emoji in the comment

Whether a comment sounds like a person is a human read, not a script check.
English counts by word. Exit code: 1 if any FAIL, else 0.
"""

import argparse
import re
import sys

BANNED = [
    "delve", "moreover", "furthermore", "in conclusion",
    "it's worth noting", "sorta", "tbh", "ngl",
    "unpopular opinion", "probably just me but", "hard disagree",
]
EMOJI_RE = re.compile(
    "[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F000-\U0001F2FF]"
    "|[\u2600-\u27BF]"
)
LINK_RE = re.compile(r"https?://\S+|www\.\S+")


def report(results, status, name, detail):
    results.append(status)
    print(f"[{status}] {name}: {detail}")


def main():
    ap = argparse.ArgumentParser(description="Pre-comment check for Reddit")
    ap.add_argument("--text")
    ap.add_argument("--file")
    ap.add_argument("--kind", choices=["main", "dense", "reply"], default="main",
                    help="length tier: main 15-40 words, dense up to 60, "
                         "reply has no floor (default: main)")
    args = ap.parse_args()
    if bool(args.text) == bool(args.file):
        print("Pick one: --text for comment text, or --file for a draft file", file=sys.stderr)
        return 2
    text = args.text if args.text else open(args.file, encoding="utf-8").read()
    text = text.strip()
    if not text:
        print("Comment text is empty", file=sys.stderr)
        return 2
    results = []

    low = text.lower()
    found = [w for w in BANNED if re.search(r"\b" + re.escape(w) + r"\b", low)]
    if found:
        report(results, "FAIL", "Banned words", "Hit: " + ", ".join(found))
    else:
        report(results, "PASS", "Banned words", "No banned words hit")

    if LINK_RE.search(text):
        report(results, "FAIL", "Links", "Comment carries a link — drop it")
    else:
        report(results, "PASS", "Links", "No link in the comment")

    emoji = EMOJI_RE.findall(text)
    if emoji:
        report(results, "FAIL", "Emoji", f"{len(emoji)} emoji found — drop them")
    else:
        report(results, "PASS", "Emoji", "No emoji in the comment")

    count = len(text.split())
    if count > 60:
        report(results, "FAIL", "Word count",
               f"{count} words ({args.kind}), over the 60 cap — cut it down")
    elif args.kind == "dense":
        if count < 15:
            report(results, "WARN", "Word count",
                   f"{count} words (dense), under 15 — a dense answer needs "
                   "the detail, or use --kind main/reply")
        else:
            report(results, "PASS", "Word count",
                   f"{count} words (dense), inside the up-to-60 tier")
    elif count > 40:
        report(results, "WARN", "Word count",
               f"{count} words ({args.kind}), over 40 — most real comments "
               "stay under 40; use --kind dense only if the detail is needed")
    elif args.kind == "main" and count < 15:
        report(results, "WARN", "Word count",
               f"{count} words (main), under 15 — main comments run 15-40; "
               "short nested replies use --kind reply")
    else:
        report(results, "PASS", "Word count",
               f"{count} words ({args.kind}), inside the tier")

    return 1 if "FAIL" in results else 0


if __name__ == "__main__":
    sys.exit(main())
