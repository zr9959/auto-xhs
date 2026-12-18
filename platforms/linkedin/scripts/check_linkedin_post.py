#!/usr/bin/env python3
"""Pre-post check for LinkedIn: run through the module README's writing rules item by item.

Usage:
    python3 check_linkedin_post.py --text "post text"
    python3 check_linkedin_post.py --file draft.txt
    python3 check_linkedin_post.py --carousel --file caption.txt
    python3 check_linkedin_post.py --allow-link --file draft.txt

Checks (FAIL = hard rule, WARN = heads-up):
  FAIL  length over 1,300 characters (800-1,300 sweet spot);
        with --carousel the cap is 1,800 (caption sweet spot 1,300-1,800)
  WARN  length under 800 characters (short posts can go out, but miss the sweet spot)
  FAIL  more than 2 hashtags (standard 0-2)
  WARN  more than 3 emoji (standard 0-3)
  FAIL  banned words (see BANNED below)
  WARN  links in the post body (keep links out of the body; --allow-link
        turns this into a PASS when a link is a deliberate choice)
  WARN  no question at the end (end with one specific question)
  WARN  first line over 160 characters (the first two lines carry the hook)

Exit code: 1 if any FAIL, else 0.
"""

import argparse
import re
import sys

BANNED = [
    "delve", "moreover", "furthermore", "in conclusion",
    "it's worth noting", "it is worth noting",
    "seamless", "comprehensive", "leverage",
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
    ap = argparse.ArgumentParser(description="Pre-post check for LinkedIn")
    ap.add_argument("--text")
    ap.add_argument("--file")
    ap.add_argument("--carousel", action="store_true",
                    help="carousel caption: length cap 1,800 instead of 1,300")
    ap.add_argument("--allow-link", action="store_true",
                    help="a link in the body is deliberate; do not warn")
    args = ap.parse_args()
    if bool(args.text) == bool(args.file):
        print("Pick one: --text for post text, or --file for a draft file", file=sys.stderr)
        return 2
    text = args.text if args.text else open(args.file, encoding="utf-8").read()
    text = text.strip()
    if not text:
        print("Post text is empty", file=sys.stderr)
        return 2
    results = []

    cap = 1800 if args.carousel else 1300
    sweet = "1,300-1,800" if args.carousel else "800-1,300"
    length = len(text)
    if length > cap:
        report(results, "FAIL", "Length",
               f"{length} characters, over the {cap:,} cap — cut it down")
    elif length < 800:
        report(results, "WARN", "Length",
               f"{length} characters, under the {sweet} sweet spot — short posts can go out")
    else:
        report(results, "PASS", "Length",
               f"{length} characters, inside the {sweet} sweet spot")

    tags = re.findall(r"#\w+", text)
    if len(tags) > 2:
        report(results, "FAIL", "Hashtags",
               f"{len(tags)} hashtags, over the 0-2 standard — drop some")
    else:
        report(results, "PASS", "Hashtags",
               f"{len(tags)} hashtags, inside the 0-2 standard")

    emoji = EMOJI_RE.findall(text)
    if len(emoji) > 3:
        report(results, "WARN", "Emoji", f"{len(emoji)} emoji, over the 0-3 standard")
    else:
        report(results, "PASS", "Emoji", f"{len(emoji)} emoji, inside the 0-3 standard")

    low = text.lower()
    found = [w for w in BANNED if re.search(r"\b" + re.escape(w) + r"\b", low)]
    if found:
        report(results, "FAIL", "Banned words", "Hit: " + ", ".join(found))
    else:
        report(results, "PASS", "Banned words", "No banned words hit")

    if LINK_RE.search(text):
        if args.allow_link:
            report(results, "PASS", "Links",
                   "Link in the body, allowed on purpose (--allow-link)")
        else:
            report(results, "WARN", "Links",
                   "Link in the post body — keep links out of the body, "
                   "they cost reach. Only keep it if it is deliberate, "
                   "then re-run with --allow-link")
    else:
        report(results, "PASS", "Links", "No link in the post body")

    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    last = lines[-1] if lines else ""
    if last.endswith("?"):
        report(results, "PASS", "Ending question",
               "Ends with a question — check it is one specific question")
    else:
        report(results, "WARN", "Ending question",
               "No question at the end — end with one specific question")

    first = lines[0] if lines else ""
    if len(first) > 160:
        report(results, "WARN", "Opening",
               f"First line is {len(first)} characters — the first two lines "
               "carry the hook, keep them short and concrete")
    else:
        report(results, "PASS", "Opening",
               "First line is short — check it carries a number, a scene, "
               "or an arguable claim (a human call, not checked here)")

    return 1 if "FAIL" in results else 0


if __name__ == "__main__":
    sys.exit(main())
