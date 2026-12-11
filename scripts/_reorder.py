#!/usr/bin/env python3
"""Réordonne et renumérote les sections d'un chapitre persan.

- déplace les blocs « جمع‌بندی » et « پرسش‌های خودآزمایی » juste avant « منابع فصل »
- renumérote toutes les sections « ## N-K » en séquence (K = 1, 2, 3 …)
"""
import re
import sys
from pathlib import Path

PERSIAN = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")


def fa(n):
    return str(n).translate(PERSIAN)


def process(path: Path, chapter_no: int) -> None:
    s = path.read_text(encoding="utf-8")
    idx = s.find("## منابع فصل")
    if idx < 0:
        raise SystemExit(f"pas de bibliographie dans {path}")
    body, tail = s[:idx], s[idx:]
    lines = body.split("\n")
    # découpe en blocs : chaque bloc commence par une ligne « ## … »
    blocks, cur = [], []
    for line in lines:
        if line.startswith("## "):
            if cur:
                blocks.append(cur)
            cur = [line]
        else:
            cur.append(line)
    if cur:
        blocks.append(cur)

    head = []
    sections = []
    late = []
    for b in blocks:
        title = b[0][3:].strip()
        if not re.match(r"^[۰-۹]+-[۰-۹]+", title):
            head.append(b)
            continue
        if "جمع‌بندی" in title or "خودآزمایی" in title:
            late.append(b)
        else:
            sections.append(b)

    ordered = head + sections + late
    n = 0
    out = []
    for b in ordered:
        if re.match(r"^## [۰-۹]+-[۰-۹]+", b[0]):
            n += 1
            b = [re.sub(r"^## [۰-۹]+-[۰-۹]+", f"## {fa(chapter_no)}-{fa(n)}", b[0])] + b[1:]
        out.append(b)
    text = "\n".join("\n".join(b).strip("\n") for b in out).strip("\n") + "\n\n"
    path.write_text(text + tail.lstrip("\n"), encoding="utf-8")
    print(f"{path.name}: {n} sections renumérotées, {len(late)} blocs déplacés")


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        p = Path(arg)
        no = int(re.search(r"(\d\d)-", p.name).group(1)) - 1
        process(p, no)
