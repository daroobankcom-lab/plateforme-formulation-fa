#!/usr/bin/env python3
"""Minimal scientific cover shared by the print PDF and web thumbnails."""
from __future__ import annotations

from io import BytesIO
from pathlib import Path
import math

from PIL import Image
import pymupdf
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor

from book_config import (AUTHOR, AUTHOR_CREDENTIAL, COLLECTION, COVER_SUBTITLE,
                         EDITION, FORMULA_COUNT, MAIN_CHAPTER_COUNT, SOURCE_COUNT)
from persian_text import fa_num, get_engine

ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = ROOT / "content/livres/piling-asidi-fa/production/images/couverture"
DESIGN_W, DESIGN_H = 1240, 1754

IVORY = "#F7F4EC"
GREEN = "#153C34"
GREEN_2 = "#245A4D"
BRASS = "#B38B4B"
BRASS_LIGHT = "#D8BF8B"
INK = "#1B2E29"
MUTED = "#5F6F68"
PALE = "#E8EFE9"
WHITE = "#FFFFFF"


def _text(c, text: str, x: float, top: float, width: float, size: float, leading: float,
          *, color: str = INK, bold: bool = False, align: str = "right") -> float:
    engine = get_engine()
    lines = engine.wrap_text(text, width, size, bold=bold, justify=False, balance=False)
    for index, line in enumerate(lines):
        baseline = top - size * 1.05 - index * leading
        engine.draw_line(c, line, x, baseline, width, size, align=align, color=color,
                         record_links=False)
    return len(lines) * leading


def draw_cover_art(c, width: float = DESIGN_W, height: float = DESIGN_H) -> None:
    sx, sy = width / DESIGN_W, height / DESIGN_H
    c.saveState()
    c.scale(sx, sy)
    w, h = DESIGN_W, DESIGN_H

    c.setFillColor(HexColor(IVORY))
    c.rect(0, 0, w, h, stroke=0, fill=1)
    c.setFillColor(HexColor(GREEN))
    c.rect(0, h - 700, w, 700, stroke=0, fill=1)

    # Quiet laboratory grid; no ornamental frame or stock photograph.
    c.setStrokeColor(HexColor("#214A41"))
    c.setLineWidth(0.7)
    for x in range(40, w, 48):
        c.line(x, h - 700, x, h)
    for y in range(h - 700, h + 1, 48):
        c.line(0, y, w, y)
    c.setFillColor(HexColor(BRASS))
    c.rect(0, h - 705, w, 5, stroke=0, fill=1)

    c.setFillColor(HexColor("#204D42"))
    c.roundRect(w - 526, h - 132, 426, 48, 8, stroke=0, fill=1)
    _text(c, COLLECTION, w - 510, h - 94, 394, 20, 28, color=BRASS_LIGHT, bold=True)

    _text(c, "پیلینگ‌های اسیدی", 100, h - 205, w - 200, 84, 104,
          color=WHITE, bold=True)
    _text(c, "AHA و BHA", 100, h - 326, w - 200, 62, 78,
          color=BRASS_LIGHT, bold=True)
    c.setFillColor(HexColor(BRASS))
    c.rect(w - 350, h - 420, 250, 4, stroke=0, fill=1)
    _text(c, COVER_SUBTITLE, 100, h - 465, w - 200, 28, 48,
          color="#DCE8E2")

    # Central scientific model card.
    card_x, card_y, card_w, card_h = 90, 515, w - 180, 448
    c.setFillColor(HexColor(WHITE))
    c.setStrokeColor(HexColor("#D9E1DA"))
    c.setLineWidth(1.2)
    c.roundRect(card_x, card_y, card_w, card_h, 16, stroke=1, fill=1)
    _text(c, "از درصد روی برچسب تا مواجههٔ واقعی", card_x + 36, card_y + card_h - 34,
          card_w - 72, 27, 38, color=GREEN, bold=True)

    # Coordinates increase left-to-right; Persian reading starts at the right.
    labels = [
        ("دوز و پاسخ", "سطح، زمان، سد"),
        ("پایه و فیلم", "حلالیت و تبخیر"),
        ("گونه و تعادل", "pH و pKₐ"),
        ("ماده و خلوص", "CoA و assay"),
    ]
    box_w, box_h, gap = 218, 118, 42
    total = 4 * box_w + 3 * gap
    start_x = card_x + (card_w - total) / 2
    box_top = card_y + 280
    for index, (title, sub) in enumerate(labels):
        # Draw left-to-right coordinates; reading starts at the rightmost box.
        bx = start_x + index * (box_w + gap)
        by = box_top - box_h
        c.setFillColor(HexColor("#E4EFE8" if index == 0 else PALE))
        c.setStrokeColor(HexColor("#BFCFC5"))
        c.roundRect(bx, by, box_w, box_h, 12, stroke=1, fill=1)
        c.setFillColor(HexColor(GREEN_2 if index == 0 else BRASS))
        c.circle(bx + box_w - 28, by + box_h - 28, 8, stroke=0, fill=1)
        _text(c, title, bx + 14, by + box_h - 38, box_w - 28, 23, 32,
              color=GREEN, bold=True, align="center")
        _text(c, sub, bx + 14, by + 48, box_w - 28, 17, 25,
              color=MUTED, align="center")
        if index < 3:
            ax0 = bx + box_w + 9
            ax1 = bx + box_w + gap - 9
            ay = by + box_h / 2
            c.setStrokeColor(HexColor(BRASS))
            c.setFillColor(HexColor(BRASS))
            c.setLineWidth(2)
            c.line(ax0, ay, ax1, ay)
            c.line(ax0, ay, ax0 + 9, ay + 6)
            c.line(ax0, ay, ax0 + 9, ay - 6)

    # Unionized fraction curve: conceptual, explicitly not an efficacy curve.
    gx0, gx1 = card_x + 112, card_x + card_w - 64
    gy0, gy1 = card_y + 54, card_y + 128
    c.setStrokeColor(HexColor("#B8C7BE"))
    c.setLineWidth(1)
    c.line(gx0, gy0, gx1, gy0)
    c.line(gx0, gy0, gx0, gy1)
    c.setStrokeColor(HexColor(GREEN_2))
    c.setLineWidth(3)
    points = []
    for step in range(81):
        ph = 2.0 + 4.0 * step / 80
        alpha = 1.0 / (1.0 + 10 ** (ph - 3.83))
        points.append((gx0 + (gx1 - gx0) * step / 80, gy0 + (gy1 - gy0) * alpha))
    path = c.beginPath()
    path.moveTo(*points[0])
    for point in points[1:]:
        path.lineTo(*point)
    c.drawPath(path, stroke=1, fill=0)
    _text(c, "سهم گونهٔ خنثی HA با pH — نمودار مفهومی، نه منحنی اثربخشی",
          gx0 + 18, gy1 + 28, gx1 - gx0 - 18, 17, 24, color=MUTED)
    _text(c, '<span dir="ltr">pH 2 → 6</span>', gx0, gy0 - 8, 180, 16, 22, color=MUTED)

    # Edition facts; formulas are never presented as ready for sale.
    strip_y = 336
    facts = [
        (fa_num(MAIN_CHAPTER_COUNT), "فصل علمی و کاربردی اصلی"),
        (fa_num(FORMULA_COUNT), "فرمول پیشنهادی و آزمایش‌نشده"),
        (fa_num(SOURCE_COUNT), "سند، مقاله و مرجع ثبت‌شده"),
    ]
    col_w = (w - 180) / 3
    for index, (number, label) in enumerate(facts):
        x = 90 + index * col_w
        if index:
            c.setStrokeColor(HexColor("#D5DCD5"))
            c.line(x, strip_y, x, strip_y + 128)
        _text(c, number, x + 20, strip_y + 118, col_w - 40, 54, 64,
              color=GREEN, bold=True, align="center")
        _text(c, label, x + 20, strip_y + 52, col_w - 40, 19, 28,
              color=MUTED, align="center")

    c.setFillColor(HexColor(BRASS))
    c.rect(w - 190, 250, 100, 4, stroke=0, fill=1)
    _text(c, AUTHOR, 90, 220, w - 180, 38, 50, color=GREEN, bold=True)
    _text(c, AUTHOR_CREDENTIAL, 90, 160, w - 180, 20, 31, color=MUTED)
    c.setStrokeColor(HexColor("#CFD7CF"))
    c.line(90, 88, w - 90, 88)
    _text(c, EDITION, 90, 68, w - 180, 17, 24, color=MUTED)
    c.restoreState()


def build_cover_files() -> tuple[Path, Path]:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    buffer = BytesIO()
    c = canvas.Canvas(buffer, pagesize=(DESIGN_W, DESIGN_H), pageCompression=1)
    draw_cover_art(c)
    c.showPage()
    c.save()
    doc = pymupdf.open(stream=buffer.getvalue(), filetype="pdf")
    pix = doc[0].get_pixmap(matrix=pymupdf.Matrix(1, 1), alpha=False)
    image = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
    full = OUT_DIR / "couverture.jpg"
    thumb = OUT_DIR / "couverture-mini.jpg"
    image.save(full, quality=94, subsampling=0, optimize=True)
    image.thumbnail((620, 877), Image.Resampling.LANCZOS)
    image.save(thumb, quality=90, optimize=True)
    print(f"Wrote {full.relative_to(ROOT)} and {thumb.name}")
    return full, thumb


if __name__ == "__main__":
    build_cover_files()
