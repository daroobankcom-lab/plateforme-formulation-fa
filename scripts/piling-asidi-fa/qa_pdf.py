#!/usr/bin/env python3
"""Independent release QA for the final Persian PDF artifact.

Checks the actual PDF (not only builder state): metadata/catalog, outline and
printed-TOC targets, every citation target, source URLs, pixel-identical image
placements, embedded font programs, per-page Unicode extraction, page bounds,
and rasterized review sheets for all pages.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from datetime import datetime, timezone
import hashlib
from io import BytesIO
import json
import os
from pathlib import Path
import re
import sys
import unicodedata

from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont
import pymupdf

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from book_config import AUTHOR, MAX_PDF_PAGES, MIN_PDF_PAGES, SOURCE_COUNT, SUBTITLE, TITLE
from book_markdown import figure_entries, parse_chapter
from build_pdf import A4, FRONT_TABLE_COUNT, chapter_paths, printed_toc_entries
from persian_text import _CITATION_RE, EN_DIGITS, fa_num, normalized_space, parse_inline, plain_text

ROOT = SCRIPT_DIR.parents[1]
PROD = ROOT / "content/livres/piling-asidi-fa/production"
QA = PROD / "qa"
PDF = PROD / "piling-asidi-fa.pdf"
SHOTS = Path(os.environ.get("PDF_QA_SCREENSHOT_DIR", "/tmp/piling-asidi-pdf-qa"))
DIGIT_TRANS = str.maketrans("۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩", "01234567890123456789")
BASE14 = {
    "Helvetica", "Helvetica-Bold", "Helvetica-Oblique", "Helvetica-BoldOblique",
    "Times-Roman", "Times-Bold", "Times-Italic", "Times-BoldItalic",
    "Courier", "Courier-Bold", "Courier-Oblique", "Courier-BoldOblique", "Symbol", "ZapfDingbats",
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def logical_tokens(text: str) -> list[str]:
    """Normalize extractable words without assuming visual bidi span order."""
    text = unicodedata.normalize("NFKC", text).translate(DIGIT_TRANS).lower()
    # PDF text extractors may join a heading number or Latin run directly to its
    # Persian neighbour. Script boundaries are logical token boundaries here.
    text = re.sub(
        r"(?<=[a-zα-ω0-9])(?=[\u0600-\u06ff])|(?<=[\u0600-\u06ff])(?=[a-zα-ω0-9])",
        " ", text,
    )
    return re.findall(r"[^\W_]+", text, re.UNICODE)


def pixel_sha256(source: Path | bytes) -> tuple[str, tuple[int, int]]:
    stream = BytesIO(source) if isinstance(source, bytes) else source
    with Image.open(stream) as image:
        rgb = image.convert("RGB")
        return hashlib.sha256(rgb.tobytes()).hexdigest(), image.size


def mask_non_citations(text: str) -> str:
    for pattern in (r"\[[^\]]+\]\([^)]+\)", r"`[^`]*`", r"<https?://[^>]+>"):
        text = re.sub(pattern, lambda match: " " * len(match.group(0)), text)
    return text


def ast_texts(block) -> list[str]:
    if block.kind in {"paragraph", "heading"}:
        return [block.text]
    if block.kind in {"quote", "list"}:
        return [text for item in block.items
                for text in [item["text"], *item.get("extra", [])]]
    if block.kind == "table":
        return [cell for row in block.rows for cell in row]
    return []


def audit_pdf(*, render: bool = True) -> dict:
    build = json.loads((QA / "pdf-build.json").read_text(encoding="utf-8"))
    blocks = json.loads((QA / "pdf-layout-blocks.json").read_text(encoding="utf-8"))
    lines = json.loads((QA / "pdf-layout-lines.json").read_text(encoding="utf-8"))
    manifest = json.loads((PROD / "images/figure-manifest.json").read_text(encoding="utf-8"))
    source_payload = json.loads((PROD / "sources.json").read_text(encoding="utf-8"))
    sources = source_payload["sources"]
    content = json.loads((QA / "content-audit.json").read_text(encoding="utf-8"))
    chapters = [parse_chapter(path) for path in chapter_paths()]
    author_chapter = next(chapter for chapter in chapters if chapter.number == "99")
    body_chapters = [chapter for chapter in chapters if chapter.number != "99"]

    assert PDF.stat().st_size == build["bytes"] and sha256(PDF) == build["sha256"], "Stale PDF build report"
    assert len(blocks) == build["qa_block_count"] and len(blocks) > 0
    assert len(lines) == build["qa_line_count"] and len(lines) > 0
    assert all(normalized_space(item["source"]) == normalized_space(item["rendered"])
               for item in blocks), "Builder logical-text mismatch"

    doc = pymupdf.open(PDF)
    assert doc.is_pdf and not doc.needs_pass and not doc.is_encrypted and not doc.is_repaired
    assert len(doc) == build["pages"] and MIN_PDF_PAGES <= len(doc) <= MAX_PDF_PAGES
    manuscript_tables = sum(block.kind == "table" for chapter in chapters for block in chapter.blocks)
    assert manuscript_tables == content["tables"]
    assert build["tables"] == manuscript_tables + FRONT_TABLE_COUNT
    assert build["figures"] == manifest["count"] == len(manifest["figures"])
    assert doc.metadata["title"] == TITLE and doc.metadata["author"] == AUTHOR
    assert doc.metadata["subject"] == SUBTITLE
    expected_creation = datetime.fromtimestamp(build["source_date_epoch"], timezone.utc).strftime(
        "D:%Y%m%d%H%M%S+00'00'"
    )
    assert doc.metadata["creationDate"] == expected_creation

    catalog = doc.pdf_catalog()
    assert doc.xref_get_key(catalog, "Lang") == ("string", "fa-IR")
    assert doc.xref_get_key(catalog, "PageMode") == ("name", "/UseOutlines")
    assert doc.xref_get_key(catalog, "PageLayout") == ("name", "/OneColumn")
    pref_type, pref_value = doc.xref_get_key(catalog, "ViewerPreferences")
    assert pref_type == "xref"
    pref_xref = int(pref_value.split()[0])
    assert doc.xref_get_key(pref_xref, "DisplayDocTitle") == ("bool", "true")

    # Outline titles, levels and destinations must equal the parsed manuscript.
    page_map = build["page_map"]
    assert (page_map["title-page"] < page_map["legal-note"] < page_map["ch99"]
            < page_map["reading-guide"] < page_map["toc"] < page_map["figure-index"]
            < page_map["ch00"]), "Front-author or navigation order is wrong"
    expected_outline = [
        (1, TITLE, page_map["title-page"]),
        (1, "یادداشت نسخه، مسئولیت و ایمنی", page_map["legal-note"]),
    ]
    for heading in author_chapter.headings:
        expected_outline.append((heading.level, plain_text(parse_inline(heading.text)),
                                 page_map[heading.ident]))
    expected_outline.extend([
        (1, "راهنمای استفاده از کتاب", page_map["reading-guide"]),
        (1, "فهرست مطالب", page_map["toc"]),
        (1, "فهرست شکل‌ها و کارت‌های ممیزی", page_map["figure-index"]),
    ])
    for chapter in body_chapters:
        for heading in chapter.headings:
            expected_outline.append((heading.level, plain_text(parse_inline(heading.text)),
                                     page_map[heading.ident]))
    actual_outline = [tuple(entry) for entry in doc.get_toc()]
    assert actual_outline == expected_outline and len(actual_outline) == len(expected_outline)

    toc_entries = printed_toc_entries(chapters)
    expected_toc_entries = len(toc_entries)
    toc_pages = set(build["toc_pages"])
    figure_index_pages = set(build["figure_index_pages"])
    assert toc_pages and figure_index_pages and not (toc_pages & figure_index_pages)
    assert min(toc_pages) == page_map["toc"] and max(toc_pages) < min(figure_index_pages)
    assert min(figure_index_pages) == page_map["figure-index"] and max(figure_index_pages) < page_map["ch00"]
    ast_internal = [
        run.style.link for chapter in chapters for block in chapter.blocks
        for text in ast_texts(block) for run in parse_inline(text)
        if run.style.link and not run.style.link.startswith(("https://", "http://", "mailto:"))
    ]
    assert len(ast_internal) == content["printed_citation_links"]
    assert all(re.fullmatch(r"ref-[0-9]+", target) for target in ast_internal)
    expected_citation_tokens = Counter(
        match.group(0) for chapter in chapters for block in chapter.blocks
        if block.kind not in {"image", "equation"} for text in ast_texts(block)
        for match in _CITATION_RE.finditer(mask_non_citations(text))
    )
    actual_citation_tokens = Counter(
        match.group(0) for line in lines
        for match in _CITATION_RE.finditer(line.get("citation_text", line["text"]))
    )
    assert sum(expected_citation_tokens.values()) == content["citation_tokens"]
    assert actual_citation_tokens == expected_citation_tokens, (
        "Citation split across PDF lines", expected_citation_tokens - actual_citation_tokens
    )
    expected_urls = {source["url"] for source in sources if source.get("url")}
    assert source_payload["count"] == len(sources) == SOURCE_COUNT
    assert len(expected_urls) == len(sources)

    actual_toc_targets: list[int] = []
    actual_figure_targets: list[int] = []
    citation_links = 0
    uri_annotations: list[str] = []
    for page_number, page in enumerate(doc, 1):
        page_rect = page.rect
        for link in page.get_links():
            rect = link["from"]
            assert not rect.is_empty and page_rect.contains(rect), (page_number, link)
            if link["kind"] == pymupdf.LINK_GOTO:
                target_page = link["page"]
                assert 0 <= target_page < len(doc)
                assert doc[target_page].rect.contains(link["to"])
                label = page.get_textbox(rect).strip()
                if page_number in toc_pages or page_number in figure_index_pages:
                    # The printed Persian page label is inside each navigation hit box.
                    assert label.startswith(fa_num(target_page + 1)), (page_number, label, target_page + 1)
                    if page_number in toc_pages:
                        actual_toc_targets.append(target_page + 1)
                    else:
                        actual_figure_targets.append(target_page + 1)
                else:
                    assert re.fullmatch(r"[0-9۰-۹]+", label), (page_number, label)
                    source_number = int(label.translate(EN_DIGITS))
                    assert 1 <= source_number <= len(sources)
                    assert target_page == page_map[f"ref-{source_number}"] - 1, (page_number, label)
                    citation_links += 1
            elif link["kind"] == pymupdf.LINK_URI:
                assert link["uri"] in expected_urls, link["uri"]
                uri_annotations.append(link["uri"])
            else:
                raise AssertionError(f"Unexpected link kind on page {page_number}: {link}")
    expected_figures = figure_entries(body_chapters)
    assert actual_toc_targets == [page_map[entry["ident"]] for entry in toc_entries]
    assert actual_figure_targets == [page_map[entry["ident"]] for entry in expected_figures]
    printed_toc_links = len(actual_toc_targets)
    figure_index_links = len(actual_figure_targets)
    assert printed_toc_links == expected_toc_entries
    assert figure_index_links == manifest["count"]
    assert citation_links == len(ast_internal)
    assert set(uri_annotations) == expected_urls
    assert len(uri_annotations) >= len(expected_urls)

    # A manuscript heading must never be the final laid-out line of a page.
    lines_by_page: dict[int, list[dict]] = defaultdict(list)
    for line in lines:
        lines_by_page[line["page"]].append(line)
    orphan_headings = [
        {"page": page_number, **page_lines[-1]}
        for page_number, page_lines in sorted(lines_by_page.items())
        if page_number >= 15 and page_lines[-1]["kind"] in {"h2", "h3", "h4"}
    ]
    assert not orphan_headings, f"Orphan PDF headings: {orphan_headings}"

    # Every raster asset must be pixel-identical to its source and appear once,
    # in manuscript order and with undistorted geometry.
    expected_pixels: dict[str, tuple[str, tuple[int, int]]] = {}
    for entry in manifest["figures"]:
        digest, size = pixel_sha256(PROD / entry["png"])
        expected_pixels[digest] = (entry["id"], size)
    author_path = PROD / "images/auteur.jpg"
    digest, size = pixel_sha256(author_path)
    expected_pixels[digest] = ("auteur", size)
    placements: list[dict] = []
    seen_xrefs: set[int] = set()
    for page_number, page in enumerate(doc, 1):
        for image_info in page.get_images(full=True):
            xref = image_info[0]
            assert xref not in seen_xrefs, f"Duplicate image placement xref {xref}"
            seen_xrefs.add(xref)
            extracted = doc.extract_image(xref)["image"]
            actual_digest, actual_size = pixel_sha256(extracted)
            assert actual_digest in expected_pixels, (page_number, xref, actual_size)
            asset_id, original_size = expected_pixels[actual_digest]
            assert actual_size == original_size
            rects = page.get_image_rects(xref)
            assert len(rects) == 1 and page.rect.contains(rects[0])
            rect = rects[0]
            assert abs((rect.width / rect.height) - (original_size[0] / original_size[1])) < 0.002
            placements.append({
                "id": asset_id, "page": page_number, "xref": xref,
                "pixels": list(original_size),
                "rect": [round(value, 3) for value in rect],
            })
    expected_image_order = ["auteur"] + [
        block.meta["path"].stem for chapter in body_chapters for block in chapter.blocks
        if block.kind == "image"
    ]
    placements.sort(key=lambda item: (item["page"], item["rect"][1]))
    assert [item["id"] for item in placements] == expected_image_order
    assert len(placements) == manifest["count"] + 1
    assert sum(item["id"] != "auteur" for item in placements) == manifest["count"]
    image_pages = {item["id"]: item["page"] for item in placements}

    # Bibliography citation, DOI/PMID/URL and scope note must stay on the page
    # named by the reference bookmark; no orphan continuation is allowed.
    reference_blocks = [item for item in blocks if item["chapter"] == "16"
                        and item["kind"] in {"reference", "reference-extra"}]
    cursor = 0
    for source in sources:
        expected_citation = normalized_space(source["citation"])
        while (cursor < len(reference_blocks)
               and normalized_space(reference_blocks[cursor]["source"]) != expected_citation):
            cursor += 1
        assert cursor < len(reference_blocks), f"Missing reference block {source['id']}"
        record_page = page_map[f"ref-{source['id']}"]
        main = reference_blocks[cursor]
        assert main["kind"] == "reference" and main["page_start"] == main["page_end"] == record_page
        cursor += 1
        while cursor < len(reference_blocks) and reference_blocks[cursor]["kind"] == "reference-extra":
            extra = reference_blocks[cursor]
            assert extra["page_start"] == extra["page_end"] == record_page, (
                f"Split bibliography record {source['id']}", extra,
            )
            cursor += 1
    assert cursor == len(reference_blocks)

    # All custom font programs are embedded and parseable. ReportLab's empty
    # initial Helvetica text object is allowed but must never show glyphs.
    font_resources: dict[int, tuple] = {}
    for page_number, page in enumerate(doc, 1):
        for font in page.get_fonts(full=True):
            font_resources[font[0]] = font
        content = b"\n".join(doc.xref_stream(xref) for xref in page.get_contents())
        f1_uses = re.findall(rb"BT /F1 12 Tf 14\.4 TL ET", content)
        assert len(f1_uses) == 1 and len(re.findall(rb"/F1\b", content)) == 1, page_number
    embedded_fonts = []
    standard_fonts = []
    for xref, font in sorted(font_resources.items()):
        basefont = font[3]
        name, ext, font_type, program = doc.extract_font(xref)
        if not program:
            assert basefont in BASE14, font
            standard_fonts.append(basefont)
            continue
        assert "AcidBookFA" in basefont and ext == "ttf", font
        parsed = TTFont(BytesIO(program))
        glyph_count = parsed["maxp"].numGlyphs
        assert glyph_count > 1 and "glyf" in parsed and "head" in parsed
        embedded_fonts.append({"name": name, "type": font_type, "glyphs": glyph_count,
                               "bytes": len(program)})
    assert len(embedded_fonts) == 3 and standard_fonts == ["Helvetica"]
    assert any("Bold" in item["name"] for item in embedded_fonts)
    assert any("Regular" in item["name"] for item in embedded_fonts)

    # Independent per-page extraction in both stream and geometric word modes.
    expected_by_page: dict[int, Counter] = defaultdict(Counter)
    for line in lines:
        expected_by_page[line["page"]].update(logical_tokens(line["text"]))
    for block in blocks:
        if block["kind"] == "equation":
            assert block["page_start"] == block["page_end"]
            expected_by_page[block["page_start"]].update(logical_tokens(block["source"]))
    raw_pages: list[str] = []
    outside_words = 0
    raw_missing_total = 0
    geometry_missing_total = 0
    page_char_counts: list[dict[str, int]] = []
    for page_number, page in enumerate(doc, 1):
        assert abs(page.rect.width - A4[0]) < 0.02 and abs(page.rect.height - A4[1]) < 0.02
        assert page.rotation == 0
        raw = page.get_text()
        words = page.get_text("words")
        assert len(raw.strip()) >= 250, f"Unexpectedly sparse/blank page {page_number}"
        page_char_counts.append({"page": page_number, "characters": len(raw.strip())})
        raw_pages.append(raw)
        raw_counts = Counter(logical_tokens(raw))
        geometry_counts = Counter(token for word in words for token in logical_tokens(word[4]))
        raw_missing_total += sum((expected_by_page[page_number] - raw_counts).values())
        geometry_missing_total += sum((expected_by_page[page_number] - geometry_counts).values())
        for word in words:
            if (word[0] < -0.5 or word[1] < -0.5
                    or word[2] > page.rect.width + 0.5 or word[3] > page.rect.height + 0.5):
                outside_words += 1
    assert raw_missing_total == 0 and geometry_missing_total == 0
    assert outside_words == 0
    all_text = unicodedata.normalize("NFKC", "\n".join(raw_pages))
    compact_text = re.sub(r"\s+", " ", all_text)
    assert "\ufffd" not in all_text and "\x00" not in all_text
    assert not re.search(r"[يىك\u202a-\u202e\u2066-\u2069]", all_text)
    assert not re.search(r"[A-Za-zΑ-Ωα-ω][\u064b-\u065f][A-Za-zΑ-Ωα-ω]", all_text), (
        "Arabic diacritic leaked inside a Latin/Greek scientific token"
    )
    assert all_text.count("2026-12-12") == len(expected_urls)
    assert "12-12-2026" not in all_text
    for sample in ("Cutibacterium acnes", "Draelos ZD (ed). Cosmetic Dermatology: Products and Procedures.",
                   "α₀ = [HA] / Cₜ = 1 / (1 + 10^(pH − pKₐ))"):
        assert unicodedata.normalize("NFKC", sample) in compact_text, sample

    visual: dict = {"thumbnail_pages": 0, "contact_sheets": [], "full_pages": []}
    if render:
        SHOTS.mkdir(parents=True, exist_ok=True)
        for old in SHOTS.glob("*.png"):
            old.unlink()
        for old in SHOTS.glob("contact-*.jpg"):
            old.unlink()
        species_table_page = next(item["page_start"] for item in blocks
                                  if item["kind"] == "table" and "87.2٪" in item["source"])
        f1_table_page = next(item["page_start"] for item in blocks
                             if item["kind"] == "table" and "Polysorbate 60" in item["source"]
                             and "Aqua (Water)" in item["source"])
        free_acid_page = next(item["page_start"] for item in blocks
                              if item["kind"] == "equation" and "α₀ = [HA]" in item["source"])
        ivrt_table_page = next(item["page_start"] for item in blocks
                               if item["kind"] == "table" and "0.0781" in item["source"]
                               and "0.2674" in item["source"])
        workshop_gate_page = next(item["page_start"] for item in blocks
                                  if item["kind"] == "table" and "مالک امضا" in item["source"])
        selected = {
            1: "cover", 2: "title", page_map["legal-note"]: "legal",
            page_map["ch99"]: "front-author", page_map["reading-guide"]: "reading-guide",
            page_map["toc"]: "toc-first", max(toc_pages): "toc-last",
            page_map["figure-index"]: "figure-index", page_map["ch01"]: "chapter-01",
            free_acid_page: "free-acid-model", species_table_page: "species-table",
            ivrt_table_page: "ivrt-worked-example",
            image_pages["01-species-curves"]: "figure-species",
            image_pages["06-design-space"]: "figure-design-space",
            image_pages["photo-06-sun-storage"]: "photo-uv-storage",
            page_map["ch13"]: "workshop-opening", f1_table_page: "formula-f1",
            image_pages["08-f2-f8-pair"]: "figure-f2-f8", workshop_gate_page: "workshop-final-gate",
            page_map["ref-103"]: "reference-103", page_map["ref-148"]: "reference-last",
            len(doc): "last-page",
        }
        if page_map["ch99"] + 1 < page_map["reading-guide"]:
            selected[page_map["ch99"] + 1] = "front-author-continuation"
        for page_number, label in sorted(selected.items()):
            filename = f"page-{page_number:03d}-{label}.png"
            doc[page_number - 1].get_pixmap(matrix=pymupdf.Matrix(1.6, 1.6), alpha=False).save(
                SHOTS / filename
            )
            visual["full_pages"].append(filename)

        thumb_w, thumb_h, label_h, gap, cols, rows = 170, 240, 22, 10, 6, 6
        per_sheet = cols * rows
        font = ImageFont.load_default()
        ink_ratios = []
        for sheet_start in range(0, len(doc), per_sheet):
            end = min(sheet_start + per_sheet, len(doc))
            sheet = Image.new("RGB", (gap + cols * (thumb_w + gap), gap + rows * (thumb_h + label_h + gap)),
                              "#d9ded9")
            draw = ImageDraw.Draw(sheet)
            for offset, page_index in enumerate(range(sheet_start, end)):
                pix = doc[page_index].get_pixmap(matrix=pymupdf.Matrix(thumb_w / A4[0], thumb_w / A4[0]),
                                                 alpha=False)
                thumb = Image.frombytes("RGB", (pix.width, pix.height), pix.samples).resize(
                    (thumb_w, thumb_h), Image.Resampling.LANCZOS
                )
                gray = thumb.convert("L")
                histogram = gray.histogram()
                ink_ratios.append((page_index + 1, sum(histogram[:245]) / (thumb_w * thumb_h)))
                col, row = offset % cols, offset // cols
                x = gap + col * (thumb_w + gap)
                y = gap + row * (thumb_h + label_h + gap)
                draw.text((x + 3, y + 4), f"PDF p. {page_index + 1:03d}", fill="#182b25", font=font)
                sheet.paste(thumb, (x, y + label_h))
                draw.rectangle((x, y + label_h, x + thumb_w - 1, y + label_h + thumb_h - 1),
                               outline="#9aa79f")
            filename = f"contact-{sheet_start // per_sheet + 1:02d}-pages-{sheet_start + 1:03d}-{end:03d}.jpg"
            sheet.save(SHOTS / filename, quality=90, subsampling=0)
            visual["contact_sheets"].append(filename)
        visual["thumbnail_pages"] = len(ink_ratios)
        visual["ink_ratio_min"] = {"page": min(ink_ratios, key=lambda item: item[1])[0],
                                   "ratio": round(min(item[1] for item in ink_ratios), 4)}
        visual["ink_ratio_max"] = {"page": max(ink_ratios, key=lambda item: item[1])[0],
                                   "ratio": round(max(item[1] for item in ink_ratios), 4)}
        assert visual["ink_ratio_min"]["ratio"] > 0.015

    report = {
        "status": "pass",
        "pdf": str(PDF.relative_to(ROOT)),
        "pdf_sha256": build["sha256"],
        "pdf_bytes": build["bytes"],
        "source_date_epoch": build["source_date_epoch"],
        "pages": len(doc),
        "page_size_pt": [round(A4[0], 4), round(A4[1], 4)],
        "tables": build["tables"],
        "figures": build["figures"],
        "catalog": {"lang": "fa-IR", "page_mode": "UseOutlines", "page_layout": "OneColumn",
                    "display_doc_title": True},
        "navigation": {
            "bookmarks": len(actual_outline),
            "printed_toc_links_checked": printed_toc_links,
            "figure_index_links_checked": figure_index_links,
            "toc_pages": sorted(toc_pages),
            "figure_index_pages": sorted(figure_index_pages),
            "front_author_page": page_map["ch99"],
            "bibliography_atomic_records": len(sources),
            "citation_links_checked": citation_links,
            "citation_tokens_intact": sum(expected_citation_tokens.values()),
            "split_citation_tokens": sum((expected_citation_tokens - actual_citation_tokens).values()),
            "unique_source_urls": len(set(uri_annotations)),
            "uri_annotations": len(uri_annotations),
            "wrapped_url_annotations": len(uri_annotations) - len(set(uri_annotations)),
        },
        "images": {"placements_checked": len(placements),
                   "scientific_pixel_exact": manifest["count"],
                   "author_pixel_exact": 1, "placements": placements},
        "fonts": {"embedded_subsets": embedded_fonts,
                  "unused_standard_resources": standard_fonts},
        "layout": {"orphan_headings": orphan_headings},
        "text_extraction": {
            "qa_blocks": len(blocks), "qa_lines": len(lines),
            "expected_token_instances": sum(sum(counter.values()) for counter in expected_by_page.values()),
            "pages_checked_in_two_modes": len(doc),
            "minimum_page_characters": min(page_char_counts, key=lambda item: item["characters"]),
            "maximum_page_characters": max(page_char_counts, key=lambda item: item["characters"]),
            "raw_missing_tokens": raw_missing_total,
            "geometric_missing_tokens": geometry_missing_total,
            "outside_page_words": outside_words,
            "iso_access_dates": all_text.count("2026-12-12"),
            "reversed_iso_dates": 0,
        },
        "visual": visual,
    }
    (QA / "pdf-document.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n",
                                          encoding="utf-8")
    doc.close()
    return report


def main() -> None:
    report = audit_pdf(render="--no-render" not in sys.argv)
    summary = {key: value for key, value in report.items()
               if key not in {"images", "fonts", "visual"}}
    summary["images"] = {key: value for key, value in report["images"].items() if key != "placements"}
    summary["fonts"] = {"embedded_subsets": len(report["fonts"]["embedded_subsets"]),
                        "unused_standard_resources": report["fonts"]["unused_standard_resources"]}
    summary["visual"] = report["visual"]
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
