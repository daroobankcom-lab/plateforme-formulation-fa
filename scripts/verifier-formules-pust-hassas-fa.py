#!/usr/bin/env python3
"""Vérifie que chaque tableau de formule du livre somme exactement à 100,00 %.

Une formule = un tableau Markdown dont la première colonne contient « فاز »
et qui possède une ligne « جمع ». Le script lit le pourcentage (colonne 3),
tolère les chiffres persans et signale tout écart.
"""
import glob
import re
import sys

PERSIAN = str.maketrans("۰۱۲۳۴۵۶۷۸۹٫", "0123456789.")


def percent(cell: str) -> float | None:
    cell = cell.translate(PERSIAN).replace("٪", "").strip()
    m = re.search(r"\d+(?:\.\d+)?", cell)
    return float(m.group(0)) if m else None


def main() -> int:
    total, bad = 0, 0
    for path in sorted(glob.glob("content/livres/pust-hassas-fa/chapitres/*.md")):
        lines = open(path, encoding="utf-8").read().split("\n")
        i = 0
        while i < len(lines):
            if lines[i].lstrip().startswith("|") and "فاز" in lines[i] and "INCI" in lines[i]:
                block = []
                while i < len(lines) and lines[i].lstrip().startswith("|"):
                    block.append(lines[i])
                    i += 1
                rows = [[c.strip() for c in r.strip().strip("|").split("|")] for r in block[2:]]
                s = 0.0
                declared = None
                for r in rows:
                    if len(r) < 3:
                        continue
                    if "جمع" in r[1] or "جمع" in r[0]:
                        declared = percent(r[2])
                        continue
                    p = percent(r[2])
                    if p is not None:
                        s += p
                total += 1
                ok = abs(s - 100.0) < 0.005
                if not ok:
                    bad += 1
                print(f"{path.split('/')[-1]:22s} formule {total:2d} : somme={s:7.2f} "
                      f"déclaré={declared if declared is not None else '—'} {'OK' if ok else 'ÉCART'}")
                continue
            i += 1
    print(f"\n{total} formules vérifiées, {bad} écart(s).")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
