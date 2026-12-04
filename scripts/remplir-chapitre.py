#!/usr/bin/env python3
"""Ajoute des sections rédigées à un chapitre, avec numérotation automatique.

Les sections sont insérées avant le paragraphe de clôture (`**خط سرخ…`) ou à la
fin du fichier, et numérotées à la suite des sous-titres existants (`## N-M`),
en chiffres persans.

Entrée : un JSON de la forme

    [{"titre": "titre sans numéro", "corps": "markdown…"}, …]

Usage :
    python3 scripts/remplir-chapitre.py <fichier.md> <sections.json>
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

FA = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")
AR = str.maketrans("۰۱۲۳۴۵۶۷۸۹", "0123456789")


def fa(n: int) -> str:
    return str(n).translate(FA)


def esc(s: str) -> str:
    """Garde-fous typographiques RTL : pas de chaînes d'opérateurs symboliques."""
    s = re.sub(r"(\d)\s*[×]\s*(\d)", r"\1 در \2", s)
    s = re.sub(r"(\d)\s*[÷]\s*(\d)", r"\1 تقسیم بر \2", s)
    return s


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("fichier")
    ap.add_argument("sections")
    args = ap.parse_args()

    path = Path(args.fichier)
    text = path.read_text(encoding="utf-8")
    blocks = json.loads(Path(args.sections).read_text(encoding="utf-8"))

    m = re.search(r"^#\s+(?:فصل\s+)?([۰-۹0-9]+)", text, re.M)
    chap = m.group(1) if m else "۱"
    nums = [int(x.translate(AR)) for x in re.findall(r"^##\s+" + re.escape(chap) + r"-([۰-۹0-9]+)", text, re.M)]
    nxt = (max(nums) + 1) if nums else 1

    chunk: list[str] = []
    for i, b in enumerate(blocks):
        titre = re.sub(r"^@\d+\.\s*", "", b["titre"]).strip()
        chunk.append(f"## {chap}-{fa(nxt + i)} {titre}\n\n{esc(b['corps'].strip())}")
    block = "\n\n".join(chunk)

    anchor = "**خط سرخ"
    if anchor in text:
        i = text.index(anchor)
        text = text[:i] + block + "\n\n" + text[i:]
    else:
        text = text.rstrip() + "\n\n" + block + "\n"

    path.write_text(text, encoding="utf-8")
    print(f"{path.name}: +{len(blocks)} sections → {len(text.split())} mots")


if __name__ == "__main__":
    main()
