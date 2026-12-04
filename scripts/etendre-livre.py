#!/usr/bin/env python3
"""Applique un lot de sections à plusieurs chapitres d'un livre.

Entrée : un JSON

    {"<fichier.md>": [{"titre": "…", "corps": "markdown…"}, …], …}

Les sections sont insérées avant `**خط سرخ` ou à la fin, numérotées à la suite
des `## N-M` existants (chiffres persans).

Usage : python3 scripts/etendre-livre.py <slug> <sections.json>
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

FA = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")
AR = str.maketrans("۰۱۲۳۴۵۶۷۸۹", "0123456789")


def fa(n: int) -> str:
    return str(n).translate(FA)


def esc(s: str) -> str:
    s = re.sub(r"(\d)\s*[×]\s*(\d)", r"\1 در \2", s)
    s = re.sub(r"(\d)\s*[÷]\s*(\d)", r"\1 تقسیم بر \2", s)
    return s


def main() -> None:
    slug = sys.argv[1]
    payload = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
    base = Path("content/livres") / slug / "chapitres"
    grand = 0
    for name, blocks in payload.items():
        path = base / name
        if not path.exists():
            print(f"  !! introuvable: {name}")
            continue
        text = path.read_text(encoding="utf-8")
        m = re.search(r"^#\s+(?:فصل\s+)?([۰-۹0-9]+)", text, re.M)
        chap = m.group(1) if m else "۱"
        nums = [int(x.translate(AR)) for x in
                re.findall(r"^##\s+" + re.escape(chap) + r"-([۰-۹0-9]+)", text, re.M)]
        nxt = (max(nums) + 1) if nums else 1
        chunk = []
        for i, b in enumerate(blocks):
            titre = re.sub(r"^@\d+\.\s*", "", b["titre"]).strip()
            chunk.append(f"## {chap}-{fa(nxt + i)} {titre}\n\n{esc(b['corps'].strip())}")
        block = "\n\n".join(chunk)
        if "**خط سرخ" in text:
            j = text.index("**خط سرخ")
            text = text[:j] + block + "\n\n" + text[j:]
        else:
            text = text.rstrip() + "\n\n" + block + "\n"
        path.write_text(text, encoding="utf-8")
        w = len(text.split())
        grand += len(blocks)
        print(f"  {name[:44]:46} +{len(blocks)} → {w:5d}w")
    print(f"{slug}: {grand} sections ajoutées")


if __name__ == "__main__":
    main()
