#!/usr/bin/env python3
"""Official-account API calls: probe + create draft. Credentials come only from environment variables, never from files.

Usage:
    MP_APPID=xxx MP_SECRET=xxx python3 mp_api.py --action probe --dry-run
    MP_APPID=xxx MP_SECRET=xxx python3 mp_api.py --action probe
    MP_APPID=xxx MP_SECRET=xxx python3 mp_api.py --action draft-add \\
        --draft-json draft.json --dry-run
    MP_APPID=xxx MP_SECRET=xxx python3 mp_api.py --action draft-add \\
        --draft-json draft.json
    MP_APPID=xxx MP_SECRET=xxx python3 mp_api.py --action verify \\
        --media-id MEDIA_ID [--title "Title"] [--cover-url URL] \\
        [--sections N | --expected-images N]

verify reads the draft back with draft/batchget and checks the title, the body
picture count, and the first picture against --cover-url when given. The
expected picture count is never hard-coded: pass --sections N and the expected
count is N + 3 (1 banner + 1 picture per section + 1 QR code + 1 like banner),
or pass --expected-images N directly. With neither, verify only reports the
actual count and does not judge it. Before comparing, it normalizes
what the read-back rewrites: the first picture URL size suffix /0 -> /640,
body <img src> -> <img data-src>, and the scheme http -> https. draft-add runs
this check once by itself right after a successful save.

Two hard limits to know first (see the module README — read before running):
  1. The caller IP must be on the official-account backend allowlist, or the call fails with 40164 — confirm the egress IP first.
  2. Personal uncertified accounts cannot call publish or mass-send endpoints (48001); this script only probes and creates drafts,
     and final publishing happens manually in the web backend.
--dry-run only prints which endpoint it would call and which fields it carries — no requests sent, no credentials printed.
"""

import argparse
import json
import os
import re
import sys
import urllib.request
import urllib.error

BASE = "https://api.weixin.qq.com"


def fail(msg, code=2):
    print(msg, file=sys.stderr)
    return code


def api_get(path, params):
    qs = "&".join(f"{k}={v}" for k, v in params.items())
    try:
        with urllib.request.urlopen(f"{BASE}{path}?{qs}", timeout=30) as r:
            return json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return {"errcode": e.code, "errmsg": f"HTTP {e.code}"}


def api_post(path, params, payload):
    qs = "&".join(f"{k}={v}" for k, v in params.items())
    req = urllib.request.Request(
        f"{BASE}{path}?{qs}",
        data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        headers={"Content-Type": "application/json"}, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return {"errcode": e.code, "errmsg": f"HTTP {e.code}"}


def explain(res):
    code = res.get("errcode", 0)
    if code == 0:
        return None
    if code == 40164:
        return "40164: the calling address is not on the IP allowlist — confirm the egress IP first, then change the allowlist; don't suspect the credentials first."
    if code == 48001:
        return "48001: endpoint unauthorized. Personal uncertified accounts get this answer for publish, mass-send, menu, and tag endpoints — switch to manual final publish."
    if code in (40001, 42001):
        return "Token invalid or expired: check whether the credential file exists and the permissions are right."
    if code == 45004:
        return "45004: summary too long — cut the summary short and save again."
    return f"API returned errcode={code} errmsg={res.get('errmsg')}"


def normalize_url(url):
    """Undo what the read-back rewrites, so the compare does not cry false:
    scheme http -> https, first-picture size suffix /0 -> /640."""
    if not url:
        return ""
    u = url.strip()
    if u.startswith("http://"):
        u = "https://" + u[len("http://"):]
    if u.endswith("/0"):
        u = u[:-2] + "/640"
    return u


def first_img_src(html_text):
    """First <img> tag's source. The read-back rewrites <img src> to <img data-src>,
    so take data-src when it is there, else src."""
    m = re.search(r"<img\b[^>]*>", html_text or "")
    if not m:
        return ""
    tag = m.group(0)
    m2 = re.search(r'data-src="([^"]+)"', tag) or re.search(r"src=\"([^\"]+)\"", tag)
    return m2.group(1) if m2 else ""


def verify_draft(token, media_id, title=None, cover_url=None, expected_images=None):
    """Read the draft back with draft/batchget and check it. Returns 0 when every
    check that could run passed, 1 when a check failed, 2 on API error."""
    res = api_post("/cgi-bin/draft/batchget", {"access_token": token},
                   {"offset": 0, "count": 20})
    hint = explain(res)
    if hint:
        print("Read-back failed: " + hint, file=sys.stderr)
        return 2
    items = res.get("item", [])
    item = next((it for it in items if it.get("media_id") == media_id), None)
    if item is None:
        print(f"Read-back: draft {media_id} not found in the first {len(items)} drafts "
              "(it may sit past offset 20 — re-run with a bigger window)")
        return 1
    # news_item sits inside content, not at the top level of the item.
    news = (item.get("content") or {}).get("news_item", [])
    if not news:
        print("Read-back: no news_item in the draft — nothing to check")
        return 1
    art = news[0]
    problems = []
    got_title = art.get("title", "")
    if title is not None:
        if got_title == title:
            print(f"Read-back: title matches ({got_title!r})")
        else:
            print(f"Read-back: title MISMATCH — draft says {got_title!r}, expected {title!r}")
            problems.append("title")
    body = art.get("content", "")
    img_count = len(re.findall(r"<img\b", body))
    if expected_images is None:
        print(f"Read-back: body picture count is {img_count} "
              "(no --sections/--expected-images given, not judged; "
              "expected count = sections + 3)")
    elif img_count == expected_images:
        print(f"Read-back: body picture count is {img_count}, as expected "
              f"({expected_images} = sections + 3: banner + section pictures + QR code + like banner)")
    else:
        print(f"Read-back: body picture count is {img_count}, expected {expected_images}")
        problems.append("picture count")
    first = normalize_url(first_img_src(body))
    if cover_url:
        if first and first == normalize_url(cover_url):
            print("Read-back: first picture matches the set header banner (after normalizing)")
        else:
            print(f"Read-back: first picture MISMATCH — read-back {first!r}, expected {normalize_url(cover_url)!r}")
            problems.append("first picture")
    elif first:
        print(f"Read-back: first picture (normalized) {first} — compare it with the set header banner by eye")
    else:
        print("Read-back: no picture found in the body")
        problems.append("first picture")
    if problems:
        print("Read-back: FAILED on: " + ", ".join(problems))
        return 1
    print("Read-back: all checks passed")
    return 0


def main():
    ap = argparse.ArgumentParser(description="Official-account API: probe + create draft + verify draft")
    ap.add_argument("--action", choices=["probe", "draft-add", "verify"], required=True)
    ap.add_argument("--draft-json")
    ap.add_argument("--media-id")
    ap.add_argument("--title")
    ap.add_argument("--cover-url")
    ap.add_argument("--sections", type=int,
                    help="body section count; expected pictures = sections + 3")
    ap.add_argument("--expected-images", type=int,
                    help="expected body picture count, given directly")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    appid = os.environ.get("MP_APPID", "")
    secret = os.environ.get("MP_SECRET", "")
    if not appid or not secret:
        return fail("No credentials given: set the MP_APPID and MP_SECRET environment variables first (never in any repo file)")
    if args.action == "draft-add" and not args.draft_json:
        return fail("draft-add needs --draft-json with the package build_draft.py generated")
    if args.action == "verify" and not args.media_id:
        return fail("verify needs --media-id of the draft to read back")
    if args.sections is not None and args.sections <= 0:
        return fail("--sections must be a positive number")
    if args.expected_images is not None and args.expected_images <= 0:
        return fail("--expected-images must be a positive number")
    if (args.sections is not None and args.expected_images is not None
            and args.sections + 3 != args.expected_images):
        return fail(f"--sections {args.sections} expects {args.sections + 3} pictures, "
                    f"but --expected-images says {args.expected_images} — pass only one")
    expected_images = args.expected_images
    if expected_images is None and args.sections is not None:
        expected_images = args.sections + 3

    if args.dry_run:
        print(f"[dry run] First call: GET /cgi-bin/token (token exchange, showing only the first 4 chars of appid, masked: {appid[:4]}****)")
        if args.action == "probe":
            print("[dry run] Then: GET /cgi-bin/draft/count (read draft count)")
            print("[dry run] Then: GET /cgi-bin/material/get_materialcount (read material count)")
        elif args.action == "verify":
            exp = f"expected {expected_images} pictures" if expected_images else "report picture count only"
            print(f"[dry run] Then: POST /cgi-bin/draft/batchget (read back draft {args.media_id}, check title, picture count ({exp}), first picture)")
        else:
            payload = json.loads(open(args.draft_json, encoding="utf-8").read())
            titles = [a.get("title", "") for a in payload.get("articles", [])]
            print(f"[dry run] Then: POST /cgi-bin/draft/add, {len(titles)} article{'s' if len(titles) != 1 else ''}: {titles}")
            print("[dry run] Then: POST /cgi-bin/draft/batchget (read the new draft back once and check it)")
        print("[dry run] No requests sent. Drop --dry-run to really call.")
        return 0

    token_res = api_get("/cgi-bin/token", {
        "grant_type": "client_credential", "appid": appid, "secret": secret})
    hint = explain(token_res)
    if hint or "access_token" not in token_res:
        return fail("Token exchange failed: " + (hint or str(token_res)))
    token = token_res["access_token"]
    print("Token exchanged (value not printed).")

    if args.action == "probe":
        res = api_get("/cgi-bin/draft/count", {"access_token": token})
        hint = explain(res)
        if hint:
            return fail("Probe failed: " + hint)
        draft_count = res.get("total_count")
        res = api_get("/cgi-bin/material/get_materialcount", {"access_token": token})
        hint = explain(res)
        if hint:
            return fail("Probe failed on material count: " + hint)
        print(f"Probe passed: draft count {draft_count}, material count "
              f"images {res.get('image_count')}, voice {res.get('voice_count')}, "
              f"video {res.get('video_count')}, news {res.get('news_count')}")
        return 0

    if args.action == "verify":
        return verify_draft(token, args.media_id, title=args.title, cover_url=args.cover_url,
                            expected_images=expected_images)

    payload = json.loads(open(args.draft_json, encoding="utf-8").read())
    res = api_post("/cgi-bin/draft/add", {"access_token": token}, payload)
    hint = explain(res)
    if hint:
        return fail("Draft creation failed: " + hint)
    media_id = res.get("media_id")
    print(f"Draft created: media_id {media_id}")
    titles = [a.get("title", "") for a in payload.get("articles", [])]
    print("Reading the new draft back once to check it...")
    rc = verify_draft(token, media_id, title=titles[0] if titles else None,
                      expected_images=expected_images)
    if rc != 0:
        print("Warning: the draft was created, but the read-back check did not pass "
              "(see above) — the draft itself is still in the draft box", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
