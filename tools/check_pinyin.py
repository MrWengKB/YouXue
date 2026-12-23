#!/usr/bin/env python3
"""新增章節後執行：python3 tools/check_pinyin.py

列出正文、增文中尚未歸類的字。每個字按《通用規範漢字表》（2013）判斷：
一級字（0001–3500，繁體按其簡體算）加入 tools/level1.txt；
其他字把讀音加入 data/pinyin.json。多音字按文義及原文「音某」注音取讀。
"""
import json
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class Text(HTMLParser):
    """收集 p.zhengwen 與序文 p.xu 中的文字，略去紅色小字注音 span.yin。"""

    def __init__(self):
        super().__init__()
        self.stack, self.lines = [], []

    def handle_starttag(self, tag, attrs):
        cls = dict(attrs).get("class") or ""
        if tag == "p" and cls.split()[:1] in (["zhengwen"], ["xu"]):
            self.stack = ["zhengwen"]
            self.lines.append("")
        elif self.stack:
            self.stack.append(cls)

    def handle_endtag(self, tag):
        if self.stack:
            self.stack.pop()

    def handle_data(self, data):
        if self.stack and "yin" not in self.stack:
            self.lines[-1] += data


known = set((ROOT / "tools/level1.txt").read_text(encoding="utf-8"))
known |= set(json.loads((ROOT / "data/pinyin.json").read_text(encoding="utf-8")))
missing = 0
for page in sorted(ROOT.glob("content/*/*.html")) + [ROOT / "xu.html"]:
    parser = Text()
    parser.feed(page.read_text(encoding="utf-8"))
    for line in parser.lines:
        for ch in line:
            if ("\u3400" <= ch <= "\u9fff" or ord(ch) >= 0x20000) and ch not in known:
                print(f"{page.name}\t{ch}\t{line}")
                known.add(ch)
                missing += 1
print(f"未歸類：{missing} 字")
