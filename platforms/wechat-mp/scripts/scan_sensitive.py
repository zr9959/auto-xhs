#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sensitive-word machine scan for one draft.

The wordlists below are an EXAMPLE wordlist. They are not official — the
platform has never published a full sensitive-word list. Maintain your own
list: add, cut, and re-check it against your own account's rules.

The machine only flags candidates. A person does the semantic review and
decides each hit: is the text reporting or discussing something, or teaching,
diverting, or promising it? A VETO hit in a tutorial / diversion / transaction
sense stops the piece; a hit in a news-reporting or warning sense can be
cleared in review. Technical terms do not count as hits — for example 节点 in
a finite-element / mesh sense, or 攻击 in a news-reporting sense.

Usage: python3 scan_sensitive.py <draft.txt>
"""
import re
import sys

# Example wordlist — not official. Maintain it yourself.
VETO = [
    "翻墙", "科学上网", "VPN", "机场", "节点", "梯子",
    "代注册", "代充", "代开通", "共享号", "卖号", "买号", "接码",
    "破解", "激活码", "注册机", "补丁下载", "盗版",
    "虚拟货币", "币圈", "交易所", "炒币", "挖矿", "空投",
    "赌博", "博彩", "赌球", "彩票预测",
    "毒品", "大麻",
    "色情", "约炮", "一夜情",
    "台独", "港独", "藏独", "疆独", "南海", "颠覆", "煽动",
    "躺赚", "稳赚", "保本", "保收益", "月入", "暴富",
    "刷单", "薅羊毛",
]
HIGH = [
    "最", "第一", "国家级", "最佳", "顶级", "首家", "唯一",
    "100%", "保证", "必", "免费", "点击", "领取",
    "攻击", "入侵", "黑客", "漏洞利用", "远程执行",
]


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 scan_sensitive.py <draft.txt>", file=sys.stderr)
        return 2
    text = open(sys.argv[1], encoding="utf-8").read()
    # Marker lines (== 第X节 == and the like) are format, not body text —
    # drop them so a section marker does not flag itself.
    text = re.sub(r"^== .+ ==$", "", text, flags=re.M)

    print("=== VETO scan (example wordlist, not official — a person reviews every hit) ===")
    veto_hits = []
    for w in VETO:
        for m in re.finditer(re.escape(w), text):
            s = max(0, m.start() - 30)
            e = min(len(text), m.end() + 30)
            veto_hits.append((w, text[s:e].replace("\n", " ")))
    if not veto_hits:
        print("no veto hits")
    for w, ctx in veto_hits:
        print(f"[{w}] ...{ctx}...")

    print("=== HIGH scan ===")
    high_hits = 0
    for w in HIGH:
        for m in re.finditer(re.escape(w), text):
            high_hits += 1
            s = max(0, m.start() - 25)
            e = min(len(text), m.end() + 25)
            print(f"[{w}] ...{text[s:e].replace(chr(10), ' ')}...")
    if not high_hits:
        print("no high hits")
    print("=== done ===")
    return 0


if __name__ == "__main__":
    sys.exit(main())
