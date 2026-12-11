#!/usr/bin/env python3
"""Vérifie que chaque tableau de formule (%) d'un livre totalise exactement 100 %.

Lit les chapitres Markdown, repère les tableaux dont l'en-tête contient une colonne
de pourcentage (درصد وزنی / ٪ / %), additionne la colonne et signale tout total qui
n'est pas exactement 100.

Usage : python3 scripts/audit-formules-100.py <slug> [<slug> ...]
"""
import glob
import os
import re
import sys

FA = "۰۱۲۳۴۵۶۷۸۹"
TOT = re.compile(r"جمع|مجموع|تکمیل|Total", re.I)
NUM = re.compile(r"\d+(?:\.\d+)?")
SEP = re.compile(r"^\s*\|?[\s:|-]+\|?\s*$")


def norm(s: str) -> str:
    s = "".join(str(FA.index(c)) if c in FA else c for c in s)
    return s.replace("٫", ".").replace("٬", "").replace("،", "")


def tables(lines):
    """Rend (en-tête, lignes, titre de section) pour chaque tableau Markdown."""
    i, section = 0, ""
    out = []
    while i < len(lines):
        line = lines[i]
        if line.startswith("## "):
            section = line[3:].strip()
        if line.lstrip().startswith("|") and i + 1 < len(lines) and SEP.match(lines[i + 1]):
            head = [c.strip() for c in line.strip().strip("|").split("|")]
            rows, j = [], i + 2
            while j < len(lines) and lines[j].lstrip().startswith("|"):
                rows.append([c.strip() for c in lines[j].strip().strip("|").split("|")])
                j += 1
            out.append((section, head, rows))
            i = j
            continue
        i += 1
    return out


def check(path):
    """Rend la liste des tableaux de formule dont le total n'est pas 100."""
    lines = open(path, encoding="utf-8").read().split("\n")
    bad = []
    for section, head, rows in tables(lines):
        # Seul un tableau dont la colonne s'intitule «درصد وزنی» est une formule
        # complète : c'est la convention de rédaction du livre. Les colonnes
        # «درصد متداول» sont des plages indicatives, hors contrôle de somme.
        col = None
        for k, h in enumerate(head):
            if re.search(r"درصد وزنی", h):
                col = k
                break
        if col is None:
            continue
        total, numeric = 0.0, 0
        for r in rows:
            if len(r) <= col:
                continue
            if TOT.search(r[0]) or TOT.search(" ".join(r)):
                continue
            cell = norm(r[col])
            if "تا" in cell or "–" in cell or "-" in cell:
                continue  # plage, pas une valeur de formule
            m = NUM.search(cell)
            if m:
                total += float(m.group(0))
                numeric += 1
        if numeric >= 3 and abs(total - 100) > 0.01:
            bad.append((section, round(total, 2), numeric))
    return bad


def main():
    slugs = sys.argv[1:] or [os.path.basename(os.path.dirname(p)) for p in
                             glob.glob("content/livres/*/meta.json")]
    problems = 0
    for slug in slugs:
        files = sorted(glob.glob(f"content/livres/{slug}/chapitres/*.md"))
        for f in files:
            for section, total, n in check(f):
                problems += 1
                print(f"{slug}/{os.path.basename(f)} — «{section}»: مجموع {total}٪ ({n} ردیف)")
    print(f"\n{problems} جدول با مجموع نامتعادل" if problems else "\nهمهٔ جدول‌های درصدی ۱۰۰٪ هستند")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
