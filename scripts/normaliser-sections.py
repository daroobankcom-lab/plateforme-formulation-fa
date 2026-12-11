#!/usr/bin/env python3
"""یکسان‌سازی ساختار بخش‌های فصل‌های کتاب.

شمارهٔ بخش‌ها را به‌ترتیب `NN-1`، `NN-2` … بازنویسی می‌کند، بخش «جمع‌بندی»
را به پایان متن (پیش از «منابع فصل») منتقل می‌کند و شمارهٔ پیشوند عنوان را
حذف می‌کند.

کاربرد:
    python3 scripts/normaliser-sections.py <book-dir>
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

FA = "۰۱۲۳۴۵۶۷۸۹"


def fa(n: int) -> str:
    return "".join(FA[int(d)] for d in str(n))


def normalize(text: str, chapter: int) -> str:
    idx = text.find("## منابع فصل")
    if idx < 0:
        return text
    body, refs = text[:idx].rstrip(), text[idx:].strip()
    parts = re.split(r"(?m)^## (.+)$", body)
    if len(parts) < 3:
        return text
    head = parts[0].rstrip()
    items = [(parts[k].strip(), parts[k + 1]) for k in range(1, len(parts), 2)]
    summary = [x for x in items if "جمع‌بندی" in x[0]]
    others = [x for x in items if "جمع‌بندی" not in x[0]]
    ordered = others + summary[:1]
    out = [head]
    for n, (title, chunk) in enumerate(ordered, 1):
        title = re.sub(r"^\d+-\d+\s+", "", title)
        out.append(f"## {fa(chapter)}-{fa(n)} {title}")
        if chunk.strip():
            out.append(chunk.strip("\n"))
    out.append(refs)
    return "\n\n".join(out).rstrip() + "\n"


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 1
    base = Path(sys.argv[1]) / "chapitres"
    changed = 0
    for path in sorted(base.glob("*.md")):
        m = re.match(r"^(\d+)-", path.name)
        if not m or int(m.group(1)) == 0:
            continue
        text = path.read_text(encoding="utf-8")
        new = normalize(text, int(m.group(1)))
        if new != text:
            path.write_text(new, encoding="utf-8")
            changed += 1
            print(f"{path.name}: بازنویسی شماره‌ها")
    print(f"{changed} فایل یکسان‌سازی شد.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
