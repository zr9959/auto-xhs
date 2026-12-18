#!/usr/bin/env python3
"""Hook-density acceptance: at least 1 hook inside the first 10 seconds, at least 1 hook
every 25 seconds across the whole video, and at least 1 punch point every 40 seconds.

Usage: python3 core/hook_check.py <material folder path> (no argument, or ".", is refused)
Inputs: scripts.txt, audio/n-*.wav (ffprobe measured durations; when a wav is missing the
line is estimated at 5.0 chars/second and named), post.md's "## 钩子清单" section
(format contract: `N. 行X content (type)`, row numbers taken from the first row),
final.mp4 (when present, its ffprobe-measured duration wins, and any deviation from
voiceover + outro is checked).
Type rules (the only source is the numbers table's "pace and information" row and the
script-writing stage's hook-density rule):
  punch point = type holds 反差 / 数字 / 纠正 / 规模 / 场景 / 价格; suspense = type holds
  悬念 / 收束 / 预告 (suspense wins over punch point); any other type, or no type at all,
  counts as a plain hook, not a punch point, and earns a warning.
Rules:
  (1) >= 1 hook inside the first 10 seconds (a listed hook with start <= 10.0s;
      reading the title out loud does not count)
  (2) >= 1 hook every 25 seconds (any two hooks at most 25s apart, counting the first
      hook's distance from 0s and the last hook's distance to the end)
  (3) >= 1 punch point every 40 seconds (any two punch points at most 40s apart, counting
      the first punch point's distance from 0s and the last one's distance to the end;
      punch points needed: at least ceil(video length / 40), about 4 for 150 seconds)
End-of-segment suspense and closing questions do not count as punch points.
Output: each hook's time, the gap table, WARN lines, the three verdicts, and a final
PASS/FAIL line; exit 0 pass, 1 fail, 2 cannot be checked (missing argument / "." /
missing files / ffprobe unavailable with no measured duration to fall back on).
Output text is English; machine-readable lines stay in Chinese to match post.md.
"""

import json
import math
import re
import subprocess
import sys
from pathlib import Path
from typing import Optional

OUTRO = 2.1
EST_RATE = 5.0
SUSPENSE_KEYS = ("悬念", "收束", "预告")
PUNCH_KEYS = ("反差", "数字", "纠正", "规模", "场景", "价格")

_ffprobe_missing = False


def probe_duration(path: Path) -> Optional[float]:
    """ffprobe-measured duration; None when ffprobe is missing or cannot read it."""
    global _ffprobe_missing
    try:
        r = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration",
             "-of", "json", str(path)],
            capture_output=True, text=True)
    except FileNotFoundError:
        _ffprobe_missing = True
        return None
    try:
        return float(json.loads(r.stdout)["format"]["duration"])
    except Exception:
        return None


def strip_key_prefix(line: str) -> str:
    """Strip the "|" key prefix (aligned with validate.py): only strip when the prefix is
    short (<=12 chars), so a "|" inside the body text is not cut by mistake."""
    if "|" in line:
        head, tail = line.split("|", 1)
        if len(head) <= 12:
            return tail
    return line


def fail_uncheckable(reason: str) -> int:
    print(f"Result: cannot check ({reason})")
    return 2


def main() -> int:
    if len(sys.argv) < 2 or sys.argv[1] == ".":
        return fail_uncheckable("a material folder path is required — no argument or '.' is not accepted")
    workdir = Path(sys.argv[1])
    if not workdir.is_dir():
        return fail_uncheckable(f"material folder does not exist: {workdir}")
    try:
        raw_lines = (workdir / "scripts.txt").read_text(
            encoding="utf-8").splitlines()
    except FileNotFoundError:
        return fail_uncheckable("missing scripts.txt")
    try:
        post = (workdir / "post.md").read_text(encoding="utf-8")
    except FileNotFoundError:
        return fail_uncheckable("missing post.md")

    warnings: list[str] = []
    # Voiceover lines: skip "画面注：" direction lines; row numbers are the raw
    # scripts.txt line numbers (blank lines are not renumbered).
    voiced = []
    for i, l in enumerate(raw_lines):
        if not l.strip():
            continue
        text = strip_key_prefix(l.strip())
        if text.startswith("画面注"):
            continue
        voiced.append((i + 1, text))
    if not voiced:
        return fail_uncheckable("scripts.txt has no voiceover lines")
    max_row = max(r for r, _ in voiced)

    durations: dict[int, float] = {}
    estimated = []
    for idx, (row, text) in enumerate(voiced, 1):
        wav = workdir / "audio" / f"n-{idx:02d}.wav"
        d = probe_duration(wav) if wav.exists() else None
        if d is None:
            d = len(text) / EST_RATE
            estimated.append(row)
        durations[row] = d
        if d > 10.0:
            warnings.append(f"Single voice line over 10s: row {row} {d:.2f}s")
    voice_total = sum(durations.values())
    total = voice_total + OUTRO
    if _ffprobe_missing:
        warnings.append("ffprobe is unavailable — every duration is estimated, none measured")
    final_mp4 = workdir / "final.mp4"
    if final_mp4.exists():
        measured = probe_duration(final_mp4)
        if measured is not None:
            if abs(measured - total) > 0.5:
                warnings.append(
                    f"final.mp4 measures {measured:.2f}s against voiceover + outro {total:.2f}s, "
                    f"deviation {abs(measured - total):.2f}s (>0.5s) — the measured value wins")
            total = measured
        elif not _ffprobe_missing:
            warnings.append("final.mp4 exists but ffprobe cannot read its duration — still using voiceover + outro")

    def start_of(row: int) -> float:
        return sum(d for r, d in durations.items() if r < row)

    # Hook list: numbered items inside the "## 钩子清单" section
    # (format contract `N. 行X content (type)`).
    hooks = []
    m = re.search(r"## 钩子清单.*?(?=\n## |\Z)", post, re.S)
    if m:
        for line in m.group(0).splitlines():
            # Only numbered items ("1. 行4 …") count; a "最核心重点" line also carries a
            # row number but is not a hook.
            rm = re.match(r"\s*\d+[.、）]\s*行\s*(\d+)", line)
            if not rm:
                continue
            row = int(rm.group(1))
            tm = re.search(r"[（(]([^）)]+)[）)]", line)
            typ = tm.group(1) if tm else ""
            if any(k in typ for k in SUSPENSE_KEYS):
                punch = False
                kind = "suspense"
            elif any(k in typ for k in PUNCH_KEYS):
                punch = True
                kind = "punch"
            else:
                punch = False
                kind = "hook"
                warnings.append(
                    f"Row {row} type \"{typ or 'unlabelled'}\" is in neither the punch-point nor "
                    "the suspense list — counted as a plain hook (not a punch point)")
            if row < 1 or row > max_row:
                warnings.append(
                    f"Row {row} is outside the voiceover row range 1–{max_row} — timed as the "
                    "end of the video; check the list's row numbers")
            hooks.append({"row": row, "type": typ or "unlabelled",
                          "start": start_of(row), "punch": punch, "kind": kind})
    if not hooks:
        warnings.append("No numbered items parsed from the hook list (format must be `N. 行X content (type)`) — the three verdicts count 0 hooks")
    hooks.sort(key=lambda h: h["start"])
    punches = [h for h in hooks if h["punch"]]

    lines = [f"Video {total:.2f}s (voiceover {voice_total:.2f}s + outro {OUTRO}s)"
             + ("; rows estimated at 5.0 chars/s: " + ",".join(map(str, estimated)) if estimated else "")]
    for h in hooks:
        lines.append(f"  row {h['row']:>2} {h['start']:6.2f}s  {h['kind']}  {h['type']}")
    gaps = [hooks[0]["start"] - 0.0] if hooks else [total]
    gaps += [b["start"] - a["start"] for a, b in zip(hooks, hooks[1:])]
    gaps.append(total - hooks[-1]["start"] if hooks else total)
    lines.append("Gaps: " + " / ".join(f"{g:.1f}s" for g in gaps))
    for w in warnings:
        lines.append(f"[WARN] {w}")

    checks = []
    first_hook = hooks[0] if hooks else None
    opening_n = sum(1 for h in hooks if h["start"] <= 10.0)
    checks.append(("1 At least 1 hook in the first 10s", opening_n >= 1,
                   f"{opening_n} hooks; first hook row {first_hook['row']} at {first_hook['start']:.2f}s" if first_hook else "no hooks"))
    max_gap = max(gaps) if gaps else total
    checks.append(("2 At least 1 hook every 25s", max_gap <= 25.0, f"longest gap {max_gap:.1f}s"))
    pgaps = [punches[0]["start"] - 0.0] if punches else [total]
    pgaps += [b["start"] - a["start"] for a, b in zip(punches, punches[1:])]
    pgaps.append(total - punches[-1]["start"] if punches else total)
    max_pgap = max(pgaps) if pgaps else total
    need = math.ceil(total / 40.0)
    checks.append(("3 At least 1 punch point every 40s", max_pgap <= 40.0 and len(punches) >= need,
                   f"{len(punches)} punch points (need >= {need}); longest punch-point gap {max_pgap:.1f}s"))
    for name, ok, detail in checks:
        lines.append(f"[{'PASS' if ok else 'FAIL'}] {name} ({detail})")
    passed = all(ok for _, ok, _ in checks)
    lines.append("Result: " + ("PASS" if passed else "FAIL"))
    print("\n".join(lines))
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
