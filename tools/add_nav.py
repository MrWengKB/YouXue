#!/usr/bin/env python3
"""給每個章節頁上下加「上一章／目錄／下一章」。章節次序取自 index.html，可重複執行。"""
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
index = (ROOT / "index.html").read_text(encoding="utf-8")
css = re.search(r"style\.css\?v=\d+", index).group(0)
chapters = [(f, t) for f, t in re.findall(r'<li><a href="([^"]+\.html)">([^<]+)</a></li>', index)
            if (ROOT / f).exists()]


def rel(target, page):
    """從 page 所在目錄指向 target 的相對路徑（兩者均相對於網站根目錄）。"""
    return os.path.relpath(ROOT / target, (ROOT / page).parent).replace(os.sep, "/")


def link(cls, label, i, page):
    if not 0 <= i < len(chapters):
        return ""
    f, t = chapters[i]
    a = f'<a href="{rel(f, page)}">{label}</a>'
    text = f"{t}|{a}" if cls == "next" else f"{a}|{t}"  # 左右對稱
    return f'<span class="{cls}">{text}</span>'


for i, (name, _) in enumerate(chapters):
    path = ROOT / name
    old = path.read_text(encoding="utf-8")
    root = rel(".", name)
    root = "./" if root == "." else root + "/"
    img = rel("img/title.png", name)
    nav = ('<nav class="nav">' + link("prev", "上一章", i - 1, name)
           + f'<a class="toc" href="{root}"><img src="{img}?v=2" alt="目錄" width="1600" height="409"></a>'
           + link("next", "下一章", i + 1, name) + '</nav>')
    new, n = re.subn(r'<nav class="nav">.*?</nav>', lambda m: nav, old, flags=re.S)
    if n != 2:
        raise SystemExit(f"{name}：應有 2 個導覽，實得 {n}")
    new = re.sub(r"style\.css\?v=\d+", css, new)
    if new != old:
        path.write_text(new, encoding="utf-8")
        print("更新", name)
print(f"共 {len(chapters)} 頁")
