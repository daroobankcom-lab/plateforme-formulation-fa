#!/usr/bin/env python3
"""Finalize only retinol-fa: real TOC pages, RTL bookmarks, links and footer."""
from __future__ import annotations

import argparse
import json
import re
from html.parser import HTMLParser
from pathlib import Path

import pymupdf as fitz

ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "content/livres/retinol-fa"
PERSIAN = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")


class Headings(HTMLParser):
    def __init__(self):
        super().__init__()
        self.headings = []
        self.current = None
        self.cover = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "section" and "couverture" in attrs.get("class", "").split():
            self.cover += 1
        if tag in ("h1", "h2", "h3") and not self.cover:
            self.current = [int(tag[1]), attrs.get("id", ""), []]

    def handle_data(self, data):
        if self.current is not None:
            self.current[2].append(data)

    def handle_endtag(self, tag):
        if self.current is not None and tag == f"h{self.current[0]}":
            self.headings.append((self.current[0], self.current[1], " ".join("".join(self.current[2]).split())))
            self.current = None
        if tag == "section" and self.cover:
            self.cover -= 1


def headings_from_html():
    parser = Headings()
    parser.feed((BOOK / "livre.html").read_text(encoding="utf-8"))
    return parser.headings


def chapter_pages(doc, meta):
    names = doc.resolve_names()
    pages = {}
    for index, relative in enumerate(meta["chapitres"]):
        key = f'{meta.get("chapterIdPrefix", "chapitre")}-{index:02d}'
        if key not in names:
            raise RuntimeError(f"Missing chapter destination {key}: {relative}")
        page = names[key]["page"] + 1
        if not 1 <= page <= len(doc):
            raise RuntimeError(f"Invalid chapter page {key}: {page}")
        pages[key] = page
    return pages


def outline(doc):
    headings = headings_from_html()
    raw = doc.get_toc()
    if len(headings) != len(raw):
        raise RuntimeError(f"Chromium heading count mismatch: HTML={len(headings)}, PDF={len(raw)}")
    result = []
    for (level, _, title), (raw_level, _, page) in zip(headings, raw, strict=True):
        if level != raw_level:
            raise RuntimeError(f"Chromium heading level mismatch at {title}: {level} != {raw_level}")
        if not 1 <= page <= len(doc):
            raise RuntimeError(f"Invalid outline page: {title}: {page}")
        result.append([level, title, page])
    return result


def update_toc(meta, pages):
    meta["tocPages"] = pages
    (BOOK / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--pages-json", type=Path)
    parser.add_argument("--report", type=Path)
    parser.add_argument("--update-meta", action="store_true")
    args = parser.parse_args()

    meta = json.loads((BOOK / "meta.json").read_text(encoding="utf-8"))
    doc = fitz.open(args.input)
    pages = chapter_pages(doc, meta)
    if args.pages_json:
        args.pages_json.parent.mkdir(parents=True, exist_ok=True)
        args.pages_json.write_text(json.dumps(pages, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.update_meta:
        update_toc(meta, pages)
    if not args.output:
        print(json.dumps({"pages": len(doc), "chapter_pages": pages}, ensure_ascii=False))
        return

    toc = outline(doc)
    chapter_titles = [re.search(r"^#\s+(.+)$", (BOOK / relative).read_text(encoding="utf-8"), re.M).group(1).strip() for relative in meta["chapitres"]]
    chapter_entries = [entry for entry in toc if entry[0] == 1 and entry[1] in chapter_titles]
    if len(chapter_entries) != len(chapter_titles):
        raise RuntimeError(f"Chapter outline mismatch: {len(chapter_entries)} / {len(chapter_titles)}")
    if [entry[2] for entry in chapter_entries] != list(pages.values()):
        raise RuntimeError("Chapter outline page does not match named chapter destination")

    # Convert Chromium's named destinations to explicit GOTO links so every PDF
    # viewer follows the TOC and bibliography links, without duplicating them.
    internal = 0
    external = 0
    for index, page in enumerate(doc):
        for link in list(page.get_links()):
            kind = link.get("kind")
            if kind == fitz.LINK_URI:
                if not link.get("uri", "").startswith(("https://", "http://")):
                    raise RuntimeError(f"Unexpected external link: {link}")
                external += 1
                continue
            if kind not in (fitz.LINK_GOTO, fitz.LINK_NAMED):
                raise RuntimeError(f"Unexpected link kind: {link}")
            target = link.get("page", -1)
            if target < 0 or target >= len(doc):
                raise RuntimeError(f"Invalid internal link target: {link}")
            point = link.get("to", fitz.Point(0, 0))
            if kind == fitz.LINK_NAMED:
                point = point * doc[target].transformation_matrix
            page.delete_link(link)
            page.insert_link({"kind": fitz.LINK_GOTO, "from": link["from"], "page": target, "to": point, "zoom": link.get("zoom", 0)})
            internal += 1

    font_buffer = (BOOK / "fonts/Vazirmatn-Regular.ttf").read_bytes()
    font = fitz.Font(fontbuffer=font_buffer)
    for index, page in enumerate(doc):
        if index == 0:
            continue
        label = str(index + 1).translate(PERSIAN)
        width = font.text_length(label, fontsize=8.5)
        page.insert_font(fontname="VazirFooter", fontbuffer=font_buffer)
        page.insert_text(((page.rect.width - width) / 2, page.rect.height - 15), label, fontname="VazirFooter", fontsize=8.5, color=(0.24, 0.34, 0.30))

    doc.set_toc(toc, collapse=0)
    doc.set_metadata({
        "title": meta["titre"],
        "author": meta["auteur"],
        "subject": "راهنمای علمی رتینوئیدها؛ فرمول‌های پیشنهادی و آزمون‌نشده، بدون ادعای کارایی بالینی یا آماده بودن برای عرضه.",
        "keywords": "رتینول، رتینوئید، فرمولاسیون، پایداری، ایمنی، شواهد بالینی",
        "creator": "isolated retinol-fa production pipeline",
        "producer": "Chromium + PyMuPDF",
    })
    doc.set_language("fa")
    doc.set_pagemode("UseOutlines")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    temp = args.output.with_suffix(".tmp.pdf")
    doc.save(temp, garbage=4, deflate=True, clean=True)
    doc.close()
    temp.replace(args.output)

    final = fitz.open(args.output)
    final_links = [link for page in final for link in page.get_links()]
    if final.get_toc() != toc:
        raise RuntimeError("Final PDF outline does not match source headings")
    if len(final) < 250:
        raise RuntimeError(f"PDF has only {len(final)} pages; minimum is 250")
    if any(link.get("kind") not in (fitz.LINK_GOTO, fitz.LINK_URI) for link in final_links):
        raise RuntimeError("A link is not explicit GOTO or URI")
    if any(link.get("kind") == fitz.LINK_GOTO and not 0 <= link.get("page", -1) < len(final) for link in final_links):
        raise RuntimeError("A final internal link has an invalid target")
    if not final[0].get_images() or final[0].get_text().strip():
        raise RuntimeError("Cover must be image-only")
    if any(len(page.get_text().strip()) < 75 for page in list(final)[1:]):
        raise RuntimeError("An unexpectedly blank page exists")
    report = {
        "book": meta["slug"], "pages": len(final), "chapter_pages": pages,
        "bookmarks": len(toc), "links_total": len(final_links), "internal_links": internal,
        "uri_links": external, "page_sizes_points": sorted({(round(page.rect.width, 2), round(page.rect.height, 2)) for page in final}),
        "cover_image_only": True, "language": "fa", "toc": toc,
    }
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in report.items() if k != "toc"}, ensure_ascii=False))


if __name__ == "__main__":
    main()
