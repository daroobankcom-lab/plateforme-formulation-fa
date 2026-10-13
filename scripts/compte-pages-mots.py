#!/usr/bin/env python3
"""Estime la pagination d'un livre Markdown de la collection (persan, RTL).

Usage :
    python3 scripts/compte-pages-mots.py content/livres/zad-aftab-spf-fa
    python3 scripts/compte-pages-mots.py content/livres/formulation-cosmetique-fa --detail

Modèle de conversion (barème du prompt maître, §5) :
    1 page A4 ≈ 310 mots en persan (Vazirmatn 11–11,5 pt, interligne 1,8)
    + 0,25 page par tableau Markdown
    + 0,35 page par illustration ![...](...)
Le total est une ESTIMATION de travail : il sert à détecter un chapitre trop court ou trop long
et à vérifier la fourchette 100–150 pages AVANT la mise en page.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

MOTS_PAR_PAGE = 310.0
PAGES_PAR_TABLEAU = 0.25
PAGES_PAR_IMAGE = 0.35


def compter(texte: str) -> tuple[int, int, int]:
    """Retourne (mots, tableaux, images) d'un contenu Markdown."""
    mots = len(re.findall(r"\S+", texte))
    # Un tableau = un bloc de lignes commençant par | (on compte les en-têtes de blocs)
    lignes = texte.splitlines()
    tableaux = 0
    dans_tableau = False
    for ligne in lignes:
        est_ligne_tableau = ligne.strip().startswith("|")
        if est_ligne_tableau and not dans_tableau:
            tableaux += 1
        dans_tableau = est_ligne_tableau
    images = len(re.findall(r"!\[[^\]]*\]\([^)]+\)", texte))
    return mots, tableaux, images


def pages(mots: int, tableaux: int, images: int) -> float:
    return mots / MOTS_PAR_PAGE + tableaux * PAGES_PAR_TABLEAU + images * PAGES_PAR_IMAGE


def main() -> int:
    ap = argparse.ArgumentParser(description="Estimation de pagination d'un livre de la collection.")
    ap.add_argument("dossier", type=Path, help="ex. content/livres/zad-aftab-spf-fa")
    ap.add_argument("--detail", action="store_true", help="affiche le détail par chapitre")
    args = ap.parse_args()

    dossier: Path = args.dossier
    chapitres = dossier / "chapitres"
    if not chapitres.is_dir():
        if (dossier / "00-plan.md").exists():
            print(f"… {dossier} : aucune rédaction commencée (structure dans 00-plan.md).")
            return 0
        print(f"✗ Pas de dossier « chapitres » dans {dossier}", file=sys.stderr)
        return 2

    fichiers = sorted(chapitres.glob("*.md"))
    if not fichiers:
        print(f"✗ Aucun chapitre dans {chapitres} — structure en attente de rédaction.")

    total_mots = total_tab = total_img = 0
    lignes = []
    for f in fichiers:
        texte = f.read_text(encoding="utf-8")
        m, t, i = compter(texte)
        p = pages(m, t, i)
        total_mots += m
        total_tab += t
        total_img += i
        lignes.append((f.name, m, t, i, p))
        if args.detail:
            print(f"{f.name:42s} {m:6d} mots  {t:3d} tab.  {i:3d} fig.  ≈ {p:5.1f} p.")

    total_pages = pages(total_mots, total_tab, total_img)
    print("-" * 78)
    print(f"{dossier} : {len(fichiers)} chapitre(s)")
    print(f"  mots : {total_mots} | tableaux : {total_tab} | illustrations : {total_img}")
    print(f"  pagination estimée : ≈ {total_pages:.0f} pages")
    print("  rappel du barème : 100–150 pages au total, 10–15 pages par chapitre")

    # Comparaison avec l'objectif déclaré dans meta.json
    meta_f = dossier / "meta.json"
    if meta_f.exists():
        meta = json.loads(meta_f.read_text(encoding="utf-8"))
        print(f"  objectif déclaré (meta.json) : {meta.get('objectifPages', '—')}")
        print(f"  statut : {meta.get('statut', '—')}")

    if not args.detail and lignes:
        courts = [n for n, _, _, _, p in lignes if p < 8]
        longs = [n for n, _, _, _, p in lignes if p > 17]
        if courts:
            print(f"  ⚠ chapitres courts (< 8 p.) : {', '.join(courts)}")
        if longs:
            print(f"  ⚠ chapitres longs (> 17 p.) : {', '.join(longs)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
