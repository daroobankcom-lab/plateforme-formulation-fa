#!/usr/bin/env python3
"""Unit tests and deterministic pre-release audit for the Persian acid-peel book.

Run directly to execute all tests and write ``production/qa/content-audit.json``,
or through ``python -m unittest discover`` as an ordinary unittest module.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from functools import lru_cache
import hashlib
import json
import math
from pathlib import Path
import re
import sys
import unittest
import xml.etree.ElementTree as ET

from PIL import Image

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import build_figures as figures
import build_sources
from book_config import EDITION_DATE_ISO, FORMULA_COUNT, SOURCE_COUNT, TITLE
from book_markdown import _TABLE_SEP_RE, _split_table_row, figure_entries, parse_chapter
from build_pdf import CONTENT_W, PDFBook, chapter_paths
from persian_text import (
    _CITATION_NUM,
    _CITATION_RE,
    EN_DIGITS,
    citation_numbers,
    get_engine,
    logical_wrapped_text,
    parse_inline,
    plain_text,
)

ROOT = SCRIPT_DIR.parents[1]
PROD = ROOT / "content/livres/piling-asidi-fa/production"
CHAPTERS = PROD / "chapitres"
QA = PROD / "qa"
FORMULA_MASTER_SHA256 = "25dea4a42c76a62f558328a603b45f15d52fc6cdb03dcd13fa3c563884d7ec0f"
FIXED_ANCHORS = {"cover", "legal-note", "reading-guide", "contents", "book-content",
                 "title-page", "toc", "figure-index", "search-dialog", "search-title"}


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _block_texts(block, *, extras: bool = True) -> list[str]:
    if block.kind in {"paragraph", "heading"}:
        return [block.text]
    if block.kind in {"quote", "list"}:
        out: list[str] = []
        for item in block.items:
            out.append(item["text"])
            if extras:
                out.extend(item.get("extra", []))
        return out
    if block.kind == "table":
        return [cell for row in block.rows for cell in row]
    return []


def _mask_non_citations(text: str) -> str:
    """Mask constructs whose square brackets are not bibliography citations."""
    patterns = (
        r"\[[^\]]+\]\([^)]+\)",  # inline Markdown links
        r"`[^`]*`",               # code, including chemical formulae
        r"<https?://[^>]+>",      # autolinks
    )
    for pattern in patterns:
        text = re.sub(pattern, lambda match: " " * len(match.group(0)), text)
    return text


def _isbn13_valid(value: str) -> bool:
    if not re.fullmatch(r"[0-9]{13}", value):
        return False
    checksum = sum((1 if i % 2 == 0 else 3) * int(ch) for i, ch in enumerate(value))
    return checksum % 10 == 0


def _check_table_shapes(path: Path) -> int:
    lines = path.read_text(encoding="utf-8").splitlines()
    count = 0
    i = 0
    while i + 1 < len(lines):
        if not lines[i].strip().startswith("|") or "|" not in lines[i + 1]:
            i += 1
            continue
        separators = _split_table_row(lines[i + 1])
        if not separators or not all(_TABLE_SEP_RE.match(cell) for cell in separators):
            i += 1
            continue
        expected = len(_split_table_row(lines[i]))
        assert expected == len(separators), f"Header/separator mismatch: {path.name}:{i + 1}"
        count += 1
        i += 2
        while i < len(lines) and lines[i].strip().startswith("|"):
            actual = len(_split_table_row(lines[i]))
            assert actual == expected, (
                f"Table row has {actual}, expected {expected} cells: {path.name}:{i + 1}"
            )
            i += 1
    return count


@lru_cache(maxsize=1)
def audit_content() -> dict:
    paths = sorted(CHAPTERS.glob("[0-9][0-9]-*.md"))
    assert len(paths) == 18, [path.name for path in paths]
    chapters = [parse_chapter(path) for path in paths]
    assert [chapter.number for chapter in chapters] == (
        ["00"] + [f"{i:02d}" for i in range(1, 17)] + ["99"]
    )

    source_payload = json.loads((PROD / "sources.json").read_text(encoding="utf-8"))
    sources = source_payload["sources"]
    assert source_payload["count"] == len(sources) == SOURCE_COUNT
    assert source_payload["accessed_utc"] == EDITION_DATE_ISO
    assert sources == build_sources.SOURCES, "sources.json is stale relative to build_sources.py"
    assert [source["id"] for source in sources] == list(range(1, SOURCE_COUNT + 1))
    for key in ("citation", "doi", "pmid", "isbn"):
        values = [source[key] for source in sources if source.get(key)]
        assert len(values) == len(set(values)), f"Duplicate source {key}"
    for source in sources:
        assert source["section"] in source_payload["sections"]
        if source["url"]:
            assert source["url"].startswith("https://"), source
            assert source["accessed"] == EDITION_DATE_ISO
        if source.get("isbn"):
            assert _isbn13_valid(source["isbn"]), source

    formula_path = PROD / "formules.json"
    formula_sha = _sha256(formula_path)
    assert formula_sha == FORMULA_MASTER_SHA256, "Verified formula master changed"
    formula_payload = json.loads(formula_path.read_text(encoding="utf-8"))
    assert len(formula_payload["formulas"]) == FORMULA_COUNT
    assert all(f["status"] == "پیشنهادی و آزمایش‌نشده" for f in formula_payload["formulas"])
    assert all(not f["laboratory_release"][flag]
               for f in formula_payload["formulas"]
               for flag in ("tested", "human_use_allowed", "sale_allowed"))

    anchors: set[str] = set(FIXED_ANCHORS)
    used: dict[int, list[str]] = defaultdict(list)
    token_count = 0
    range_count = 0
    malformed: list[dict] = []
    image_targets: list[Path] = []
    chapter_reports: list[dict] = []
    raw_table_total = 0

    def add_anchor(ident: str, where: str) -> None:
        assert ident and ident not in anchors, f"Duplicate/empty anchor {ident!r} at {where}"
        anchors.add(ident)

    for chapter in chapters:
        assert sum(h.level == 1 for h in chapter.headings) == 1, chapter.path
        raw_source = chapter.path.read_text(encoding="utf-8")
        assert "\ufffd" not in raw_source
        assert not re.search(r"[يىك]", raw_source), f"Arabic yeh/kaf in {chapter.path.name}"
        assert not re.search(r"[\u202a-\u202e\u2066-\u2069]", raw_source), chapter.path
        for line_number, line in enumerate(raw_source.splitlines(), 1):
            assert len(re.findall(r"(?<!\\)`", line)) % 2 == 0, (
                f"Unbalanced inline code: {chapter.path.name}:{line_number}"
            )
        raw_table_total += _check_table_shapes(chapter.path)
        chapter_tokens = 0
        chapter_tables = 0
        for block_index, block in enumerate(chapter.blocks):
            where = f"{chapter.path.name}#b-{chapter.number}-{block_index}"
            if block.kind == "heading":
                add_anchor(block.ident, where)
            if block.kind == "list":
                for item in block.items:
                    if item.get("ident"):
                        add_anchor(item["ident"], where)
            if block.kind == "image":
                target = block.meta["path"]
                assert target.is_file(), target
                assert target.is_relative_to(PROD), target
                image_targets.append(target)
                add_anchor(block.ident, where)
                # Alt/caption text is deliberately excluded from citation coverage.
                continue
            if block.kind == "table":
                chapter_tables += 1
            if block.kind == "equation":
                continue
            for text in _block_texts(block):
                clean = _mask_non_citations(text)
                printed_ids: list[int] = []
                for match in _CITATION_RE.finditer(clean):
                    token = match.group(0)
                    numbers = citation_numbers(token)
                    assert len(numbers) == len(set(numbers)), f"Redundant citation {token} at {where}"
                    assert all(1 <= number <= SOURCE_COUNT for number in numbers), (where, token)
                    token_count += 1
                    chapter_tokens += 1
                    if len(numbers) > 1 and re.search(r"تا|\bto\b|[–-]", match.group(1)):
                        range_count += 1
                    printed_ids.extend(int(n.translate(EN_DIGITS))
                                       for n in re.findall(_CITATION_NUM, match.group(1)))
                    for number in numbers:
                        used[number].append(where)
                linked_ids = [
                    int(run.style.link[4:]) for run in parse_inline(text)
                    if re.fullmatch(r"ref-[0-9]+", run.style.link)
                ]
                assert linked_ids == printed_ids, (where, linked_ids, printed_ids)
                for bracket in re.finditer(r"\[([^\]\n]{0,100})\]", clean):
                    if re.search(r"[0-9۰-۹]", bracket.group(1)) and not _CITATION_RE.fullmatch(bracket.group(0)):
                        malformed.append({"where": where, "token": bracket.group(0)})
        chapter_reports.append({
            "file": chapter.path.name,
            "title": chapter.title,
            "blocks": len(chapter.blocks),
            "headings": len(chapter.headings),
            "tables": chapter_tables,
            "citation_tokens": chapter_tokens,
        })
    assert not malformed, malformed
    assert set(used) == set(range(1, SOURCE_COUNT + 1)), (
        f"Missing sources: {sorted(set(range(1, SOURCE_COUNT + 1)) - set(used))}"
    )

    # Chapter 16 must be an exact, ordered rendering of the curated register.
    ref_chapter = next(chapter for chapter in chapters if chapter.number == "16")
    ref_items = [item for block in ref_chapter.blocks if block.kind == "list"
                 for item in block.items if item.get("ident")]
    assert len(ref_items) == SOURCE_COUNT
    for source, item in zip(sources, ref_items):
        number = source["id"]
        assert item["ident"] == f"ref-{number}"
        assert int(item["marker"].translate(EN_DIGITS)) == number
        assert plain_text(parse_inline(item["text"])) == source["citation"]
        extras = "\n".join(item["extra"])
        for key in ("doi", "pmid", "isbn", "url"):
            if source.get(key):
                assert source[key] in extras, (number, key)
        if source.get("note"):
            assert source["note"] in extras, (number, "note")

    # Every internal Markdown/citation target resolves to a unique parsed anchor.
    internal_links = 0
    for chapter in chapters:
        for block in chapter.blocks:
            if block.kind in {"image", "equation"}:
                continue
            for text in _block_texts(block):
                for run in parse_inline(text):
                    link = run.style.link
                    if not link or link.startswith(("https://", "http://", "mailto:")):
                        continue
                    target = link[1:] if link.startswith("#") else link
                    assert target in anchors, f"Broken internal link {link!r} in {chapter.path.name}"
                    internal_links += 1

    # Figures: exact source/output set, valid XML, current hashes, and in-range citations.
    manifest = json.loads((PROD / "images/figure-manifest.json").read_text(encoding="utf-8"))
    entries = manifest["figures"]
    assert manifest["count"] == len(entries) == 22
    assert len({entry["id"] for entry in entries}) == 22
    svg_files = {path.name for path in (PROD / "images/svg").glob("*.svg")}
    png_files = {path.name for path in (PROD / "images/figures").glob("*.png")}
    assert svg_files == {f"{entry['id']}.svg" for entry in entries}
    assert png_files == {f"{entry['id']}.png" for entry in entries}
    figure_citations = 0
    photo_count = 0
    for entry in entries:
        svg_path = PROD / entry["svg"]
        png_path = PROD / entry["png"]
        ET.parse(svg_path)
        assert _sha256(svg_path) == entry["svg_sha256"], entry["id"]
        assert _sha256(png_path) == entry["sha256"], entry["id"]
        assert png_path.stat().st_size == entry["bytes"], entry["id"]
        with Image.open(png_path) as image:
            assert image.size == (1800, 1040), entry["id"]
        svg = svg_path.read_text(encoding="utf-8")
        assert "<tspan" not in svg
        if entry["id"].startswith("photo-"):
            photo_count += 1
            plain_svg = re.sub(r"[\u2066-\u2069]", "", svg)
            assert "عکس صحنه‌ای برای آموزش — سند QC/GMP نیست" in plain_svg
        for match in _CITATION_RE.finditer(svg):
            figure_citations += 1
            assert all(1 <= number <= SOURCE_COUNT for number in citation_numbers(match.group(0))), entry["id"]
    assert photo_count == 6
    scientific_images = [path for path in image_targets if path.parent.name == "figures"]
    assert len(scientific_images) == 22
    assert Counter(scientific_images) == Counter(PROD / entry["png"] for entry in entries)

    cover = PROD / "images/couverture/couverture.jpg"
    with Image.open(cover) as image:
        assert image.size == (1240, 1754)

    usage_counts = {str(number): len(used[number]) for number in range(1, SOURCE_COUNT + 1)}
    return {
        "status": "pass",
        "edition_date": EDITION_DATE_ISO,
        "title": TITLE,
        "chapters": len(chapters),
        "blocks": sum(len(chapter.blocks) for chapter in chapters),
        "corpus_whitespace_tokens": sum(len(chapter.path.read_text(encoding="utf-8").split())
                                        for chapter in chapters),
        "tables": sum(item["tables"] for item in chapter_reports),
        "raw_markdown_tables_checked": raw_table_total,
        "citation_tokens": token_count,
        "citation_tokens_with_ranges": range_count,
        "printed_citation_links": sum(
            len(re.findall(_CITATION_NUM, match.group(1)))
            for chapter in chapters if chapter.number != "16"
            for block in chapter.blocks if block.kind not in {"image", "equation"}
            for text in _block_texts(block)
            for match in _CITATION_RE.finditer(_mask_non_citations(text))
        ),
        "unique_sources_cited_after_range_expansion": len(used),
        "source_usage_counts": usage_counts,
        "malformed_citations": malformed,
        "unique_anchors": len(anchors),
        "internal_links_checked": internal_links,
        "figures": len(entries),
        "photo_cards": photo_count,
        "figure_citation_tokens": figure_citations,
        "formula_master_sha256": formula_sha,
        "cover_sha256": _sha256(cover),
        "chapter_details": chapter_reports,
    }


class CitationGrammarTests(unittest.TestCase):
    def test_valid_forms_and_range_expansion(self) -> None:
        cases = {
            "[۷]": [7],
            "[1, 2؛ ۳،۴]": [1, 2, 3, 4],
            "[۱ تا ۷]": [1, 2, 3, 4, 5, 6, 7],
            "[9، 12 تا 16]": [9, 12, 13, 14, 15, 16],
            "[1–3, ۵]": [1, 2, 3, 5],
            "[9 to 11]": [9, 10, 11],
            "[۱۲ - ۱۴]": [12, 13, 14],
        }
        for token, expected in cases.items():
            with self.subTest(token=token):
                self.assertIsNotNone(_CITATION_RE.fullmatch(token))
                self.assertEqual(citation_numbers(token), expected)

    def test_malformed_forms_are_rejected(self) -> None:
        for token in ("[]", "[۷،]", "[۱ تا]", "[1--3]", "[1-2-3]", "[۱، x]", "[1 2]"):
            with self.subTest(token=token):
                self.assertIsNone(_CITATION_RE.fullmatch(token))
                with self.assertRaises(ValueError):
                    citation_numbers(token)
        self.assertIsNotNone(_CITATION_RE.fullmatch("[۹ تا ۲]"))
        with self.assertRaisesRegex(ValueError, "Descending"):
            citation_numbers("[۹ تا ۲]")

    def test_inline_parser_links_printed_endpoints_only(self) -> None:
        source = "الف [۱ تا ۳، ۵] ب و [پیوست ۲](#sec-15-2)."
        runs = parse_inline(source)
        self.assertEqual(plain_text(runs), "الف [۱ تا ۳، ۵] ب و پیوست ۲.")
        self.assertEqual([run.style.link for run in runs if run.style.link.startswith("ref-")],
                         ["ref-1", "ref-3", "ref-5"])
        self.assertIn("#sec-15-2", [run.style.link for run in runs])
        self.assertEqual(_CITATION_RE.findall(_mask_non_citations(source)), ["۱ تا ۳، ۵"])
        date_runs = [run for run in parse_inline("تاریخ دسترسی: 2026-12-12.") if "2026" in run.text]
        self.assertEqual(len(date_runs), 1)
        self.assertEqual((date_runs[0].text, date_runs[0].style.direction, date_runs[0].atomic),
                         ("2026-12-12", "L", True))

    def test_pdf_citation_units_are_atomic_and_keep_endpoint_links(self) -> None:
        engine = get_engine()
        for token in ("[۶۲]", "[۱۹ تا ۲۲]", "[۷۵، ۷۶، ۷۸، ۸۰، ۸۳، ۸۴]"):
            with self.subTest(token=token):
                source = f"چند واژهٔ فارسی برای آزمون خط‌بندی {token} و پایان جمله"
                units = engine._tokenize(parse_inline(source))
                citation = next(unit for unit in units
                                if "".join(spec.ch for spec in unit.chars) == token)
                links = []
                for spec in citation.chars:
                    if spec.style.link and spec.style.link not in links:
                        links.append(spec.style.link)
                expected = [f"ref-{int(value.translate(EN_DIGITS))}"
                            for value in re.findall(_CITATION_NUM, token)]
                self.assertEqual(links, expected)
                width = engine.unit_width(citation, 12.0) + 35
                lines = engine.wrap_text(source, width, 12.0, balance=False)
                self.assertGreater(len(lines), 1)
                self.assertEqual(sum(token in line.raw_text for line in lines), 1)
                self.assertTrue(all(line.raw_text.count("[") == line.raw_text.count("]")
                                    for line in lines))
                self.assertEqual(logical_wrapped_text(lines), source)


class FigureTokenizerTests(unittest.TestCase):
    def test_scientific_runs_and_citations(self) -> None:
        cases = {
            "α₀ = 1 / (1 + 10^(pH−pKa)). گونهٔ خنثی": "⁦α₀ = 1 / (1 + 10^(pH−pKa))⁩",
            "GDL: Kh=[HA]/[L]=7.7 و pKa=3.7011 [۲۷، ۲۹].": "⁦pKa=3.7011⁩ [۲۷، ۲۹]",
            "1.1294 g/100 g": "⁦1.1294 g/100 g⁩",
            "ژل گلیکولیک ۵٪ — طراحی pH ۳٫۶": "⁦pH ۳٫۶⁩",
            "F4: 5.45٪ L | 41.94٪ HA | 52.61٪ A⁻": "⁦52.61٪ A⁻⁩",
            "عکس صحنه‌ای — سند QC/GMP نیست": "⁦QC/GMP⁩",
        }
        for source, expected in cases.items():
            with self.subTest(source=source):
                rendered = figures.rich_text(source, True)
                self.assertIn(expected, rendered)
                self.assertNotRegex(rendered, r"⁦\s|\s⁩")

    def test_wrapper_never_splits_atomic_scientific_tokens(self) -> None:
        tokens = ("α₀ = 1 / (1 + 10^(pH−pKa))", "C. acnes", "mg product/cm²",
                  "F1–F8", "A²⁻", "S_app/S₀", "pH 3.6", "pH ۳٫۶", "1.1294 g/100 g",
                  "[۲۷، ۲۹]", "[۱۲۰ تا ۱۲۳]")
        for token in tokens:
            with self.subTest(token=token):
                lines = figures.wrap_fa(f"شرح کوتاه برای آزمون {token} و ادامهٔ متن فارسی", 105, 12)
                self.assertGreater(len(lines), 1)
                self.assertEqual(sum(token in line for line in lines), 1, lines)


class PDFBidiTests(unittest.TestCase):
    def test_isolated_latin_abbreviation_keeps_trailing_period(self) -> None:
        line = get_engine().wrap_text("تنظیم نهایی `q.s.` انجام شود", 240, 12.0)[0]
        code_glyphs = sorted((glyph for glyph in line.glyphs if glyph.style.code),
                             key=lambda glyph: glyph.x)
        self.assertEqual("".join(glyph.original for glyph in code_glyphs), "q.s.")


class PDFTableLayoutTests(unittest.TestCase):
    def test_every_markdown_table_spans_content_width(self) -> None:
        layout = PDFBook.__new__(PDFBook)
        layout.engine = get_engine()
        checked = 0
        for path in chapter_paths():
            for block in parse_chapter(path).blocks:
                if block.kind != "table":
                    continue
                columns = len(block.rows[0])
                size = 9.0 if columns <= 4 else (8.5 if columns == 5 else 8.0)
                widths, _ = layout._table_widths(block, size)
                self.assertAlmostEqual(sum(widths), CONTENT_W, places=3, msg=path.name)
                self.assertTrue(all(width > 0 for width in widths))
                checked += 1
        expected = sum(_check_table_shapes(path) for path in chapter_paths())
        self.assertGreater(checked, 0)
        self.assertEqual(checked, expected)


class PDFCitationMaskTests(unittest.TestCase):
    def test_code_subscripts_are_not_citations(self) -> None:
        lines = get_engine().wrap_text("قطر Sauter با `d[3,2]` و منبع [۴، ۵] گزارش شود", 420, 12.0)
        joined = "\n".join(line.citation_text for line in lines)
        self.assertNotIn("[3,2]", joined)
        self.assertEqual(_CITATION_RE.findall(joined), ["۴، ۵"])


class ScientificCalculationTests(unittest.TestCase):
    """Recalculate every worked example added in the expanded edition."""

    def test_worked_examples_and_printed_rounding(self) -> None:
        corpus = "\n".join(path.read_text(encoding="utf-8") for path in chapter_paths())

        log_gamma = -0.509 * math.sqrt(0.0010)
        self.assertAlmostEqual(log_gamma, -0.0161, places=4)
        self.assertAlmostEqual(10 ** log_gamma, 0.9636, places=4)
        self.assertIn("γ ≈ 0.9636", corpus)

        solubility = [2.0 * (1 + 10 ** (ph - 2.97)) for ph in (2.00, 2.97, 3.00, 4.00)]
        self.assertEqual([round(value, 2) for value in solubility], [2.21, 4.00, 4.14, 23.43])
        self.assertAlmostEqual(6 / (1.50 * 0.001), 4000.0)
        self.assertAlmostEqual(6 / (1.50 * 0.0002), 20000.0)

        times = [0.5, 1.0, 2.0, 3.0, 4.0, 6.0]
        concentrations = [0.0115, 0.0152, 0.0208, 0.0240, 0.0266, 0.0312]
        area, receiver, sample = 1.767, 12.0, 1.0
        masses, q_values = [], []
        for index, concentration in enumerate(concentrations):
            mass = receiver * concentration + sample * sum(concentrations[:index])
            masses.append(mass)
            q_values.append(mass / area)
        self.assertAlmostEqual(masses[-1], 0.4725, places=8)
        self.assertAlmostEqual((masses[-1] - receiver * concentrations[-1]) / masses[-1] * 100,
                               20.7619, places=4)
        xs = [math.sqrt(value) for value in times]
        x_mean, y_mean = sum(xs) / len(xs), sum(q_values) / len(q_values)
        slope = sum((x - x_mean) * (y - y_mean) for x, y in zip(xs, q_values)) / sum(
            (x - x_mean) ** 2 for x in xs
        )
        intercept = y_mean - slope * x_mean
        origin_slope = sum(x * y for x, y in zip(xs, q_values)) / sum(x * x for x in xs)
        self.assertAlmostEqual(slope, 0.1092, places=4)
        self.assertAlmostEqual(intercept, 0.0011, places=4)
        self.assertAlmostEqual(origin_slope, 0.1098, places=4)
        self.assertIn("دادهٔ ساختگیِ یک سل برای تمرین حساب‌اند", corpus)

        recovered = 0.0680 + 0.0045 + 0.0018 + 0.0032 + 0.0195
        self.assertAlmostEqual(recovered, 0.0970, places=8)
        self.assertAlmostEqual((0.0032 + 0.0018) / 0.1000 * 100, 5.0, places=8)
        self.assertEqual(f"{1.005 / 90 * 100:.3f}", "1.117")
        self.assertEqual(f"{1.005 / 80 * 100:.3f}", "1.256")
        self.assertEqual(round(5000 / 76.05 + 5000 / 90.08, 2), 121.25)
        self.assertIn("1.005/90×100 = 1.117٪", corpus)


class CorpusReleaseTests(unittest.TestCase):
    def test_pre_release_content_audit(self) -> None:
        report = audit_content()
        self.assertEqual(report["status"], "pass")
        self.assertEqual(report["unique_sources_cited_after_range_expansion"], SOURCE_COUNT)
        self.assertEqual(report["figures"], 22)
        entries = figure_entries([parse_chapter(path) for path in chapter_paths()])
        self.assertEqual(len(entries), report["figures"])
        self.assertEqual(len({entry["ident"] for entry in entries}), len(entries))
        self.assertTrue(all(entry["label"] and entry["chapter"] != "99" for entry in entries))
        self.assertEqual(report["malformed_citations"], [])
        references = parse_chapter(ROOT / "content/livres/piling-asidi-fa/production/chapitres/16-manabe.md")
        bibliography_sections = [plain_text(parse_inline(block.text)) for block in references.blocks
                                 if block.kind == "heading" and block.level == 2]
        self.assertEqual(len(bibliography_sections), len(set(bibliography_sections)))


def main() -> None:
    suite = unittest.defaultTestLoader.loadTestsFromModule(sys.modules[__name__])
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    if not result.wasSuccessful():
        raise SystemExit(1)
    report = audit_content()
    QA.mkdir(parents=True, exist_ok=True)
    target = QA / "content-audit.json"
    target.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({key: value for key, value in report.items()
                      if key not in {"source_usage_counts", "chapter_details"}},
                     ensure_ascii=False, indent=2))
    print(f"Wrote {target.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
