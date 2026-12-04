#!/usr/bin/env python3
"""Structural QA and page rendering for the saved soap-book production PDF."""
import argparse
import collections
import json
import re
from pathlib import Path

import fitz

DIGITS = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--pdf", required=True)
    parser.add_argument("--build-report", required=True)
    parser.add_argument("--report", required=True)
    parser.add_argument("--render-dir")
    args = parser.parse_args()

    doc = fitz.open(args.pdf)
    build = json.loads(Path(args.build_report).read_text(encoding="utf-8"))
    checks = []

    def check(name, condition, detail=None):
        checks.append({"name": name, "pass": bool(condition), "detail": detail})

    sizes = collections.Counter((round(page.rect.width, 2), round(page.rect.height, 2)) for page in doc)
    check("All pages are A4", set(sizes) == {(594.96, 841.92)}, {str(key): value for key, value in sizes.items()})
    check("Final page count matches build", len(doc) == build["pages"], len(doc))
    check("120-page target achieved", len(doc) == 120, len(doc))
    check("Cover has one raster image and no footer text", len(doc[0].get_images(full=True)) == 1 and not doc[0].get_text("text").strip(), {"images": len(doc[0].get_images(full=True)), "text": doc[0].get_text("text")})

    footer_errors = []
    for index in range(1, len(doc)):
        page = doc[index]
        rect = page.rect
        footer = page.get_text("text", clip=fitz.Rect(0, rect.height - 45, rect.width, rect.height)).strip()
        expected = str(index + 1).translate(DIGITS)
        if footer != expected:
            footer_errors.append({"page": index + 1, "expected": expected, "actual": footer})
    check("Every non-cover page has the correct Persian footer number", not footer_errors, footer_errors)

    out_of_bounds = []
    nearly_blank = []
    raster_images = 0
    raster_xrefs = set()
    for index, page in enumerate(doc):
        page_images = page.get_images(full=True)
        raster_images += len(page_images)
        raster_xrefs.update(image[0] for image in page_images)
        text = page.get_text("text")
        clean = re.sub(r"SABOONCHAPTER\d{2}", "", text)
        clean = clean.replace(str(index + 1).translate(DIGITS), "")
        if index > 0 and len(re.sub(r"\s+", "", clean)) < 30 and not page.get_images(full=True) and not page.get_drawings():
            nearly_blank.append({"page": index + 1, "text": clean})
        data = page.get_text("dict")
        for block in data.get("blocks", []):
            if block.get("type") != 0:
                continue
            for line in block.get("lines", []):
                for span in line.get("spans", []):
                    x0, y0, x1, y1 = span["bbox"]
                    if x0 < -0.75 or y0 < -0.75 or x1 > page.rect.width + 0.75 or y1 > page.rect.height + 0.75:
                        out_of_bounds.append({"page": index + 1, "text": span.get("text", "")[:120], "bbox": span["bbox"]})
    check("No unexpected nearly blank page", not nearly_blank, nearly_blank)
    check("No extracted text span lies outside the MediaBox", not out_of_bounds, out_of_bounds[:50])
    check("Seven unique raster assets (cover + six JPGs) appear in eight placements", raster_images == 8 and len(raster_xrefs) == 7, {"placements": raster_images, "unique_xrefs": len(raster_xrefs)})

    toc = doc.get_toc()
    check("PDF has title plus twenty chapter bookmarks", len(toc) == 21, len(toc))
    expected_bookmark_pages = [1] + [build["chapter_pages"][f"{index:02d}"] for index in range(20)]
    check("Bookmark targets match the chapter map", [row[2] for row in toc] == expected_bookmark_pages, {"actual": [row[2] for row in toc], "expected": expected_bookmark_pages})

    links = [(index, link) for index, page in enumerate(doc) for link in page.get_links()]
    kinds = collections.Counter(link["kind"] for _, link in links)
    bad_targets = [{"source_page": index + 1, "link": link} for index, link in links if link["kind"] == fitz.LINK_GOTO and not (0 <= link.get("page", -1) < len(doc))]
    check("All internal link targets are valid", not bad_targets, bad_targets[:20])
    check("602 internal link annotations survived cover merge", kinds[fitz.LINK_GOTO] == 602, dict(kinds))
    external_uris = [link["uri"] for _, link in links if link["kind"] == fitz.LINK_URI]
    check("46 external annotations resolve to 34 unique source URLs", len(external_uris) == 46 and len(set(external_uris)) == 34, {"annotations": len(external_uris), "unique_urls": len(set(external_uris))})
    toc_links = sorted(doc[2].get_links(), key=lambda link: (round(link["from"].y0, 2), link["from"].x0))
    actual_toc_targets = [link.get("page", -1) + 1 for link in toc_links if link["kind"] == fitz.LINK_GOTO]
    expected_toc_targets = [build["chapter_pages"][f"{index:02d}"] for index in range(20)]
    check("Twenty visible TOC links target the serialized chapter pages", actual_toc_targets == expected_toc_targets, {"actual": actual_toc_targets, "expected": expected_toc_targets})

    metadata = doc.metadata
    check("Persian title and author metadata are present", metadata.get("title") == build["metadata"]["title"] and metadata.get("author") == build["metadata"]["author"], metadata)
    check("Untested educational status is embedded in PDF subject", "آزمون نشده" in metadata.get("subject", "") and "فروش" in metadata.get("subject", ""), metadata.get("subject"))

    if args.render_dir:
        render = Path(args.render_dir)
        pages_dir = render / "pages"
        detail_dir = render / "details"
        pages_dir.mkdir(parents=True, exist_ok=True)
        detail_dir.mkdir(parents=True, exist_ok=True)
        for index, page in enumerate(doc):
            page.get_pixmap(matrix=fitz.Matrix(0.5, 0.5), alpha=False).save(pages_dir / f"page-{index + 1:03d}.png")
        detailed = [1, 2, 3, 4, 12, 18, 36, 51, 62, 63, 64, 65, 66, 70, 78, 84, 95, 101, 106, 116, 120]
        for number in detailed:
            doc[number - 1].get_pixmap(matrix=fitz.Matrix(1.25, 1.25), alpha=False).save(detail_dir / f"page-{number:03d}.png")

    report = {
        "book": "saboon-sard-sonati-fa",
        "pdf": args.pdf,
        "pages": len(doc),
        "checks": checks,
        "passed": sum(item["pass"] for item in checks),
        "failed": sum(not item["pass"] for item in checks),
        "link_kinds": dict(kinds),
        "raster_images": raster_images,
        "unique_raster_xrefs": len(raster_xrefs),
        "unique_external_urls": len(set(external_uris)),
        "nearly_blank_pages": nearly_blank,
        "out_of_bounds_count": len(out_of_bounds),
        "render_directory": args.render_dir,
    }
    Path(args.report).write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"pages": len(doc), "passed": report["passed"], "failed": report["failed"], "link_kinds": dict(kinds), "raster_images": raster_images, "nearly_blank": len(nearly_blank), "out_of_bounds": len(out_of_bounds)}, ensure_ascii=False, indent=2))
    if report["failed"]:
        for item in checks:
            if not item["pass"]:
                print("FAIL", item["name"], json.dumps(item["detail"], ensure_ascii=False)[:2000])
        raise SystemExit(1)


if __name__ == "__main__":
    main()
