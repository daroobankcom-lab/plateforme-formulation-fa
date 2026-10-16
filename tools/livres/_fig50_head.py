# -*- coding: utf-8 -*-
"""Generateur des 16 SVG du livre #50 « ایمنی محصولات آرایشی و بهداشتی برای کودکان ».

Modele durci : largeur de caractere conservatrice (0,75 em), retour a la ligne a 2 lignes,
ancrage explicite (text-anchor=middle avec x pre-centre) pour un rendu identique dans tous
les moteurs SVG (navigateur, resvg).
"""
import os
import re
import math

W, H = 900, 520
BG = "#faf7f2"; INK = "#22302b"; MUTED = "#5b6b64"; BRASS = "#b88d51"
PAL = {
    "green": ("#eef4ef", "#9dc4ab", "#2f6b45"),
    "sand":  ("#f4f0e8", "#d8c39a", "#8a6a2f"),
    "blue":  ("#eef1f5", "#a9bcd0", "#3d5a7a"),
    "rose":  ("#f7efec", "#dfbdb4", "#a1563f"),
    "plum":  ("#f2eef6", "#c3b0d6", "#6a4f8a"),
}
FONT = "Vazirmatn, Tahoma, 'Noto Naskh Arabic', 'DejaVu Sans', sans-serif"
OUT = "/home/user/plateforme-formulation-fa/content/livres/imeni-mahsoolat-koodakan-fa/images/svg"

CHAR_W = 0.75  # modele conservateur (em)


def est(txt, fs):
    lat = sum(1 for c in str(txt) if ord(c) < 0x600)
    other = len(str(txt)) - lat
    return (other * CHAR_W + lat * 0.56) * fs


def fit(txt, maxw, fs, minscale=0.70):
    w = est(txt, fs)
    if w <= maxw or w == 0:
        return fs
    return max(fs * maxw / w, fs * minscale)


def wrap(txt, maxw, fs, maxlines=2):
    words = str(txt).split(" ")
    lines, cur = [], ""
    for wd in words:
        trial = (cur + " " + wd).strip()
        if est(trial, fs) <= maxw or not cur:
            cur = trial
        else:
            lines.append(cur); cur = wd
    if cur:
        lines.append(cur)
    if len(lines) > maxlines:
        lines = lines[:maxlines - 1] + [" ".join(lines[maxlines - 1:])]
    return lines


class Svg:
    def __init__(self, title, sub=None):
        self.parts = []
        self.box(0, 0, W, H, BG, None, 0)
        self.text(450, 36, title, 22, INK, "middle", 34, maxw=W - 80)
        if sub:
            self.text(450, 60, sub, 12.5, MUTED, "middle", 34, maxw=W - 80)

    def text(self, x, y, txt, fs, fill, anchor="start", margin=40, maxw=None):
        if maxw:
            fs = fit(str(txt), maxw, fs)
        if anchor in ("start", "end"):
            w = est(str(txt), fs)
            x = x - w / 2 if anchor == "start" else x + w / 2
            anchor = "middle"
        esc = (str(txt).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))
        self.parts.append(
            f'  <text direction="rtl" x="{x:.1f}" y="{y:.1f}" font-size="{fs:.1f}" '
            f'text-anchor="{anchor}" fill="{fill}">{esc}</text>')

    def box(self, x, y, w, h, fill, stroke=None, rx=12, op=None):
        st = f' stroke="{stroke}"' if stroke else ""
        o = f' opacity="{op}"' if op else ""
        self.parts.append(f'  <rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" '
                          f'rx="{rx}" fill="{fill}"{st}{o}/>')

    def line(self, x1, y1, x2, y2, stroke=MUTED, w=1, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.parts.append(f'  <line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
                          f'stroke="{stroke}" stroke-width="{w}"{d}/>')

    def circle(self, cx, cy, r, fill, stroke=None):
        st = f' stroke="{stroke}"' if stroke else ""
        self.parts.append(f'  <circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}"{st}/>')

    def path(self, d, stroke, w=2.0, fill="none"):
        self.parts.append(f'  <path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" '
                          f'stroke-linecap="round"/>')

    def arrow(self, x1, y1, x2, y2, stroke=BRASS, w=1.6):
        self.line(x1, y1, x2, y2, stroke, w)
        a = math.atan2(y2 - y1, x2 - x1)
        for s in (2.5, -2.5):
            self.line(x2, y2, x2 - 9 * math.cos(a + s * 0.12), y2 - 9 * math.sin(a + s * 0.12),
                      stroke, w)

    def save(self, name):
        head = ('<?xml version="1.0" encoding="UTF-8"?>\n'
                f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
                f'width="{W}" height="{H}" font-family="{FONT}">\n'
                f'  <title>{name}</title>\n')
        body = "\n".join(self.parts) + "\n</svg>\n"
        os.makedirs(OUT, exist_ok=True)
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
            f.write(head + body)
        return name


def card(s, x, y, w, h, pal, head, rows, note=None, head_fs=13.0, row_fs=10.6):
    light, mid, dark = PAL[pal]
    s.box(x, y, w, h, light, mid)
    s.text(x + w - 12, y + 28, head, head_fs, dark, "start", 30, maxw=w - 44)
    n = max(len(rows), 1)
    top = y + 42
    bot = y + h - (26 if note else 12)
    step = max(bot - top, 20) / n
    chip_h = min(30, max(step - 6, 16))
    for i, r in enumerate(rows):
        cy = top + i * step
        s.box(x + 12, cy, w - 24, chip_h, "#ffffff", mid, rx=6)
        lines = wrap(r, w - 46, row_fs, 2)
        if len(lines) == 1:
            s.text(x + w - 22, cy + chip_h * 0.68, lines[0], row_fs, INK, "start", 30, maxw=w - 46)
        else:
            f2 = max(row_fs * 0.92, 9.2)
            s.text(x + w - 22, cy + chip_h * 0.46, lines[0], f2, INK, "start", 30, maxw=w - 46)
            s.text(x + w - 22, cy + chip_h * 0.82, lines[1], f2, INK, "start", 30, maxw=w - 46)
    if note:
        s.text(x + w - 12, y + h - 10, note, 10.0, MUTED, "start", 30, maxw=w - 44)


def band(s, lines, y=410, h=90):
    fs_used = lines[0][1] if lines else 11.0
    wrapped = []
    for txt, fs, col in lines:
        for ln in wrap(txt, W - 130, fs, 2):
            wrapped.append((ln, fs, col))
    need = 26 + len(wrapped) * (fs_used + 6) + 8
    h = max(h, need)
    if y + h > 508:
        y = max(508 - h, 300)
    s.box(40, y, W - 80, h, "#ffffff", "#d9d2c6", rx=12)
    n = len(wrapped)
    top = y + 26
    step = (h - 26 - 14) / (n - 1) if n > 1 else 0
    for i, (txt, fs, col) in enumerate(wrapped):
        s.text(W - 60, top + i * step, txt, fs, col, "start", 40, maxw=W - 130)


def cols(n, y=96, h=300, gap=18, margin=40):
    w = (W - 2 * margin - (n - 1) * gap) / n
    return [(W - margin - w - i * (w + gap), y, w, h) for i in range(n)]


def chain(s, y, h, items, pals=("green", "sand", "blue", "rose", "plum"), w=150, gap=24):
    n = len(items)
    total = n * w + (n - 1) * gap
    x0 = (W - total) / 2
    for i, (head, rows) in enumerate(items):
        x = x0 + (n - 1 - i) * (w + gap)
        card(s, x, y, w, h, pals[i % len(pals)], head, rows, head_fs=12.0, row_fs=10.0)
        if i < n - 1:
            s.arrow(x - 4, y + h / 2, x - gap + 4, y + h / 2)


def ladder(s, x, y, w, h, steps, pal="sand", gap=6):
    light, mid, dark = PAL[pal]
    n = len(steps)
    bh = h / n
    for i, (t, d) in enumerate(steps):
        yy = y + i * bh
        s.box(x, yy, w, bh - gap, light if i % 2 == 0 else "#ffffff", mid, rx=8)
        s.text(x + w - 12, yy + bh * 0.40, t, 12.2, dark, "start", 30, maxw=w - 30)
        s.text(x + w - 12, yy + bh * 0.76, d, 10.4, INK, "start", 30, maxw=w - 30)


def bars(s, x, y, w, h, rows, pal="blue"):
    light, mid, dark = PAL[pal]
    s.box(x, y, w, h, "#ffffff", "#d9d2c6", rx=12)
    n = len(rows)
    top = y + 22
    step = (h - 32) / n
    for i, (lab, val) in enumerate(rows):
        yy = top + i * step
        s.text(x + w - 14, yy + 14, lab, 11.0, INK, "start", 30, maxw=w - 30)
        s.box(x + 14, yy + 20, w - 28, 10, "#f1ece4", "#e6e0d6", rx=5)
        bw = max((w - 28) * val, 8)
        s.box(x + w - 14 - bw, yy + 20, bw, 10, mid, dark, rx=5)


def table(s, x, y, w, headers, rows, widths=None, pal="blue", row_h=38, head_h=34, fs=10.4):
    """Tableau simple : en-tete + lignes, colonnes de largeur egale ou explicite."""
    light, mid, dark = PAL[pal]
    n = len(headers)
    widths = widths or [w / n] * n
    s.box(x, y, w, head_h, light, mid, rx=8)
    cx = x + w
    for hd, cw in zip(headers, widths):
        s.text(cx - 14, y + head_h * 0.68, hd, 11.2, dark, "start", 20, maxw=cw - 24)
        cx -= cw
    yy = y + head_h + 4
    for i, r in enumerate(rows):
        fill = "#ffffff" if i % 2 == 0 else "#f6f2ea"
        s.box(x, yy, w, row_h, fill, "#e2dcd2", rx=6)
        cx = x + w
        for val, cw in zip(r, widths):
            lines = wrap(val, cw - 24, fs, 2)
            if len(lines) == 1:
                s.text(cx - 14, yy + row_h * 0.66, lines[0], fs, INK, "start", 20, maxw=cw - 24)
            else:
                f2 = max(fs * 0.9, 8.8)
                s.text(cx - 14, yy + row_h * 0.44, lines[0], f2, INK, "start", 20, maxw=cw - 24)
                s.text(cx - 14, yy + row_h * 0.80, lines[1], f2, INK, "start", 20, maxw=cw - 24)
            cx -= cw
        yy += row_h + 4
    return yy
