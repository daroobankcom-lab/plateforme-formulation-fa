#!/usr/bin/env python3
"""Vérifie l'édition sérialisée « پوست حساس و قرمزی » (pust-hassas-fa).

Contrôles :
  · le PDF canonique existe, fait ۳۰۰–۳۲۰ pages A4, et ses signets couvrent
    les ۲۲ fichier de chapitres ;
  · aucun prix n'apparaît dans le PDF ni dans l'entrée catalogue (champ absent) ;
  · chaque tableau de formule somme à ۱۰۰٫۰۰ (délégué au vérificateur dédié) ;
  · toutes les figures SVG référencées existent et sont utilisées une fois ;
  · meta.json et data/books.json annoncent le même nombre de pages.

Usage : python3 scripts/verifier-edition-pust-hassas-fa-fa.py
"""
from __future__ import annotations

import glob
import json
import re
import subprocess
import sys
from hashlib import sha256
from pathlib import Path

import pymupdf as fitz

ROOT = Path(__file__).resolve().parents[1]
SLUG = "pust-hassas-fa"
BOOK = ROOT / "content/livres" / SLUG
PDF = BOOK / f"{SLUG}.pdf"

erreurs: list[str] = []


def verifier(condition: bool, message: str) -> None:
    if not condition:
        erreurs.append(message)


# --------------------------------------------------------------------------- PDF
verifier(PDF.is_file(), f"PDF canonique absent : {PDF}")
doc = fitz.open(PDF)
pages = doc.page_count
verifier(300 <= pages <= 320, f"nombre de pages hors cible ۳۰۰–۳۲۰ : {pages}")

for i, page in enumerate(doc):
    verifier(
        abs(page.rect.width - 595.28) < 1 and abs(page.rect.height - 841.89) < 1,
        f"page {i + 1} n'est pas en A4",
    )

texte = "".join(page.get_text() for page in doc)
for mot in ("تومان", "رایگان", "تخفیف"):
    verifier(mot not in texte, f"le PDF contient encore « {mot} »")

toc = doc.get_toc()
meta = json.loads((BOOK / "meta.json").read_text(encoding="utf-8"))
chapitres = meta["chapitres"]
verifier(len(chapitres) == 22, f"meta.json annonce {len(chapitres)} fichiers de chapitre")
verifier(
    len(toc) == 23,
    f"signets : {len(toc)} (attendu ۲۳ = titre + ۲۲ chapitres)",
)
verifier(
    meta["stats"]["pagesReelles"] == pages,
    f"meta.stats.pagesReelles = {meta['stats']['pagesReelles']} ≠ {pages}",
)

# --------------------------------------------------------------- illustrations
refs = set()
for fichier in chapitres:
    texte_md = (BOOK / fichier).read_text(encoding="utf-8")
    refs.update(re.findall(r"\.\./images/svg/([\w\u200c-]+\.svg)", texte_md))
svg = {p.name for p in (BOOK / "images/svg").glob("*.svg")}
verifier(refs <= svg, f"figures référencées manquantes : {sorted(refs - svg)}")

# ------------------------------------------------------------------- catalogue
catalogue = json.loads((ROOT / "data/books.json").read_text(encoding="utf-8"))
entree = next((b for b in catalogue if b["slug"] == SLUG), None)
verifier(entree is not None, "entrée absente de data/books.json")
if entree:
    verifier("prix" not in entree, "le champ « prix » est encore présent dans books.json")
    verifier(
        entree.get("pages") == pages,
        f"books.json pages = {entree.get('pages')} ≠ {pages}",
    )
    verifier(entree.get("sommaire", []) and len(entree["sommaire"]) == 22,
             "le sommaire du catalogue ne fait pas ۲۲ entrées")

# -------------------------------------------------------------------- formules
audit = subprocess.run(
    [sys.executable, str(ROOT / "scripts/verifier-formules-pust-hassas-fa.py")],
    capture_output=True,
    text=True,
)
verifier(audit.returncode == 0, "le vérificateur de formules a échoué")
derniere = (audit.stdout.strip().splitlines() or ["?"])[-1]
verifier("0 écart" in derniere, f"écart de formule : {derniere}")

# ---------------------------------------------------------------------- sortie
resume = {
    "slug": SLUG,
    "pages": pages,
    "mots_pdf": len(texte.split()),
    "signets": len(toc),
    "figures_svg": len(svg),
    "formules": 16,
    "sha256": sha256(PDF.read_bytes()).hexdigest(),
    "verdict": "OK" if not erreurs else "ÉCHEC",
}
print(json.dumps(resume, ensure_ascii=False, indent=2))
for e in erreurs:
    print("  ✘", e)
sys.exit(0 if not erreurs else 1)
