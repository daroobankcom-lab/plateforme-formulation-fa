#!/usr/bin/env python3
"""Read-only integration, numerical and PDF QA for retinol-fa."""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from decimal import Decimal
from hashlib import sha256
from html.parser import HTMLParser
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
try:
    import pymupdf as fitz
except ModuleNotFoundError:
    venv = ROOT / ".venv/bin/python"
    if venv.exists():
        os.execv(str(venv), [str(venv), *sys.argv])
    raise RuntimeError("Install scripts/requirements-retinol.txt before running retinol-fa QA")

BOOK = ROOT / "content/livres/retinol-fa"
META = json.loads((BOOK / "meta.json").read_text(encoding="utf-8"))
CATALOG = json.loads((ROOT / "data/books.json").read_text(encoding="utf-8"))


def check(condition, message):
    if not condition:
        raise AssertionError(message)


class HTML(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.anchors = []
        self.images = []
        self.toc = []
        self.in_toc = 0
        self.current = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "section" and "toc" in attrs.get("class", "").split():
            self.in_toc += 1
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag == "a":
            href = attrs.get("href", "")
            if href.startswith("#"):
                self.anchors.append(href[1:])
            if self.in_toc and href.startswith("#"):
                self.current = [href[1:], "", ""]
        if tag == "span" and self.current is not None and attrs.get("class") == "toc-t":
            self.current[1] = ""
        if tag == "span" and self.current is not None and attrs.get("class") == "toc-p":
            self.current[2] = ""
        if tag == "img":
            self.images.append(attrs.get("src", ""))

    def handle_data(self, data):
        if self.current is not None:
            if self.lasttag == "span":
                if self.current[1] == "":
                    self.current[1] = data.strip()
                else:
                    self.current[2] = data.strip()

    def handle_endtag(self, tag):
        if tag == "a" and self.current is not None:
            self.toc.append(self.current)
            self.current = None
        if tag == "section" and self.in_toc:
            self.in_toc -= 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--candidate", action="store_true", help="verify build/retinol-fa/retinol-fa.pdf without requiring publication metadata")
    parser.add_argument("--pdf", type=Path, help="override the PDF to verify")
    args = parser.parse_args()
    pdf = args.pdf.resolve() if args.pdf else (ROOT / "build/retinol-fa/retinol-fa.pdf" if args.candidate else BOOK / "retinol-fa.pdf")
    candidate = args.candidate or args.pdf is not None
    chapters = [(BOOK / relative).read_text(encoding="utf-8") for relative in META["chapitres"]]
    check(len(chapters) == 19, "Expected 19 chapter files including front/back matter")
    text = "\n".join(chapters)
    refs = set(re.findall(r"^### (R\d{2}) —", chapters[16], re.M))
    check(len(refs) == 52, f"Expected 52 canonical references, got {len(refs)}")
    citations = set(re.findall(r"\[(R\d{2})\]", text))
    check(citations <= refs, f"Citations missing from bibliography: {citations - refs}")
    check(len(re.findall(r"^### R\d{2} —", chapters[16], re.M)) == len(refs), "Duplicate bibliography IDs")
    for chapter in chapters:
        headings = re.findall(r"^## (.+)$", chapter, re.M)
        check(len(headings) == len(set(headings)), f"Duplicate section heading in {chapter.splitlines()[0]}")
        source = re.split(r"(?m)^## (?:منابع فصل|منابع تکمیلی این بخش)", chapter)[0]
        cited = set(re.findall(r"\[(R\d{2})\]", source))
        if cited and chapter is not chapters[16]:
            listed = set(re.findall(r"^\d+\. \[(R\d{2}) —", chapter, re.M))
            check(cited <= listed, f"Chapter reference list incomplete in {chapter.splitlines()[0]}: {cited - listed}")

    formula_chapters = [chapters[8], chapters[13]]
    formulas = []
    for chapter in formula_chapters:
        for section in re.split(r"(?m)^## ", chapter)[1:]:
            if not re.match(r"(?:۸|۱۳)-[۱-۵] فرمول", section):
                continue
            rows = re.findall(r"^\| [A-D] \| ([^|]+) \| ([0-9]+\.[0-9]{2}) \|", section, re.M)
            if rows:
                formulas.append((section.splitlines()[0], sum(Decimal(value) for _, value in rows)))
                check("پیشنهادی و آزمون‌نشده" in section, f"Formula not marked proposed/untested: {section.splitlines()[0]}")
                active = [(name, Decimal(value)) for name, value in rows if re.search(r"\bRetinol\b|\bRetinal\b|\bRetinyl Palmitate\b", name) and not name.startswith("AC Retinol")]
                if "AC Retinol Liposome OS" in section:
                    grade = [(name, Decimal(value)) for name, value in rows if name.startswith("AC Retinol Liposome OS")]
                    check(len(grade) == 1 and grade[0][1] == Decimal("1.00") and "10%" in grade[0][0], "Commercial grade amount or nominal active is incorrect")
                    check("۰٫۱۰٪ رتینول خالص" in section, "Commercial grade active conversion missing")
                elif active:
                    expected = Decimal("0.08") if "Retinyl Palmitate" in active[0][0] else Decimal("0.05") if "Retinal" in active[0][0] else Decimal("0.10") if section.startswith("۱۳-۱") else Decimal("0.30")
                    check(active[0][1] == expected, f"Unexpected active percentage: {active[0]}")
                if any(name.startswith("Aqua") for name, _ in rows):
                    check("۵٫۵ تا ۶٫۰" in section, f"Aqueous pH target missing: {section.splitlines()[0]}")
    check(len(formulas) == 8, f"Expected eight numeric formulas, got {len(formulas)}")
    check(all(total == Decimal("100.00") for _, total in formulas), f"Formula sums: {formulas}")
    check(text.count("AC Retinol Liposome OS") >= 2, "Commercial liposome grade missing")
    check("Caprylic/Capric Triglyceride, Phospholipids, Retinol" in text, "Commercial liposome INCI missing")
    check("۰٫۰۴۴٪ RE" in text, "Retinyl palmitate RE calculation missing")
    check("۱۲۵ نفر" in chapters[3] and "۱۳۵ نفر" in chapters[3] and "[R25]" in chapters[3], "Creidi population and reference missing")

    html = HTML()
    html.feed((BOOK / "livre.html").read_text(encoding="utf-8"))
    check(len(html.ids) == len(set(html.ids)), "Duplicate HTML IDs")
    check(set(html.anchors) <= set(html.ids), f"Broken internal HTML links: {set(html.anchors) - set(html.ids)}")
    check(len(html.toc) == 19, f"TOC entries: {len(html.toc)}")
    check(all(row[2] for row in html.toc), "TOC page slots are empty")
    for image in html.images:
        check((BOOK / image).exists(), f"Missing HTML image: {image}")
    svgs = list((BOOK / "images/svg").glob("*.svg"))
    check(len(svgs) == 18, f"Expected 18 SVGs, got {len(svgs)}")
    for svg in svgs:
        root = ElementTree.parse(svg).getroot()
        check(root.find("{*}title") is not None, f"SVG title missing: {svg.name}")
        check("data:font/woff2;base64," in svg.read_text(encoding="utf-8"), f"SVG font not embedded: {svg.name}")

    check(pdf.exists(), f"PDF missing: {pdf}")
    doc = fitz.open(pdf)
    check(250 <= len(doc) <= 400, f"Page target not met: {len(doc)}")
    if not candidate:
        check(len(doc) == META["stats"]["pagesReellesPdf"] == META["stats"]["pagesReelles"], "Meta page count mismatch")
        item = next(book for book in CATALOG if book["slug"] == "retinol-fa")
        check(item["pages"] == len(doc), "Catalog page count mismatch")
        check(item["fichier"] == "retinol-fa.pdf" and item["publie"] and item["urlSlug"] == "retinol-and-retinoids-safety-guide", "Catalog download entry or public alias is incorrect")
        check(item["sommaire"] == [re.search(r"^#\s+(.+)$", chapter, re.M).group(1).strip() for chapter in chapters], "Catalog TOC mismatch")
        persian = lambda value: str(value).translate(str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹"))
        glossary = len(re.findall(r"^## بخش ", chapters[15], re.M))
        bibliography = len(re.findall(r"^## بخش ", chapters[16], re.M))
        appendices = len(re.findall(r"^## پیوست ", chapters[17], re.M))
        check(all(value in META["statut"] for value in (f"واژه‌نامهٔ {persian(glossary)} بخش", f"{persian(bibliography)} بخش منابع", f"{persian(appendices)} پیوست")), "Meta section counts do not match source")
    check(doc.metadata["title"] == META["titre"] and doc.metadata["author"] == META["auteur"], "PDF metadata mismatch")
    check(sum(page.get_text().count("100.00") for page in doc) == 8, "A formula total is split or missing in the rendered PDF")
    check(doc[0].get_images() and not doc[0].get_text().strip(), "Cover must be image-only")
    toc = doc.get_toc()
    chapter_titles = [re.search(r"^#\s+(.+)$", chapter, re.M).group(1).strip() for chapter in chapters]
    chapter_toc = [row for row in toc if row[0] == 1 and row[1] in chapter_titles]
    check([row[1] for row in chapter_toc] == chapter_titles, "PDF chapter bookmarks missing or reordered")
    check([row[2] for row in chapter_toc] == list(META["tocPages"].values()), "PDF chapter bookmarks do not match TOC pages")
    check(len(toc) >= 300, f"Expected detailed bookmarks, got {len(toc)}")
    check(0 < META["tocPages"]["chapitre-18"] <= len(doc), "Last chapter page is outside the PDF")
    for index, page in enumerate(doc):
        check(abs(page.rect.width - 595.28) < 1 and abs(page.rect.height - 841.89) < 1, f"Not A4: page {index + 1}")
        if index:
            page_text = page.get_text().strip()
            check(len(page_text) >= 75, f"Blank page {index + 1}")
            if index > 1:
                check(len(page_text) >= 400, f"Nearly empty content or orphaned reference page {index + 1}")
            check("\ufffd" not in page_text, f"Replacement glyph on page {index + 1}")
        for link in page.get_links():
            check(link["kind"] in (fitz.LINK_GOTO, fitz.LINK_URI), f"Non-explicit link: {link}")
            if link["kind"] == fitz.LINK_GOTO:
                check(0 <= link.get("page", -1) < len(doc), f"Invalid link target: {link}")
            else:
                check(link.get("uri", "").startswith("https://"), f"Non-HTTPS URI: {link}")
    toc_links = [link for page in list(doc)[2:4] for link in page.get_links() if link.get("kind") == fitz.LINK_GOTO]
    check(len(toc_links) >= 19, f"TOC links missing: {len(toc_links)}")
    check([link["page"] + 1 for link in toc_links[:19]] == list(META["tocPages"].values()), "TOC links do not land on recorded pages")
    resolver = (ROOT / "lib/files.ts").read_text(encoding="utf-8")
    route = (ROOT / "app/api/books/download/[slug]/route.ts").read_text(encoding="utf-8")
    purchase = (ROOT / "lib/purchase.ts").read_text(encoding="utf-8")
    check(
        '"retinol-and-retinoids-safety-guide") return "retinol-fa"' in resolver
        and 'if (fs.existsSync(dossierEditorial) && fs.statSync(dossierEditorial).isDirectory())' in resolver
        and 'return fs.existsSync(officiel) && fs.statSync(officiel).isFile() ? officiel : null;' in resolver
        and resolver.index('if (fs.existsSync(dossierEditorial)') < resolver.index('const uploadsRoot = path.resolve(racineFichiers())'),
        "Official retinol release must resolve from content/livres before any upload fallback",
    )
    check("const slugAchat = livre.slug;" in route or re.search(r'const slugAchat = \[[^\]]*"retinol-fa"', route), "Purchase lookup must resolve every public alias to its stable catalog slug")
    check(re.search(r'if \(type === "book"\)[\s\S]{0,300}?slug = livre\.slug;', purchase) or 'if (livre.slug === "retinol-fa") slug = livre.slug;' in purchase, "Public-alias purchases must be recorded under the stable catalog slug")
    print(json.dumps({"pages": len(doc), "formulas": len(formulas), "references": len(refs), "bookmarks": len(toc), "links": sum(len(page.get_links()) for page in doc), "sha256": sha256(pdf.read_bytes()).hexdigest()}, ensure_ascii=False))


if __name__ == "__main__":
    main()
