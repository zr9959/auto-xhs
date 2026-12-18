#!/usr/bin/env python3
"""Machine acceptance for the finished video — read-only, it never edits.

Usage: python3 core/validate.py <day's material folder path>

Thresholds come from the repo-root config.yaml (one level above core).
Only the simple "section: key: value" form is recognized — no extra libraries needed.
Without a config.yaml, the script's built-in recommended defaults apply, and the first output line says so.
A "." path is refused (exit 2): a bare "." makes folder-date parsing unreliable.

Checks (32 items; output is English, machine-readable field names stay in Chinese
so they match post.md exactly):
  1. Voiceover character count in scripts.txt (key prefix stripped, whitespace removed;
     no word-count cap — length follows the content, measured time wins)
  2. post.md structure (3 title versions, final title, body, topics, first comment, material list);
     the final title must actually extract to non-empty text
  3. Finished-video specs: 1080x1920, H.264, 60-156 seconds at normal speed (over 156s FAIL);
     a landscape finished video is a widescreen exception — no 1080x1920 FAIL, check the
     widescreen specs by hand instead
  4. silencedetect (-45dB/1.5s): any silence segment >2s is FAIL; a <=2s natural pause touching
     the head or tail is only noted, not failed; a trailing unclosed segment is closed with the
     total duration and judged the same way; no audio stream is FAIL (a silent finished video
     used to pass by mistake)
  5. Cover image exists and is 1080x1440
  6. Issue number: the post.md machine line "期号：N" is the only evidence; a "第 N 期" in
     prose is only printed as a hint, never used as proof; the ledger's main-table rows are
     counted only up to the first "## " section (supplement rows below it do not count);
     same-day second episodes match by exact final-title equality (substring matching is retired)
  7. Blank/frozen frames (WARN only): freezedetect for >=1s stills, then one frame per second
     scored by pixel standard deviation for near-blank runs >=2s
  8. Bitrate note (WARN only): video stream bitrate printed every run, <700 kb/s warns
  9. Final-title weighted length (WARN only): Chinese/full-width punctuation 1, ASCII
     letters/digits/half-width symbols 0.5, emoji 1; weighted >20 warns
 10. Body text <=1000 chars (WARN only)
 11. Topic count 3-5 (WARN only)
 12. Single subtitle <=38 chars (WARN only): scripts.txt split on punctuation, line by line
 13. Voice fingerprint: the narration source file is checked — wav in the current standard
     (24kHz mono PCM) passes; mp3 bitrates matching the retired-engine fingerprint bands
     configured under tts.retired_mp3_bands fail from tts.retired_voice_from on; no voice
     names are written here, the configured pipeline is the standard. The narration bitrate
     note rides along here (WARN only, never fails): the narration file's bitrate against
     the expected value in config
 14. Title emotion carrier: post.md must carry a machine line "情绪承载字：「…」" quoting
     >=2 chars that appear character for character in the final title; missing / not in
     the title fails from 2026-10-18 on, warns before that
 15. Opening line must read the full title: the first scripts.txt segment starts with the
     fixed opening line and reads the final title in full; missing / incomplete fails
     from 2026-10-18 on, warns before that
 16. Emotion position is free: the carrier phrase may sit anywhere in the title — front,
     middle, or end. Only its start position (weighted char) and the title length are
     recorded in the PASS line; position is never failed on
 17. Emotion relevance: post.md must carry a machine line "情绪关联：「<concrete fact> →
     <punchy phrase>」" and the right-side phrase must appear character for character in
     the final title; missing / badly formed / not in the title fails from 2026-10-23 on
 18. Title format: the 3 candidate versions must use 3 different formats; post.md must carry
     a machine line "标题格式：「…」"; the settled format must differ from the previous
     episode's; fails from 2026-10-31 on (candidates under 3 versions fail the same way)
 19. Title emotion direction (WARN only, never FAIL): no emotion word pool — wording is
     free, positive first, negative sparingly. A title holding a negative emotion word
     only warns, so a person can confirm the content itself is a risk, a loss, or a trap
 20. Title cumulative variety: the same carrier phrase must not repeat within 2 weeks
     (ledger main-table dates; this episode's date back 14 days, today included);
     fails from 2026-11-07 on, warns before that
 21. Title anchor: the machine line "标题锚点" must be >=4 chars and appear character for
     character in the final title; fails from 2026-10-26 on
 22. Cover AI source: declaration plus source file, both required — post.md must declare
     "封面主视觉：AI生成" and the material folder must hold a recognizable AI source image;
     a filename merely containing the substring "ai" does not count; missing either side
     fails from 2026-10-21 on, warns before that
 23. Finished-video size, decimal MB: >100MB FAIL, 95-100MB WARN
 24. Encoding details (WARN only): H.264 High, yuv420p, video track timescale 600,
     AAC 48kHz, use_editlist 0, faststart; a value that cannot be read warns, never
     silently skips
 25. Compliance pre-screen (WARN only, never FAIL): the sensitive-words prompt list is
     scanned over publishable text only (final title / body / voiceover lines / topics /
     first comment, plus a cover-headline line when one is written down); hits are listed
     for a human to confirm — the final call is the manager's, checked again on the
     publish page
 26. Voiceover word-count consistency: post.md's declared voiceover word count (whitespace
     removed, punctuation kept) is compared with the measured scripts.txt count; a
     deviation over 2% is FAIL; no declaration line warns as "not declared"
 27. Ledger fragility (WARN only, never changes counts): a section heading inside the
     ledger's main table warns (counting may truncate); a title containing "|" warns
 28. Three title versions complete: counted only inside the "标题三版" section — ①②③
     must all three be there, otherwise WARN (counting the whole file never triggered,
     because body checklists use ①②③ too)
 29. Section extraction: exact "## <title>" match first, fallback matching only
     afterwards (parenthesized suffix stripped, or a title followed only by 清单/预案);
     any fallback use is named in the output
 30. No-date folders: the epoch checks and the issue check all warn and skip, never one
     FAIL and one WARN
 31. Machine blind spots (human-only, listed at the end, never changes the PASS/FAIL
     counts): subtitle burn-in position, per-segment audio-video sync, cover corner label
     and art style, motion density, category rotation, brand outro, the five human gates,
     each voice line at most 10 seconds, product pictures or real interfaces in at least
     2 segments, layout zone numbers, a hook in the title's first 10 characters,
     first-segment local bitrate, any silence of 1 second or more inside one segment,
     the audio track's content matching the final voiceover script (14 kinds in all)
 32. Title subject: post.md must carry a machine line "标题主体：「…」", >=2 chars and
     appearing character for character in the final title; fails from 2026-11-01 on

Exit code: 1 if any FAIL, 0 if everything is PASS/WARN, 2 if the folder cannot be checked.
All numbers follow the numbers table in core/CONSTITUTION.md — the two must agree.
"""

import datetime
import math
import re
import subprocess
import sys
from pathlib import Path
from zoneinfo import ZoneInfo

CST = ZoneInfo("Asia/Shanghai")

# Recommended defaults, matching the numbers table in the constitution page. Values in config win.
DEFAULTS = {
    "account.channel_name": "",
    "video.voiceover_target_seconds": "130-150",
    "video.voiceover_target_words": 750,
    "video.voiceover_words_per_second": 5.0,
    "video.voiceover_min_seconds": 100,
    "video.duration_min_seconds": 60,
    "video.duration_max_seconds": 156,
    "video.orientation": "portrait",
    "video.width": 1080,
    "video.height": 1920,
    "video.codec": "h264",
    "video.cover_width": 1080,
    "video.cover_height": 1440,
    "video.max_size_mb": 100,
    "audio.silence_threshold_db": -45,
    "audio.silence_window_seconds": 1.5,
    "audio.silence_max_gap_seconds": 2.0,
    "video.min_bitrate_kbps": 700,
    "video.blank_min_seconds": 2.0,
    "video.freeze_warn_seconds": 1.0,
    "video.subtitle_max_chars": 38,
    "content.title_max_chars": 20,
    "content.body_max_chars": 1000,
    "content.topics_min": 3,
    "content.topics_max": 5,
    "tts.expected_bitrate_kbps": 0,
    "tts.retired_voice_from": "2026-10-31",
    "tts.retired_mp3_bands": "40-56,56-72",
    "paths.ledger_file": "data/ledger.md",
    "publish.issue_required_from": "",
}

RESULTS = []
# section() fallback records: when an exact "## <title>" match fails and the fallback
# matcher is used instead, the "section -> actual heading" note is kept here for main().
SECTION_FALLBACKS = []


def report(status, name, detail):
    RESULTS.append((status, name, detail))
    print(f"[{status}] {name}: {detail}")


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, timeout=600)


# ---------- read config ----------
def parse_scalar(val):
    # Strip trailing comments, one character at a time: a # inside quotes is not a comment.
    # An earlier shortcut skipped cutting any line starting with a quote, so `"path" # comment`
    # kept the comment as part of the value and broke the path — fixed here.
    out = []
    quote = ""
    for ch in val:
        if quote:
            out.append(ch)
            if ch == quote:
                quote = ""
        elif ch in "\"'":
            quote = ch
            out.append(ch)
        elif ch == "#":
            break
        else:
            out.append(ch)
    val = "".join(out).strip()
    if len(val) >= 2 and val[0] == val[-1] and val[0] in "\"'":
        return val[1:-1]
    low = val.lower()
    if low in ("true", "false"):
        return low == "true"
    try:
        return int(val)
    except ValueError:
        pass
    try:
        return float(val)
    except ValueError:
        return val


def parse_simple_yaml(text):
    # Only enough to read this config's indented section structure; lists and other complex forms are not recognized.
    root = {}
    stack = [(-1, root)]
    for raw in text.splitlines():
        stripped = raw.strip()
        if not stripped or stripped.startswith("#") or ":" not in stripped:
            continue
        indent = len(raw) - len(raw.lstrip(" "))
        key, _, val = stripped.partition(":")
        key = key.strip().strip("\"'")
        val = val.strip()
        while stack and indent <= stack[-1][0]:
            stack.pop()
        parent = stack[-1][1]
        if val == "":
            node = {}
            parent[key] = node
            stack.append((indent, node))
        else:
            parent[key] = parse_scalar(val)
    return root


def load_settings():
    repo_root = Path(__file__).resolve().parent.parent
    cfg_file = repo_root / "config.yaml"
    settings = dict(DEFAULTS)
    if not cfg_file.exists():
        return settings, repo_root, False
    parsed = parse_simple_yaml(cfg_file.read_text(encoding="utf-8"))

    def walk(node, prefix):
        for k, v in node.items():
            dotted = f"{prefix}.{k}" if prefix else k
            if isinstance(v, dict):
                walk(v, dotted)
            elif dotted in settings:
                settings[dotted] = v

    walk(parsed, "")
    # The ledger path may be written as ledger or ledger_file — accept both.
    ledger_alt = parsed.get("paths", {})
    if isinstance(ledger_alt, dict) and "ledger" in ledger_alt:
        settings["paths.ledger_file"] = ledger_alt["ledger"]
    return settings, repo_root, True


CFG, REPO_ROOT, CFG_FOUND = load_settings()


def num(key):
    return float(CFG[key])


def _ledger_path():
    # The ledger lives in the operator's own data dir (config paths.ledger_file,
    # relative to the repo root); never a hard-coded absolute path.
    p = Path(str(CFG["paths.ledger_file"])).expanduser()
    return p if p.is_absolute() else REPO_ROOT / p


# ---------- pick a file by its canonical name ----------
def pick_named_file(folder, exact_names, glob_patterns):
    """Lookup order: exact canonical name first, then the first glob hit.
    An old-named file (scripts-old.txt and the like) must never win over the canonical
    name by alphabetical order; when a glob guess is used the caller must name the
    actual file it measured. Returns (Path|None, was a glob guess)."""
    for n in exact_names:
        p = folder / n
        if p.exists():
            return p, False
    cands = []
    for pat in glob_patterns:
        cands += sorted(folder.glob(pat))
    seen, uniq = set(), []
    for p in cands:
        if p.name not in seen:
            seen.add(p.name)
            uniq.append(p)
    if uniq:
        return uniq[0], True
    return None, False


def scripts_file(folder):
    return pick_named_file(folder, ["scripts.txt"],
                           ["scripts*.txt", "script*.txt"])


# ---------- 1. voiceover character count ----------
def check_scripts(folder):
    name = "Voiceover chars"
    f, guessed = scripts_file(folder)
    if f is None:
        report("FAIL", name, "scripts.txt not found")
        return
    total = 0
    segs = 0
    for line in f.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        # One segment per line: the part before | is the segment name, the rest is the voiceover text.
        text = line.split("|", 1)[1] if "|" in line else line
        total += len(re.sub(r"\s", "", text))
        segs += 1
    ok = total > 0
    note = f" (non-canonical name, glob picked {f.name} — named here)" if guessed else ""
    report("PASS" if ok else "FAIL", name,
           f"{f.name}: {segs} segments, {total} chars total (no word-count cap; "
           f"voiceover target {CFG['video.voiceover_target_seconds']}s, about "
           f"{CFG['video.voiceover_target_words']} words, measured time wins){note}")


# ---------- 2. post.md structure ----------
def _heading_matches(heading, title):
    """Fallback heading test: strip a parenthesized suffix first ("正文（精简版…）" -> "正文"),
    then accept an exact match, or the title followed only by 清单/预案/留证
    ("话题清单", "第一条评论预案"). A bare "标题" never matches "标题三版"."""
    h = re.sub(r"[（(].*[）)]\s*$", "", heading.strip()).strip()
    if h == title:
        return True
    return h.startswith(title) and h[len(title):] in ("清单", "预案", "留证")


def section(text, *titles):
    """Return the body of a ## section, or None.
    Exact match on "## <title>" first; only if that finds nothing, fall back to the
    matcher above — and record the fallback so main() names it in the output."""
    lines = text.splitlines()
    # First pass: exact match.
    out, capture = [], False
    for ln in lines:
        if ln.startswith("## "):
            capture = ln[3:].strip() in titles
            continue
        if capture:
            out.append(ln)
    body = "\n".join(out).strip()
    if body:
        return body
    # Second pass: fallback match, recorded.
    out, capture = [], False
    matched_heading = ""
    for ln in lines:
        if ln.startswith("## "):
            capture = any(_heading_matches(ln[3:].strip(), t) for t in titles)
            if capture and not matched_heading:
                matched_heading = ln.strip()
            continue
        if capture:
            out.append(ln)
    body = "\n".join(out).strip()
    if body and matched_heading:
        note = f"{'/'.join(titles)}->{matched_heading} (fallback match)"
        if note not in SECTION_FALLBACKS:
            SECTION_FALLBACKS.append(note)
    return body if body else None


def check_postmd(folder):
    name = "post.md structure"
    f = folder / "post.md"
    if not f.exists():
        report("FAIL", name, "post.md not found")
        return None
    text = f.read_text(encoding="utf-8")
    missing = []
    # Three title versions: count ①②③ only inside the "标题三版" section — counting the
    # whole file never triggered, because body checklists use ①②③ too. Not complete only
    # warns here (it is not a FAIL missing item); completeness has its own check below.
    cand_body = section(text, "标题三版", "三版标题", "候选留证", "候选") or ""
    has_three = all(c in cand_body for c in "①②③")
    if not has_three:
        report("WARN", "Three title versions",
               "The title-versions section needs ①②③ all three to count as complete; "
               "as it stands some are missing — the manager checks by hand")
    if not (re.search(r"标题三版|三版标题", text) or has_three):
        missing.append("3 title versions")
    # The final title must actually extract to non-empty text; a title line with an empty
    # section no longer counts as present.
    if extract_final_title(text) is None:
        missing.append("final title section (empty or title not extractable)")
    if section(text, "正文") is None:
        missing.append("body section")
    if section(text, "话题") is None:
        missing.append("topics section")
    if section(text, "置顶评论", "第一条评论", "首评") is None:
        missing.append("pinned comment section")
    if "素材清单" not in text:
        missing.append("material list")
    if missing:
        report("FAIL", name, "Missing: " + ", ".join(missing))
    else:
        report("PASS", name, "3 title versions / final title / body / topics / pinned comment / material list all present")
    return text


# ---------- pick the finished video ----------
DISCARD_HINTS = ("作废", "移存", "旧版", "废片", "弃用", "superseded")


def pick_video(folder, post_text):
    """Pick order:
    1) the mp4 named on a "最终文件：" line in the docs (most authoritative);
    2) an mp4 on a line mentioning 最终/成片/路径;
    3) any other mp4 mentioned in the docs;
    4) the largest mp4 in the folder root (excluding sample/preview).
    Lines carrying a discard hint are skipped at every tier.
    Returns (Path|None, tier); tier >=3 with several mp4s in the root earns a WARN
    from check_video naming the candidates."""
    texts = []
    acc = folder / "验收.md"
    if acc.exists():
        texts.append(acc.read_text(encoding="utf-8"))
    if post_text:
        texts.append(post_text)
    lines = [ln for t in texts for ln in t.splitlines()]
    # Match by the mp4 filename as it literally appears in the line — a [\w.-]+ regex
    # cannot match Chinese or space-containing filenames.
    _root_mp4_names = sorted(p.name for p in folder.glob("*.mp4"))

    def first_mp4(ln):
        hits = [(ln.find(nm), nm) for nm in _root_mp4_names if nm in ln]
        if not hits:
            return None
        hits.sort()
        return folder / hits[0][1]

    for ln in lines:
        if any(h in ln for h in DISCARD_HINTS):
            continue
        if re.search(r"最终文件\s*[:：]", ln):
            p = first_mp4(ln)
            if p:
                return p, 1
    for ln in lines:
        if any(h in ln for h in DISCARD_HINTS):
            continue
        if any(k in ln for k in ("最终", "成片", "路径")):
            p = first_mp4(ln)
            if p:
                return p, 2
    for ln in lines:
        if any(h in ln for h in DISCARD_HINTS):
            continue
        p = first_mp4(ln)
        if p:
            return p, 3
    mp4s = [p for p in folder.glob("*.mp4")
            if "sample" not in p.name.lower() and "preview" not in p.name.lower()]
    if not mp4s:
        return None, 0
    return max(mp4s, key=lambda p: p.stat().st_size), 4


def root_mp4s(folder):
    return sorted(p.name for p in folder.glob("*.mp4"))

# ---------- 3. finished video specs ----------
def check_video(folder, post_text):
    name = "Video specs"
    v, tier = pick_video(folder, post_text)
    if v is None:
        report("FAIL", name, "No finished mp4 in the material folder")
        return None
    all_mp4 = root_mp4s(folder)
    if tier >= 3 and len(all_mp4) > 1:
        report("WARN", "Video pick note",
               f"No \"最终文件：\" line in the docs; the folder root holds {len(all_mp4)} mp4s "
               f"({', '.join(all_mp4)}), picked {v.name} by rule — move superseded cuts out "
               "of the root so the wrong file is never checked")
    r = run(["ffprobe", "-v", "error", "-select_streams", "v:0",
             "-show_entries", "stream=codec_name,width,height",
             "-show_entries", "format=duration", "-of", "csv=p=0", str(v)])
    parts = [x.strip() for x in r.stdout.replace("\n", ",").split(",") if x.strip()]
    codec = parts[0] if len(parts) > 0 else "?"
    w = parts[1] if len(parts) > 1 else "?"
    h = parts[2] if len(parts) > 2 else "?"
    try:
        dur = float(parts[3]) if len(parts) > 3 else -1
    except ValueError:
        # ffprobe returning N/A used to crash here with ValueError.
        dur = -1
    want_codec = str(CFG["video.codec"]).lower()
    d_lo, d_hi = num("video.duration_min_seconds"), num("video.duration_max_seconds")
    problems = []
    if codec.lower() != want_codec:
        problems.append(f"codec {codec}!={want_codec}")
    wide_note = ""
    if (w, h) != ("1080", "1920"):
        if w.isdigit() and h.isdigit() and int(w) > int(h):
            # Widescreen exception: a landscape finished video is not judged against
            # 1080x1920 — its specs are checked by hand instead. No landscape size
            # thresholds are invented here, only the portrait-size item is waived.
            wide_note = f"; landscape (widescreen exception): {w}x{h}, not judged against 1080x1920 — check the landscape specs by hand"
        else:
            problems.append(f"resolution {w}x{h}!=1080x1920")
    if dur < 0:
        problems.append("duration unreadable (ffprobe returned no valid duration), cannot judge "
                        f"{d_lo:.0f}-{d_hi:.0f}s")
    elif dur < d_lo:
        problems.append(f"duration {dur:.1f}s below the {d_lo:.0f}s floor")
    elif dur > d_hi:
        problems.append(f"duration {dur:.1f}s over the {d_hi:.0f}s cap (at 1.3x playback that is over 120s)")
    # Finished-video size, decimal MB: >100MB fails here, 95-100MB warns on its own line.
    size_mb = v.stat().st_size / 1e6
    if size_mb > 100:
        problems.append(f"file {size_mb:.1f}MB over the 100MB cap")
    elif size_mb >= 95:
        report("WARN", "Video size",
               f"{v.name} {size_mb:.1f}MB, close to the 100MB cap — confirm by hand whether this is the final cut")
    mtime = datetime.datetime.fromtimestamp(
        st_mtime(v), CST).strftime("%Y-%m-%d %H:%M") + " CST"
    dur_txt = f"{dur:.1f}s" if dur >= 0 else "unknown"
    detail = (f"{v.name} ({size_mb:.1f}MB, modified {mtime}): {codec} {w}x{h}, {dur_txt} "
              f"(standard 1080x1920/{want_codec}/{d_lo:.0f}-{d_hi:.0f}s at normal speed, <=100MB)"
              f"{wide_note}")
    report("FAIL" if problems else "PASS", name,
           detail + ("; problems: " + "; ".join(problems) if problems else ""))
    # Orientation must also match the dimensions: landscape means width greater than height;
    # portrait means height greater than or equal to width. A mismatch usually means the
    # dimensions weren't updated when the orientation changed — warn only, since the item
    # above already checks dimensions against the standard.
    ori = str(CFG["video.orientation"]).lower()
    want_w, want_h = int(num("video.width")), int(num("video.height"))
    if ori == "landscape" and not want_w > want_h:
        report("WARN", "Orientation",
               f"Orientation is landscape, but dimensions are {want_w}x{want_h}; "
               "landscape needs width greater than height. Set width to 1920 and height to 1080.")
    elif ori == "portrait" and not want_h >= want_w:
        report("WARN", "Orientation",
               f"Orientation is portrait, but dimensions are {want_w}x{want_h}; "
               "portrait needs height greater than or equal to width. Set width to 1080 and height to 1920.")
    check_video_encoding(v)
    return v


def st_mtime(p):
    return p.stat().st_mtime


def _faststart_order(video):
    """Scan the top-level boxes at the head of the file; return 'moov-first' (passes),
    'mdat-first' (faststart missing), or None (cannot tell). Only box headers are read,
    never the media data."""
    try:
        with open(video, "rb") as fh:
            seen = []
            while len(seen) < 2:
                head = fh.read(8)
                if len(head) < 8:
                    break
                size = int.from_bytes(head[:4], "big")
                typ = head[4:8].decode("ascii", "ignore")
                if size == 1:
                    ext = fh.read(8)
                    if len(ext) < 8:
                        break
                    size = int.from_bytes(ext, "big")
                    hdr = 16
                elif size == 0:
                    break  # box runs to end of file, nothing further to scan
                else:
                    hdr = 8
                if typ in ("moov", "mdat") and typ not in seen:
                    seen.append(typ)
                    if len(seen) == 2:
                        break
                if size < hdr:
                    break
                fh.seek(size - hdr, 1)
    except OSError:
        return None
    if "moov" in seen and "mdat" in seen:
        return "moov-first" if seen[0] == "moov" else "mdat-first"
    return None


def _has_edit_list(video):
    """Whether moov holds an elst box (i.e. use_editlist != 0): walk the box tree,
    reading box headers only. Returns True/False; None when parsing fails.
    ffprobe does not expose the edit list directly, so the boxes must be scanned."""
    containers = {"moov", "trak", "edts", "mdia", "minf", "stbl", "dinf"}
    try:
        size_total = video.stat().st_size
        with open(video, "rb") as fh:
            def walk(start, end):
                fh.seek(start)
                off = start
                while off + 8 <= end:
                    head = fh.read(8)
                    if len(head) < 8:
                        return None
                    size = int.from_bytes(head[:4], "big")
                    typ = head[4:8].decode("ascii", "ignore")
                    hdr = 8
                    if size == 1:
                        ext = fh.read(8)
                        if len(ext) < 8:
                            return None
                        size = int.from_bytes(ext, "big")
                        hdr = 16
                    elif size == 0:
                        size = end - off
                    if size < hdr or off + size > end:
                        return None
                    if typ == "elst":
                        return True
                    if typ in containers or typ == "meta":
                        # A meta box has 4 version/flags bytes after its header; its child
                        # boxes start after those.
                        child = off + hdr + (4 if typ == "meta" else 0)
                        r = walk(child, off + size)
                        if r is True:
                            return True
                        if r is None:
                            return None
                    off += size
                    fh.seek(off)
                return False
            return walk(0, size_total)
    except OSError:
        return None


def check_video_encoding(video):
    """Encoding details (WARN only, never FAIL): H.264 High, yuv420p, video timescale 600,
    AAC 48kHz audio, use_editlist 0, faststart. A value that cannot be read warns —
    it is never silently skipped."""
    name = "Encoding details"
    issues = []
    r = run(["ffprobe", "-v", "error", "-select_streams", "v:0",
             "-show_entries", "stream=profile,pix_fmt,time_base",
             "-of", "default=noprint_wrappers=1", str(video)])
    kv = dict(l.split("=", 1) for l in r.stdout.strip().splitlines() if "=" in l)
    profile, pix_fmt = kv.get("profile"), kv.get("pix_fmt")
    if profile is None or pix_fmt is None:
        issues.append("ffprobe cannot read profile/pix_fmt — check by hand")
    else:
        if profile != "High":
            issues.append(f"profile {profile}!=High")
        if pix_fmt != "yuv420p":
            issues.append(f"pix_fmt {pix_fmt}!=yuv420p")
    tb = kv.get("time_base")
    if tb is None:
        issues.append("ffprobe cannot read time_base, timescale cannot be checked — check by hand")
    else:
        try:
            _num, den = tb.split("/")
            if int(den) != 600:
                issues.append(f"video timescale {den}!=600 (time_base {tb})")
        except ValueError:
            issues.append(f"time_base {tb} gives no readable timescale — check by hand")
    ra = run(["ffprobe", "-v", "error", "-select_streams", "a:0",
              "-show_entries", "stream=codec_name,sample_rate",
              "-of", "default=noprint_wrappers=1", str(video)])
    akv = dict(l.split("=", 1) for l in ra.stdout.strip().splitlines() if "=" in l)
    acodec, arate = akv.get("codec_name"), akv.get("sample_rate")
    if acodec is None:
        issues.append("ffprobe cannot read an audio stream, AAC 48kHz cannot be checked "
                      "(whether an audio stream exists at all is covered by the silence check)")
    else:
        if acodec != "aac":
            issues.append(f"audio codec {acodec}!=aac")
        if arate is None:
            issues.append("audio sample rate unreadable — check by hand")
        elif arate != "48000":
            issues.append(f"audio sample rate {arate}!=48000")
    elst = _has_edit_list(video)
    if elst is None:
        issues.append("edit list cannot be judged (moov parse failed) — check by hand")
    elif elst:
        issues.append("contains an edit list (elst present, use_editlist!=0)")
    order = _faststart_order(video)
    if order == "mdat-first":
        issues.append("faststart missing (mdat comes before moov)")
    elif order is None:
        issues.append("faststart cannot be judged (moov/mdat not found in the file head) — check by hand")
    if issues:
        report("WARN", name, "; ".join(issues) + " (WARN only, never FAIL)")


# ---------- 4. silence detection ----------
def _video_duration(video):
    r = run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
             "-of", "csv=p=0", str(video)])
    try:
        return float(r.stdout.strip())
    except ValueError:
        return -1.0


def check_silence(video):
    """Silence rule: any silence segment >2s anywhere in the video is FAIL, position does not
    matter; a <=2s natural pause touching the head or tail is only noted, not failed.
    A trailing unclosed segment (silence_start with no silence_end) is closed with the total
    duration and judged the same way. A video with no audio stream fails outright — with no
    audio, silencedetect prints nothing and the empty segment list used to read as PASS."""
    name = "Whole-video silence"
    if video is None:
        report("FAIL", name, "No finished video to test")
        return
    ra = run(["ffprobe", "-v", "error", "-select_streams", "a:0",
              "-show_entries", "stream=codec_name,duration",
              "-of", "default=noprint_wrappers=1", str(video)])
    akv = dict(l.split("=", 1) for l in ra.stdout.strip().splitlines() if "=" in l)
    if akv.get("codec_name") is None:
        report("FAIL", name,
               "Finished video has no audio stream (ffprobe reads no audio stream) — "
               "silence cannot be tested, and a silent finished video must not pass")
        return
    adur = akv.get("duration")
    if adur is not None:
        try:
            if float(adur) <= 0:
                report("FAIL", name, "Finished video's audio stream is 0s long — a silent finished video must not pass")
                return
        except ValueError:
            pass
    db = num("audio.silence_threshold_db")
    db = -abs(db)  # Whether config says 45 or -45, treat it as -45dB.
    win = num("audio.silence_window_seconds")
    max_gap = num("audio.silence_max_gap_seconds")
    total = _video_duration(video)
    r = run(["ffmpeg", "-nostats", "-i", str(video),
             "-af", f"silencedetect=noise={db:.0f}dB:d={win}", "-f", "null", "-"])
    if r.returncode != 0:
        report("FAIL", name, "Silence detection itself failed (ffmpeg error) — no silence output to judge")
        return
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r.stderr)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r.stderr)]
    segs = [(s, e) for s, e in zip(starts, ends)]
    unclosed = False
    if len(starts) > len(ends) and total > 0:
        segs.append((starts[-1], total))
        unclosed = True

    def at_edge(s, e):
        return s <= 0.1 or (total > 0 and e >= total - 0.1)

    over = [(s, e) for s, e in segs if e - s > max_gap]
    edge_ok = [(s, e) for s, e in segs if e - s <= max_gap and at_edge(s, e)]
    mx = max((e - s for s, e in segs), default=0.0)
    detail = (f"threshold {db:.0f}dB/{win}s, {len(segs)} silent segments, longest {mx:.2f}s "
              f"(standard: no segment >{max_gap:.0f}s; head/tail pauses <={max_gap:.0f}s only noted)")
    if unclosed:
        detail += "; the trailing unclosed segment was closed with the total duration and judged the same way"
    if edge_ok:
        lst = ", ".join(f"{s:.1f}-{e:.1f}s" for s, e in edge_ok)
        detail += f"; head/tail <={max_gap:.0f}s pauses: {len(edge_ok)} ({lst}), noted only, not failed"
    if over:
        lst = ", ".join(f"{s:.1f}-{e:.1f}s" for s, e in over)
        detail += f"; over the limit: {len(over)} segments (any position): {lst}"
    report("FAIL" if over else "PASS", name, detail)


# ---------- 7. blank / frozen frames (WARN only) ----------
# Calibration: per-second 90x160 grayscale frames, pixel standard deviation —
# a solid-color frame scores ~0.1, a gradient-plus-grain background ~5.7, real content
# frames start at ~24.3, so the near-blank threshold is 12: empty background frames are
# caught and real content has about 2x headroom against false alarms.
# Freeze layer: freezedetect n=0.003 / d=1.0s.
BLANK_STD_MAX = 12.0


def _freeze_intervals(video):
    """freezedetect over the whole video; returns [(start, end), ...] of >=0.95s stills."""
    r = run(["ffmpeg", "-nostats", "-i", str(video),
             "-vf", "freezedetect=n=0.003:d=1.0", "-an", "-f", "null", "-"])
    starts = [float(x) for x in
              re.findall(r"freeze_start:\s*([\d.]+)", r.stderr)]
    ends = [float(x) for x in
            re.findall(r"freeze_end:\s*([\d.]+)", r.stderr)]
    ivs = [(s, e) for s, e in zip(starts, ends) if e - s >= 0.95]
    if len(starts) > len(ends):  # A still running to the end has no end time — close it with the total duration.
        dur = _video_duration(video)
        if dur > 0 and dur - starts[-1] >= 0.95:
            ivs.append((starts[-1], dur))
    return ivs


def _frame_stds(video):
    """One frame per second (90x160 grayscale); returns the per-frame pixel standard
    deviation list, index ~= second. Returns None when ffmpeg fails or returns no frames
    (an empty list used to read as "no near-blank frames" by mistake)."""
    w, h = 90, 160
    r = subprocess.run(
        ["ffmpeg", "-nostats", "-loglevel", "error", "-i", str(video),
         "-vf", f"fps=1,scale={w}:{h},format=gray", "-f", "rawvideo", "-"],
        capture_output=True, timeout=600)
    data = r.stdout
    if r.returncode != 0 or not data:
        return None
    fs = w * h
    stds = []
    for i in range(0, len(data) - fs + 1, fs):
        fr = data[i:i + fs]
        mean = sum(fr) / fs
        var = sum(b * b for b in fr) / fs - mean * mean
        stds.append(math.sqrt(max(var, 0.0)))
    return stds


def check_picture(video):
    name = "Blank/frozen frames"
    if video is None:
        report("WARN", name, "No finished video to test, skipped (WARN-only check, untestable is not a failure)")
        return
    notes = []
    warned = False
    ivs = _freeze_intervals(video)
    if ivs:
        warned = True
        lst = ", ".join(f"{s:.1f}-{e:.1f}s" for s, e in ivs)
        notes.append(f"Still >=1s in {len(ivs)} places: {lst} "
                     "(a legitimate static info card triggers this too — check against sampled frames first)")
    else:
        notes.append("freezedetect found no >=1s stills")
    stds = _frame_stds(video)
    if stds is None:
        warned = True
        notes.append("Frame sampling failed (ffmpeg returned no frames) — the near-blank check did not run, check by hand")
    elif stds:
        hits = [i for i, s in enumerate(stds) if s < BLANK_STD_MAX]
        runs = []
        for i in hits:  # Only runs of >=2 consecutive seconds count as one near-blank stretch.
            if runs and i == runs[-1][1]:
                runs[-1][1] = i + 1
            else:
                runs.append([i, i + 1])
        runs = [tuple(x) for x in runs if x[1] - x[0] >= 2]
        if runs:
            warned = True
            lst = ", ".join(f"seconds {a}-{b}" for a, b in runs)
            notes.append(f"Near-blank frames (std dev <{BLANK_STD_MAX:.0f}) for >=2s continuously: {lst}")
        else:
            notes.append(f"Sampled {len(stds)} frames one per second, lowest std dev "
                         f"{min(stds):.1f} (near-blank threshold {BLANK_STD_MAX:.0f}), "
                         "no continuous near-blank run")
    report("WARN" if warned else "PASS", name, "; ".join(notes))


# ---------- 8. minimum bitrate (WARN only) ----------
def check_bitrate(video):
    name = "Minimum bitrate"
    if video is None:
        report("WARN", name, "No finished video to test, skipped (WARN-only check)")
        return

    def _num(out):  # ffprobe csv output carries a trailing comma — take the first numeric token.
        tok = out.strip().split(",")[0].strip()
        return int(tok) / 1000.0 if tok.isdigit() else None

    r = run(["ffprobe", "-v", "error", "-select_streams", "v:0",
             "-show_entries", "stream=bit_rate", "-of", "csv=p=0", str(video)])
    kbps = _num(r.stdout)
    if kbps is None:  # Some encoders write no stream bitrate — fall back to the container bitrate.
        r2 = run(["ffprobe", "-v", "error", "-show_entries", "format=bit_rate",
                  "-of", "csv=p=0", str(video)])
        kbps = _num(r2.stdout)
    floor = num("video.min_bitrate_kbps")
    if kbps is None:
        report("WARN", name, "ffprobe cannot read a video bitrate — check by hand")
    elif kbps < floor:
        report("WARN", name,
               f"Measured {kbps:.0f} kb/s, low (warn line {floor:.0f} kb/s): "
               "the platform's re-encode may blur small text further — look at text sharpness by hand")
    else:
        report("PASS", name, f"Measured {kbps:.0f} kb/s (warn line {floor:.0f} kb/s)")


# ---------- 9. final title weighted length (WARN only) ----------
def title_weight(title):
    """Weighted title length (platform 20-char cap): Chinese and full-width punctuation 1,
    ASCII letters/digits/half-width symbols 0.5, emoji and other characters conservatively 1;
    variation selectors (U+FE0F) and zero-width joiners (U+200D) do not count on their own."""
    total = 0.0
    for ch in title:
        if ch in ("\ufe0f", "\u200d"):
            continue
        total += 0.5 if ord(ch) < 0x80 else 1.0
    return total


def extract_final_title(post_text):
    """Take the final title from post.md: first the "## 标题" (or "## 定稿标题") section's
    first non-empty line; if the section gives nothing, fall back to a "定稿标题:"
    marker in the full text."""
    if not post_text:
        return None
    body = section(post_text, "定稿标题", "标题")
    if body:
        for ln in body.splitlines():
            t = ln.strip().lstrip("-*> ").strip("*").strip("《》").strip()
            # Evidence-style whole lines ("候选①（定稿）：标题｜公式…") keep only the title
            # itself: drop the leading candidate label and anything after a ｜ or | divider.
            # (An earlier version took the whole line as the title, polluting the char count
            # and the opening-line check.)
            t = re.sub(r"^候选[①②③1-3]?\s*[（(]?定稿[）)]?\s*[:：]\s*", "", t)
            t = t.split("｜")[0].split("|")[0].strip()
            if t:
                return t
    m = re.search(r"定稿标题\s*[:：]\s*《?([^》\n]+)》?", post_text)
    if m:
        return m.group(1).strip().strip("*").strip()
    return None


def check_title(post_text):
    name = "Title weighted length"
    title = extract_final_title(post_text)
    if title is None:
        report("WARN", name, "No final title found in post.md — check by hand (WARN-only check)")
        return
    w = title_weight(title)
    cap = num("content.title_max_chars")
    detail = f'Final title "{title}" weighted {w:g} chars (cap {cap:.0f} chars)'
    if w > cap:
        report("WARN", name, detail + "; over the platform cap — shorten before publishing")
    else:
        report("PASS", name, detail)

# ---------- title checks ----------
# Rule effective dates: a check fails only for material folders dated on/after its rule's
# effective date; earlier folders warn instead. A folder with no date in its name never
# fails on epoch grounds — it warns (see _strict).
EPOCH_EMOTION = "2026-10-18"      # carrier + opening line
EPOCH_HARD = "2026-10-21"         # cover AI source
EPOCH_RELEVANCE = "2026-10-23"    # emotion relevance (rule set 2026-10-22, enforced next day)
EPOCH_ANCHOR = "2026-10-26"       # title anchor (rule set 2026-10-25, enforced next day)
EPOCH_FORMAT = "2026-10-31"       # title format (rule set 2026-10-30, enforced next day)
EPOCH_SUBJECT = "2026-11-01"      # title subject (rule set 2026-10-31, enforced next day)
EPOCH_CUMULATIVE = "2026-11-07"   # cumulative no-repeat (rule set 2026-11-06, enforced next day)
EPOCH_ISSUE = "2026-10-16"        # issue-number field rule

# Negative emotion words, for the direction reminder only. There is no emotion word
# pool to pick from and nothing here is a must-hit list: wording is free, positive
# first, negative sparingly. A title holding one of these words only warns, never
# fails. Neutral or positive words (surprise, windfall, actually-great and the like)
# are not on this list.
NEGATIVE_WORDS = [
    "心在滴血", "滴血", "心疼到", "慌到失眠", "失眠", "慌到",
    "翻麻", "麻了", "气笑", "气得", "吓哭", "吓得", "吓傻", "人傻了",
    "不敢睡", "连夜", "崩溃", "直抖", "发抖",
    "想退", "想注销", "想删", "剁住",
]


def _folder_date(folder):
    """The date in the folder name, or None when the folder has no date."""
    m = re.search(r"(\d{4}-\d{2}-\d{2})", folder.name)
    return m.group(1) if m else None


def _strict(folder, epoch):
    """Epoch gate: strict (FAIL) only when the folder carries a date on/after the epoch.
    A folder with no date is never strict — it warns instead."""
    d = _folder_date(folder)
    return d is not None and d >= epoch


def _scripts_word_count(folder):
    """scripts.txt measured word count, same counting as check_scripts: strip the key prefix
    (before the first |), remove whitespace. Returns (total, segments, filename) or None."""
    f, _g = scripts_file(folder)
    if f is None:
        return None
    total = 0
    segs = 0
    for line in f.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        text = line.split("|", 1)[1] if "|" in line else line
        total += len(re.sub(r"\s", "", text))
        segs += 1
    return total, segs, f.name


def _carrier_quote(post_text):
    m = re.search(r"情绪承载字\s*[:：]\s*[「『\"]([^」』\"]+)[」』\"]",
                  post_text or "")
    return m.group(1).strip() if m else None


def check_title_emotion(post_text, folder):
    name = "Title emotion carrier"
    strict = _strict(folder, EPOCH_EMOTION)
    sev = "FAIL" if strict else "WARN"
    title = extract_final_title(post_text) if post_text else None
    if title is None:
        report("WARN", name, "Final title cannot be extracted — check by hand (note only)")
        return
    quote = _carrier_quote(post_text)
    if quote is None:
        report(sev, name,
               "post.md has no machine line 「情绪承载字：「…」」 — the resonance point "
               "cannot be machine-checked (it must quote, character for character, words "
               "that are actually in the title)")
        return
    if len(quote) < 2:
        report(sev, name, f"Carrier phrase 「{quote}」 is under 2 chars — that does not count")
    elif quote not in title:
        report(sev, name,
               f"Carrier phrase 「{quote}」 is not in the final title 《{title}》 — "
               "the resonance point must be words the title really has, not invented ones")
    else:
        report("PASS", name,
               f"Carrier phrase 「{quote}」 appears character for character in the final title 《{title}》")


def check_title_valence(post_text, folder):
    """Title emotion direction (WARN only, never FAIL): no emotion word pool, wording
    is free — positive first, negative sparingly. A title holding a negative emotion
    word only warns, so a person can confirm the content itself is a risk, a loss, or
    a trap. No negative word means PASS."""
    name = "Title emotion direction"
    quote = _carrier_quote(post_text)
    if quote is None:
        report("WARN", name, "No carrier phrase to check (see the carrier item) — emotion direction cannot be checked")
        return
    title = extract_final_title(post_text) if post_text else None
    hits = [w for w in NEGATIVE_WORDS if w in (title or "")]
    if hits:
        report("WARN", name,
               f"Title holds the negative emotion word 「{hits[0]}」 (carrier 「{quote}」) — "
               "positive first, negative sparingly: use it only when the content itself is "
               "a risk, a loss, or a trap, and never repeat the phrase within 2 weeks "
               "(the cumulative check looks at that separately)")
    else:
        report("PASS", name,
               "Title holds no negative emotion word — it follows the positive-first "
               "direction (wording is free, there is no word list to hit)")


def _ledger_main_rows():
    """Ledger main-table rows: (sequence, date, title text, whole line). The title is the
    3rd column's exact text — no substring matching. Only rows before the first "## "
    section count; supplement rows below it do not take part."""
    rows = []
    ledger = _ledger_path()
    if ledger.exists():
        main_lines = []
        for ln in ledger.read_text(encoding="utf-8").splitlines():
            if ln.startswith("## "):
                break
            main_lines.append(ln)
        for i, ln in enumerate(
                [x for x in main_lines
                 if re.match(r"\|\s*20\d{2}-\d{2}-\d{2}\s*\|", x)], 1):
            parts = ln.split("|")
            date = parts[1].strip() if len(parts) > 1 else ""
            title = parts[3].strip() if len(parts) > 3 else ""
            rows.append((i, date, title, ln))
    return rows


def _prev_episode_folder(post_text, folder):
    """Find the previous episode's material folder by ledger row order.
    When this episode's title is not in the ledger (renamed / not logged yet), no silent
    fallback to the ledger's last row happens — None is returned and the caller warns
    that the comparison target is unreliable.
    Returns (prev_path|None, fallback_note, reason): reason is None when found."""
    all_dirs = sorted(
        p for p in folder.parent.iterdir()
        if p.is_dir() and p.name != folder.name
        and (re.match(r"\d{4}-\d{2}-\d{2}-", p.name)
             or p.name.startswith("activity-")))
    if not all_dirs:
        return None, "", "No previous episode folder found — nothing to compare against"
    rows = _ledger_main_rows()
    ledger_titles = [ttl for _seq, _d, ttl, _ln in rows]
    cur_title = extract_final_title(post_text)
    if not cur_title or cur_title not in ledger_titles:
        return None, "", ("This episode's title is not in the ledger's main table (it may have "
                          "been renamed or not logged yet), so the previous episode cannot be "
                          "located by ledger row order and the comparison target is unreliable")
    # A repeated title is located by date + title: prefer the row dated the same as this
    # folder; otherwise the latest row dated no later than this folder.
    cur_date = _folder_date(folder)
    cand = [(seq, d) for seq, d, ttl, _ln in rows if ttl == cur_title]
    if len(cand) > 1:
        same = [c for c in cand if cur_date and c[1] == cur_date]
        if same:
            seq = same[0][0]
        else:
            prior = [c for c in cand if not cur_date or c[1] <= cur_date]
            seq = (prior or cand)[-1][0]
        idx = seq - 1  # seq is 1-based row order, ledger_titles is 0-based
    else:
        idx = ledger_titles.index(cur_title)
    if idx == 0:
        return None, "", "First row in the ledger — no previous episode to compare against"
    prev_title = ledger_titles[idx - 1]
    for cand_dir in all_dirs:
        pf = cand_dir / "post.md"
        if not pf.exists():
            continue
        if extract_final_title(pf.read_text(encoding="utf-8", errors="ignore")) == prev_title:
            return cand_dir, "", None
    # The previous title is known but no folder matched it by title: only for a dated
    # folder, fall back to the previous folder by name order — and say so in the output.
    # A folder with no date cannot be located by name order.
    cur_date = _folder_date(folder)
    if cur_date is None:
        return None, "", (f"The previous episode's title 《{prev_title}》 matches no material "
                          "folder — nothing to compare against")
    older = [p for p in all_dirs
             if re.match(r"\d{4}-\d{2}-\d{2}-", p.name)
             and p.name < folder.name]
    if not older:
        return None, "", "No previous episode folder found — nothing to compare against"
    return older[-1], " (ledger title did not match a folder, fell back to the previous folder by name order)", None


def _ledger_row_index(post_text, folder):
    """Locate this episode's row in the ledger's main table (same rule as
    _prev_episode_folder: title match, repeated titles located by date + title).
    Returns (index, rows): index is the 0-based position in rows, None when not found."""
    rows = _ledger_main_rows()
    cur_title = extract_final_title(post_text)
    if not cur_title:
        return None, rows
    cand = [(i, d) for i, (_s, d, ttl, _ln) in enumerate(rows)
            if ttl == cur_title]
    if not cand:
        return None, rows
    if len(cand) == 1:
        return cand[0][0], rows
    cur_date = _folder_date(folder)
    same = [i for i, d in cand if cur_date and d == cur_date]
    if same:
        return same[0], rows
    prior = [i for i, d in cand if not cur_date or d <= cur_date]
    return (prior or [c[0] for c in cand])[-1], rows


def _parse_row_date(s):
    """Ledger date "YYYY-MM-DD" to a date, or None when it does not parse."""
    try:
        return datetime.date.fromisoformat((s or "").strip())
    except ValueError:
        return None


def check_title_cumulative(post_text, folder):
    """Cumulative no-repeat (2-week window): the same carrier phrase must not repeat
    within 2 weeks. Window is counted on ledger main-table dates: this episode's date
    back 14 days, today included. Checking only the previous episode cannot catch
    repeats spaced one episode apart."""
    name = "Title cumulative variety"
    strict = _strict(folder, EPOCH_CUMULATIVE)
    sev = "FAIL" if strict else "WARN"
    quote = _carrier_quote(post_text)
    if quote is None:
        report(sev, name, "No carrier phrase — the cumulative comparison cannot run")
        return
    if extract_final_title(post_text) is None:
        report("WARN", name, "Final title cannot be extracted — the cumulative comparison cannot run, check by hand")
        return
    cur_d = _parse_row_date(_folder_date(folder) or "")
    if cur_d is None:
        report("WARN", name, "Folder name carries no date — the 2-week window cannot be judged, check by hand")
        return
    idx, rows = _ledger_row_index(post_text, folder)
    if idx is None:
        prev_rows = rows  # This title is not in the ledger, so every row in it is an earlier episode.
        note = " (this episode's title is not in the ledger's main table, compared against the whole table)"
    else:
        prev_rows = rows[:idx]
        note = ""
    # Window: rows dated within 14 days before this episode's date (today included),
    # and never dated after it.
    window = []
    for _s, d, t, _ln in prev_rows:
        rd = _parse_row_date(d)
        if rd is None or rd > cur_d:
            continue
        if (cur_d - rd).days < 14:
            window.append((d, t))
    # Carrier phrase: no repeat within 2 weeks (a substring hit in the title counts).
    hits = [(d, t) for d, t in window if quote and quote in t]
    if hits:
        d, t = hits[-1]
        report(sev, name,
               f"Carrier phrase 「{quote}」 was already used within 2 weeks ({d} 《{t}》) — "
               f"the same carrier phrase must not repeat within 2 weeks, change the wording{note}")
        return
    report("PASS", name,
           f"Carrier phrase 「{quote}」 not used in the last 2 weeks{note}")


def check_title_position(post_text, folder):
    name = "Title emotion position"
    title = extract_final_title(post_text) if post_text else None
    quote = _carrier_quote(post_text)
    if title is None or quote is None:
        report("WARN", name, "Final title or carrier phrase missing — position cannot be checked (see the carrier item)")
        return
    idx = title.find(quote)
    if idx < 0:
        report("WARN", name, f"Carrier phrase 「{quote}」 is not in the final title — position cannot be checked (see the carrier item)")
        return
    start = title_weight(title[:idx])
    total = title_weight(title)
    report("PASS", name,
           f"Carrier phrase 「{quote}」 starts at weighted char {start:g} (title is {total:g} chars) — "
           "position is free, no front-half rule applies")


def check_title_relevance(post_text, folder):
    name = "Title emotion relevance"
    strict = _strict(folder, EPOCH_RELEVANCE)
    sev = "FAIL" if strict else "WARN"
    title = extract_final_title(post_text) if post_text else None
    m = re.search(r"情绪关联\s*[:：]\s*[「『\"]([^」』\"]+)[」』\"]",
                  post_text or "")
    if not m:
        report(sev, name,
               "post.md has no machine line 「情绪关联：「<concrete fact> → <punchy phrase>」」 — "
               "there is no machine proof the exaggerated tone was picked from this episode's content")
        return
    rel = m.group(1).strip()
    parts = re.split(r"\s*(?:→|->)\s*", rel, maxsplit=1)
    if len(parts) != 2 or len(parts[0].strip()) < 4 or not parts[1].strip():
        report(sev, name,
               f"Emotion relevance 「{rel}」 is badly formed: the part before the arrow must be "
               "this episode's concrete fact (>=4 chars), the part after it the punchy phrase")
        return
    fact, phrase = parts[0].strip(), parts[1].strip()
    if title is None:
        # Unfindable warns, never passes.
        report("WARN", name, "Final title cannot be extracted — the relevance landing point cannot be checked, check by hand")
    elif phrase not in title:
        report(sev, name,
               f"The punchy phrase 「{phrase}」 from the relevance line is not in the final title "
               f"《{title}》 — the link must land on the actual title")
    else:
        report("PASS", name,
               f"Relevance is logged: 「{fact} → {phrase}」; whether the wording truly fits "
               "the content is the manager's call by hand")


def check_title_anchor(post_text, folder):
    name = "Title anchor"
    strict = _strict(folder, EPOCH_ANCHOR)
    sev = "FAIL" if strict else "WARN"
    title = extract_final_title(post_text) if post_text else None
    m = re.search(r"标题锚点\s*[:：]\s*[「『\"]([^」』\"]+)[」』\"]",
                  post_text or "")
    if not m:
        report(sev, name,
               "post.md has no machine line 「标题锚点：「…」」 — set the episode's sharpest "
               "concrete point before writing the title; picking an emotion word first and "
               "then fitting facts to it is not allowed")
        return
    anchor = m.group(1).strip()
    if len(anchor) < 4:
        report(sev, name,
               f"Title anchor 「{anchor}」 is under 4 chars — too vague; an anchor must be a "
               "concrete fact, number, or scene phrase, a bare product name does not count")
        return
    if title is None:
        report("WARN", name, "Final title cannot be extracted — check by hand (note only)")
        return
    if anchor not in title:
        report(sev, name,
               f"Title anchor 「{anchor}」 is not in the final title 《{title}》 — "
               "the anchor must land in the title, not only in the rationale")
    else:
        report("PASS", name,
               f"Title anchor 「{anchor}」 appears character for character in the final title 《{title}》")


def check_title_subject(post_text, folder):
    name = "Title subject"
    strict = _strict(folder, EPOCH_SUBJECT)
    sev = "FAIL" if strict else "WARN"
    title = extract_final_title(post_text) if post_text else None
    m = re.search(r"标题主体\s*[:：]\s*[「『\"]([^」』\"]+)[」』\"]",
                  post_text or "")
    if not m:
        report(sev, name,
               "post.md has no machine line 「标题主体：「…」」 — the final title must name "
               "this episode's core subject (the product or topic it is about); a title with "
               "only a price or a number and no subject fails")
        return
    subject = m.group(1).strip()
    if len(subject) < 2:
        report(sev, name,
               f"Title subject 「{subject}」 is under 2 chars — too vague; a subject must be a "
               "noun that says what this episode is about")
        return
    if title is None:
        report("WARN", name, "Final title cannot be extracted — check by hand (note only)")
        return
    if subject not in title:
        report(sev, name,
               f"Title subject 「{subject}」 is not in the final title 《{title}》 — "
               "the subject must land in the title, not only in the rationale")
    else:
        report("PASS", name,
               f"Title subject 「{subject}」 appears character for character in the final title 《{title}》")


def check_title_format(post_text, folder):
    name = "Title format"
    strict = _strict(folder, EPOCH_FORMAT)
    sev = "FAIL" if strict else "WARN"
    if not post_text:
        report("WARN", name, "post.md cannot be read — format cannot be checked")
        return
    # 1. The three candidate versions must use three different formats.
    cand_body = section(post_text, "标题三版", "三版标题", "候选留证", "候选") or ""
    cand_lines = []
    for ln in cand_body.splitlines():
        s = ln.strip().lstrip("-* ").strip()
        if s[:1] in ("①", "②", "③"):
            cand_lines.append(s)
    if len(cand_lines) < 3:
        report(sev, name, "Fewer than 3 candidate title versions — format variety cannot be machine-checked (the manager checks by hand)")
    else:
        fmts = []
        for ln in cand_lines:
            # The format regex stops at commas,顿号, and closing brackets, so a hook label
            # after the format does not pollute the variety judgment.
            fm = re.search(r"格式\s*[:：]\s*([^；），、,）\s（(]+)", ln)
            fmts.append(fm.group(1).strip() if fm else "")
        if any(not f for f in fmts):
            report(sev, name, "Some candidate version has no 「格式：X」 label — all 3 versions must be labelled with 3 different formats")
        elif len(set(fmts)) < 3:
            report(sev, name,
                   f"Candidate formats are not all different: {fmts} — the 3 versions must use 3 different title formats")
        else:
            report("PASS", name, f"Candidate formats are all different: {fmts}")
    # 2. The settled format field, and it must differ from the previous episode's.
    fm = re.search(r"标题格式\s*[:：]\s*[「『\"]([^」』\"]+)[」』\"]", post_text)
    if not fm or not fm.group(1).strip():
        report(sev, name, "post.md has no machine line 「标题格式：「…」」 — the settled format must be logged")
        return
    fmt = fm.group(1).strip()
    prev, fallback_note, reason = _prev_episode_folder(post_text, folder)
    if prev is None:
        # Unfindable warns, never passes.
        report("WARN", name, f"Settled format 「{fmt}」 is logged; {reason}")
        return
    prev_text = (prev / "post.md").read_text(encoding="utf-8", errors="ignore") \
        if (prev / "post.md").exists() else ""
    pm = re.search(r"标题格式\s*[:：]\s*[「『\"]([^」』\"]+)[」』\"]", prev_text)
    if not pm or not pm.group(1).strip():
        report("WARN", name,
               f"Settled format 「{fmt}」 is logged; the previous episode {prev.name} has no "
               "format label, so no comparison is possible — check by hand")
        return
    pfmt = pm.group(1).strip()
    if pfmt == fmt:
        report(sev, name,
               f"Settled format 「{fmt}」 is the same as the previous episode {prev.name} — "
               f"the settled format must differ from the previous episode's{fallback_note}")
    else:
        report("PASS", name,
               f"Settled format 「{fmt}」 != previous episode's 「{pfmt}」 — no repeat{fallback_note}")


def check_opening_line(folder, post_text):
    name = "Opening line reads title"
    strict = _strict(folder, EPOCH_EMOTION)
    sev = "FAIL" if strict else "WARN"
    title = extract_final_title(post_text) if post_text else None
    f, _g = scripts_file(folder)
    if f is None or title is None:
        report("WARN", name, "scripts.txt or the final title is missing — check by hand (note only)")
        return
    first = ""
    for line in f.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line:
            first = line.split("|", 1)[1] if "|" in line else line
            break
    first = re.sub(r"\s", "", first)
    # The fixed opening is "<channel name>，今天我们来讲讲：<title>" — the channel name
    # comes from config account.channel_name; when it is not set, only the fixed phrase
    # and the full title are enforced, and the output says so.
    channel = str(CFG.get("account.channel_name") or "").strip()
    channel_ok = (not channel) or first.startswith(re.sub(r"\s", "", channel))
    phrase = "今天我们来讲讲："
    ok = (channel_ok and phrase in first
          and title.replace(" ", "") in first
          and first.index(phrase) < first.index(title.replace(" ", "")))
    if ok:
        report("PASS", name,
               f"First segment opens with the fixed opening line and reads the full title 《{title}》"
               + ("" if channel else " (channel name not set in config, the name prefix was not checked)"))
    else:
        report(sev, name,
               f"First segment does not read the full title 《{title}》 with the fixed opening line; "
               f"it starts with: 「{first[:30]}…」 (fixed form: <channel name>，今天我们来讲讲：<title>)")

# ---------- cover AI source ----------
def check_cover_source(folder, post_text):
    name = "Cover AI source"
    strict = _strict(folder, EPOCH_HARD)
    sev = "FAIL" if strict else "WARN"
    texts = post_text or ""
    acc = folder / "验收.md"
    if acc.exists():
        texts += "\n" + acc.read_text(encoding="utf-8", errors="ignore")
    m = re.search(r"封面主视觉\s*[:：]\s*([^\s，。；]+)", texts)
    # Declaration plus source file, both required. A filename merely containing the
    # substring "ai" (e.g. main.jpg, detail.jpg) does not count on its own; a recognizable
    # AI source image is one whose name starts with "media-generation-" or carries an
    # -ai- / _ai_ / ai- / ai_ marker. The search is recursive — the source image only
    # has to stay somewhere inside the day's material folder.
    def _is_ai_src(p):
        if p.suffix.lower() not in (".jpg", ".jpeg", ".png", ".webp"):
            return False
        low = p.name.lower()
        return (low.startswith("media-generation-") or "-ai-" in low
                or "_ai_" in low or low.startswith("ai-") or low.startswith("ai_"))
    has_src = any(_is_ai_src(p) for p in folder.rglob("*") if p.is_file())
    # The declaration is strict on case: only a capital-A "AI" opening counts.
    if m and m.group(1).startswith("AI"):
        if has_src:
            report("PASS", name, "Declared AI-generated and an AI source image is in the material folder (declaration + source file, both present)")
        else:
            report(sev, name, "Declared AI-generated, but no recognizable AI source image file is in the folder — the source is in doubt (a filename merely containing \"ai\" does not count)")
    elif m:
        report(sev, name,
               f"Cover main visual is declared as 「{m.group(1)}」 — the cover's main visual must "
               "be AI-generated")
    else:
        report(sev, name,
               "post.md / 验收.md has no machine line 「封面主视觉：AI生成」 — the cover's source cannot be machine-checked")


# ---------- 5. cover ----------
def check_cover(folder):
    name = "Cover"
    f, guessed = pick_named_file(folder, ["cover.jpg", "cover.png"],
                                 ["cover*.jpg", "cover*.png",
                                  "封面*.jpg", "封面*.png"])
    if f is None:
        report("FAIL", name, "No cover image found")
        return
    r = run(["ffprobe", "-v", "error", "-select_streams", "v:0",
             "-show_entries", "stream=width,height", "-of", "csv=p=0", str(f)])
    wh = r.stdout.strip().split(",")
    w, h = (wh + ["?", "?"])[:2]
    want_w, want_h = int(num("video.cover_width")), int(num("video.cover_height"))
    ok = (w, h) == (str(want_w), str(want_h))
    note = " (non-canonical name, glob picked it — named here)" if guessed else ""
    report("PASS" if ok else "FAIL", name,
           f"{f.name}: {w}x{h} (standard {want_w}x{want_h}){note}")


# ---------- 10. body length (WARN only) ----------
def check_body(post_text):
    name = "Body length"
    if not post_text:
        report("WARN", name, "No post.md to test, skipped (WARN-only check)")
        return
    body = section(post_text, "正文")
    if body is None:
        report("WARN", name, "No body section in post.md — check by hand (WARN-only check)")
        return
    n = len(re.sub(r"\s", "", body))
    cap = int(num("content.body_max_chars"))
    detail = f"Body {n} chars (cap {cap} chars)"
    if n > cap:
        report("WARN", name, detail + "; over the cap — cut it down before publishing")
    else:
        report("PASS", name, detail)


# ---------- 11. topic count (WARN only) ----------
def check_topics(post_text):
    name = "Topic count"
    if not post_text:
        report("WARN", name, "No post.md to test, skipped (WARN-only check)")
        return
    body = section(post_text, "话题")
    if body is None:
        report("WARN", name, "No topics section in post.md — check by hand (WARN-only check)")
        return
    topics = []
    for ln in body.splitlines():
        ln = ln.strip().lstrip("-*> ").strip()
        if not ln or ln.startswith("（") or ln.startswith("("):
            continue  # A parenthetical note line (e.g. "（发布时逐个点选成蓝色…）") is not topics.
        ln = ln.lstrip("#")
        topics += [t.strip().lstrip("#") for t in re.split(r"[、,，;；\s]+", ln)
                   if t.strip()]
    n = len(topics)
    lo, hi = int(num("content.topics_min")), int(num("content.topics_max"))
    if lo <= n <= hi:
        report("PASS", name, f"Topics section has {n} topics (standard {lo}–{hi})")
    else:
        report("WARN", name,
               f"Topics section has {n} topics, outside the {lo}–{hi} standard — "
               "check against the plan before publishing "
               "(counted by splitting the topics section on 、/,/;/whitespace or #)")


# ---------- 12. single subtitle length (WARN only) ----------
def check_subtitles(folder):
    """A writing-stage approximation of the <=38-char subtitle rule: each scripts.txt segment
    is split on sentence punctuation and counted without whitespace; over-long lines only
    warn, telling the writer to split them when the video is made. Direction lines
    (starting with "画面注") are not subtitle lines and are not counted."""
    name = "Single subtitle length"
    f, guessed = scripts_file(folder)
    if f is None:
        report("WARN", name, "scripts.txt not found, skipped (WARN-only check)")
        return
    if guessed:
        report("WARN", name,
               f"No canonical scripts.txt; measured {f.name} by glob instead — named here (WARN-only check)")
    cap = int(num("video.subtitle_max_chars"))
    over, total = [], 0
    for line in f.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        text = line.split("|", 1)[1] if "|" in line else line
        if text.strip().startswith("画面注"):
            continue
        for clause in re.split(r"[，。！？；：、…—]+", text):
            c = re.sub(r"\s", "", clause)
            if not c:
                continue
            total += 1
            if len(c) > cap:
                over.append((len(c), c[:16]))
    if over:
        lst = "、".join(f"{n} chars 「{t}…」" for n, t in over[:5])
        report("WARN", name,
               f"{f.name} split on punctuation gives {total} lines, {len(over)} over {cap} chars: {lst} "
               "(split these when the video is made — see the subtitle rule)")
    else:
        report("PASS", name,
               f"{f.name} split on punctuation gives {total} lines, every line <={cap} chars")


# ---------- 13. voice fingerprint ----------
def _retired_bands():
    """Retired-engine mp3 bitrate bands from config tts.retired_mp3_bands
    (e.g. "40-56,56-72"); falls back to the built-in bands when the config value
    does not parse. These are bitrate fingerprints of retired voice engines — no
    engine or voice names are written anywhere in this script."""
    raw = str(CFG.get("tts.retired_mp3_bands") or "40-56,56-72")
    bands = []
    for part in raw.split(","):
        part = part.strip()
        if "-" not in part:
            continue
        lo, hi = part.split("-", 1)
        try:
            bands.append((float(lo), float(hi)))
        except ValueError:
            pass
    return bands or [(40.0, 56.0), (56.0, 72.0)]


def check_voice_fingerprint(folder):
    """Voice fingerprint — a glance for the manager at which voice pipeline this episode used.
    Only the narration source file is tested, never the finished video (the finished video is
    re-encoded to AAC, which keeps no fingerprint). wav in the current standard (24kHz mono
    PCM) passes; mp3 bitrates landing in the retired-engine bands fail from
    tts.retired_voice_from on — retired engines are not usable; earlier folders keep the old
    behaviour (all-retired reads as the old pipeline, mixed/unknown warns). The actual voice
    in use is whatever the operator configured; this script never names a voice."""
    name = "Voice fingerprint"
    wavs = sorted((folder / "audio").glob("*.wav")) or sorted(folder.glob("*.wav"))
    if wavs:
        ok = 0
        for f in wavs:
            r = run(["ffprobe", "-v", "error", "-select_streams", "a:0",
                     "-show_entries", "stream=sample_rate,channels,codec_name",
                     "-of", "default=noprint_wrappers=1", str(f)])
            kv = dict(l.split("=", 1) for l in r.stdout.strip().splitlines() if "=" in l)
            if kv.get("sample_rate") == "24000" and kv.get("channels") == "1" and kv.get("codec_name") == "pcm_s16le":
                ok += 1
        if ok == len(wavs):
            report("PASS", name,
                   f"Narration {len(wavs)} wav segments, 24kHz mono PCM — the current standard pipeline")
        else:
            report("WARN", name,
                   f"Narration wav {len(wavs)} segments, {ok} of them 24kHz mono PCM, the rest off-spec — "
                   "check by hand (note only)")
        return
    files = sorted((folder / "audio").glob("*.mp3")) or sorted(folder.glob("*.mp3"))
    if not files:
        report("WARN", name, "No narration source file found (no wav/mp3 in audio/ or the folder root) — the fingerprint cannot be checked (note only)")
        return
    rates = []
    for f in files:
        r = run(["ffprobe", "-v", "error", "-select_streams", "a:0",
                 "-show_entries", "stream=bit_rate", "-of", "csv=p=0", str(f)])
        try:
            rates.append(round(int(r.stdout.strip()) / 1000))
        except ValueError:
            pass
    if not rates:
        report("WARN", name, f"Narration mp3 {len(files)} segments, but the bitrate cannot be read — the fingerprint cannot be checked (note only)")
        return
    bands = _retired_bands()
    hits = sum(1 for k in rates if any(lo <= k <= hi for lo, hi in bands))
    span = f"{min(rates)}–{max(rates)}kbps" if min(rates) != max(rates) else f"{rates[0]}kbps"
    retired_from = str(CFG.get("tts.retired_voice_from") or "2026-10-31")
    if _strict(folder, retired_from) and hits > 0:
        report("FAIL", name,
               f"Narration {len(rates)} segments at {span}, {hits} of them match the retired-engine "
               f"mp3 fingerprint bands ({', '.join(f'{lo:g}-{hi:g}' for lo, hi in bands)} kbps) — "
               "retired voice engines are not usable; the current standard is the configured voice pipeline")
        return
    if hits == len(rates):
        report("PASS", name,
               f"Narration {len(rates)} segments at {span}, matching the retired-engine fingerprint — "
               "an old episode, not reworked (retired engines are not usable for new episodes)")
    else:
        report("WARN", name,
               f"Narration {len(rates)} segments at {span}: retired-engine fingerprint {hits} segments, "
               f"unrecognized {len(rates) - hits} segments — mixed or unknown pipeline, check by hand (note only)")


# ---------- narration bitrate note (WARN only, never fails) ----------
def check_narration(folder):
    name = "Narration bitrate"
    cands = sorted(folder.glob("audio/*.mp3")) + sorted(folder.glob("n-*.mp3"))
    if not cands:
        return  # No narration source file kept in the material folder — this check stays silent.
    f = cands[0]
    r = run(["ffprobe", "-v", "error", "-show_entries", "format=bit_rate",
             "-of", "csv=p=0", str(f)])
    try:
        kbps = int(r.stdout.strip().split(",")[0]) / 1000.0
    except (ValueError, IndexError):
        report("WARN", name, f"Can't read {f.name}'s bitrate — confirm by hand")
        return
    expect = num("tts.expected_bitrate_kbps")
    if expect > 0 and abs(kbps - expect) / expect > 0.25:
        report("WARN", name,
               f"{f.name} is about {kbps:.0f} kb/s, but expected about {expect:.0f} kb/s — "
               "this episode probably switched voice engines or settings; confirm the switch was intentional before continuing")
    elif expect > 0:
        report("PASS", name, f"{f.name} is about {kbps:.0f} kb/s, matching the expected {expect:.0f} kb/s")
    else:
        report("PASS", name,
               f"{f.name} is about {kbps:.0f} kb/s (no expected bitrate in config, so this just logs the number; "
               "to make this check warn, fill in tts.expected_bitrate_kbps)")


# ---------- 6. issue number ----------
EPOCH_ISSUE_FIELD = EPOCH_ISSUE  # The issue-field rule was set 2026-10-16; that date enforces it.


def extract_issue_field(post_text):
    """Take the issue number only from a line containing "期号". Returns (number|None,
    is_canonical): canonical means a standalone line "期号：N" (pure digits); a list-item
    form such as "- 期号：第 8 期" yields the number but is not canonical. A "第 N 期" in
    prose is never taken here — it is only printed as a hint when the field is missing."""
    if not post_text:
        return None, False
    for ln in post_text.splitlines():
        s = ln.strip()
        if "期号" not in s:
            continue
        mm = re.fullmatch(r"期号\s*[:：]\s*(\d+)", s)
        if mm:
            return int(mm.group(1)), True
        mm = re.search(r"期号\s*[:：]?\s*第?\s*(\d+)\s*期?", s)
        if mm:
            return int(mm.group(1)), False
    return None, False


def check_issue(folder, post_text):
    """Issue-number check, with the post.md machine line "期号：N" as the only evidence.
    When the ledger already has a row for today (checking again after publishing), N must
    equal that row's sequence; for same-day multi-episode days the row is found by exact
    final-title match — never by substring, and never by taking the first row of the day.
    A same-day second episode checked before publishing (a morning row already exists,
    this episode not yet logged) must equal main-table rows + 1, not the morning row's
    sequence. With no row for today yet (manager checks before publishing), N must equal
    main-table rows + 1. Main-table rows count only up to the first "## " section —
    supplement rows below it do not take part. The field rule was set 2026-10-16: folders
    from that date on fail on a missing/mismatched number, earlier ones only warn.
    A non-canonical issue form warns even when the number matches; only the canonical
    standalone "期号：N" line passes."""
    name = "Issue number"
    m = re.search(r"(\d{4}-\d{2}-\d{2})", folder.name)
    if not m:
        report("WARN", name, f"Folder name {folder.name} carries no date — skipping the check")
        return
    date = m.group(1)
    strict = date >= EPOCH_ISSUE_FIELD
    main_rows = _ledger_main_rows()
    rows = [r[3] for r in main_rows]
    today_rows = [(seq, ttl, ln) for seq, d, ttl, ln in main_rows if d == date]
    seq_today = None
    second_of_day = False
    if len(today_rows) == 1:
        # Same-day second episode: a morning row already exists and this episode is not
        # logged yet, so its final title exactly differs from the morning row's title.
        # Substring matching is retired: an afternoon title that is a substring of the
        # morning title used to be misread as the morning episode.
        _t = extract_final_title(post_text)
        if _t and _t != today_rows[0][1]:
            second_of_day = True
        else:
            seq_today = today_rows[0][0]
    elif len(today_rows) > 1:
        # Same-day multi-episode: never take the first row of the day — match this
        # episode's final title against the title column exactly.
        title = extract_final_title(post_text)
        matched = [seq for seq, ttl, _ln in today_rows if title and title == ttl]
        if len(matched) == 1:
            seq_today = matched[0]
        else:
            # Pin it down by the issue field: when the machine issue number equals
            # exactly one of today's row sequences, that row is the one; otherwise the
            # number cannot be pinned down — warn and say so, never silently pass.
            _rec, _can = extract_issue_field(post_text)
            _seqs = [seq for seq, _ttl, _ln in today_rows]
            if _rec is not None and _rec in _seqs:
                seq_today = _rec
            else:
                report("WARN", name,
                       f"The ledger has {len(today_rows)} rows for today, this episode's final title "
                       f"《{title}》 exactly matches {len(matched)} of them, and the issue field "
                       "cannot pin it down either — the issue number cannot be uniquely checked; "
                       "check whether the ledger's title for today matches the final title")
                return
    recorded, canonical = extract_issue_field(post_text)
    if seq_today is not None:
        expected, basis = seq_today, "today's ledger row sequence"
    elif second_of_day:
        expected, basis = len(rows) + 1, "same-day second-episode rule (main-table rows + 1)"
    else:
        expected, basis = len(rows) + 1, "pre-publish rule (main-table rows + 1)"
    if recorded is None:
        hint = ""
        if post_text:
            hm = re.search(r"第\s*(\d+)\s*期", post_text)
            if hm:
                hint = (f"; the prose mentions \"第 {hm.group(1)} 期\", printed only as a hint, "
                        "not as evidence — add a standalone line 「期号：N」")
        report("FAIL" if strict else "WARN", name,
               f"post.md has no machine line 「期号：N」; by the {basis} it should be issue {expected}{hint}"
               + (" (the field rule was set 2026-10-16; a missing number fails)" if strict
                  else " (the field rule was only set 2026-10-16; older material only warns)"))
        return
    if recorded != expected:
        report("FAIL" if strict else "WARN", name,
               f"post.md says 「期号：{recorded}」, but the {basis} says issue {expected} — mismatch")
    elif not canonical:
        # Non-canonical form: the number matches but it does not pass — only a WARN.
        report("WARN", name,
               f"post.md 「期号：{recorded}」 matches the {basis} (issue {expected}) "
               f"but the form is not canonical — write it as a standalone line 「期号：{recorded}」")
    else:
        report("PASS", name,
               f"post.md 「期号：{recorded}」 matches the {basis} (issue {expected})")


# ---------- 25. compliance pre-screen (WARN only, never FAIL) ----------
# Prompt list for the pre-screen (wording rules, not a verdict): absolute claims, diversion
# and its homophone variants, medical efficacy, financial advice, politics/VPN/crypto,
# purchase/engagement bait, extended diversion, banned categories, superstition,
# originality/low-quality behaviour, bypass links, tool circumvention. A hit only warns
# and lists the words — the manager confirms by context. This list is a snapshot; the
# wording rules themselves live in the sensitive-words template.
COMPLIANCE_WORDS = {
    "absolute": ["第一", "顶级", "极致", "史上最", "100%", "永久", "国家级",
                 "全球首款", "最强", "最佳",
                 "销量冠军", "首家", "绝对", "完全", "全网第一", "世界级",
                 "独家", "绝无仅有"],
    "diversion": ["微信号", "二维码", "私信我", "加微信", "评论区扣", "扣1",
                  "短链", "薇信", "威信", "加薇"],
    "medical": ["根治", "治愈", "抗癌", "防癌", "无毒副作用", "医院同款",
                "消炎", "祛痘", "美白", "淡斑", "瘦脸", "生发", "抗敏",
                "修复屏障", "7天见效", "7 天见效", "永不反弹", "痊愈"],
    "finance": ["保本", "稳赚", "翻倍", "必涨", "上车", "抄底", "内幕消息",
                "荐股", "值得买入"],
    "politics/vpn/crypto": ["翻墙", "科学上网", "梯子", "比特币", "以太坊",
                            "加密货币", "虚拟货币", "台湾国", "两岸三地", "制裁"],
    "purchase-bait": ["秒杀", "抢爆", "错过不再有", "万人疯抢", "恭喜中奖",
                      "全民免单", "点击领取", "仅剩"],
    "engagement-bait": ["求赞", "求收藏", "刷赞", "刷收藏"],
    "diversion-extended": ["加V", "加 V", "VX", "薇❤", "电话", "主页链接", "邮箱",
                           "银行账户", "支付方式", "淘宝", "天猫", "京东", "拼多多",
                           "抖音", "快手", "B站", "B 站", "闲鱼", "公众号", "加我",
                           "进群", "私信领取", "资源分享", "免费领资料", "拉群",
                           "私域", "同名抖音"],
    "banned-category": ["暴力", "血腥", "复仇", "毒品", "赌博", "境外博彩",
                        "烟草", "违禁药物"],
    "superstition": ["旺财"],
    "originality/low-quality": ["搬运", "洗稿", "抄袭", "盗图"],
    "bypass-links": ["注册接码", "代充", "代购", "绕过教程"],
    "tool-circumvention": ["机场", "节点", "越狱", "破解版", "激活工具"],
}
# Bait phrasing with a variable (X is a number): "最后 X 小时" — a bare "最后" is too
# common to list on its own, only the numbered phrasing counts.
COMPLIANCE_PATTERNS = [
    (r"最后\s*\d+\s*小时", "最后X小时 (purchase-bait)"),
]


def check_compliance_prescreen(folder, post_text):
    """Compliance pre-screen (WARN only, never FAIL). Only publishable text is scanned —
    the final title, the body section, the voiceover lines in scripts.txt (which double
    as the subtitle text), the topics section, and the first-comment text, plus a
    cover-headline line when one is written down in post.md. Internal sections (source
    review notes, the material list, hook lists, cut records) are not scanned — an
    earlier version scanned the whole files and false-alarmed on internal notes such as
    a ban written as "do not mention X"."""
    name = "Compliance pre-screen"
    parts = []
    if post_text:
        title = extract_final_title(post_text)
        if title:
            parts.append(title)
        for sec_titles in (("正文",), ("话题",),
                           ("置顶评论", "第一条评论", "首评")):
            body = section(post_text, *sec_titles)
            if body:
                parts.append(body)
        # Cover headline, when written down: the cover is an image and its text cannot be
        # scanned from pixels, so only a written-down headline line can join the screen.
        cm = re.search(r"封面大字\s*[:：]\s*(.+)", post_text)
        if cm:
            parts.append(cm.group(1).strip())
    f, _g = scripts_file(folder)
    if f is not None:
        # Only voiceover lines count as publishable: skip blank lines and "画面注：" direction lines.
        for line in f.read_text(encoding="utf-8", errors="ignore").splitlines():
            line = line.strip()
            if not line:
                continue
            text = line.split("|", 1)[1] if "|" in line else line
            if text.strip().startswith("画面注"):
                continue
            parts.append(text)
    joined = "\n".join(parts)
    if not joined.strip():
        report("WARN", name, "No publishable text to scan (post.md / scripts.txt have no publishable sections) — check by hand")
        return
    hits = []
    for _cat, words in COMPLIANCE_WORDS.items():
        for w in words:
            if w in joined:
                hits.append(w)
    for pat, label in COMPLIANCE_PATTERNS:
        if re.search(pat, joined):
            hits.append(label)
    # A bare "最" on its own: time and degree words are excluded, or the whole file would warn.
    if re.search(r"最(?!近|后|先|初|终|开始|新|好|多|高|大|快|少|长|短|早|晚)", joined):
        hits.append("最 (absolute claim, after excluding time/degree words)")
    if hits:
        seen, uniq = set(), []
        for h in hits:
            if h not in seen:
                seen.add(h)
                uniq.append(h)
        report("WARN", name,
               "Hit the prompt list (publishable text only: title / body / voiceover / topics / "
               "first comment; a reminder only — the manager confirms by context, never FAIL): "
               + "、".join(uniq[:20]))
    else:
        report("PASS", name, "Publishable text hits no compliance prompt-list word (title / body / voiceover / topics / first comment; WARN-only check)")


# ---------- 26. voiceover word-count consistency ----------
def check_script_word_consistency(folder, post_text):
    name = "Voiceover word-count consistency"
    counted = _scripts_word_count(folder)
    if counted is None:
        report("WARN", name, "scripts.txt not found — the voiceover word count cannot be compared (note only)")
        return
    measured, _segs, _fname = counted
    declared = None
    if post_text:
        # Take the declaration only from the "口播稿" section — an earlier version took the
        # first match in the whole file and could pick up an estimate number from an earlier
        # chapter instead. Fall back to the whole text when the section is missing.
        decl_text = section(post_text, "口播稿") or post_text
        mm = re.search(r"口播(?:稿)?(?:实际)?字数\s*[:：]\s*(\d+)\s*字?",
                       decl_text)
        if mm:
            declared = int(mm.group(1))
    if declared is None:
        report("WARN", name, "post.md declares no voiceover word count (not declared) — check by hand")
        return
    if measured == 0:
        report("WARN", name, f"post.md declares {declared} words, scripts.txt measures 0 words — cannot compare")
        return
    dev = abs(declared - measured) / measured
    if dev > 0.02:
        report("FAIL", name,
               f"post.md declares {declared} words, scripts.txt measures {measured} words without whitespace, "
               f"deviation {dev:.1%} (>2%) — the two numbers disagree")
    else:
        report("PASS", name,
               f"post.md declares {declared} words, scripts.txt measures {measured} words without whitespace, "
               f"deviation {dev:.1%} (<=2%)")


# ---------- 27. ledger fragility (WARN only, never changes counts) ----------
def check_ledger_fragility():
    name = "Ledger fragility"
    ledger = _ledger_path()
    if not ledger.exists():
        return
    lines = ledger.read_text(encoding="utf-8").splitlines()
    headings = [ln.strip() for ln in lines if ln.startswith("## ")]
    # A section heading inside the main table: the row counter stops at the first "## ",
    # so an unexpected heading can truncate the count.
    warned_headings = set()
    if headings and "预排选题" not in headings[0]:
        report("WARN", name,
               f"The ledger's main table holds a section heading — counting may truncate "
               f"(first ## is {headings[0]}, not the expected 预排选题 section)")
        warned_headings.add(headings[0])
    for hd in headings:
        if hd in warned_headings:
            continue
        if "预排选题" not in hd and "特别篇补登" not in hd:
            report("WARN", name,
                   f"The ledger's main table holds a section heading — counting may truncate "
                   f"(unexpected heading: {hd})")
    # A title containing |: main-table rows are split on |, so a | inside a title shifts
    # the columns and the title column is read wrong.
    main_lines = []
    for ln in lines:
        if ln.startswith("## "):
            break
        main_lines.append(ln)
    # The expected pipe count is derived from the header row, not hard-coded — adding a
    # column moves it automatically.
    expected_pipes = 6
    for ln in main_lines:
        if ln.startswith("|") and "日期" in ln and "品类" in ln:
            expected_pipes = ln.count("|")
            break
    for ln in main_lines:
        if re.match(r"\|\s*20\d{2}-\d{2}-\d{2}\s*\|", ln) and ln.count("|") != expected_pipes:
            report("WARN", name,
                   f"A main-table row has an abnormal | count (expected {expected_pipes}, "
                   f"measured {ln.count('|')}; the title may contain | and the columns may be "
                   f"shifted): {ln[:60]}…")


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    if sys.argv[1] in (".", "./"):
        # A "." path makes folder-date parsing unreliable and the epoch and issue checks
        # misjudge; no argument and "." are both refused (exit 2), matching hook_check.py.
        print("Usage error: pass a full material-folder path — \".\" is not accepted "
              "(folder-date parsing goes wrong and the epoch and issue checks misjudge)")
        print(__doc__)
        return 2
    folder = Path(sys.argv[1]).expanduser().resolve()
    if not folder.is_dir():
        print(f"Material folder not found: {folder}")
        return 2
    if CFG_FOUND:
        print("Config: using the repo-root config.yaml")
    else:
        print("Config: no repo-root config.yaml found, using built-in recommended defaults")
    print(f"Checking: {folder}")
    if _folder_date(folder) is None:
        # No-date folders: every epoch check warns instead of failing.
        print("Note: the folder name carries no date — all epoch checks warn instead of failing")
    _fd = _folder_date(folder)
    if _fd is not None and _fd != datetime.datetime.now(CST).strftime("%Y-%m-%d"):
        # A folder date that is not today only warns; no FAIL rule changes. Epochs are
        # still judged on the folder-name date, so an old-named new folder cannot quietly
        # slip past a new gate.
        report("WARN", "Folder date",
               f"Folder-name date {_fd} != today's date (Beijing); epoch checks still use the "
               "folder-name date — confirm the folder is named with today's date")
    check_scripts(folder)
    post_text = check_postmd(folder)
    check_title(post_text)
    check_title_emotion(post_text, folder)
    check_title_valence(post_text, folder)
    check_title_cumulative(post_text, folder)
    check_title_position(post_text, folder)
    check_title_relevance(post_text, folder)
    check_title_anchor(post_text, folder)
    check_title_subject(post_text, folder)
    check_title_format(post_text, folder)
    check_opening_line(folder, post_text)
    check_body(post_text)
    check_topics(post_text)
    check_subtitles(folder)
    check_voice_fingerprint(folder)
    check_narration(folder)
    video = check_video(folder, post_text)
    check_silence(video)
    check_picture(video)
    check_bitrate(video)
    check_cover(folder)
    check_cover_source(folder, post_text)
    check_issue(folder, post_text)
    check_compliance_prescreen(folder, post_text)
    check_script_word_consistency(folder, post_text)
    check_ledger_fragility()
    if SECTION_FALLBACKS:
        report("WARN", "Section fallback match",
               "The following sections had no exact ## <title> match and were taken by "
               "fallback matching — the result may span the wrong section, check by hand: "
               + "; ".join(SECTION_FALLBACKS))
    fails = [r for r in RESULTS if r[0] == "FAIL"]
    warns = [r for r in RESULTS if r[0] == "WARN"]
    print(f"Summary: {len(fails)} FAIL, {len(warns)} WARN, "
          f"{len(RESULTS) - len(fails) - len(warns)} PASS")
    # Machine blind spots (human-only): a plain list, never changing any PASS/FAIL count —
    # the machine does not test these, or tests them unreliably, so the manager checks each
    # one by eye with a frame number or a timestamp. A validate PASS never replaces them.
    print("Machine blind spots (check by hand): subtitle burn-in position (bottom edge y=1536); "
          "per-segment audio-video sync; cover corner label and art style; motion density; "
          "category rotation; brand outro; the five human gates (all topics blue, AI declaration, "
          "absolute words, diversion, flame/finance advice); each voice line at most 10 seconds; "
          "product pictures or real interfaces in at least 2 segments; layout zone numbers; "
          "a hook in the title's first 10 characters; first-segment local bitrate; "
          "any silence of 1 second or more inside one segment; the audio track's "
          "content matching the final voiceover script")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
