#!/usr/bin/env python3
"""Pre-upload check for YouTube: title, thumbnail, description, tags, video, captions, and chapters.

Usage:
    python3 check_upload.py --dir <package directory> [--shorts]

The package directory holds:
    title.txt        title (one line)
    description.txt  description (optional, but chapter lines must be valid when present)
    thumbnail.jpg    thumbnail (jpg or png)
    video.mp4        finished video
    tags.txt         tags (optional, one per line)
    captions.srt     captions (srt or vtt; at least one is expected)

Checks (FAIL = hard rule, WARN = heads-up):
  FAIL  title missing or over 100 chars (platform cap)
  WARN  long-video title over 55 chars; with --shorts, title over 40 chars
  FAIL  thumbnail missing, or not 1280x720, 2560x1440, or 3840x2160
  WARN  thumbnail file over 5 MB (compress it)
  FAIL  video missing or undecodable
  FAIL  video at 720p (1280x720 or 720x1280) — ship in 1080p
  PASS  video at 1920x1080 (landscape) or 1080x1920 (Shorts)
  WARN  video at any other resolution
  WARN  with --shorts, video over 60 seconds (copyright claims can block it)
  FAIL  with --shorts, video over 180 seconds (not a Short)
  INFO  long video under 8 minutes (no mid-roll ads; not an error)
  WARN  description missing
  WARN  description contains ">" (can be rejected as invalidDescription)
  WARN  no captions.srt or captions.vtt in the package
  WARN  captions file present but empty or unparseable
  FAIL  first chapter line not starting at 0:00 (when chapters exist)
  WARN  fewer than 3 chapters
  WARN  any two chapters less than 10 seconds apart
  WARN  no chapters in the description (long videos only; skipped with --shorts)
  WARN  tags over 500 chars total (platform cap)

Known API gotchas are listed in README.md, in the "API first" section.

Only needs ffprobe. Exit code: 1 if any FAIL, else 0.
"""

import argparse
import os
import re
import subprocess
import sys
from pathlib import Path


def report(results, status, name, detail):
    results.append(status)
    print(f"[{status}] {name}: {detail}")


def ffprobe_ok(video):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                        "stream=width,height,codec_name",
                        "-show_entries", "format=duration",
                        "-of", "default=noprint_wrappers=1", str(video)],
                       capture_output=True, text=True)
    return r.returncode == 0, r.stdout


def thumb_size(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0",
                        "-show_entries", "stream=width,height", "-of", "csv=p=0",
                        str(path)], capture_output=True, text=True)
    if r.returncode != 0:
        return None
    w, h = r.stdout.strip().split(",")
    return int(w), int(h)


def parse_video_size(probe_out):
    width = height = None
    for ln in probe_out.splitlines():
        if ln.startswith("width="):
            width = int(ln.split("=")[1])
        elif ln.startswith("height="):
            height = int(ln.split("=")[1])
    if width and height:
        return width, height
    return None


def chapter_seconds(ts):
    parts = [int(p) for p in ts.split(":")]
    if len(parts) == 2:
        return parts[0] * 60 + parts[1]
    return parts[0] * 3600 + parts[1] * 60 + parts[2]


def captions_ok(path):
    text = path.read_text(encoding="utf-8", errors="replace").strip()
    if not text:
        return False
    if path.suffix.lower() == ".srt":
        return bool(re.search(r"\d\d:\d\d:\d\d,\d\d\d\s+-->\s+\d\d:\d\d:\d\d,\d\d\d", text))
    return bool(re.search(r"\d\d:\d\d:\d\d\.\d+\s+-->\s+\d\d:\d\d:\d\d\.\d+", text)) or "WEBVTT" in text


def main():
    ap = argparse.ArgumentParser(description="Pre-upload check for YouTube")
    ap.add_argument("--dir", required=True)
    ap.add_argument("--shorts", action="store_true",
                    help="check as a Short: title over 40 chars warns, "
                         "over 60 seconds warns, over 180 seconds fails")
    args = ap.parse_args()
    d = Path(args.dir)
    if not d.is_dir():
        print(f"Package directory not found: {d}", file=sys.stderr)
        return 2
    results = []

    title_p = d / "title.txt"
    if not title_p.is_file():
        report(results, "FAIL", "Title", "No title.txt")
    else:
        title = title_p.read_text(encoding="utf-8").strip()
        if not title:
            report(results, "FAIL", "Title", "title.txt is empty")
        elif len(title) > 100:
            report(results, "FAIL", "Title", f"{len(title)} chars — over the platform cap of 100 chars")
        elif args.shorts and len(title) > 40:
            report(results, "WARN", "Title", f"{len(title)} chars — Shorts titles stay under 40 chars; the feed shows one line")
        elif not args.shorts and len(title) > 55:
            report(results, "WARN", "Title", f"{len(title)} chars — long-video titles stay under 55 chars")
        else:
            report(results, "PASS", "Title", f"{len(title)} chars")

    thumbs = sorted(d.glob("thumbnail.*"))
    if not thumbs:
        report(results, "FAIL", "Thumbnail", "No thumbnail.jpg/png")
    else:
        size = thumb_size(thumbs[0])
        if size in ((1280, 720), (2560, 1440), (3840, 2160)):
            report(results, "PASS", "Thumbnail", f"{thumbs[0].name} {size[0]}x{size[1]}")
        elif size is None:
            report(results, "FAIL", "Thumbnail", f"{thumbs[0].name} size unreadable")
        else:
            report(results, "FAIL", "Thumbnail", f"{thumbs[0].name} is {size[0]}x{size[1]} — use 1280x720, 2560x1440, or 3840x2160")
        if os.path.getsize(thumbs[0]) > 5 * 1024 * 1024:
            report(results, "WARN", "Thumbnail", f"{thumbs[0].name} is over 5 MB — compress it")

    videos = sorted(d.glob("video.*"))
    if not videos:
        report(results, "FAIL", "Video", "No video.mp4")
    else:
        ok, out = ffprobe_ok(videos[0])
        if ok:
            dur = ""
            duration = None
            for ln in out.splitlines():
                if ln.startswith("duration="):
                    duration = float(ln.split("=")[1])
                    dur = f", duration {duration:.1f}s"
            vsize = parse_video_size(out)
            if vsize in ((1920, 1080), (1080, 1920)):
                report(results, "PASS", "Video", f"{videos[0].name} {vsize[0]}x{vsize[1]}{dur}")
            elif vsize in ((1280, 720), (720, 1280)):
                report(results, "FAIL", "Video", f"{videos[0].name} is {vsize[0]}x{vsize[1]} (720p) — ship in 1080p")
            elif vsize:
                report(results, "WARN", "Video", f"{videos[0].name} is {vsize[0]}x{vsize[1]} — ship 1920x1080 landscape or 1080x1920 for Shorts")
            else:
                report(results, "PASS", "Video", f"{videos[0].name} decodes{dur}")
            if duration is not None:
                if args.shorts and duration > 180:
                    report(results, "FAIL", "Duration",
                           f"{duration:.1f}s — over 180s is not a Short")
                elif args.shorts and duration > 60:
                    report(results, "WARN", "Duration",
                           f"{duration:.1f}s — a Short over 60s with a live copyright "
                           "claim can be blocked worldwide; check Content ID first")
                elif not args.shorts and duration < 8 * 60:
                    report(results, "INFO", "Duration",
                           f"{duration:.1f}s — under 8 minutes, so no mid-roll ads; "
                           "not an error")
        else:
            report(results, "FAIL", "Video", f"{videos[0].name} failed to decode")

    caps = sorted(d.glob("captions.srt")) + sorted(d.glob("captions.vtt"))
    if not caps:
        report(results, "WARN", "Captions", "No captions.srt or captions.vtt in the package")
    elif captions_ok(caps[0]):
        report(results, "PASS", "Captions", f"{caps[0].name} parses and is not empty")
    else:
        report(results, "WARN", "Captions", f"{caps[0].name} is empty or unparseable")

    desc_p = d / "description.txt"
    if not desc_p.is_file():
        report(results, "WARN", "Description", "No description.txt")
    else:
        desc = desc_p.read_text(encoding="utf-8")
        if ">" in desc:
            report(results, "WARN", "Description",
                   'contains ">" — can be rejected as invalidDescription; use → instead')
        chapters = re.findall(r"^(\d+:\d\d(?::\d\d)?)\s+.+", desc, re.M)
        if chapters:
            if chapters[0] in ("0:00", "00:00", "0:00:00"):
                report(results, "PASS", "Chapters", f"{len(chapters)} chapter{'s' if len(chapters) != 1 else ''}, first line starts at 0:00")
            else:
                report(results, "FAIL", "Chapters", f"First line is {chapters[0]} — chapters must start at 0:00")
            if len(chapters) < 3:
                report(results, "WARN", "Chapters", f"Only {len(chapters)} chapter{'s' if len(chapters) != 1 else ''} — use at least 3")
            seconds = [chapter_seconds(t) for t in chapters]
            for a, b in zip(seconds, seconds[1:]):
                if b - a < 10:
                    report(results, "WARN", "Chapters", f"Chapters {a}s and {b}s are less than 10 seconds apart — each chapter needs at least 10 seconds")
                    break
        elif not args.shorts:
            report(results, "WARN", "Chapters", "No chapters in the description — long videos should carry timestamp chapters")

    tags_p = d / "tags.txt"
    if tags_p.is_file():
        tags = [ln.strip() for ln in tags_p.read_text(encoding="utf-8").splitlines()
                if ln.strip()]
        total = sum(len(t) for t in tags)
        if total > 500:
            report(results, "WARN", "Tags", f"{len(tags)} tag{'s' if len(tags) != 1 else ''}, {total} chars total — over the platform cap of 500 chars")
        else:
            report(results, "PASS", "Tags", f"{len(tags)} tag{'s' if len(tags) != 1 else ''}, {total} chars total")
    else:
        report(results, "PASS", "Tags", "No tags file — not checked")

    fails = results.count("FAIL")
    warns = results.count("WARN")
    print(f"Summary: {fails} FAIL, {warns} WARN")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
