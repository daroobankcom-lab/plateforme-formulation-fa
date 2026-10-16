#!/usr/bin/env python3
"""Assemble un livre Markdown (chapitres/*.md) en un fichier HTML lisible.

Usage :  python3 scripts/build-livre.py content/livres/formulation-cosmetique
Dépendance : le module `markdown` (pip install markdown).

Produit <livre>/livre.html : couverture, page de titre, table des matières
cliquable, chapitres dans l'ordre des fichiers, styles d'impression (A4).
Ce fichier est une version de relecture, NON protégée : le filigrane nominatif
et l'accès protégé ne sont pas encore implémentés.
"""
import html
import json
import re
import sys
from pathlib import Path

import markdown

CSS = """
@page { size: A4; margin: 22mm 20mm; }
body { font-family: Georgia, 'Times New Roman', serif; color: #22302b; line-height: 1.75; max-width: 780px; margin: 0 auto; padding: 24px; }
.couverture { text-align: center; page-break-after: always; min-height: 90vh; display: flex; flex-direction: column; justify-content: center; align-items: center; }
.couverture img { max-width: 100%; max-height: 62vh; border-radius: 8px; box-shadow: 0 6px 24px rgba(0,0,0,.18); }
.couverture h1 { font-size: 2.2em; margin: 28px 0 6px; color: #1e5c4f; }
.couverture .sous { font-style: italic; color: #5b6b64; font-size: 1.1em; }
.couverture .auteur { margin-top: 28px; font-size: 1.1em; }
.page-titre { text-align: center; page-break-after: always; padding-top: 30vh; }
.page-titre h1 { font-size: 2em; color: #1e5c4f; }
.toc { page-break-after: always; }
.toc ol { line-height: 2; }
.toc a { color: #1e5c4f; text-decoration: none; }
h1 { color: #1e5c4f; border-bottom: 2px solid #a67c34; padding-bottom: 6px; margin-top: 56px; page-break-before: always; }
h2 { color: #1e5c4f; margin-top: 36px; }
h3 { color: #22302b; }
img { max-width: 100%; height: auto; display: block; margin: 24px auto; border-radius: 6px; }
table { border-collapse: collapse; width: 100%; margin: 18px 0; font-size: 0.95em; }
th, td { border: 1px solid #cfc6b4; padding: 8px 10px; text-align: left; vertical-align: top; }
th { background: #e7f0e8; }
blockquote { border-inline-start: 4px solid #a67c34; background: #f6ebd6; margin: 18px 0; padding: 10px 16px; }
code { font-family: Consolas, monospace; background: #f1efe9; padding: 1px 4px; border-radius: 3px; }
hr { border: none; border-top: 1px solid #cfc6b4; margin: 36px 0; }
[dir=rtl] body, body[dir=rtl] { font-family: Vazirmatn, Tahoma, 'Noto Naskh Arabic', serif; }
[dir=rtl] blockquote { border-inline-start: 4px solid #a67c34; }
[dir=rtl] th, [dir=rtl] td { text-align: right; }
@media print { body { padding: 0; } .toc a { color: inherit; } }
"""


def slug_id(texte: str, i: int) -> str:
    base = re.sub(r"[^\w\s-]", "", texte, flags=re.UNICODE).strip().lower()
    base = re.sub(r"[\s]+", "-", base)
    return f"c{i}-{base[:40]}" if base else f"c{i}"


def main(dossier: Path) -> None:
    meta = json.loads((dossier / "meta.json").read_text(encoding="utf-8"))
    fichiers = sorted((dossier / "chapitres").glob("*.md"))
    if not fichiers:
        sys.exit(f"Aucun chapitre dans {dossier}/chapitres")

    md = markdown.Markdown(extensions=["tables", "fenced_code", "toc"])
    sections = []
    entrees = []
    for i, f in enumerate(fichiers):
        contenu = f.read_text(encoding="utf-8")
        # Chemins relatifs : les images sont dans <livre>/images/, le HTML est à la racine du livre.
        contenu = contenu.replace("../images/", "images/")
        md.reset()
        corps = md.convert(contenu)
        premier_titre = re.search(r"^#\s+(.+)$", contenu, re.M)
        titre = premier_titre.group(1).strip() if premier_titre else f.stem
        ident = slug_id(titre, i)
        corps = re.sub(r"<h1>", f'<h1 id="{ident}">', corps, count=1)
        sections.append(corps)
        entrees.append((ident, titre))

    langue = meta.get("langue", "fr")
    sens = "rtl" if langue in ("fa", "ar", "he") else "ltr"
    libelles = {
        "fa": {"toc": "فهرست مطالب", "edition": "نسخه مرور — محافظت‌نشده"},
        "fr": {"toc": "Table des matières", "edition": "Version de relecture — non protégée"},
    }.get(langue, {"toc": "Table des matières", "edition": "Version de relecture"})
    couverture = meta.get("couverture", "")
    img_couv = f'<img src="{html.escape(couverture)}" alt="Couverture du livre">' if couverture else ""
    toc = "\n".join(f'<li><a href="#{i}">{html.escape(t)}</a></li>' for i, t in entrees)

    page = f"""<!DOCTYPE html>
<html lang="{html.escape(langue)}" dir="{sens}">
<head>
<meta charset="utf-8">
<title>{html.escape(meta['titre'])}</title>
<style>{CSS}</style>
</head>
<body>
<section class="couverture">
  {img_couv}
  <h1>{html.escape(meta['titre'])}</h1>
  <div class="sous">{html.escape(meta.get('sousTitre', ''))}</div>
  <div class="auteur">{html.escape(meta.get('auteur', ''))}<br><small>{html.escape(meta.get('auteurTitre', ''))}</small></div>
</section>
<section class="page-titre">
  <h1>{html.escape(meta['titre'])}</h1>
  <p class="sous">{html.escape(meta.get('sousTitre', ''))}</p>
  <p>{html.escape(meta.get('auteur', ''))}</p>
  <p><small>{html.escape(meta.get('edition', ''))} · {libelles['edition']}</small></p>
</section>
<section class="toc">
  <h1>{libelles['toc']}</h1>
  <ol>{toc}</ol>
</section>
{''.join(sections)}
</body>
</html>
"""
    sortie = dossier / "livre.html"
    sortie.write_text(page, encoding="utf-8")
    print(f"OK : {sortie} ({len(fichiers)} chapitres)")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
