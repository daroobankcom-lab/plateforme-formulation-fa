#!/usr/bin/env python3
"""Build the searchable Persian A4 book PDF with ReportLab + HarfBuzz.

Two deterministic passes resolve the printed TOC and internal links. The first
pass uses fixed-width placeholder page numbers; the second asserts that real
numbers did not repaginate the book. No tracked baseline file is modified.
"""
from __future__ import annotations

import argparse
from datetime import datetime
import hashlib
from io import BytesIO
import json
import math
import os
from pathlib import Path
import re
import sys
from typing import Any, Sequence

from PIL import Image
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase.pdfdoc import PDFDictionary, PDFName, PDFString, PDFtrue
from reportlab.pdfgen import canvas

from book_config import (
    AUTHOR, AUTHOR_CREDENTIAL, COLLECTION, EDITION, EDITION_DATE_FA, EDITION_DATE_ISO,
    HOW_TO_USE_INTRO, LEGAL_PARAGRAPHS, READING_RULES, READING_TRACKS,
    SHORT_TITLE, SUBTITLE, TITLE,
)
from book_markdown import Block, Chapter, block_plain_text, figure_entries, parse_chapter
from cover import BRASS, GREEN, GREEN_2, IVORY, MUTED, draw_cover_art
from persian_text import (
    EN_DIGITS, LineLayout, Style, fa_num, get_engine, logical_wrapped_text,
    normalized_space, parse_inline, plain_text,
)

ROOT = Path(__file__).resolve().parents[2]
PRODUCTION = ROOT / "content/livres/piling-asidi-fa/production"
CHAPTER_DIR = PRODUCTION / "chapitres"
QA_DIR = PRODUCTION / "qa"

PAGE_W, PAGE_H = A4
MARGIN_X = 62.0
TOP = 764.0
BOTTOM = 64.0
CONTENT_W = PAGE_W - 2 * MARGIN_X
BODY_SIZE = 12.0
BODY_LEADING = 22.0
FRONT_TABLE_COUNT = 2  # edition metadata + reading tracks

INK = "#20312B"
PALE = "#F3F6F1"
RULE = "#CFD8D1"
WARNING = "#A54732"


def _has_persian(text: str) -> bool:
    return any("\u0600" <= ch <= "\u06FF" and ch.isalpha() for ch in text)


def _compact_whitespace(text: str) -> str:
    return re.sub(r"\s+", "", text)


def printed_toc_entries(chapters: Sequence[Chapter]) -> list[dict[str, Any]]:
    """Single source of truth for the printed TOC in builder and independent QA."""
    author = next(chapter for chapter in chapters if chapter.number == "99")
    entries: list[dict[str, Any]] = [
        {"ident": "legal-note", "text": "یادداشت نسخه، مسئولیت و ایمنی", "level": 1, "chapter": ""},
        {"ident": author.headings[0].ident, "text": author.title, "level": 1, "chapter": "99"},
        {"ident": "reading-guide", "text": "راهنمای استفاده از کتاب", "level": 1, "chapter": ""},
        {"ident": "figure-index", "text": "فهرست شکل‌ها و کارت‌های ممیزی", "level": 1, "chapter": ""},
    ]
    for chapter in chapters:
        if chapter.number == "99":
            continue
        for heading in chapter.headings:
            if heading.level > 2 or heading.text.strip() == "خلاصهٔ اجرایی فصل":
                continue
            entries.append({"ident": heading.ident, "text": heading.text,
                            "level": heading.level, "chapter": chapter.number})
    return entries


class PDFBook:
    def __init__(self, target: str | Path | BytesIO, chapters: Sequence[Chapter],
                 page_numbers: dict[str, int] | None = None) -> None:
        self.all_chapters = list(chapters)
        author_chapters = [chapter for chapter in self.all_chapters if chapter.number == "99"]
        assert len(author_chapters) == 1, "Exactly one front-author chapter is required"
        self.author_chapter = author_chapters[0]
        self.chapters = [chapter for chapter in self.all_chapters if chapter.number != "99"]
        self.engine = get_engine()
        self.page_numbers = page_numbers or {}
        self.canvas = canvas.Canvas(str(target) if isinstance(target, Path) else target,
                                    pagesize=A4, pageCompression=1, pdfVersion=(1, 7))
        self.canvas.setTitle(TITLE)
        self.canvas.setAuthor(AUTHOR)
        self.canvas.setSubject(SUBTITLE)
        self.canvas.setCreator("AcidBookFA ReportLab/HarfBuzz Persian pipeline")
        self.canvas.setKeywords("AHA, BHA, PHA, پیلینگ اسیدی, فرمولاسیون, ایمنی پوست")
        self.canvas._doc.Catalog.Lang = PDFString("fa-IR")
        self.canvas._doc.Catalog.PageMode = PDFName("UseOutlines")
        self.canvas._doc.Catalog.PageLayout = PDFName("OneColumn")
        self.canvas._doc.Catalog.ViewerPreferences = PDFDictionary({"DisplayDocTitle": PDFtrue})
        self.page_no = 0
        self.page_active = False
        self.y = TOP
        self.current_header = SHORT_TITLE
        self.current_chapter = ""
        self.page_map: dict[str, int] = {}
        self.qa_blocks: list[dict[str, Any]] = []
        self.qa_lines: list[dict[str, Any]] = []
        self.table_count = 0
        self.figure_count = 0
        self._figure_local: dict[str, int] = {}
        self._outline_level = 0
        self.toc_pages: list[int] = []
        self.figure_index_pages: list[int] = []

    # ---- page furniture and low-level drawing -----------------------------
    def new_page(self, *, chrome: bool = True, header: bool = True) -> None:
        if self.page_active:
            self.canvas.showPage()
        self.page_no += 1
        self.page_active = True
        self.y = TOP
        if chrome:
            self._draw_chrome(header=header)

    def _single_line(self, text: str, x: float, baseline: float, width: float, size: float,
                     *, align: str = "right", color: str = MUTED, bold: bool = False) -> None:
        value = text
        lines = self.engine.wrap_text(value, width, size, bold=bold, justify=False, balance=False)
        while len(lines) > 1 and len(value) > 8:
            value = value[:-2].rstrip() + "…"
            lines = self.engine.wrap_text(value, width, size, bold=bold, justify=False, balance=False)
        if lines:
            self.engine.draw_line(self.canvas, lines[0], x, baseline, width, size,
                                  align=align, color=color, record_links=False)

    def _draw_chrome(self, *, header: bool) -> None:
        c = self.canvas
        if header:
            c.setStrokeColor(HexColor(RULE))
            c.setLineWidth(0.55)
            c.line(MARGIN_X, PAGE_H - 47, PAGE_W - MARGIN_X, PAGE_H - 47)
            self._single_line(self.current_header, PAGE_W / 2 - 6, PAGE_H - 35,
                              PAGE_W / 2 - MARGIN_X + 6, 8.1, color=MUTED)
            self._single_line(SHORT_TITLE, MARGIN_X, PAGE_H - 35,
                              PAGE_W / 2 - MARGIN_X - 12, 8.1, align="left", color=MUTED)
        c.setStrokeColor(HexColor(RULE))
        c.setLineWidth(0.5)
        c.line(MARGIN_X, 47, PAGE_W - MARGIN_X, 47)
        self._single_line(fa_num(self.page_no), PAGE_W / 2 - 28, 30, 56, 8.8,
                          align="center", color=GREEN, bold=True)
        if self.current_chapter == "13":
            self._single_line("F1–F8 پیشنهادی و آزمایش‌نشده‌اند؛ مصرف انسانی و فروش پیش از اعتبارسنجی ممنوع است",
                              PAGE_W / 2 + 38, 30, PAGE_W / 2 - MARGIN_X - 38, 7.1,
                              color=WARNING)
        else:
            self._single_line("نسخهٔ آموزشی تخصصی • ۲۰۲۶", MARGIN_X, 30, 150, 7.3,
                              align="left", color=MUTED)

    def _bookmark(self, ident: str, title: str | None = None, *, level: int | None = None,
                  top: float | None = None, closed: bool = True) -> None:
        destination_y = top if top is not None else self.y + 8
        self.canvas.bookmarkPage(ident, fit="FitH", top=destination_y)
        self.page_map[ident] = self.page_no
        if title is not None and level is not None:
            self.canvas.addOutlineEntry(title, ident, level=level, closed=closed)

    def _record_line(self, line: LineLayout, kind: str) -> None:
        self.qa_lines.append({"page": self.page_no, "y": round(self.y, 2),
                              "kind": kind, "chapter": self.current_chapter,
                              "text": line.raw_text, "citation_text": line.citation_text})

    def _draw_prepared_lines(self, lines: Sequence[LineLayout], *, x: float, width: float,
                             size: float, leading: float, color: str = INK,
                             align: str = "right", kind: str = "paragraph") -> None:
        for line in lines:
            if self.y - leading < BOTTOM - 0.1:
                self.new_page()
            baseline = self.y - size * 1.08
            self.engine.draw_line(self.canvas, line, x, baseline, width, size,
                                  align=align, color=color)
            self._record_line(line, kind)
            self.y -= leading

    # ---- paragraphs and headings ------------------------------------------
    def paragraph(self, text: str, *, x: float = MARGIN_X, width: float = CONTENT_W,
                  size: float = BODY_SIZE, leading: float = BODY_LEADING,
                  after: float = 7.0, color: str = INK, base_dir: str = "R",
                  align: str = "right", justify: bool = True, bold: bool = False,
                  kind: str = "paragraph", track_qa: bool = True) -> None:
        lines = self.engine.wrap_text(text, width, size, base_dir=base_dir, bold=bold,
                                      justify=justify)
        start_page = self.page_no
        start_y = self.y
        index = 0
        while index < len(lines):
            available = int((self.y - BOTTOM + 0.01) // leading)
            if available <= 0 or (available == 1 and len(lines) > 1):
                self.new_page()
                continue
            remaining = len(lines) - index
            take = min(available, remaining)
            # Keep at least two lines together on both sides of a page break.
            if remaining > take and remaining - take == 1 and take >= 3:
                take -= 1
            chunk = lines[index:index + take]
            self._draw_prepared_lines(chunk, x=x, width=width, size=size, leading=leading,
                                      color=color, align=align, kind=kind)
            index += take
            if index < len(lines):
                self.new_page()
        self.y -= after
        if track_qa:
            source = plain_text(parse_inline(text))
            rendered = logical_wrapped_text(lines)
            if normalized_space(source) != normalized_space(rendered):
                raise AssertionError(f"Layout changed text/spacing: {source!r} != {rendered!r}")
            self.qa_blocks.append({"chapter": self.current_chapter, "kind": kind,
                                   "page_start": start_page, "page_end": self.page_no,
                                   "start_y": round(start_y, 2),
                                   "source": source, "rendered": rendered})

    def _reference_item_height(self, item: dict[str, Any]) -> float:
        size, leading, after_item = 8.8, 14.0, 6.0
        text_w = CONTENT_W - 30
        main_plain = plain_text(parse_inline(item["text"]))
        main_ltr = not _has_persian(main_plain)
        main_lines = self.engine.wrap_text(
            item["text"], text_w, size, base_dir="L" if main_ltr else "R",
            justify=not main_ltr,
        )
        height = len(main_lines) * leading + (1.5 if item.get("extra") else after_item)
        for extra in item.get("extra", []):
            extra_ltr = not _has_persian(plain_text(parse_inline(extra)))
            extra_lines = self.engine.wrap_text(
                extra, text_w, size - 0.2, base_dir="L" if extra_ltr else "R",
                justify=False,
            )
            height += len(extra_lines) * leading + 1.8
        return height

    def _next_block_minimum(self, block: Block | None) -> float:
        if block is None:
            return 0.0
        if block.kind == "paragraph":
            return 2 * BODY_LEADING + 6
        if block.kind == "heading":
            return 46
        if block.kind == "list":
            if not block.items:
                return 0.0
            first = block.items[0]
            if self.current_chapter == "16":
                # Bibliography records are atomic; a section heading must move
                # with the complete first record, not merely 48 pt of it.
                return self._reference_item_height(first) + 1
            # Match list_block()'s first-item page-break guard exactly.
            return (4 if first.get("ident") else 2) * 20.8 + 3.5
        if block.kind == "table":
            return 92
        if block.kind in {"quote", "equation"}:
            return 66
        if block.kind == "image":
            return 120
        return 0

    def _heading_layout(self, block: Block) -> tuple[float, float, float, float, str, list, float]:
        level = block.level
        specs = {
            2: (14.8, 23.0, 18.0, 7.0, GREEN),
            3: (12.6, 20.5, 14.0, 5.0, GREEN_2),
            4: (11.6, 19.0, 10.0, 4.0, MUTED),
        }
        size, leading, before, after, color = specs[level]
        lines = self.engine.wrap_text(block.text, CONTENT_W - (14 if level == 2 else 0),
                                      size, bold=True, justify=False, balance=False)
        height = before + len(lines) * leading + after + (6 if level == 2 else 0)
        return size, leading, before, after, color, lines, height

    def _following_minimum(self, blocks: Sequence[Block]) -> float:
        if not blocks:
            return 0.0
        first = blocks[0]
        if first.kind == "heading" and first.level != 1:
            # Keep consecutive H2/H3/H4 openers together with the first body
            # unit; otherwise an H3 can paginate away and strand its parent H2.
            return self._heading_layout(first)[-1] + self._following_minimum(blocks[1:])
        return self._next_block_minimum(first)

    def heading(self, block: Block, following_blocks: Sequence[Block]) -> None:
        level = block.level
        size, leading, before, after, color, lines, height = self._heading_layout(block)
        if self.y - height - self._following_minimum(following_blocks) < BOTTOM:
            self.new_page()
        self.y -= before
        self._bookmark(block.ident, plain_text(parse_inline(block.text)),
                       level=level - 1, top=self.y + leading, closed=level >= 2)
        if level == 2:
            self.canvas.setFillColor(HexColor(BRASS))
            self.canvas.rect(PAGE_W - MARGIN_X - 36, self.y - 1, 36, 2.4, stroke=0, fill=1)
            self.y -= 7
        self._draw_prepared_lines(lines, x=MARGIN_X, width=CONTENT_W - (14 if level == 2 else 0),
                                  size=size, leading=leading, color=color, kind=f"h{level}")
        self.y -= after

    def chapter_title(self, block: Block) -> None:
        title = plain_text(parse_inline(block.text))
        self.current_header = title
        self.new_page(chrome=True, header=False)
        band_top = PAGE_H - 64
        band_height = 126.0
        band_bottom = band_top - band_height
        band_x = MARGIN_X - 12
        band_w = CONTENT_W + 24
        c = self.canvas
        c.setFillColor(HexColor(GREEN))
        c.roundRect(band_x, band_bottom, band_w, band_height, 10, stroke=0, fill=1)
        c.setFillColor(HexColor(BRASS))
        c.rect(band_x + band_w - 5, band_bottom + 14, 5, band_height - 28, stroke=0, fill=1)
        self._bookmark(block.ident, title, level=0, top=band_top + 4, closed=False)
        number_match = re.match(r"^فصل\s+([۰-۹]+)\s*[—-]", title)
        text_x = band_x + 28
        text_w = band_w - 56
        if number_match:
            number = number_match.group(1)
            self._single_line(number, band_x + 24, band_bottom + 42, 88, 54,
                              align="left", color="#D8BF8B", bold=True)
            text_x = band_x + 120
            text_w = band_w - 150
        self._single_line(COLLECTION, text_x, band_top - 23, text_w, 8.6,
                          color="#D8BF8B", bold=True)
        size = 20.5 if len(title) < 95 else 18.8
        lines = self.engine.wrap_text(block.text, text_w, size, bold=True,
                                      justify=False, balance=False)
        total_height = len(lines) * 30
        title_top = band_top - 42 - max(0, (60 - total_height) / 2)
        for index, line in enumerate(lines):
            baseline = title_top - size * 1.05 - index * 30
            self.engine.draw_line(c, line, text_x, baseline, text_w, size,
                                  color="#FFFFFF", record_links=False)
            self.qa_lines.append({"page": self.page_no, "y": round(baseline, 2),
                                  "kind": "h1", "chapter": self.current_chapter,
                                  "text": line.raw_text})
        self.y = band_bottom - 22
        rendered = logical_wrapped_text(lines)
        if normalized_space(title) != normalized_space(rendered):
            raise AssertionError(f"Chapter title changed text/spacing: {title!r} != {rendered!r}")
        self.qa_blocks.append({"chapter": self.current_chapter, "kind": "h1",
                               "page_start": self.page_no, "page_end": self.page_no,
                               "source": title, "rendered": rendered})

    # ---- lists, callouts, equations ---------------------------------------
    def list_block(self, block: Block) -> None:
        is_reference = self.current_chapter == "16"
        size = 8.8 if is_reference else 11.5
        leading = 14.0 if is_reference else 20.8
        marker_w = 30 if is_reference else 26
        after_item = 6.0 if is_reference else 3.5
        text_w = CONTENT_W - marker_w
        for item in block.items:
            if is_reference:
                # A bibliography record, its identifiers/URL and its scope note
                # are one logical record: never orphan a scope note on a new page.
                item_height = self._reference_item_height(item)
                if self.y - item_height < BOTTOM and item_height <= TOP - BOTTOM:
                    self.new_page()
            else:
                minimum = 4 * leading if item.get("ident") else 2 * leading
                if self.y - minimum < BOTTOM:
                    self.new_page()
            if item.get("ident"):
                self._bookmark(item["ident"], top=self.y + 6)
            marker = item["marker"]
            if item.get("task") is not None:
                box_size = 10.0
                bx = PAGE_W - MARGIN_X - box_size - 1
                by = self.y - size * 1.05
                self.canvas.setStrokeColor(HexColor(GREEN_2))
                self.canvas.setLineWidth(0.8)
                self.canvas.rect(bx, by, box_size, box_size, stroke=1, fill=0)
                if item["task"]:
                    self.canvas.setStrokeColor(HexColor(BRASS))
                    self.canvas.setLineWidth(1.4)
                    self.canvas.line(bx + 2, by + 5, bx + 4.3, by + 2.5)
                    self.canvas.line(bx + 4.3, by + 2.5, bx + 8.3, by + 8)
            else:
                marker_text = f"{marker}." if block.meta.get("ordered") else "•"
                self._single_line(marker_text, PAGE_W - MARGIN_X - marker_w + 3,
                                  self.y - size * 1.08, marker_w - 3, size,
                                  color=BRASS if not block.meta.get("ordered") else GREEN,
                                  bold=True)
            item_text = item["text"]
            item_plain = plain_text(parse_inline(item_text))
            pure_ltr = is_reference and not _has_persian(item_plain)
            self.paragraph(item_text, width=text_w, size=size, leading=leading,
                           after=1.5 if item.get("extra") else after_item,
                           base_dir="L" if pure_ltr else "R",
                           align="left" if pure_ltr else "right",
                           justify=not pure_ltr, kind="reference" if is_reference else "list")
            for extra in item.get("extra", []):
                extra_plain = plain_text(parse_inline(extra))
                extra_ltr = not _has_persian(extra_plain)
                self.paragraph(extra, width=text_w, size=size - (0.2 if is_reference else 0),
                               leading=leading, after=1.8, color=MUTED if not extra_ltr else INK,
                               base_dir="L" if extra_ltr else "R",
                               align="left" if extra_ltr else "right", justify=False,
                               kind="reference-extra" if is_reference else "list-extra",
                               track_qa=True)
            if is_reference:
                self.canvas.setStrokeColor(HexColor("#E6ECE7"))
                self.canvas.setLineWidth(0.35)
                self.canvas.line(MARGIN_X, self.y + 3, PAGE_W - MARGIN_X - marker_w, self.y + 3)
        self.y -= 4 if not is_reference else 1

    def quote(self, block: Block) -> None:
        warning = bool(block.meta.get("warning"))
        size, leading = 11.1, 20.0
        inner_x = MARGIN_X + 16
        inner_w = CONTENT_W - 32
        prepared = [self.engine.wrap_text(item["text"], inner_w, size, justify=True)
                    for item in block.items]
        height = 22 + sum(len(lines) * leading for lines in prepared) + 6 * (len(prepared) - 1)
        if self.y - height < BOTTOM:
            self.new_page()
        top = self.y
        bottom = top - height
        c = self.canvas
        c.setFillColor(HexColor("#FFF3EC" if warning else PALE))
        c.setStrokeColor(HexColor("#E4C1B3" if warning else "#D8E1D8"))
        c.setLineWidth(0.6)
        c.roundRect(MARGIN_X, bottom, CONTENT_W, height, 6, stroke=1, fill=1)
        c.setFillColor(HexColor(WARNING if warning else BRASS))
        c.rect(PAGE_W - MARGIN_X - 4, bottom + 6, 4, height - 12, stroke=0, fill=1)
        self.y = top - 12
        for idx, lines in enumerate(prepared):
            self._draw_prepared_lines(lines, x=inner_x, width=inner_w, size=size,
                                      leading=leading, color=INK, kind="warning" if warning else "quote")
            if idx + 1 < len(prepared):
                self.y -= 6
        self.y = bottom - 10
        source = " ".join(plain_text(parse_inline(item["text"])) for item in block.items)
        rendered = " ".join(logical_wrapped_text(lines) for lines in prepared)
        assert normalized_space(source) == normalized_space(rendered)
        self.qa_blocks.append({"chapter": self.current_chapter, "kind": "quote",
                               "page_start": self.page_no, "page_end": self.page_no,
                               "source": source, "rendered": rendered})

    def equation(self, block: Block) -> None:
        invalid = "invalid" in block.meta.get("classes", "")
        size, leading = 10.8, 18.0
        inner_w = CONTENT_W - 42
        lines = self.engine.wrap_text(block.text, inner_w, size, base_dir="L",
                                      justify=False, balance=False)
        label = "رابطهٔ غیرمعتبر به‌عنوان قانون کمی" if invalid else ""
        height = 20 + len(lines) * leading + (20 if invalid else 0)
        if self.y - height < BOTTOM:
            self.new_page()
        top = self.y
        bottom = top - height
        c = self.canvas
        c.setFillColor(HexColor("#FFF2EE" if invalid else "#F2F6F4"))
        c.setStrokeColor(HexColor("#D9A897" if invalid else "#D4E0D9"))
        c.roundRect(MARGIN_X, bottom, CONTENT_W, height, 5, stroke=1, fill=1)
        baseline = top - 11 - size
        for index, line in enumerate(lines):
            y = baseline - index * leading
            self.engine.draw_line(c, line, MARGIN_X + 21, y, inner_w, size,
                                  align="center", color=WARNING if invalid else GREEN,
                                  record_links=False)
            if invalid:
                c.setStrokeColor(HexColor(WARNING))
                c.setLineWidth(1.2)
                line_start = MARGIN_X + 21 + (inner_w - line.width) / 2
                c.line(line_start - 4, y + size * 0.35,
                       line_start + line.width + 4, y + size * 0.35)
        if invalid:
            self._single_line(label, MARGIN_X + 16, bottom + 15, CONTENT_W - 32, 8.8,
                              align="center", color=WARNING, bold=True)
        self.y = bottom - 10
        self.qa_blocks.append({"chapter": self.current_chapter, "kind": "equation",
                               "page_start": self.page_no, "page_end": self.page_no,
                               "source": plain_text(parse_inline(block.text)),
                               "rendered": logical_wrapped_text(lines)})

    # ---- tables ------------------------------------------------------------
    def _table_widths(self, block: Block, size: float) -> tuple[list[float], list[bool]]:
        ncols = len(block.rows[0])
        numeric: list[bool] = []
        max_words: list[float] = []
        avg_lengths: list[float] = []
        for col in range(ncols):
            body = [row[col] for row in block.rows[1:] if row[col].strip()]
            digit_cells = 0
            for cell in body:
                value = plain_text(parse_inline(cell))
                if not _has_persian(value) and any(ch.isdigit() for ch in value) and len(value) <= 45:
                    digit_cells += 1
            numeric.append(bool(body) and digit_cells >= math.ceil(len(body) * 0.60))
            widths: list[float] = []
            lengths: list[int] = []
            for row in [block.rows[0]] + block.rows[1:]:
                runs = parse_inline(row[col])
                lengths.append(len(plain_text(runs)))
                for unit in self.engine._tokenize(runs):
                    widths.append(self.engine.unit_width(unit, size, "R"))
            max_words.append(max(widths or [0.0]))
            avg_lengths.append(sum(lengths) / max(1, len(lengths)))

        if ncols <= 4:
            text_min, num_min = 72.0, 52.0
        elif ncols == 5:
            text_min, num_min = 59.0, 43.0
        else:
            text_min, num_min = 48.0, 36.0
        mins = [num_min if numeric[i] else text_min for i in range(ncols)]
        if sum(mins) > CONTENT_W:
            scale = CONTENT_W / sum(mins)
            mins = [value * scale for value in mins]
        weights = [
            0.18 if numeric[i] else max(0.45, (avg_lengths[i] / 18.0) ** 0.72)
            for i in range(ncols)
        ]
        caps = [
            (max_words[i] + 24) if numeric[i] else CONTENT_W
            for i in range(ncols)
        ]
        caps = [max(caps[i], mins[i]) for i in range(ncols)]
        widths = list(mins)
        remaining = CONTENT_W - sum(widths)
        active = set(range(ncols))
        while remaining > 0.05 and active:
            weight_sum = sum(weights[i] for i in active)
            saturated: list[int] = []
            for i in list(active):
                share = remaining * weights[i] / weight_sum
                if widths[i] + share >= caps[i]:
                    remaining -= caps[i] - widths[i]
                    widths[i] = caps[i]
                    saturated.append(i)
            if saturated:
                for i in saturated:
                    active.remove(i)
                continue
            for i in active:
                widths[i] += remaining * weights[i] / weight_sum
            remaining = 0.0
        if remaining > 0.05:
            # Every column reached its cap (notably all-numeric tables). The
            # background spans CONTENT_W, so relax caps proportionally rather
            # than leaving an empty band beside a narrower cell grid.
            scale = CONTENT_W / sum(widths)
            widths = [value * scale for value in widths]
        assert math.isclose(sum(widths), CONTENT_W, abs_tol=0.01), (widths, CONTENT_W)
        return widths, numeric

    def _cell_lines(self, text: str, width: float, size: float, leading: float,
                    *, bold: bool = False) -> tuple[list[LineLayout], str, str]:
        value = plain_text(parse_inline(text))
        base = "R" if _has_persian(value) else "L"
        align = "right" if base == "R" else "left"
        lines = self.engine.wrap_text(text, width, size, base_dir=base, bold=bold,
                                      justify=False, balance=False)
        return lines, base, align

    def table(self, block: Block) -> None:
        self.table_count += 1
        ncols = len(block.rows[0])
        size = 9.0 if ncols <= 4 else (8.5 if ncols == 5 else 8.0)
        leading = 14.2 if ncols <= 4 else 13.3
        pad_x, pad_y = 6.0, 6.0
        widths, numeric = self._table_widths(block, size)
        self.y -= 5
        start_page = self.page_no
        source = " ".join(plain_text(parse_inline(cell)) for row in block.rows for cell in row)
        rendered_parts: list[str] = []

        def prepare_row(row: list[str], header: bool = False) -> tuple[list[list[LineLayout]], list[str], float]:
            all_lines: list[list[LineLayout]] = []
            aligns: list[str] = []
            max_height = 0.0
            for col, cell in enumerate(row):
                lines, _, align = self._cell_lines(cell, widths[col] - 2 * pad_x,
                                                   size - (0.1 if header else 0), leading,
                                                   bold=header)
                if header or numeric[col]:
                    align = "center"
                all_lines.append(lines)
                aligns.append(align)
                max_height = max(max_height, len(lines) * leading + 2 * pad_y)
            return all_lines, aligns, max(28.0, max_height)

        header_lines, header_aligns, header_height = prepare_row(block.rows[0], True)
        first_lines, first_aligns, first_height = prepare_row(block.rows[1]) if len(block.rows) > 1 else ([], [], 0)

        def draw_row(prepared: list[list[LineLayout]], aligns: list[str], height: float,
                     *, header: bool = False, odd: bool = False, record: bool = True) -> None:
            top = self.y
            bottom = top - height
            c = self.canvas
            c.setFillColor(HexColor(GREEN if header else ("#F6F8F5" if odd else "#FFFFFF")))
            c.rect(MARGIN_X, bottom, CONTENT_W, height, stroke=0, fill=1)
            right = PAGE_W - MARGIN_X
            for col, lines in enumerate(prepared):
                width = widths[col]
                left = right - width
                c.setStrokeColor(HexColor("#3F665A" if header else RULE))
                c.setLineWidth(0.45)
                c.rect(left, bottom, width, height, stroke=1, fill=0)
                color = "#FFFFFF" if header else INK
                for line_index, line in enumerate(lines):
                    baseline = top - pad_y - size * 1.02 - line_index * leading
                    self.engine.draw_line(c, line, left + pad_x, baseline,
                                          width - 2 * pad_x, size, align=aligns[col], color=color)
                    self.qa_lines.append({"page": self.page_no, "y": round(baseline, 2),
                                          "kind": "th" if header else "td",
                                          "chapter": self.current_chapter, "text": line.raw_text})
                if record:
                    rendered_parts.append(logical_wrapped_text(lines))
                right = left
            self.y = bottom

        if self.y - header_height - first_height < BOTTOM:
            self.new_page()
        draw_row(header_lines, header_aligns, header_height, header=True)
        for row_index, row in enumerate(block.rows[1:]):
            if row_index == 0 and first_lines:
                row_lines, row_aligns, row_height = first_lines, first_aligns, first_height
            else:
                row_lines, row_aligns, row_height = prepare_row(row)
            if row_height > TOP - BOTTOM - header_height - 10:
                raise RuntimeError(f"Table row too tall ({row_height:.1f} pt) in chapter {self.current_chapter}")
            if self.y - row_height < BOTTOM:
                self.new_page()
                draw_row(header_lines, header_aligns, header_height, header=True, record=False)
            draw_row(row_lines, row_aligns, row_height, odd=bool(row_index % 2))
        self.y -= 10
        # Cell order in the PDF drawing is the same logical column order.
        rendered_table = " ".join(rendered_parts)
        assert normalized_space(source) == normalized_space(rendered_table), (
            f"Table text mismatch in chapter {self.current_chapter}, table {self.table_count}")
        self.qa_blocks.append({"chapter": self.current_chapter, "kind": "table",
                               "page_start": start_page, "page_end": self.page_no,
                               "source": source, "rendered": rendered_table})

    # ---- images ------------------------------------------------------------
    def image(self, block: Block) -> None:
        path: Path = block.meta["path"]
        if not path.exists():
            raise FileNotFoundError(path)
        with Image.open(path) as img:
            px_w, px_h = img.size
        is_portrait = self.current_chapter == "99"
        max_w = 176.0 if is_portrait else CONTENT_W - 20
        max_h = 220.0 if is_portrait else 390.0
        scale = min(max_w / px_w, max_h / px_h)
        draw_w, draw_h = px_w * scale, px_h * scale
        caption = "" if is_portrait else block.text
        caption_lines = self.engine.wrap_text(caption, CONTENT_W - 30, 9.3,
                                              justify=False, balance=False) if caption else []
        height = draw_h + (len(caption_lines) * 15 + 12 if caption else 8)
        if self.y - height < BOTTOM:
            self.new_page()
        x = (PAGE_W - draw_w) / 2
        y = self.y - draw_h
        self._bookmark(block.ident, top=self.y + 4)
        if is_portrait:
            self.canvas.setFillColor(HexColor(PALE))
            self.canvas.roundRect(x - 9, y - 9, draw_w + 18, draw_h + 18, 8, stroke=0, fill=1)
        self.canvas.drawImage(str(path), x, y, width=draw_w, height=draw_h,
                              preserveAspectRatio=True, mask="auto")
        self.y = y - 7
        if caption_lines:
            self._figure_local[self.current_chapter] = self._figure_local.get(self.current_chapter, 0) + 1
            self.figure_count += 1
            local = self._figure_local[self.current_chapter]
            prefix = f"شکل {fa_num(self.current_chapter)}‑{fa_num(local)} — "
            caption_runs = parse_inline(prefix + caption)
            caption_lines = self.engine.wrap_runs(caption_runs, CONTENT_W - 30, 9.3,
                                                  justify=False, balance=False)
            self._draw_prepared_lines(caption_lines, x=MARGIN_X + 15, width=CONTENT_W - 30,
                                      size=9.3, leading=15.0, color=MUTED,
                                      align="center", kind="caption")
            self.y -= 7
        else:
            self.y -= 10

    # ---- front matter and TOC ---------------------------------------------
    def cover(self) -> None:
        self.new_page(chrome=False)
        draw_cover_art(self.canvas, PAGE_W, PAGE_H)
        self._bookmark("cover", top=PAGE_H)

    def title_page(self) -> None:
        self.new_page(chrome=False)
        c = self.canvas
        c.setFillColor(HexColor(IVORY))
        c.rect(0, 0, PAGE_W, PAGE_H, stroke=0, fill=1)
        c.setFillColor(HexColor(GREEN))
        c.rect(0, PAGE_H - 16, PAGE_W, 16, stroke=0, fill=1)
        self._bookmark("title-page", TITLE, level=0, top=PAGE_H - 60, closed=False)
        self._single_line(COLLECTION, 90, PAGE_H - 112, PAGE_W - 180, 10.5,
                          align="center", color=BRASS, bold=True)
        self.paragraph(TITLE, x=75, width=PAGE_W - 150, size=29, leading=43,
                       after=16, color=GREEN, align="center", justify=False,
                       bold=True, kind="title", track_qa=False)
        # paragraph() starts at TOP; move the title block to the optical center.
        # The cover/title artwork below uses explicit coordinates instead.
        # Reset by overdrawing is undesirable, so title_page uses helper below.

    def _center_text(self, text: str, top: float, width: float, size: float, leading: float,
                     *, color: str, bold: bool = False) -> float:
        x = (PAGE_W - width) / 2
        lines = self.engine.wrap_text(text, width, size, bold=bold, justify=False, balance=False)
        for index, line in enumerate(lines):
            self.engine.draw_line(self.canvas, line, x, top - size * 1.05 - index * leading,
                                  width, size, align="center", color=color, record_links=False)
        return len(lines) * leading

    def draw_title_page(self) -> None:
        self.new_page(chrome=False)
        c = self.canvas
        c.setFillColor(HexColor(IVORY))
        c.rect(0, 0, PAGE_W, PAGE_H, stroke=0, fill=1)
        c.setFillColor(HexColor(GREEN))
        c.rect(0, PAGE_H - 16, PAGE_W, 16, stroke=0, fill=1)
        self._bookmark("title-page", TITLE, level=0, top=PAGE_H - 60, closed=False)
        self._single_line(COLLECTION, 80, PAGE_H - 120, PAGE_W - 160, 10.5,
                          align="center", color=BRASS, bold=True)
        used = self._center_text(TITLE, PAGE_H - 205, PAGE_W - 130, 30, 44,
                                 color=GREEN, bold=True)
        c.setFillColor(HexColor(BRASS))
        c.rect(PAGE_W / 2 - 46, PAGE_H - 205 - used - 10, 92, 3, stroke=0, fill=1)
        self._center_text(SUBTITLE, PAGE_H - 245 - used, PAGE_W - 150, 13.5, 24, color=MUTED)
        self._center_text(AUTHOR, 340, PAGE_W - 140, 16, 26, color=GREEN, bold=True)
        self._center_text(AUTHOR_CREDENTIAL, 304, PAGE_W - 130, 9.5, 18, color=MUTED)
        c.setFillColor(HexColor("#FFF3EC"))
        c.setStrokeColor(HexColor("#E1B7A5"))
        c.roundRect(76, 132, PAGE_W - 152, 86, 7, stroke=1, fill=1)
        self._center_text("هشت فرمول کارگاه، پیشنهادی و آزمایش‌نشده‌اند؛ استفاده روی انسان و فروش پیش از اعتبارسنجی کامل مجاز نیست.",
                          199, PAGE_W - 184, 10.5, 19, color=WARNING, bold=True)
        self._single_line(EDITION + " • " + EDITION_DATE_FA, 80, 80, PAGE_W - 160, 9.2,
                          align="center", color=MUTED)

    def section_front_title(self, ident: str, title: str) -> None:
        self.current_header = title
        self.new_page()
        self._bookmark(ident, title, level=0, top=TOP + 4, closed=False)
        lines = self.engine.wrap_text(title, CONTENT_W, 21, bold=True,
                                      justify=False, balance=False)
        self._draw_prepared_lines(lines, x=MARGIN_X, width=CONTENT_W, size=21,
                                  leading=32, color=GREEN, kind="front-h1")
        self.canvas.setFillColor(HexColor(BRASS))
        self.canvas.rect(PAGE_W - MARGIN_X - 52, self.y - 1, 52, 2.5, stroke=0, fill=1)
        self.y -= 20

    def legal_pages(self) -> None:
        self.current_chapter = ""
        self.section_front_title("legal-note", "یادداشت نسخه، مسئولیت و ایمنی")
        for text in LEGAL_PARAGRAPHS:
            self.paragraph(text, size=10.8, leading=19.8, after=9)
        self.y -= 4
        rows = [
            ["مشخصات نسخه", "شرح"],
            ["عنوان", TITLE],
            ["نویسنده", AUTHOR],
            ["تاریخ تثبیت منابع و مقررات", EDITION_DATE_FA],
            ["دامنه", "۱۳ فصل اصلی؛ واژه‌نامه و پیوست‌های مرجع؛ ۸ فرمول پیشنهادی و آزمایش‌نشده"],
            ["فونت‌های embedded", "AcidBookFA: Vazirmatn (SIL OFL 1.1) + DejaVu Sans (Bitstream Vera/DejaVu)"],
        ]
        self.table(Block("table", rows=rows, aligns=["right", "right"]))

    def how_to_use_pages(self) -> None:
        self.current_chapter = ""
        self.section_front_title("reading-guide", "راهنمای استفاده از کتاب")
        self.paragraph(HOW_TO_USE_INTRO, size=11.2, leading=20.5, after=10)
        rows = [["مسیر خواندن", "فصل‌های پیشنهادی", "تمرکز و مرز استفاده"]]
        rows.extend([list(track) for track in READING_TRACKS])
        self.table(Block("table", rows=rows, aligns=["right", "right", "right"]))
        self.paragraph("چهار قاعده برای خواندن عددها و شواهد", size=13.2, leading=22,
                       after=6, color=GREEN, bold=True, justify=False, track_qa=False)
        self.list_block(Block("list", items=[{"marker": "•", "text": rule, "extra": [], "task": None}
                                             for rule in READING_RULES], meta={"ordered": False}))

    def _toc_entries(self) -> list[dict[str, Any]]:
        return printed_toc_entries(self.all_chapters)

    def _linked_page_entries(self, entries: Sequence[dict[str, Any]], *, kind: str) -> None:
        for entry in entries:
            is_chapter = entry.get("level") == 1
            size = 10.7 if is_chapter else 9.3
            leading = 17.2 if is_chapter else 15.4
            indent = 0 if is_chapter else 15
            before = 6.5 if is_chapter else 0.5
            text_x = MARGIN_X + 43
            text_w = CONTENT_W - 43 - indent
            lines = self.engine.wrap_text(entry["text"], text_w, size, bold=is_chapter,
                                          justify=False, balance=False)
            height = before + len(lines) * leading + 1.5
            if self.y - height < BOTTOM:
                self.new_page()
            self.y -= before
            first_baseline = self.y - size * 1.05
            page_label = (fa_num(self.page_numbers[entry["ident"]])
                          if entry["ident"] in self.page_numbers else "۰۰۰")
            self._single_line(page_label, MARGIN_X, first_baseline, 34, size,
                              align="left", color=BRASS if is_chapter else MUTED,
                              bold=is_chapter)
            for index, line in enumerate(lines):
                baseline = first_baseline - index * leading
                self.engine.draw_line(self.canvas, line, text_x - indent, baseline,
                                      text_w, size, align="right",
                                      color=GREEN if is_chapter else INK, record_links=False)
                line_kind = ("toc-chapter" if is_chapter else "toc-section") if kind == "toc" else kind
                self._record_line(line, line_kind)
                if index == len(lines) - 1:
                    line_start = text_x - indent + text_w - line.width
                    left_ink = line_start + min((g.x for g in line.glyphs), default=0)
                    dot_x0 = MARGIN_X + 39
                    dot_x1 = left_ink - 8
                    if dot_x1 > dot_x0 + 8:
                        self.canvas.setFillColor(HexColor("#C5CFC7"))
                        dot = dot_x0
                        while dot < dot_x1:
                            self.canvas.circle(dot, baseline + 1.2, 0.62, stroke=0, fill=1)
                            dot += 5.4
            entry_top = self.y + 2
            self.y -= len(lines) * leading + 1.5
            self.canvas.linkRect("", entry["ident"],
                                 (MARGIN_X, self.y, PAGE_W - MARGIN_X, entry_top),
                                 relative=0, thickness=0)

    def toc(self) -> None:
        self.current_chapter = ""
        self.section_front_title("toc", "فهرست مطالب")
        start = self.page_no
        self._linked_page_entries(self._toc_entries(), kind="toc")
        self.toc_pages = list(range(start, self.page_no + 1))

    def figure_index(self) -> None:
        self.current_chapter = ""
        self.section_front_title("figure-index", "فهرست شکل‌ها و کارت‌های ممیزی")
        start = self.page_no
        self.paragraph(
            "پیوند هر عنوان به صفحهٔ شکل می‌رود. شرح کوتاهِ این فهرست جایگزین کپشن کامل و هشدارِ علمیِ کنار تصویر نیست.",
            size=10.2, leading=18.0, after=8, color=MUTED,
        )
        entries = [{"ident": item["ident"], "text": item["label"], "level": 2,
                    "chapter": item["chapter"]} for item in figure_entries(self.chapters)]
        self._linked_page_entries(entries, kind="figure-index")
        self.figure_index_pages = list(range(start, self.page_no + 1))

    # ---- book loop ---------------------------------------------------------
    def render_chapter(self, chapter: Chapter) -> None:
        self.current_chapter = chapter.number
        self.current_header = chapter.title
        for index, block in enumerate(chapter.blocks):
            if block.kind == "heading" and block.level == 1:
                self.chapter_title(block)
            elif block.kind == "heading":
                self.heading(block, chapter.blocks[index + 1:])
            elif block.kind == "paragraph":
                self.paragraph(block.text)
            elif block.kind == "list":
                self.list_block(block)
            elif block.kind == "quote":
                self.quote(block)
            elif block.kind == "equation":
                self.equation(block)
            elif block.kind == "table":
                self.table(block)
            elif block.kind == "image":
                self.image(block)
            elif block.kind == "rule":
                self.y -= 6
                self.canvas.setStrokeColor(HexColor(RULE))
                self.canvas.line(MARGIN_X, self.y, PAGE_W - MARGIN_X, self.y)
                self.y -= 12
            else:
                raise ValueError(block.kind)

    def build(self) -> dict[str, Any]:
        self.cover()
        self.draw_title_page()
        self.legal_pages()
        # The verified author portrait and biography belong to the front matter,
        # while the source file remains 99-*.md for corpus compatibility.
        self.render_chapter(self.author_chapter)
        self.how_to_use_pages()
        self.toc()
        self.figure_index()
        for chapter in self.chapters:
            self.render_chapter(chapter)
        if self.page_active:
            self.canvas.showPage()
        self.canvas.save()
        return {
            "pages": self.page_no,
            "page_map": self.page_map,
            "tables": self.table_count,
            "figures": self.figure_count,
            "toc_pages": self.toc_pages,
            "figure_index_pages": self.figure_index_pages,
            "qa_blocks": self.qa_blocks,
            "qa_lines": self.qa_lines,
        }


def chapter_paths() -> list[Path]:
    order = ["00-pishgoftar.md"]
    order += [f"{number:02d}-" for number in range(1, 14)]
    order += ["14-", "15-", "16-manabe.md", "99-darbareh-nevisande.md"]
    paths: list[Path] = []
    for item in order:
        if item.endswith(".md"):
            path = CHAPTER_DIR / item
            if path.exists():
                paths.append(path)
            elif not item.startswith(("14", "15")):
                raise FileNotFoundError(path)
        else:
            paths.extend(sorted(CHAPTER_DIR.glob(item + "*.md")))
    return paths


def build_book(output: Path, passes: int = 2) -> dict[str, Any]:
    # Reproducible metadata and document ID; callers may explicitly override the epoch.
    source_date_epoch = int(datetime.fromisoformat(EDITION_DATE_ISO + "T12:00:00+00:00").timestamp())
    os.environ.setdefault("SOURCE_DATE_EPOCH", str(source_date_epoch))
    source_date_epoch = int(os.environ["SOURCE_DATE_EPOCH"])
    chapters = [parse_chapter(path) for path in chapter_paths()]
    page_numbers: dict[str, int] = {}
    result: dict[str, Any] = {}
    for pass_index in range(passes):
        target = BytesIO() if pass_index + 1 < passes else output
        builder = PDFBook(target, chapters, page_numbers)
        result = builder.build()
        new_numbers = {key: value for key, value in result["page_map"].items()}
        if page_numbers and new_numbers != page_numbers:
            if pass_index + 1 >= passes:
                raise RuntimeError("TOC page numbers did not converge")
            page_numbers = new_numbers
            continue
        page_numbers = new_numbers
        if pass_index + 1 < passes:
            # A second pass is still required to replace zero placeholders.
            continue
    output.parent.mkdir(parents=True, exist_ok=True)
    QA_DIR.mkdir(parents=True, exist_ok=True)
    public_result = {key: value for key, value in result.items() if key not in {"qa_blocks", "qa_lines"}}
    public_result.update({
        "pdf": str(output.resolve().relative_to(ROOT)),
        "bytes": output.stat().st_size,
        "sha256": hashlib.sha256(output.read_bytes()).hexdigest(),
        "source_date_epoch": source_date_epoch,
        "body_size_pt": BODY_SIZE,
        "body_leading_pt": BODY_LEADING,
        "content_width_pt": CONTENT_W,
        "chapters": [path.name for path in chapter_paths()],
        "qa_block_count": len(result["qa_blocks"]),
        "qa_line_count": len(result["qa_lines"]),
    })
    (QA_DIR / "pdf-build.json").write_text(json.dumps(public_result, ensure_ascii=False, indent=2) + "\n")
    (QA_DIR / "pdf-layout-lines.json").write_text(json.dumps(result["qa_lines"], ensure_ascii=False) + "\n")
    (QA_DIR / "pdf-layout-blocks.json").write_text(json.dumps(result["qa_blocks"], ensure_ascii=False, indent=2) + "\n")
    return public_result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, default=PRODUCTION / "piling-asidi-fa.pdf")
    parser.add_argument("--passes", type=int, default=2)
    args = parser.parse_args()
    stats = build_book(args.out, passes=args.passes)
    print(json.dumps({k: v for k, v in stats.items() if k != "page_map"}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
