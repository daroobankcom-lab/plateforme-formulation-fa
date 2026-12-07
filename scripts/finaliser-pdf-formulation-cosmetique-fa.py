#!/usr/bin/env python3
"""Merge, paginate and bookmark only the formulation-cosmetique-fa production PDF."""
import argparse
import json
import re
from pathlib import Path

import fitz

PERSIAN_DIGITS = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")


def persian_number(value):
    return str(value).translate(PERSIAN_DIGITS)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--cover", required=True)
    parser.add_argument("--body", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--book-root", required=True)
    parser.add_argument("--font", required=True)
    parser.add_argument("--report", required=True)
    args = parser.parse_args()

    book_root = Path(args.book_root)
    meta = json.loads((book_root / "meta.json").read_text(encoding="utf-8"))
    titles = []
    for relative in meta["chapitres"]:
        text = (book_root / relative).read_text(encoding="utf-8")
        match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
        if not match:
            raise RuntimeError(f"Missing H1: {relative}")
        titles.append(match.group(1).strip())

    body = fitz.open(args.body)
    marker_pages = {}
    for index, page in enumerate(body):
        text = page.get_text("text", clip=fitz.Rect(0,0,page.rect.width,110))
        for marker in re.findall(r"COSMETICCHAPTER(\d{2})", text):
            if marker in marker_pages:
                raise RuntimeError(f"Duplicate marker {marker}")
            marker_pages[marker] = index
    expected = {f"{index:02d}" for index in range(len(titles))}
    if set(marker_pages) != expected:
        raise RuntimeError(f"Marker mismatch: got {sorted(marker_pages)}, expected {sorted(expected)}")

    output = fitz.open()
    cover = fitz.open(args.cover)
    if len(cover) != 1:
        raise RuntimeError("Cover PDF must contain exactly one page")
    output.insert_pdf(cover)
    output.insert_pdf(body)

    # PyMuPDF preserves URI annotations on insert_pdf but drops Chromium's named
    # destinations. Recreate every internal target with the exact one-page offset.
    recreated_internal_links = 0
    for body_index, body_page in enumerate(body):
        for link in body_page.get_links():
            if link.get("kind") not in (fitz.LINK_GOTO, fitz.LINK_NAMED):
                continue
            target = link.get("page", -1)
            if target < 0 or target >= len(body):
                raise RuntimeError(f"Invalid internal link target: {link}")
            output[body_index + 1].insert_link({
                "kind": fitz.LINK_GOTO,
                "from": link["from"],
                "page": target + 1,
                "to": link.get("to", fitz.Point(0, 0)),
                "zoom": link.get("zoom", 0),
            })
            recreated_internal_links += 1

    font_buffer = Path(args.font).read_bytes()
    font = fitz.Font(fontbuffer=font_buffer)
    for index, page in enumerate(output):
        if index == 0:
            continue
        label = persian_number(index + 1)
        width = font.text_length(label, fontsize=8.5)
        page.insert_font(fontname="VazirFooter", fontbuffer=font_buffer)
        page.insert_text((45,page.rect.height-15), "FORMULATION   /   ARIA MORADKHANI", fontsize=6, color=(0.46,0.54,0.51))
        page.insert_text(
            ((page.rect.width - width) / 2, page.rect.height - 15),
            label,
            fontname="VazirFooter",
            fontsize=8.5,
            color=(0.24, 0.34, 0.30),
        )

    toc = [[1, meta["titre"], 1]]
    chapter_pages = {}
    for index, title in enumerate(titles):
        key = f"{index:02d}"
        final_page = marker_pages[key] + 2
        chapter_pages[key] = final_page
        toc.append([1, title, final_page])
    output.set_toc(toc, collapse=0)
    output.set_metadata({
        "title": meta["titre"],
        "author": meta["auteur"],
        "subject": "اصول طراحی، ساخت، پایداری و ارزیابی ایمنی؛ مثال‌های آموزشی فرضی.",
        "keywords": "امولسیون، رئولوژی، فرمولاسیون، پایداری، کنترل کیفیت",
        "creator": "isolated formulation-cosmetique-fa production pipeline",
        "producer": "Chromium + PyMuPDF",
    })
    output.set_language("fa")
    output.set_pagemode("UseOutlines")
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    temporary = output_path.with_suffix(".tmp.pdf")
    output.save(temporary, garbage=4, deflate=True, clean=True)
    output.close()
    body.close()
    cover.close()
    temporary.replace(output_path)

    final = fitz.open(output_path)
    links = [link for page in final for link in page.get_links()]
    report = {
        "book": meta["slug"],
        "output": str(output_path),
        "pages": len(final),
        "chapter_pages": chapter_pages,
        "bookmarks": final.get_toc(),
        "links_total": len(links),
        "internal_links": sum(1 for link in links if link.get("kind") in (fitz.LINK_GOTO, fitz.LINK_NAMED)),
        "recreated_internal_links": recreated_internal_links,
        "uri_links": sum(1 for link in links if link.get("kind") == fitz.LINK_URI),
        "page_sizes_points": sorted({(round(page.rect.width, 2), round(page.rect.height, 2)) for page in final}),
        "metadata": final.metadata,
    }
    final.close()
    Path(args.report).write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"pages": report["pages"], "chapter_pages": chapter_pages, "links_total": len(links)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
