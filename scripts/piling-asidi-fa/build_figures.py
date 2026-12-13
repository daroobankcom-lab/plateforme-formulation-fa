#!/usr/bin/env python3
"""Build scientifically scoped Persian SVG/PNG figures and audited photo cards.

The legacy diagrams are used only as a topic inventory. Every output below is
regenerated from explicit models or the verified formula master; fixed peel
calendars and multiplicative 'power' rules are intentionally not reproduced.
"""
from __future__ import annotations

import base64
import hashlib
import html
import json
import math
import re
from pathlib import Path
import subprocess
import sys

from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
PROD = ROOT / "content/livres/piling-asidi-fa/production"
BASE_IMAGES = ROOT / "content/livres/piling-asidi-fa/images"
SVG_DIR = PROD / "images/svg"
PNG_DIR = PROD / "images/figures"

BG = "#FAF7F2"
INK = "#22302B"
MUTED = "#5B6B64"
GREEN = "#245B47"
MINT = "#E7F1EB"
BRASS = "#A97D3F"
SAND = "#F3EBDD"
BLUE = "#3D6382"
PALE_BLUE = "#E9F0F5"
RED = "#A34838"
PALE_RED = "#F8EAE5"
PURPLE = "#725A86"
PALE_PURPLE = "#F0EBF4"
WHITE = "#FFFFFF"
RULE = "#D8D0C3"
FA_DIGITS = str.maketrans("0123456789.", "۰۱۲۳۴۵۶۷۸۹٫")


def fa(value: object) -> str:
    return str(value).translate(FA_DIGITS)


def esc(value: object) -> str:
    return html.escape(str(value), quote=True)


_SUB = "₀-₉⁰-⁹¹²³⁻"
_WORD = rf"[A-Za-z_][A-Za-z0-9_{_SUB}]*\.?(?:[./:\-–][A-Za-z0-9_{_SUB}]+)*"
_CHAIN = rf"(?:\s+(?:{_WORD}|[0-9]+(?:[.,][0-9]+)*(?:[/%][A-Za-z0-9²³]+)?|[۰-۹]+(?:[٫.,][۰-۹]+)?))*"
_LATIN_RUN = re.compile(
    r"\([^()\n]*[=÷×^][^()\n]*\)"
    rf"|[A-Za-zα-ωΑ-Ω_][A-Za-z0-9_α-ωΑ-Ω{_SUB}]*\s*=\s*(?:(?!\[[۰-۹])[^.؛\n\u0600-\u06FF]|\.(?=[0-9]))+(?<=\S)"
    rf"|{_WORD}(?:\s*[=<>≤≥≈+×÷−/]\s*(?:[A-Za-z0-9_({_SUB}\[])[A-Za-z0-9_./:\-\[\](){_SUB}^+×=÷−]*)+{_CHAIN}?"
    rf"|{_WORD}{_CHAIN}"
    rf"|(?:≈\s*)?[0-9]+(?:[.,][0-9]+)*(?:\s*(?:°\s*)?[A-Za-zµ%٪][A-Za-z0-9µ²³/]*(?:\s+[A-Za-z][A-Za-z0-9_{_SUB}]*)?)?"
)
_FA_CITATION_NUM = r"[۰-۹]+"
_FA_CITATION_ITEM = rf"(?:{_FA_CITATION_NUM}(?:\s+تا\s+|\s*[–-]\s*){_FA_CITATION_NUM}|{_FA_CITATION_NUM})"
_CITATION_TOKEN = re.compile(rf"\[{_FA_CITATION_ITEM}(?:\s*[,،;؛]\s*{_FA_CITATION_ITEM})*\]")


def rich_text(value: object, rtl: bool) -> str:
    """Isolate Latin/math runs and citations inside RTL SVG text.

    Plain unicode-bidi:embed reverses punctuation between adjacent LTR runs
    (e.g. QC/GMP and C_total > S_app). Unicode LRI/PDI isolates preserve
    reading order without triggering Chromium nested-tspan anchor bugs.
    """
    raw = str(value)
    if not rtl or not any(ord(ch) < 128 for ch in raw):
        return esc(raw)
    spans: list[tuple[int, int, bool]] = []
    occupied = [False] * len(raw)
    for match in _CITATION_TOKEN.finditer(raw):
        spans.append((match.start(), match.end(), False))
        for i in range(match.start(), match.end()):
            occupied[i] = True
    for match in _LATIN_RUN.finditer(raw):
        if any(occupied[match.start():match.end()]):
            continue
        spans.append((match.start(), match.end(), False))
    spans.sort(key=lambda item: (item[0], -(item[1] - item[0])))
    merged: list[tuple[int, int, bool]] = []
    for item in spans:
        if merged and item[0] < merged[-1][1]:
            continue
        merged.append(item)
    out: list[str] = []
    cursor = 0
    for start, end, _ in merged:
        out.append(esc(raw[cursor:start]))
        token = raw[start:end]
        if token.startswith("["):
            out.append(esc(token))
        else:
            # Unicode isolates avoid Chromium's SVG nested-tspan anchor bug.
            out.append("\u2066" + esc(token) + "\u2069")
        cursor = end
    out.append(esc(raw[cursor:]))
    return "".join(out)


def wrap_fa(text: str, width: float, size: float) -> list[str]:
    """Conservative wrapper; never split citations or multiword Latin runs."""
    capacity = max(8.0, width / (size * 0.57))
    raw_lines: list[str] = []
    citations: list[tuple[str, str]] = []
    for paragraph in text.split("\n"):
        cursor = 0
        pieces = []
        for match in _CITATION_TOKEN.finditer(paragraph):
            pieces.append(paragraph[cursor:match.start()])
            marker = f"CITE{len(citations)}TOKEN"
            pieces.append(marker)
            citations.append((marker, match.group(0)))
            cursor = match.end()
        pieces.append(paragraph[cursor:])
        protected = "".join(pieces)
        raw_lines.append(_LATIN_RUN.sub(lambda m: m.group(0).replace(" ", "\u00a0"), protected))
    lines: list[str] = []
    for paragraph in raw_lines:
        words = [word for word in paragraph.split(" ") if word]
        if not words:
            lines.append("")
            continue
        current = ""
        used = 0.0
        for word in words:
            weight = sum(0.35 if ch in " \u00a0" else 0.64 if ord(ch) < 128 else 1.0 for ch in word)
            extra = weight + (0.35 if current else 0.0)
            if current and used + extra > capacity:
                lines.append(current)
                current, used = word, weight
            else:
                current = f"{current} {word}" if current else word
                used += extra
        if current:
            lines.append(current)
    lines = [row.replace("\u00a0", " ") for row in lines]
    for marker, citation in citations:
        for row_index, row in enumerate(lines):
            if marker in row:
                lines[row_index] = row.replace(marker, citation, 1)
                break
    return lines


class Canvas:
    def __init__(self, title: str, subtitle: str = "") -> None:
        self.parts: list[str] = [
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 520" width="900" height="520">',
            f"<title>{esc(title)}</title>",
            '<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="#5B6B64"/></marker>',
            '<marker id="arrow-red" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="#A34838"/></marker></defs>',
            f'<rect width="900" height="520" fill="{BG}"/>',
            '<rect x="858" y="18" width="20" height="3" rx="1.5" fill="#B88D51"/>',
        ]
        self.text(450, 42, title, 22, anchor="middle", fill=INK, bold=True)
        if subtitle:
            self.text(450, 66, subtitle, 12.5, anchor="middle", fill=MUTED)

    def text(self, x: float, y: float, value: object, size: float = 14, *,
             anchor: str = "start", fill: str = INK, bold: bool = False,
             rtl: bool = True, opacity: float = 1.0,
             fit: tuple[float, float, float, float] | None = None) -> None:
        direction = "rtl" if rtl else "ltr"
        fit_attr = "" if fit is None else f' data-fit="{fit[0]},{fit[1]},{fit[2]},{fit[3]}"'
        self.parts.append(
            f'<text x="{x:.2f}" y="{y:.2f}" font-size="{size}" text-anchor="{anchor}" '
            f'fill="{fill}" font-weight="{700 if bold else 400}" direction="{direction}" '
            f'style="unicode-bidi:embed" opacity="{opacity}"{fit_attr}>{rich_text(value, rtl)}</text>'
        )

    def lines(self, x: float, y: float, value: str | list[str], width: float,
              size: float = 14, *, leading: float | None = None, fill: str = INK,
              bold_first: bool = False, max_lines: int | None = None,
              anchor: str = "start",
              fit: tuple[float, float, float, float] | None = None) -> float:
        rows = value if isinstance(value, list) else wrap_fa(value, width, size)
        if max_lines is not None and len(rows) > max_lines:
            raise ValueError(f"Too many SVG lines ({len(rows)}>{max_lines}): {rows}")
        step = leading or size * 1.55
        for index, row in enumerate(rows):
            self.text(x, y + index * step, row, size, anchor=anchor, fill=fill,
                      bold=bold_first and index == 0, fit=fit)
        return y + len(rows) * step

    def rect(self, x: float, y: float, w: float, h: float, *, fill: str = WHITE,
             stroke: str = RULE, radius: float = 12, dash: str = "") -> None:
        dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
        self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{fill}" stroke="{stroke}" stroke-width="1.2"{dash_attr}/>')

    def line(self, x1: float, y1: float, x2: float, y2: float, *, stroke: str = MUTED,
             width: float = 1.5, arrow: bool = False, dash: str = "") -> None:
        marker = ' marker-end="url(#arrow)"' if arrow else ""
        dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
        self.parts.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{width}"{marker}{dash_attr}/>')

    def path(self, points: list[tuple[float, float]], *, stroke: str, width: float = 2.5,
             fill: str = "none", dash: str = "", close: bool = False) -> None:
        d = "M " + " L ".join(f"{x:.2f} {y:.2f}" for x, y in points) + (" Z" if close else "")
        dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
        self.parts.append(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" stroke-linejoin="round" stroke-linecap="round"{dash_attr}/>')

    def circle(self, cx: float, cy: float, r: float, *, fill: str = WHITE,
               stroke: str = RULE, width: float = 1.2) -> None:
        self.parts.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>')

    def pill(self, x: float, y: float, w: float, label: str, *, fill: str = MINT,
             color: str = GREEN, size: float = 12.5) -> None:
        self.rect(x, y, w, 28, fill=fill, stroke=fill, radius=14)
        self.text(x + w / 2, y + 19, label, size, anchor="middle", fill=color, bold=True,
                  fit=(x + 7, y + 3, w - 14, 22))

    def card(self, x: float, y: float, w: float, h: float, title: str, body: str | list[str], *,
             fill: str = WHITE, accent: str = GREEN, size: float = 13.5,
             title_size: float = 15.5) -> None:
        self.rect(x, y, w, h, fill=fill, stroke=accent, radius=12)
        self.parts.append(f'<rect x="{x + w - 5}" y="{y + 14}" width="5" height="{h - 28}" rx="2.5" fill="{accent}"/>')
        self.text(x + w - 18, y + 29, title, title_size, fill=accent, bold=True,
                  fit=(x + 12, y + 9, w - 27, 27))
        self.lines(x + w - 18, y + 56, body, w - 34, size, fill=INK,
                   fit=(x + 12, y + 40, w - 27, h - 49))

    def footer(self, text: str, *, warning: bool = False) -> None:
        color = RED if warning else MUTED
        self.rect(24, 455, 852, 48, fill=PALE_RED if warning else WHITE,
                  stroke="#E4B9AE" if warning else RULE, radius=10)
        self.lines(858, 476, text, 820, 11.5, leading=17, fill=color, max_lines=2,
                   fit=(36, 461, 828, 36))

    def save(self, name: str) -> None:
        self.parts.append("</svg>")
        (SVG_DIR / name).write_text("\n".join(self.parts), encoding="utf-8")


def axes(c: Canvas, x: float, y: float, w: float, h: float,
         x_ticks: list[tuple[float, str]], y_ticks: list[tuple[float, str]],
         x_label: str, y_label: str) -> None:
    c.rect(x, y, w, h, fill=WHITE, stroke=RULE, radius=4)
    for value, label in y_ticks:
        py = y + h * (1 - value)
        c.line(x, py, x + w, py, stroke="#E9E3D9", width=0.8)
        c.text(x - 10, py + 4, label, 11, anchor="end", fill=MUTED, rtl=False)
    for value, label in x_ticks:
        px = x + w * value
        c.line(px, y + h, px, y + h + 5, stroke=MUTED, width=1)
        c.text(px, y + h + 20, label, 11, anchor="middle", fill=MUTED, rtl=False)
    c.text(x + w / 2, y + h + 40, x_label, 12, anchor="middle", fill=INK, bold=True)
    c.text(x + 4, y - 10, y_label, 11.5, anchor="start", fill=INK)


def fig01_species() -> None:
    c = Canvas("سهم گونهٔ خنثی: منحنی تعادل، نه ضریب اثربخشی",
               "مدل تک‌پروتونهٔ ایده‌آل در آب و ۲۵ °C — همهٔ ماده حل‌شده و بدون نمک/هم‌حلال فرض شده است")
    acids = [
        ("گلیکولیک · pKa 3.83", 3.83, GREEN),
        ("لاکتیک · pKa 3.86", 3.86, BRASS),
        ("ماندلیک · pKa 3.41", 3.41, BLUE),
        ("سالیسیلیک · pKa 2.985", 2.985, RED),
    ]
    x, y, w, h = 92, 112, 760, 278
    axes(c, x, y, w, h,
         [(i / 5, str(v)) for i, v in enumerate(range(1, 7))],
         [(v, f"{round(v*100)}%") for v in (0, .25, .5, .75, 1)],
         "pH", "سهم HA (٪)")
    for label, pka, color in acids:
        pts = []
        for i in range(201):
            ph = 1 + 5 * i / 200
            alpha = 1 / (1 + 10 ** (ph - pka))
            pts.append((x + w * (ph - 1) / 5, y + h * (1 - alpha)))
        c.path(pts, stroke=color, width=2.8)
        pka_x = x + w * (pka - 1) / 5
        c.circle(pka_x, y + h / 2, 4.5, fill=color, stroke=color)
    for index, (label, _, color) in enumerate(acids):
        lx = 96 + index * 190
        c.line(lx, 91, lx + 24, 91, stroke=color, width=3)
        c.text(lx + 30, 95, label, 11.5, fill=INK, rtl=False)
    for ph, alpha, label, color in [
        (3.6, .62922, "F2 · 62.9٪", GREEN),
        (4.0, .40334, "F8 · 40.3٪", BRASS),
        (3.3, .3265, "F3 غربال آبی · 32.7٪", RED),
    ]:
        px = x + w * (ph - 1) / 5
        py = y + h * (1 - alpha)
        c.circle(px, py, 6, fill=WHITE, stroke=color, width=2.5)
    # Leader lines make each callout unambiguously belong to its open marker.
    c.line(493, 210, 575, 194, stroke=GREEN, width=1.3, dash="3 3")
    c.pill(575, 176, 150, "F2: pH 3.6 → 62.9٪", fill=MINT, color=GREEN, size=11)
    c.line(554, 283, 660, 340, stroke=BRASS, width=1.3, dash="3 3")
    c.pill(660, 330, 150, "F8: pH 4.0 → 40.3٪", fill=SAND, color=BRASS, size=11)
    c.line(435, 303, 415, 336, stroke=RED, width=1.3, dash="3 3")
    c.pill(195, 322, 220, "F3 غربال آبی: pH 3.3 → 32.7٪", fill=PALE_RED, color=RED, size=10.8)
    c.footer("α₀ = 1 / (1 + 10^(pH−pKa)). گونهٔ خنثیِ محلول، دوز تحویلی، نفوذ یا پاسخ بالینی نیست؛ تفاوت pKaهای کوچک در مقیاس لگاریتمی دیده شود.")
    c.save("01-species-curves.svg")


def fig02_skin() -> None:
    c = Canvas("سد پوست و مسیرهای تحویل: مدل کیفی، نه مقطع اندازه‌گیری‌شده",
               "گونهٔ خنثی، آب‌گریزی، سلامت سد، vehicle و دوز سطحی با هم مسیر را تعیین می‌کنند")
    c.rect(38, 95, 824, 80, fill="#DDBB9F", stroke="#B9896C", radius=8)
    # Corneocyte bricks and lipid mortar.
    label_zones = [(270, 98, 125, 28), (540, 118, 185, 32), (770, 98, 68, 28)]
    for row in range(3):
        for col in range(12):
            bx = 52 + col * 66 + (28 if row % 2 else 0)
            by = 104 + row * 22
            if bx + 54 < 850 and not any(bx < zx + zw and bx + 54 > zx and by < zy + zh and by + 15 > zy for zx, zy, zw, zh in label_zones):
                c.rect(bx, by, 54, 15, fill="#F5DFC9", stroke="#C49273", radius=5)
    c.text(846, 87, "لایهٔ شاخی: کرنئوسیت + دامنهٔ لیپیدی", 13, fill=INK, bold=True)
    c.rect(38, 175, 824, 115, fill="#F3D6C4", stroke="#D2A58D", radius=0)
    for i in range(20):
        cx, cy = 65 + i * 40, 212 + (i % 3) * 23
        if not (cx > 586 and 225 < cy < 278):
            c.circle(cx, cy, 9, fill="#E8BDA8", stroke="#C7927D")
    c.text(846, 202, "اپیدرم زنده: سلول، التهاب و ترمیم", 13, fill=INK, bold=True)
    c.rect(38, 290, 824, 130, fill="#F7E7DC", stroke="#D8B5A1", radius=0)
    c.text(846, 400, "درم: عروق و ماتریس — هدف مصرف موضعیِ معمول نیست", 12.5, fill=MUTED)
    # Follicle and sebaceous gland.
    c.path([(520, 108), (512, 190), (525, 340)], stroke="#5B4337", width=13)
    c.path([(520, 108), (512, 190), (525, 340)], stroke="#F6E6D6", width=8)
    c.path([(517, 120), (505, 88)], stroke="#5B4337", width=4)
    for cx, cy, r in [(545, 215, 17), (558, 228, 16), (542, 240, 17), (565, 210, 12)]:
        c.circle(cx, cy, r, fill="#EBCB75", stroke="#B99A48")
    c.text(842, 240, "واحد فولیکول–سباسه", 12.5, fill=INK, bold=True)
    c.text(842, 262, "مسیر احتمالی، نه تونل باز", 11.5, fill=MUTED)
    # Arrows and annotations.
    c.line(748, 91, 748, 150, stroke=GREEN, width=3, arrow=True)
    c.text(740, 112, "HA محلول", 12, anchor="end", fill=GREEN, bold=True)
    c.line(330, 91, 330, 150, stroke=BLUE, width=3, arrow=True, dash="5 4")
    c.text(320, 112, "A⁻ + رطوبت", 12, anchor="end", fill=BLUE, bold=True)
    c.line(705, 145, 705, 96, stroke=RED, width=2, arrow=True)
    c.text(714, 135, "تبخیر/TEWL در سد آسیب‌دیده", 11.5, fill=RED)
    c.rect(72, 305, 360, 94, fill=WHITE, stroke=RULE, radius=10)
    c.lines(414, 328, ["ورود بیشتر همیشه مطلوب نیست.", "عبور به بافت زنده می‌تواند سوزش و التهاب", "را بیشتر کند؛ دوز و حد نفوذ باید تعریف شود."], 328, 13, leading=22)
    c.footer("نمایش کیفی بر پایهٔ زیست‌شناسی سد [۱ تا ۷]. عمق رنگ یا ضخامت بلوک‌ها مقیاس میکرومتری و نرخ نفوذ واقعی را نشان نمی‌دهد.")
    c.save("02-skin-delivery.svg")


def fig03_aha() -> None:
    c = Canvas("خانوادهٔ AHA: جرم مولی، گروه‌های عاملی و مرز استنباط",
               "جرم مولی یک ویژگی ساختار است؛ رتبهٔ سرعت نفوذ یا ملایمت بالینی از آن به‌تنهایی به دست نمی‌آید")
    mono = [
        (610, "گلیکولیک", "76.05 g/mol", "HOCH₂COOH", "یک COOH · pKa 3.83", GREEN, MINT),
        (330, "لاکتیک", "90.08 g/mol", "CH₃CH(OH)COOH", "یک COOH · pKa 3.86", BRASS, SAND),
        (50, "ماندلیک", "152.15 g/mol", "C₆H₅CH(OH)COOH", "حلقهٔ آروماتیک · pKa 3.41", BLUE, PALE_BLUE),
    ]
    for x, name, mw, formula, note, accent, fill in mono:
        c.rect(x, 92, 240, 204, fill=WHITE, stroke=accent, radius=12)
        c.rect(x, 92, 240, 42, fill=fill, stroke=accent, radius=12)
        c.text(x + 222, 120, name, 16, fill=accent, bold=True, fit=(x+12, 99, 210, 27))
        c.text(x + 120, 164, mw, 16, anchor="middle", fill=INK, bold=True, rtl=False)
        c.text(x + 120, 205, formula, 15, anchor="middle", fill=INK, rtl=False)
        c.line(x + 20, 224, x + 220, 224, stroke=RULE, width=1)
        c.text(x + 120, 252, note, 12.5, anchor="middle", fill=MUTED)
        c.text(x + 120, 278, "تک‌پروتونه در مدل فصل ۱", 11.5, anchor="middle", fill=accent)
    c.text(450, 322, "اسیدهای چندعاملی: تعداد گروه‌های COOH، مدل یونیزاسیون و نقش فرمول را عوض می‌کند", 13, anchor="middle", fill=INK, bold=True)
    poly = [
        (610, "سیتریک · 192.12", ["۳ گروه COOH و ۱ OH", "بوفر/کلات؛ مدل چندپروتونه"]),
        (330, "مالیک · 134.09", ["۲ گروه COOH و ۱ OH", "یک pKa برای کل مولکول کافی نیست"]),
        (50, "تارتاریک · 150.09", ["۲ گروه COOH و ۲ OH", "حلالیت و تعادل چندمرحله‌ای"]),
    ]
    for x, title, body in poly:
        c.card(x, 340, 240, 96, title, body, fill=WHITE, accent=PURPLE, size=11.8, title_size=13.8)
    c.footer("مقایسهٔ ساختاری [۱۰، ۱۹ تا ۲۱]. شماتیک، آرایش فضایی کامل یا شار نفوذ را نشان نمی‌دهد؛ pH، حلالیت، تقسیم فاز و دوز را جدا سنجید.")
    c.save("03-aha-structure.svg")

def fig04_bha() -> None:
    c = Canvas("سالیسیلیک اسید: فولیکول هدف است، اما حلالیت سقف طراحی را می‌سازد",
               "دو کنترل هم‌زمان: تقسیم به محیط لیپیدی و ماندنِ گونهٔ خنثی زیر مرز بلور")
    c.rect(532, 90, 330, 342, fill=WHITE, stroke=RULE, radius=12)
    c.text(842, 118, "واحد فولیکول–سباسه", 16, fill=GREEN, bold=True)
    c.rect(554, 138, 286, 56, fill="#E6C3A8", stroke="#C6967C", radius=8)
    c.path([(604, 138), (598, 224), (608, 318)], stroke="#65493C", width=24)
    c.path([(604, 138), (598, 224), (608, 318)], stroke="#F5DECA", width=15)
    c.rect(584, 178, 34, 54, fill="#725342", stroke="#4F382E", radius=14)
    c.text(694, 166, "کراتین + سبوم", 11.5, anchor="middle", fill=INK)
    for cx, cy in [(644, 224), (665, 238), (644, 253), (673, 216)]:
        c.circle(cx, cy, 16, fill="#EBCB75", stroke="#B99A48")
    c.path([(626, 238), (613, 222)], stroke=BRASS, width=7)
    c.text(840, 229, "غدد سباسه", 12, fill=INK, bold=True)
    c.text(840, 251, "مسیر احتمالی، نه تونل باز", 11.5, fill=MUTED)
    c.line(552, 326, 842, 326, stroke=RULE, width=1)
    c.lines(840, 350, ["• HA چربی‌دوست‌تر از سالیسیلات یونی است.", "• اثر بر کمدون کمکی و وابسته به فرمول است.", "• ادعای ضدآکنه به وضعیت قانونی بازار وابسته است."], 282, 11.5, leading=24,
            fit=(550, 334, 294, 88))
    c.rect(38, 90, 474, 342, fill=WHITE, stroke=RULE, radius=12)
    c.text(492, 118, "پنجرهٔ انحلال در مدل آبی", 16, fill=BLUE, bold=True)
    c.text(275, 147, "S_app = S₀ × (1 + 10^(pH − pKa))", 15, anchor="middle", fill=INK, rtl=False)
    c.text(275, 170, "یونیزاسیون، حلالیت ظاهری را افزایش می‌دهد", 11.5, anchor="middle", fill=BLUE)
    x, y, w, h = 88, 190, 368, 142
    c.rect(x, y, w, h, fill="#FBF9F5", stroke=RULE, radius=4)
    pts = []
    for i in range(121):
        ph = 2 + 3 * i / 120
        val = math.log10(1 + 10 ** (ph - 2.985))
        pts.append((x + w * (ph - 2) / 3, y + h * (1 - val / 2.2)))
    c.path(pts, stroke=BLUE, width=3)
    c.text(x + w / 2, y + h + 22, "pH 2  ←——————→  5", 11.5, anchor="middle", fill=MUTED, rtl=False)
    c.text(x - 8, y + 8, "log₁₀(S/S₀)", 10.5, anchor="end", fill=MUTED, rtl=False)
    c.rect(66, 368, 416, 48, fill=PALE_RED, stroke="#E4B9AE", radius=8)
    c.lines(468, 387, "اگر C_total > S_app: اشباع، رسوب و تغییر دوز در نوک بسته. در آب–اتانول، S₀ و pKa ظاهری تغییر می‌کنند.", 388, 11.3, leading=17, fill=RED, max_lines=2,
            fit=(76, 374, 396, 36))
    c.footer("pKa ≈ 2.985 در ۲۵ °C [۲۲]؛ منحنی نسبت بدون‌بعد S_app/S₀ در مدل آب است و جای آزمون بلور در تونر هیدروالکلی F3 را نمی‌گیرد.")
    c.save("04-bha-follicle-solubility.svg")

def fig05_pha_azelaic() -> None:
    c = Canvas("GDL و آزلائیک: دو نمونه که در آن‌ها «یک درصد × یک کسر» کافی نیست",
               "چپ: تعادل کوپل‌شدهٔ لاکتون–اسید–نمک در ۲۵ °C | راست: اسید دوپروتونه با بخش عمدهٔ معلق")
    c.rect(36, 90, 496, 344, fill=WHITE, stroke=RULE, radius=12)
    c.text(512, 117, "F4 — گونه‌های تعادلی GDL", 15.5, fill=GREEN, bold=True)
    x, y, w, h = 82, 145, 402, 185
    axes(c, x, y, w, h,
         [(i / 6, f"{2.5+i*.5:.1f}") for i in range(7)],
         [(0, "0%"), (.5, "50%"), (1, "100%")], "pH", "کسر مولی")
    colors = [("لاکتون L", BRASS), ("اسید گلوکونیک HA", GREEN), ("گلوکونات A⁻", BLUE)]
    for idx, (_, color) in enumerate(colors):
        pts = []
        for i in range(181):
            ph = 2.5 + 3 * i / 180
            r = 10 ** (ph - 3.7011)
            den = 8.7 + 7.7 * r
            fraction = [1 / den, 7.7 / den, 7.7 * r / den][idx]
            pts.append((x + w * (ph - 2.5) / 3, y + h * (1 - fraction)))
        c.path(pts, stroke=color, width=2.7)
    target_x = x + w * (3.8 - 2.5) / 3
    c.line(target_x, y, target_x, y + h, stroke=RED, width=1.5, dash="4 3")
    c.text(target_x - 6, y + 16, "pH 3.8", 10.5, anchor="end", fill=RED, rtl=False)
    for i, (label, color) in enumerate(colors):
        c.circle(474 - i * 136, 388, 4, fill=color, stroke=color)
        c.text(464 - i * 136, 392, label, 10.5, fill=INK)
    c.text(506, 417, "F4: 5.45٪ L | 41.94٪ HA | 52.61٪ A⁻", 11.5, fill=INK)
    # Azelaic panel.
    c.rect(548, 90, 316, 344, fill=WHITE, stroke=RULE, radius=12)
    c.text(844, 117, "F5 — آزلائیک ۱۰٪", 15.5, fill=PURPLE, bold=True)
    c.text(706, 148, "گونه‌ها در pH 4.0 (اگر حل باشد)", 12.5, anchor="middle", fill=MUTED)
    species = [("H₂A", .77489, PURPLE), ("HA⁻", .21821, BLUE), ("A²⁻", .00689, BRASS)]
    yy = 174
    for label, fraction, color in species:
        c.text(828, yy + 13, f"{label} · {fraction*100:.1f}٪", 11.5, fill=INK)
        c.rect(580, yy + 20, 248, 14, fill="#EEE9E2", stroke="#EEE9E2", radius=7)
        c.rect(828 - 248 * fraction, yy + 20, max(3, 248 * fraction), 14, fill=color, stroke=color, radius=7)
        yy += 50
    c.text(824, 334, "شکاف مقیاس حلالیت آب‌تنها", 12.5, fill=RED, bold=True)
    c.rect(580, 348, 248, 20, fill=PALE_PURPLE, stroke=PURPLE, radius=6)
    c.rect(580, 348, 8, 20, fill=PURPLE, stroke=PURPLE, radius=4)
    c.text(824, 390, "≈3.1 g/L حل‌شده در برابر ≈100 g/L ورودی", 11.5, fill=INK)
    c.text(824, 412, "بنابراین F5 سوسپانسیون است؛ D90 و کیک بسنجید.", 11.5, fill=MUTED)
    c.footer("GDL: Kh=[HA]/[L]=7.7 و pKa=3.7011 [۲۷، ۲۹]. آزلائیک: pKa₁=4.55، pKa₂=5.50 و حلالیت برآوردی آب‌تنها [۳۹، ۴۰]؛ هیچ‌کدام نتیجهٔ فرمول ساخته‌شده نیست.")
    c.save("05-gdl-azelaic-models.svg")


def fig06_design_space() -> None:
    c = Canvas("فضای طراحی پیلینگ: چند محور مستقل، نه یک عدد «قدرت»",
               "ضرب‌کردن غلظت، اسید آزاد و زمان، واحد و معنای بیولوژیکِ معتبری برای رتبه‌بندی محصول نمی‌سازد")
    c.rect(210, 86, 480, 52, fill=PALE_RED, stroke="#DFA99D", radius=10)
    c.text(450, 118, "Power = C × FAV × time", 20, anchor="middle", fill=RED, bold=True, rtl=False)
    c.line(230, 96, 668, 130, stroke=RED, width=3)
    # Central response node.
    c.circle(450, 278, 69, fill=GREEN, stroke=GREEN)
    c.text(450, 266, "دو خروجی جدا", 16, anchor="middle", fill=WHITE, bold=True)
    c.text(450, 290, "اثر هدف  |  آسیب/تحریک", 13, anchor="middle", fill=WHITE)
    c.text(450, 312, "پنجرهٔ درمانی", 12, anchor="middle", fill="#DDECE3")
    nodes = [
        (46, 160, 248, 108, "۱ · شیمی فرمول", "pH/دما، HA محلول، β، حلالیت، فعل‌وانفع", GREEN, MINT),
        (606, 160, 248, 108, "۲ · تحویل و پایه", "vehicle، رئولوژی، تبخیر، ذره و سازگاری بسته", BLUE, PALE_BLUE),
        (46, 318, 248, 108, "۳ · مواجههٔ واقعی", "دوز، سطح، تکرار، زمان و هم‌محرک‌ها", BRASS, SAND),
        (606, 318, 248, 108, "۴ · زیست‌شناسی میزبان", "سد، ناحیه، بیماری، فوتوتیپ، UV و التهاب", PURPLE, PALE_PURPLE),
    ]
    for x, y, w, h, title, body, accent, fill in nodes:
        c.card(x, y, w, h, title, body, fill=fill, accent=accent, size=12.5, title_size=14.5)
    c.line(294, 214, 392, 250, arrow=True)
    c.line(606, 214, 508, 250, arrow=True)
    c.line(294, 372, 392, 315, arrow=True)
    c.line(606, 372, 508, 315, arrow=True)
    c.footer("برای مقایسه، هر بار یک عامل را تغییر دهید و بقیه—از جمله رئولوژی و دوز—را کنترل کنید؛ نتیجه فقط در بازهٔ آزموده‌شده معتبر است [۱۰، ۱۱، ۱۵].")
    c.save("06-design-space.svg")


def fig07_vehicles() -> None:
    c = Canvas("نقشهٔ پایه‌ها: هر فرم، یک شکست غالب و یک کنترل طراحی",
               "انتخاب vehicle از فیزیک ماده و الگوی مصرف شروع می‌شود؛ نام بازاریِ «سرم» مشخصات فنی نیست")
    cards = [
        (612, 90, "ژل / سرم آبی", "خطر: تیغ/حباب و تغییر ویسکوزیته با نمک\nکنترل: منحنی جریان + جرم پمپ", GREEN, MINT),
        (336, 90, "تونر هیدروالکلی", "خطر: تبخیر، pH ظاهری و بلور در نوک\nکنترل: assay الکل + چرخهٔ بسته", RED, PALE_RED),
        (60, 90, "پد آغشته", "خطر: خشکی پد بالا و آلودگی جار\nکنترل: assay عمودی + PAO", BRASS, SAND),
        (612, 260, "سوسپانسیون کرم", "خطر: رشد بلور و کیک غیرقابل بازپخش\nکنترل: D90 + assay چندسطحی", PURPLE, PALE_PURPLE),
        (336, 260, "امولسیون W/O", "خطر: جدایش و رنگدانه‌گذاری نامتقارن\nکنترل: قطره/رنگ + چرخهٔ دما", BLUE, PALE_BLUE),
        (60, 260, "ماسک خاک‌رس شستنی", "خطر: جذب نگهدارنده و زمان تماس غلط\nکنترل: شست‌وشوی آزموده + بازیابی", GREEN, MINT),
    ]
    for x, y, title, body, accent, fill in cards:
        c.card(x, y, 252, 148, title, body, fill=fill, accent=accent, size=12.8, title_size=15)
    c.footer("پایه باید دوز تکرارپذیر، پایداری شیمیایی/فیزیکی و حفاظت میکروبی را هم‌زمان تأمین کند. رقیق‌تر بودن یا «سرم» نامیدن، معیار نفوذ یا ایمنی نیست.")
    c.save("07-vehicle-map.svg")


def fig08_pair(formulas: dict[str, dict]) -> None:
    f2, f8 = formulas["F2"]["acid_model"], formulas["F8"]["acid_model"]
    c = Canvas("زوج F2/F8: یک فعال، دو هدف pH و یک آزمون کنترل‌شده",
               "برابری جرم فعال به‌تنهایی کافی نیست؛ رئولوژی و جرم تحویلی پمپ نیز باید معادل‌سازی شوند")
    c.pill(664, 84, 192, "فعل‌وانفع و HEC یکسان", fill=MINT, color=GREEN)
    c.pill(44, 84, 314, "NaOH و آب متفاوت‌اند؛ جرم کل جبران شود", fill=SAND, color=BRASS, size=11.5)
    panels = [
        (478, "F2 · هدف pH 3.6", f2, GREEN, MINT, "9.75 g", "73.25 g"),
        (58, "F8 · هدف pH 4.0", f8, BLUE, PALE_BLUE, "15.69 g", "67.31 g"),
    ]
    for x, title, model, accent, fill, naoh, water in panels:
        c.rect(x, 128, 364, 302, fill=WHITE, stroke=accent, radius=14)
        c.rect(x, 128, 364, 54, fill=fill, stroke=accent, radius=14)
        c.text(x + 344, 162, title, 18, fill=accent, bold=True)
        active = model["active_input_g_per_100g"]
        ha = model["unionized_acid_g_per_100g"]
        beta = model["incremental_buffer_mmol_NaOH_per_100g_per_pH"]
        rows = [
            ("گلیکولیک فعال", f"{active:.4f} g/100 g"),
            ("HA مدل ایده‌آل", f"{ha:.4f} g/100 g"),
            ("کسر یونیزه‌نشده", f"{model['unionized_fraction']*100:.2f}٪"),
            ("β موضعیِ مدل", f"{beta:.3f} mmol/pH"),
            ("NaOH ۱۰٪ آغازین", naoh),
            ("آب مستقیم", water),
        ]
        yy = 210
        for label, value in rows:
            c.text(x + 342, yy, label, 12.5, fill=MUTED)
            c.text(x + 22, yy, value, 13, fill=INK, bold=True, rtl=False)
            c.line(x + 22, yy + 10, x + 342, yy + 10, stroke="#ECE6DC", width=0.8)
            yy += 34
    c.text(450, 236, "در برابر", 13, anchor="middle", fill=MUTED, bold=True)
    c.line(452, 255, 452, 358, stroke=RULE, width=2, dash="4 4")
    c.footer("اختلاف HA مدل 1.1294 g/100 g است؛ HA و β ضریب درمان نیستند.\nپیش از مقایسه: پایداری pH پس از ۲۴ ساعت، assay، رئولوژی و mg/pump هر دو بچ در پنجرهٔ پذیرش باشند.", warning=True)
    c.save("08-f2-f8-pair.svg")


def fig09_tolerance() -> None:
    c = Canvas("ساخت تحمل: تصمیم بر اساس پاسخ، نه تقویم ثابت هشت‌هفته‌ای",
               "فقط برای محصول نهاییِ اعتبارسنجی‌شده و در چارچوب برچسب/مشاوره — فرمول‌های کتاب فعلاً مجاز به آزمون انسانی نیستند")
    c.rect(230, 88, 440, 55, fill=GREEN, stroke=GREEN, radius=12)
    c.text(450, 111, "شروع طبق برچسبِ محصول تأییدشده", 15.5, anchor="middle", fill=WHITE, bold=True)
    c.text(450, 131, "ثبت دوز، ناحیه، فرکانس و محصولات همراه", 12, anchor="middle", fill="#DFEEE6")
    c.line(450, 143, 450, 165, arrow=True)
    c.rect(260, 168, 380, 46, fill=WHITE, stroke=GREEN, radius=10)
    c.text(450, 197, "ارزیابی پاسخ پس از مواجهه و پیش از تکرار", 14, anchor="middle", fill=GREEN, bold=True)
    branches = [
        (684, "پاسخ مطلوب", "بدون علامت ماندگار\nادامهٔ همان سطح؛ افزایش فقط با هدف و تحمل", GREEN, MINT),
        (466, "خفیف و زودگذر", "فاصلهٔ بیشتر یا دوز کمتر\nساده‌سازی روتین و بازارزیابی", BRASS, SAND),
        (248, "ماندگار / فزاینده", "توقف اسید و محرک‌ها\nبازگشت به سد؛ ارزیابی در تداوم/شدت", RED, PALE_RED),
        (30, "شدید / عمومی / چشم", "توقف و شست‌وشوی فوری\nمسیر اورژانس یا ارزیابی پزشکی", RED, "#F6DED7"),
    ]
    for x, title, body, accent, fill in branches:
        w = 192 if x >= 466 else 204
        c.card(x, 268, w, 158, title, body, fill=fill, accent=accent, size=12, title_size=14)
        c.line(450, 214, x + w / 2, 262, stroke=accent, width=1.8, arrow=True)
    c.footer("پچ‌تست خانگی با بانداچسبیدن اسید، آلرژی را رد نمی‌کند و می‌تواند سوختگی تحریکی بسازد [۷]. درد شدید از ثانیهٔ اول غیرعادی است.", warning=True)
    c.save("09-adaptive-tolerance.svg")


def fig10_exposure() -> None:
    c = Canvas("مواجههٔ تجمعی در اقلیم گرم و آفتابی",
               "نورمحافظت بخشی از کنترل مواجهه است، نه مجوز پایین‌آوردن pH یا بالابردن فرکانس")
    layers = [
        ("۱", "دوز هر بار", "mg product/cm² × کسر جرمی فعال", GREEN, MINT),
        ("۲", "وسعت و تکرار", "سطح واقعی × دفعات در هفته", BLUE, PALE_BLUE),
        ("۳", "هم‌مواجهی", "رتینوئید، بنزوئیل‌پراکسید، اسکراب، اپیلاسیون", BRASS, SAND),
        ("۴", "سد و ناحیه", "پلک/گردن، رطوبت، عرق، occlusion و التهاب", PURPLE, PALE_PURPLE),
        ("۵", "تابش و رفتار", "UV، زمان بیرون، سایه/پوشش و ضدآفتاب", RED, PALE_RED),
    ]
    y = 92
    for number, title, detail, color, fill in layers:
        c.rect(60, y, 802, 54, fill=fill, stroke=color, radius=10)
        c.circle(832, y + 27, 16, fill=color, stroke=color)
        c.text(832, y + 33, number, 14, anchor="middle", fill=WHITE, bold=True)
        c.text(800, y + 24, title, 14, fill=color, bold=True)
        c.text(800, y + 44, detail, 11.8, fill=INK)
        c.text(84, y + 33, "+", 20, anchor="middle", fill=color, bold=True, rtl=False)
        y += 64
    c.rect(60, 416, 802, 25, fill=WHITE, stroke=RULE, radius=8)
    c.text(461, 433, "لایه‌ها هم‌وزن یا عددی نیستند؛ حذف یک لایه، باقی مواجهه‌ها را خودکار ایمن نمی‌کند.", 11.3, anchor="middle", fill=MUTED)
    c.footer("AHA می‌تواند حساسیت به آسیب UV را موقتاً بیشتر کند؛ ضدآفتاب broad-spectrum، سایه/پوشش و نگهداری بسته دور از گرما لازم است [۶۲، ۶۳، ۶۷].")
    c.save("10-cumulative-exposure.svg")

def fig11_acne() -> None:
    c = Canvas("آکنه چندعاملی است: جای اسیدها کمکی و مشخص است",
               "اسیدها همهٔ مسیرهای آکنه را درمان نمی‌کنند و ادعای درمان می‌تواند محصول را به قلمرو دارو ببرد")
    factors = [
        (684, "سبوم و فولیکول", "سبوم بیشتر و بستر میکروکمدون", BRASS, SAND),
        (468, "کراتین‌سازی", "تجمع کراتین و انسداد دهانهٔ فولیکول", GREEN, MINT),
        (252, "میکروبیوم / التهاب", "C. acnes و پاسخ التهابی", BLUE, PALE_BLUE),
        (36, "زمینهٔ میزبان", "هورمون، دارو، اصطکاک و ژنتیک", PURPLE, PALE_PURPLE),
    ]
    for x, title, body, accent, fill in factors:
        c.card(x, 90, 198, 106, title, body, fill=fill, accent=accent, size=11.8, title_size=13.8)
        c.line(x + 99, 196, 450, 240, stroke=accent, width=1.5, arrow=True)
    c.rect(285, 238, 330, 66, fill=WHITE, stroke=INK, radius=12)
    c.text(450, 261, "کمدون ↔ ضایعهٔ التهابی", 16, anchor="middle", fill=INK, bold=True)
    c.lines(450, 280, ["کمدون غیرالتهابی هم داریم؛ التهاب و دست‌کاری", "خطر PIH و اسکار را بیشتر می‌کنند"], 308, 10.5, leading=14, anchor="middle", fill=RED, max_lines=2, fit=(296, 267, 308, 31))
    c.line(450, 304, 450, 320, arrow=True)
    cols = [
        (604, "نقش معقول اسیدها", ["سالیسیلیک: اثر کمکی بر کمدون", "AHA: بافت و لایه‌برداری سطحی", "آزلائیک: شواهد مجزا در آکنه/لک"], GREEN, MINT),
        (316, "درمان شواهدمحور", ["بنزوئیل‌پراکسید/رتینوئید: جایگاه درمانی", "شدت، بارداری و مقاومت در انتخاب مهم‌اند", "ترکیب با تحمل و قانون هماهنگ شود"], BLUE, PALE_BLUE),
        (28, "آنچه نباید وعده داد", ["«سم‌زدایی منافذ» یا درمان قطعی با سرم", "ریشه‌کنی C. acnes یا جایگزینی درمان", "صفر بودن PIH در تمام فوتوتیپ‌ها"], RED, PALE_RED),
    ]
    for x, title, bullets, accent, fill in cols:
        c.rect(x, 323, 268, 113, fill=fill, stroke=accent, radius=10)
        c.text(x + 250, 347, title, 14, fill=accent, bold=True)
        for i, bullet in enumerate(bullets):
            c.lines(x + 250, 368 + i * 22, "• " + bullet, 238, 10.8, leading=15, max_lines=1)
    c.footer("راهنمای AAD 2024 و اصلاحیهٔ 2026 مبنای موقعیت درمان‌هاست [۴۱، ۴۲]. کیفیت شواهد هر ماده، دوز و شدت بیماری متفاوت است.")
    c.save("11-acne-pathways.svg")


def fig12_pih() -> None:
    c = Canvas("رنگدانه و PIH: اندام هدف، التهاب و نور باید با هم کنترل شوند",
               "فوتوتیپ بالاتر ممنوعیت خودکار نیست؛ اما توهم «یک پروتکل برای همه» خطر آسیب رنگدانه‌ای را زیاد می‌کند")
    steps = [
        (692, "محرک", "UV / التهاب / آسیب سد", RED),
        (474, "ملانوسیت", "ملانوژنز و فعال‌شدن تیروزیناز", BRASS),
        (256, "انتقال رنگدانه", "ملانوزوم به کراتینوسیت", PURPLE),
        (38, "پیامد قابل سنجش", "PIH، ملاسما یا تیرگی ناهمگون", BLUE),
    ]
    for x, title, body, color in steps:
        c.rect(x, 96, 174, 116, fill=WHITE, stroke=color, radius=12)
        c.circle(x + 148, 120, 11, fill=color, stroke=color)
        c.text(x + 158, 160, title, 14, fill=color, bold=True)
        c.lines(x + 158, 180, body, 142, 11.5, leading=16, max_lines=2)
        if x > 38:
            c.line(x - 8, 144, x - 28, 144, arrow=True)
    c.rect(36, 222, 830, 2, fill=RULE, stroke=RULE, radius=0)
    controls = [
        (604, "پیش از مداخله", "تشخیص نوع لک، فوتوتیپ، سابقهٔ PIH/کلوئید\nداروها، UV و فعال‌بودن التهاب", GREEN, MINT),
        (320, "حین برنامه", "دوز/سطح/زمان استاندارد، پایان‌دهی بر پاسخ\nعدم تعقیب frost یا سوزش به‌عنوان هدف", BRASS, SAND),
        (36, "پیگیری معنادار", "عکاسی استاندارد + ارزیاب رنگ/شدت\nثبت جداگانهٔ اریتم، PIH و افت شرکت‌کننده", BLUE, PALE_BLUE),
    ]
    for x, title, body, accent, fill in controls:
        c.card(x, 240, 262, 184, title, body, fill=fill, accent=accent, size=12.5, title_size=15)
    c.footer("مدل مسیر رنگدانه و محدودیت شواهد پیلینگ در پوست‌های رنگدانه‌دار در فصل ۱۰ [۴۵ تا ۴۹، ۵۷ تا ۶۰] آمده است. نتیجهٔ یک مطالعهٔ کوچک، تضمین فردی نیست.")
    c.save("12-pih-controls.svg")


def fig13_triage() -> None:
    c = Canvas("تریاژ واکنش پس از اسید: اول حذف مواجهه، سپس تعیین مسیر",
               "هیچ آستانهٔ جهانی مثل «سوزش تا ۳۰ ثانیه طبیعی است» وجود ندارد")
    c.rect(34, 86, 832, 66, fill=RED, stroke=RED, radius=12)
    c.text(844, 113, "تماس با چشم = اورژانس", 18, fill=WHITE, bold=True)
    c.text(844, 137, "شست‌وشوی فوری و فراوان با آب/سالین؛ ادامهٔ شست‌وشو و ارزیابی فوری اورژانس/چشم‌پزشکی — بدون خنثی‌سازی خانگی", 13, fill=WHITE)
    columns = [
        (596, "سبز · پایش و ساده‌سازی", ["حس خفیف، کوتاه و فروکش‌کننده", "بدون تاول، زخم، درد شدید یا گسترش", "حذف محرک‌ها و مراقبت ساده از سد", "پیگیری؛ تکرار فقط در صورت بهبود و توجیه"], GREEN, MINT),
        (316, "کهربایی · توقف و ارزیابی", ["سوزش ماندگار یا هر بار شدیدتر", "اریتم/گرمای پایدار، تورم یا خارش اگزمایی", "تیرگی تازه، ترک، خشکی پیشرونده", "توقف؛ ارزیابی پزشکی در تداوم، شدت یا تردید"], BRASS, SAND),
        (36, "قرمز · اقدام فوری", ["درد شدید، سفیدی/خاکستری پایدار، بی‌حسی", "تاول، زخم، وسعت زیاد یا علائم عفونت/HSV", "تورم لب/زبان، تنگی نفس، کهیر منتشر، گیجی", "شست‌وشو/توقف و اورژانس یا مرکز مسمومیت"], RED, PALE_RED),
    ]
    for x, title, bullets, accent, fill in columns:
        c.rect(x, 170, 264, 265, fill=fill, stroke=accent, radius=12)
        c.text(x + 244, 200, title, 14.5, fill=accent, bold=True)
        yy = 230
        for bullet in bullets:
            end = c.lines(x + 244, yy, "• " + bullet, 232, 12.2, leading=18)
            yy = end + 8
    c.footer("تشخیص از روی یک عکس کافی نیست؛ رویدادها برای cosmetovigilance ثبت شوند [۱۰۷ تا ۱۱۲]. علائم چشمی/عمومی منتظر پیگیری معمول نمی‌مانند.", warning=True)
    c.save("13-adverse-triage.svg")


def fig14_gates() -> None:
    c = Canvas("چهار دروازهٔ پیش از مصرف یا عرضه: شکست در هر دروازه یعنی قرنطینه",
               "عدد ۱۰۰٫۰۰٪ و pH هدف فقط بلیت ورود به کارگاه‌اند، نه مجوز عبور از انتهای زنجیره")
    gates = [
        (684, "۱ · طرح قابل حسابرسی", ["ترکیب و CoA", "تراز اسید–باز–آب", "مرز حلالیت و مدل"], GREEN, MINT),
        (468, "۲ · فرمول و QC", ["سه بچ و مشخصات", "پایداری و بسته", "میکروب/چلنج و روش"], BLUE, PALE_BLUE),
        (252, "۳ · ایمنی و قانون", ["SED/MoS و CPSR", "وضعیت cosmetic/OTC", "برچسب، RP/اعلان"], BRASS, SAND),
        (36, "۴ · ادعا و بازار", ["مطالعهٔ ادعا و تحمل", "آموزش کانال فروش", "شکایت/CAPA/فراخوان"], PURPLE, PALE_PURPLE),
    ]
    for x, title, bullets, accent, fill in gates:
        c.rect(x, 122, 198, 238, fill=fill, stroke=accent, radius=14)
        c.circle(x + 99, 122, 22, fill=accent, stroke=WHITE, width=3)
        number, clean_title = title.split(" · ", 1)
        c.text(x + 99, 128, number, 15, anchor="middle", fill=WHITE, bold=True)
        c.text(x + 180, 165, clean_title, 14.2, fill=accent, bold=True, fit=(x+14, 148, 166, 25))
        for i, bullet in enumerate(bullets):
            c.rect(x + 18, 190 + i * 43, 162, 32, fill=WHITE, stroke=WHITE, radius=7)
            c.text(x + 168, 211 + i * 43, "✓ " + bullet, 12.3, fill=INK)
        c.pill(x + 24, 322, 150, "تأیید کتبی مسئول", fill=WHITE, color=accent, size=11)
        if x > 36:
            c.line(x - 9, 240, x - 25, 240, width=2, arrow=True)
    c.rect(100, 390, 700, 43, fill=PALE_RED, stroke="#E4B9AE", radius=10)
    c.text(450, 417, "F1–F8 در دروازهٔ نخست‌اند: پیشنهادی و آزمایش‌نشده؛ مصرف انسانی و فروش ممنوع", 13.2, anchor="middle", fill=RED, bold=True, fit=(116, 400, 668, 25))
    c.footer("GMP، ارزیابی ایمنی و الزامات بازار جای یکدیگر را نمی‌گیرند. گواهی آزمایشگاه یا ادعای «طبیعی» نیز دروازهٔ قانونی/ایمنی را حذف نمی‌کند [۷۸ تا ۹۱].")
    c.save("14-release-gates.svg")


def fig15_formulas(formulas: dict[str, dict]) -> None:
    c = Canvas("نقشهٔ هشت فرمول کارگاه: هر فرمول یک مسئلهٔ کنترل کیفیت",
               "همهٔ فرمول‌ها پیشنهادی و آزمایش‌نشده‌اند؛ تمرکز کارگاه بر محاسبه و طراحی آزمون است، نه نسخهٔ آمادهٔ فروش")
    cqa = {
        "F1": "معادل AHA + پایداری امولسیون",
        "F2": "زوج pH 3.6 + رئولوژی",
        "F3": "تبخیر اتانول + بلور نوک",
        "F4": "سینتیک هیدرولیز GDL",
        "F5": "D90 و یکنواختی ذره",
        "F6": "بلور پس از نگهداری + جرم پمپ",
        "F7": "کائولن + شست‌وشو/زمان تماس",
        "F8": "زوج pH 4.0 + جرم پمپ",
    }
    accents = [GREEN, GREEN, RED, BRASS, PURPLE, BLUE, GREEN, BLUE]
    fills = [MINT, MINT, PALE_RED, SAND, PALE_PURPLE, PALE_BLUE, MINT, PALE_BLUE]
    for i, fid in enumerate([f"F{n}" for n in range(1, 9)]):
        row, col = divmod(i, 4)
        x = 684 - col * 216
        y = 88 + row * 174
        title = formulas[fid]["title"]
        # Split at the em dash so long titles remain legible.
        chunks = wrap_fa(title, 168, 12.3)
        c.rect(x, y, 198, 154, fill=WHITE, stroke=accents[i], radius=12)
        c.rect(x, y, 198, 34, fill=fills[i], stroke=accents[i], radius=12)
        c.text(x + 180, y + 23, f"{fid} · آزمایش‌نشده", 12.5, fill=accents[i], bold=True)
        c.lines(x + 180, y + 57, chunks, 168, 12.3, leading=20, max_lines=2, fit=(x+14, y+41, 166, 48))
        c.line(x + 16, y + 99, x + 182, y + 99, stroke="#E8E1D6", width=0.8)
        c.lines(x + 180, y + 119, "CQA: " + cqa[fid], 168, 11.5, leading=17, fill=MUTED, max_lines=2, fit=(x+14, y+104, 166, 40))
    c.footer("دادهٔ مادرِ هشت فرمول — جمع هر فرمول ۱۰۰٫۰۰٪ و verifier مستقل پاس شده است. این کنترل ریاضی، اعتبارسنجی محصول نیست.", warning=True)
    c.save("15-eight-formula-map.svg")


def fig16_evidence() -> None:
    c = Canvas("نردبان شواهد: از مولکول تا ادعای روی بسته",
               "نتیجهٔ هر پله فقط برای همان مدل و شرایط معتبر است؛ پرش از شیمی به وعدهٔ بالینی مجاز نیست")
    steps = [
        ("۵", "ادعای محصول نهایی", "مطالعهٔ کنترل‌شده، نقطهٔ پایان ازپیش‌تعریف‌شده، جمعیت هدف، ایمنی و بازار", GREEN, 620),
        ("۴", "تحمل و کارایی انسانی", "پروتکل اخلاقی، محصول قفل‌شده، ثبت عارضه و پیگیری", BLUE, 546),
        ("۳", "عملکرد و تحویل", "IVPT/IVRT در صورت نیاز، دوز سطحی، رئولوژی و جرم پمپ", BRASS, 450),
        ("۲", "فرمول در بستهٔ نهایی", "assay، pH، ذره/قطره، پایداری، میکروب و سازگاری بسته", PURPLE, 354),
        ("۱", "شیمی و مادهٔ اولیه", "ساختار، pKa، CoA، حلالیت و مدل گونه‌ها", RED, 258),
    ]
    y = 94
    for number, title, body, color, width in steps:
        x = 860 - width
        c.rect(x, y, width, 58, fill=WHITE, stroke=color, radius=10)
        c.circle(x + width - 28, y + 29, 17, fill=color, stroke=color)
        c.text(x + width - 28, y + 35, fa(number), 15, anchor="middle", fill=WHITE, bold=True)
        c.text(x + width - 56, y + 24, title, 14, fill=color, bold=True)
        c.text(x + width - 56, y + 45, body, 11.3, fill=MUTED)
        y += 68
    c.rect(38, 100, 192, 322, fill=PALE_RED, stroke="#DFA99D", radius=12)
    c.text(210, 130, "میان‌برهای غیرمعتبر", 14.5, fill=RED, bold=True)
    c.lines(210, 162, ["✕ pKa پایین‌تر = درمان قوی‌تر", "✕ HA بیشتر = دو برابر اثر", "✕ RhE پاس = تحمل مکرر", "✕ INCI مجاز = محصول ایمن", "✕ طبیعی = بدون عارضه"], 154, 12.5, leading=48, max_lines=10)
    c.footer("ادعا باید دقیقاً به SKU، دوز، زمان، کنترل و جمعیتِ آزموده‌شده متصل باشد [۸۱، ۸۲، ۱۰۰، ۱۰۶، ۱۱۷ تا ۱۱۹]. واژهٔ «بالینی» بدون گزارش قابل بررسی کافی نیست.")
    c.save("16-evidence-ladder.svg")


def photo_card(filename: str, source: str, title: str, subtitle: str,
               findings: list[tuple[str, str]], footer: str, warning: bool = False) -> None:
    c = Canvas(title, subtitle)
    data = base64.b64encode((BASE_IMAGES / "photos" / source).read_bytes()).decode("ascii")
    c.parts.append('<clipPath id="photo-clip"><rect x="20" y="84" width="580" height="316" rx="12"/></clipPath>')
    c.parts.append(f'<image x="20" y="84" width="580" height="316" preserveAspectRatio="xMidYMid slice" clip-path="url(#photo-clip)" href="data:image/jpeg;base64,{data}"/>')
    c.rect(20, 84, 580, 316, fill="none", stroke=RULE, radius=12)
    c.rect(36, 362, 326, 26, fill="#22302B", stroke="#22302B", radius=8)
    c.text(348, 380, "عکس صحنه‌ای برای آموزش — سند QC/GMP نیست", 11.5, fill=WHITE, rtl=True, fit=(44, 365, 310, 20))
    c.rect(616, 84, 260, 316, fill=PALE_RED if warning else WHITE,
           stroke="#DFA99D" if warning else RULE, radius=12)
    c.text(856, 114, "ممیزی بصری", 16, fill=RED if warning else GREEN, bold=True)
    yy = 148
    for index, (head, detail) in enumerate(findings, 1):
        c.circle(846, yy - 5, 11, fill=RED if warning else GREEN, stroke=WHITE)
        c.text(846, yy, fa(index), 11, anchor="middle", fill=WHITE, bold=True)
        c.text(826, yy, head, 13, fill=INK, bold=True)
        end = c.lines(856, yy + 22, detail, 218, 11.8, leading=17, fill=MUTED, fit=(628, yy+7, 230, 63))
        yy = end + 11
    c.footer(footer, warning=warning)
    c.save(filename)


def build_all() -> list[dict[str, str]]:
    SVG_DIR.mkdir(parents=True, exist_ok=True)
    PNG_DIR.mkdir(parents=True, exist_ok=True)
    formulas = {f["id"]: f for f in json.loads((PROD / "formules.json").read_text(encoding="utf-8"))["formulas"]}
    fig01_species()
    fig02_skin()
    fig03_aha()
    fig04_bha()
    fig05_pha_azelaic()
    fig06_design_space()
    fig07_vehicles()
    fig08_pair(formulas)
    fig09_tolerance()
    fig10_exposure()
    fig11_acne()
    fig12_pih()
    fig13_triage()
    fig14_gates()
    fig15_formulas(formulas)
    fig16_evidence()
    photo_card(
        "photo-01-weighing-audit.svg", "01-poudre-glycolique.jpg",
        "توزین پودر گلیکولیک: صحنهٔ کار در برابر سند بچ",
        "برای F2/F8 هدف توزین پودر ۹۹٪، 5.05 g در هر ۱۰۰ گرم است",
        [("قرائت عکس", "عدد روی نمایشگر این عکس، رکورد بچ F2/F8 نیست و نباید به‌جای 5.05 g خوانده شود."),
         ("Tare و صلاحیت", "صفرشدن با ظرف، دقت/کالیبراسیون و ثبت جرم واقعی فقط از روی عکس قابل اثبات نیست."),
         ("ایمنی پودر", "کنترل غبار، PPE و جلوگیری از رطوبت/پراکندگی باید در SOP مستند شود.")],
        "مثال محاسباتیِ شارژ اجرایی 5.05 g بر پایهٔ (5.0000 ÷ 0.99 = 5.0505 g). عدد تصویر عمداً دادهٔ کیفیت تلقی نمی‌شود.",
    )
    photo_card(
        "photo-02-phmeter-audit.svg", "02-phmetre-buffer.jpg",
        "ایستگاه pH: چه چیزی از یک عکس معلوم نمی‌شود؟",
        "حضور بافر 4.01 و 7.00 آغاز کار است، نه اثبات کالیبراسیون معتبر",
        [("محلول داخل بشر", "آب، بافر یا نمونه؟ خوانش بدون تعریف نمونه، دما و زمان قابل تفسیر نیست."),
         ("شیب و کنترل", "تاریخ کالیبراسیون، شیب/offset، بافر کنترل و سلامت junction باید در لاگ ثبت شود."),
         ("ماتریس واقعی", "ژل غلیظ، کائولن یا آب–الکل به الکترود و روش اختصاصی نیاز دارد.")],
        "SOP کامل در پیوست ۴ آمده است؛ متن نمایشگر و برچسب‌های این عکس صحنه‌ای، گواهی کالیبراسیون نیستند [۱۱۵].",
    )
    photo_card(
        "photo-03-pads-audit.svg", "03-pads-acides.jpg",
        "پد آغشته: تک‌دوز بودن باید اثبات شود",
        "درپوش بسته در عکس، ریسک تبخیر هنگام مصرف و گرادیان داخل جار را رد نمی‌کند",
        [("گرادیان عمودی", "پد بالا ممکن است خشک‌تر و پد ته پرمایه‌تر باشد؛ assay چندسطحی لازم است."),
         ("الگوی مصرف", "زمان بازماندن درپوش، تماس انگشت و PAO باید در آزمون شبیه‌سازی شود."),
         ("استخراج روش", "جذب اسید/نگهدارنده به الیاف و بازیابی کامل از پد باید اعتبارسنجی شود.")],
        "تبخیر حلال می‌تواند غلظت و حلالیت را عوض کند. تا اثبات یکنواختی، «هر پد = یک دوز ثابت» نوشته نشود.", warning=True,
    )
    photo_card(
        "photo-04-dropper-hazard.svg", "04-serum-ambree.jpg",
        "هشدار طراحی بسته: قطره‌ریز سرم می‌تواند با قطرهٔ چشم اشتباه شود",
        "رنگ کهربایی به‌تنهایی پایداری نوری را ثابت نمی‌کند و شکل قطره‌ریز، ریسک مسیر مصرف را حذف نمی‌کند",
        [("گزارش آسیب واقعی", "ورود اشتباهی سالیسیلیک به چشم، آسیب قرنیه/ملتحمه ایجاد کرده است [۱۰۹، ۱۱۰]."),
         ("طراحی پیشگیرانه", "تفکیک شکل/درپوش/برچسب از محصولات چشمی و هشدار خوانا، لایهٔ ایمنی است."),
         ("اقدام فوری", "در تماس چشمی: شست‌وشوی فراوان و ارزیابی فوری؛ درد کم رد آسیب نیست.")],
        "این عکس الگوی بسته‌بندی پیشنهادی نیست؛ مطالعهٔ موردیِ ریسک است. محصول آزمایش‌نشده را برای استفادهٔ خانگی عرضه نکنید.", warning=True,
    )
    photo_card(
        "photo-05-barrier-pack.svg", "05-lotion-reparation.jpg",
        "ترمیم سد و بسته‌بندی: پمپ و جار یکسان نیستند",
        "پشتیبانی از سد، جایگزین حذف عامل محرک یا درمان عارضهٔ شدید نیست",
        [("مسیر تماس", "پمپ تماس انگشت را کم می‌کند؛ جار به کنترل میکروبی و رفتار مصرف حساس‌تر است."),
         ("سادگی فرمول", "در تحریک، روتین کم‌ماده و بدون رایحه/اسیدهای هم‌زمان منطقی‌تر از انباشت محصول است."),
         ("مرز ادعا", "کرم مرطوب‌کننده، تاول/زخم یا آلرژی را درمان قطعی نمی‌کند؛ علائم هشدار ارجاع دارند.")],
        "تصویر فقط برای مقایسهٔ مفهومی بسته و مراقبت سد است؛ هیچ محصول مشخصی تأیید یا ارزیابی بالینی نشده است.",
    )
    photo_card(
        "photo-06-sun-storage.svg", "06-packaging-soleil.jpg",
        "نورمحافظت درست، نگهداری نادرست در آفتاب مستقیم",
        "کلاه و عینک مفیدند؛ اما قرارگرفتن طولانیِ بسته در آفتاب/حرارت، پایداری و عملکرد را تهدید می‌کند",
        [("دمای بسته", "لبهٔ استخر، سطح داغ یا خودرو می‌تواند فرمول و پمپ را از شرایط پایداری خارج کند."),
         ("SPF به‌تنهایی", "SPF بیشتر به UVB مربوط است.\nدر broad-spectrum، معیار UVA نیز\nبررسی شود [۹۵، ۹۶]."),
         ("الگوی کاربر", "مقدار کافی، تجدید طبق برچسب، سایه و پوشش بخشی از کاهش مواجههٔ UV هستند.")],
        "این صحنه برای نقد نگهداری انتخاب شده است، نه تبلیغ نگهداری ضدآفتاب زیر تابش مستقیم. دستور بسته و ISO 24443/24444 مبناست.", warning=True,
    )
    return [
        {"id": "01-species-curves", "replaces": "svg/esid-azad-ph-pka.svg"},
        {"id": "02-skin-delivery", "replaces": "svg/laye-shakhi-piling.svg"},
        {"id": "03-aha-structure", "replaces": "svg/khanvade-aha.svg"},
        {"id": "04-bha-follicle-solubility", "replaces": "svg/bha-folicol.svg"},
        {"id": "05-gdl-azelaic-models", "replaces": "svg/pha-azelaic.svg"},
        {"id": "06-design-space", "replaces": "svg/seganeh-ghodrat.svg"},
        {"id": "07-vehicle-map", "replaces": "svg/formol-piling.svg"},
        {"id": "08-f2-f8-pair", "replaces": "svg/gilikolik-nofuz.svg"},
        {"id": "09-adaptive-tolerance", "replaces": "svg/barnameh-tadriji.svg"},
        {"id": "10-cumulative-exposure", "replaces": "svg/piling-gholim-garm.svg"},
        {"id": "11-acne-pathways", "replaces": "svg/masir-josh-manafez.svg"},
        {"id": "12-pih-controls", "replaces": "svg/jadval-enteghab-piling.svg"},
        {"id": "13-adverse-triage", "replaces": "svg/azmoon-tahamol.svg"},
        {"id": "14-release-gates", "replaces": "svg/chahar-ghanoon-piling.svg"},
        {"id": "15-eight-formula-map", "replaces": "svg/kargah-panj-piling.svg"},
        {"id": "16-evidence-ladder", "replaces": "svg/rotin-piling.svg"},
    ]


def main() -> None:
    mapping = build_all()
    if "--no-render" in sys.argv:
        # Never bless pre-existing PNGs after changing SVG sources. A release
        # manifest is written only after Chromium has rendered and checked all files.
        print(f"Wrote {len(list(SVG_DIR.glob('*.svg')))} SVG sources; PNG render and manifest refresh skipped")
        return
    subprocess.run(["node", str(ROOT / "scripts/piling-asidi-fa/render_figures.cjs")], check=True, cwd=ROOT)
    for item in mapping:
        item["svg"] = f"images/svg/{item['id']}.svg"
        item["png"] = f"images/figures/{item['id']}.png"
    for svg_path in sorted(SVG_DIR.glob("photo-*.svg")):
        item = {"id": svg_path.stem, "replaces": "baseline staged photograph",
                "svg": f"images/svg/{svg_path.name}", "png": f"images/figures/{svg_path.stem}.png"}
        mapping.append(item)
    for item in mapping:
        svg = PROD / item["svg"]
        png = PROD / item["png"]
        if not svg.exists() or not png.exists():
            raise FileNotFoundError(svg if not svg.exists() else png)
        with Image.open(png) as im:
            if im.size != (1800, 1040):
                raise ValueError(f"Unexpected dimensions: {png} {im.size}")
        item["svg_sha256"] = hashlib.sha256(svg.read_bytes()).hexdigest()
        item["sha256"] = hashlib.sha256(png.read_bytes()).hexdigest()
        item["bytes"] = png.stat().st_size
    manifest = {
        "edition_date": "2026-12-12",
        "render": "Chromium, inline SVG, Vazirmatn regular/bold, 1800×1040 PNG",
        "policy": "No fixed peel calendar, multiplicative power score, or untested human-use instruction. Staged photographs are explicitly not QC/GMP records.",
        "count": len(mapping), "figures": mapping,
    }
    (PROD / "images/figure-manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Figure manifest: {len(mapping)} verified PNGs")


if __name__ == "__main__":
    main()
