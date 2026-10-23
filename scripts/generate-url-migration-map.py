#!/usr/bin/env python3
"""Generate the permanent redirect inventory for the English URL migration."""
from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "url-migration-map-en-2026-10-22.csv"
SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def read(name: str):
    return json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))


def main() -> None:
    rows: list[dict[str, str]] = []

    def add(old: str, new: str, page_type: str, note: str) -> None:
        if old == new:
            return
        if old in {row["ancienne_url"] for row in rows}:
            raise ValueError(f"Duplicate legacy route: {old}")
        rows.append({
            "ancienne_url": old,
            "nouvelle_url": new,
            "type_page": page_type,
            "redirection": "permanente (308)",
            "note": note,
        })

    for course in read("courses.json"):
        old_slug = course["slug"]
        new_slug = course.get("urlSlug") or old_slug
        if not SLUG_RE.fullmatch(new_slug):
            raise ValueError(f"Invalid English course URL slug: {new_slug}")
        add(f"/courses/{old_slug}", f"/courses/{new_slug}", "fiche cours", "ancien identifiant conservé en interne")
        add(
            f"/courses/{old_slug}/espace",
            f"/courses/{new_slug}/learn",
            "espace de cours",
            "segment français remplacé par learn",
        )
        add(
            f"/courses/{old_slug}/espace/:lecon",
            f"/courses/{new_slug}/learn/:lesson",
            "leçon de cours",
            "segment français remplacé par learn/:lesson",
        )

    for book in read("books.json"):
        old_slug = book["slug"]
        new_slug = book.get("urlSlug") or old_slug
        if not SLUG_RE.fullmatch(new_slug):
            raise ValueError(f"Invalid English book URL slug: {new_slug}")
        add(f"/books/{old_slug}", f"/books/{new_slug}", "fiche livre", "identifiant de stockage et d’achat inchangé")
        add(
            f"/books/confirmation/{old_slug}",
            f"/books/confirmation/{new_slug}",
            "confirmation livre",
            "identifiant de stockage et d’achat inchangé",
        )

    add("/checkout/succes/:ref", "/checkout/success/:ref", "confirmation de commande", "paramètre de commande conservé")
    add("/checkout/echec", "/checkout/failure", "échec de paiement", "segment français remplacé")
    add(
        "/blog/sensory-evaluation-panel-Quantitative-Descriptive-Analysis-QDA-cosmetics",
        "/blog/cosmetic-sensory-evaluation-panel-quantitative-descriptive-analysis",
        "article de blog",
        "remplacement par un slug anglais normalisé en minuscules",
    )

    rows.sort(key=lambda row: row["ancienne_url"])
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", encoding="utf-8-sig", newline="") as fp:
        writer = csv.DictWriter(fp, fieldnames=list(rows[0].keys()), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(f"Écrit : {OUT.relative_to(ROOT)} ({len(rows)} redirections permanentes)")


if __name__ == "__main__":
    main()
