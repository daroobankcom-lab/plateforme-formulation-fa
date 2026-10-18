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
@page { size: A4; margin: 18mm 16mm; }
* { box-sizing: border-box; }
body { font-family: Georgia, 'Times New Roman', serif; color: #22302b; font-size: 14px; line-height: 1.8; max-width: 840px; margin: 0 auto; padding: 24px; overflow-wrap: break-word; }
p { margin-block: .72em; text-align: start; }
.couverture { text-align: center; page-break-after: always; min-height: 90vh; display: flex; flex-direction: column; justify-content: center; align-items: center; }
.couverture img { max-width: 100%; max-height: 62vh; border-radius: 8px; box-shadow: 0 6px 24px rgba(0,0,0,.18); }
.couverture h1 { font-size: 2.2em; margin: 28px 0 6px; color: #1e5c4f; }
.couverture .sous { font-style: italic; color: #5b6b64; font-size: 1.1em; }
.couverture .auteur { margin-top: 28px; font-size: 1.1em; }
.page-titre { text-align: center; page-break-after: always; padding-top: 30vh; }
.page-titre h1 { font-size: 2em; color: #1e5c4f; }
.toc { page-break-after: always; }
.toc ol { line-height: 2; padding-inline-start: 1.6em; }
.toc a { color: #1e5c4f; text-decoration: none; }
h1 { color: #1e5c4f; font-size: 1.8em; line-height: 1.45; border-bottom: 2px solid #a67c34; padding-bottom: 6px; margin-top: 56px; page-break-before: always; break-after: avoid; }
h2 { color: #1e5c4f; font-size: 1.35em; line-height: 1.5; margin-top: 36px; break-after: avoid; }
h3 { color: #22302b; font-size: 1.1em; line-height: 1.5; break-after: avoid; }
img { max-width: 100%; height: auto; display: block; margin: 24px auto; border-radius: 6px; }
figure.illustration { max-width: 100%; margin: 24px auto; padding: 10px; border: 1px solid #e1dbd0; border-radius: 10px; background: #fff; text-align: center; break-inside: avoid; page-break-inside: avoid; }
figure.illustration img { display: block; width: auto; max-width: 100%; max-height: 82vh; height: auto; margin: 0 auto; border-radius: 4px; }
figure.illustration figcaption { margin-block-start: 10px; color: #5b6b64; font-size: .91em; line-height: 1.6; text-align: center; }
.table-scroll { max-width: 100%; width: 100%; margin: 18px 0 24px; overflow-x: auto; overscroll-behavior-inline: contain; -webkit-overflow-scrolling: touch; border: 1px solid #cfc6b4; border-radius: 10px; background: #fff; scroll-padding-inline: 12px; }
.table-scroll:focus-visible { outline: 2px solid #1e5c4f; outline-offset: 2px; }
table { border-collapse: collapse; width: max-content; min-width: 100%; margin: 0; font-size: .93em; line-height: 1.6; }
th, td { border: 1px solid #e1dbd0; padding: 9px 11px; text-align: start; vertical-align: top; min-width: 7rem; max-width: 24rem; overflow-wrap: anywhere; }
th { background: #e7f0e8; border-bottom: 2px solid #9dc4ab; font-weight: 700; }
tbody tr:nth-child(even) td { background: #fbf9f5; }
caption { caption-side: top; padding: 8px; font-weight: 700; text-align: start; }
blockquote { border-inline-start: 4px solid #a67c34; background: #f6ebd6; margin: 18px 0; padding: 10px 16px; }
code { font-family: Consolas, monospace; background: #f1efe9; padding: 1px 4px; border-radius: 3px; }
hr { border: none; border-top: 1px solid #cfc6b4; margin: 36px 0; }
[dir=rtl] body { font-family: Vazirmatn, Tahoma, 'Noto Naskh Arabic', 'DejaVu Sans', serif; }
@media (max-width: 640px) { body { padding: 16px; } figure.illustration { padding: 6px; } th, td { padding: 8px; } }
@media print {
  body { max-width: none; padding: 0; font-size: 11pt; }
  .toc a { color: inherit; }
  .table-scroll { overflow: visible; border: 0; border-radius: 0; margin: 14px 0; break-inside: avoid; page-break-inside: avoid; }
  .table-scroll table { width: 100%; min-width: 0; table-layout: fixed; font-size: 8.5pt; }
  thead { display: table-header-group; }
  tr { break-inside: avoid; page-break-inside: avoid; }
  th, td { min-width: 0; max-width: none; padding: 4px 5px; overflow-wrap: anywhere; }
  figure.illustration { border: 0; padding: 0; background: transparent; margin: 16px auto; }
  figure.illustration img { max-height: 72vh; }
}
"""


def slug_id(texte: str, i: int) -> str:
    base = re.sub(r"[^\w\s-]", "", texte, flags=re.UNICODE).strip().lower()
    base = re.sub(r"[\s]+", "-", base)
    return f"c{i}-{base[:40]}" if base else f"c{i}"


def namespace_fragment_ids(
    corps: str, chapitre_id: str, aliases: dict[str, str] | None = None
) -> str:
    """Make Markdown-generated heading IDs unique across the assembled book."""
    id_attr = re.compile(r"(?P<prefix>\bid\s*=\s*)(?P<quote>[\"'])(?P<value>[^\"']*)(?P=quote)", re.I)
    href_attr = re.compile(r"(?P<prefix>\bhref\s*=\s*)(?P<quote>[\"'])(?P<value>#[^\"']*)(?P=quote)", re.I)
    counts: dict[str, int] = {}
    renamed: dict[str, str] = dict(aliases or {})

    def prefix_id(match: re.Match[str]) -> str:
        value = match.group("value")
        if value == chapitre_id:
            return match.group(0)
        counts[value] = counts.get(value, 0) + 1
        suffix = f"-{counts[value]}" if counts[value] > 1 else ""
        unique = f"{chapitre_id}-{value}{suffix}"
        renamed.setdefault(value, unique)
        return f"{match.group('prefix')}{match.group('quote')}{unique}{match.group('quote')}"

    corps = id_attr.sub(prefix_id, corps)

    def prefix_fragment(match: re.Match[str]) -> str:
        fragment = match.group("value")[1:]
        target = renamed.get(fragment)
        if target is None:
            return match.group(0)
        return f"{match.group('prefix')}{match.group('quote')}#{target}{match.group('quote')}"

    return href_attr.sub(prefix_fragment, corps)

def wrap_illustrations(corps: str) -> str:
    """Group standalone images with their following italic caption, when present."""
    image_block = re.compile(
        r"<p>\s*(<img\b[^>]*>)\s*</p>(?:\s*<p>\s*(<em>.*?</em>|<strong>.*?</strong>)\s*</p>)?",
        re.IGNORECASE | re.DOTALL,
    )

    def replace(match: re.Match[str]) -> str:
        image = match.group(1)
        caption = match.group(2)
        caption_html = f"\n  <figcaption>{caption}</figcaption>" if caption else ""
        return f'<figure class="illustration">\n  {image}{caption_html}\n</figure>'

    return image_block.sub(replace, corps)


def wrap_tables(corps: str, langue: str) -> str:
    """Make wide tables keyboard-scrollable and visually distinct from prose."""
    table_block = re.compile(r"<table\b[^>]*>.*?</table>", re.IGNORECASE | re.DOTALL)
    if langue == "fa":
        label = "جدول داده؛ برای دیدن ستون‌های بیشتر پیمایش کنید"
    else:
        label = "Tableau de données ; faites défiler horizontalement si nécessaire"
    label = html.escape(label, quote=True)
    return table_block.sub(
        lambda match: (
            f'<div class="table-scroll" role="group" tabindex="0" aria-label="{label}">\n'
            f'{match.group(0)}\n</div>'
        ),
        corps,
    )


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
        corps = wrap_illustrations(corps)
        corps = wrap_tables(corps, meta.get("langue", "fr"))
        premier_titre = re.search(r"^#\s+(.+)$", contenu, re.M)
        titre = premier_titre.group(1).strip() if premier_titre else f.stem
        ident = slug_id(titre, i)
        h1_tag = re.search(r"<h1\b[^>]*>", corps, re.I)
        old_h1_id = None
        if h1_tag:
            old_id_match = re.search(r"\bid=[\"']([^\"']+)[\"']", h1_tag.group(0), re.I)
            if old_id_match:
                old_h1_id = old_id_match.group(1)
            corps = re.sub(r"<h1\b[^>]*>", f'<h1 id="{ident}">', corps, count=1, flags=re.I)
        aliases = {old_h1_id: ident} if old_h1_id else None
        corps = namespace_fragment_ids(corps, ident, aliases)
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
