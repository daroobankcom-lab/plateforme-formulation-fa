#!/usr/bin/env python3
"""Rendu des figures SVG de la collection en page PDF vectorielle.

MuPDF sait ouvrir un SVG, mais il ne dispose pas de la police Vazirmatn
embarquée en base64 dans chaque fichier : les libellés persans sortent en
caractères décomposés et mal ordonnés. Ce module reconstruit donc chaque figure
avec les primitives de dessin de PyMuPDF et place les textes dans des boîtes
HTML (`insert_htmlbox`) qui, elles, bénéficient du moteur RTL et de la police
du dépôt.

Primitives prises en charge : rect, circle, ellipse, line, polyline, polygon,
path, g (translation), text. Les dégradés sont aplatis en couleur unie.
"""
from __future__ import annotations

import math
import re
import xml.etree.ElementTree as ET
from pathlib import Path

import pymupdf

NS = "{http://www.w3.org/2000/svg}"

def _fix_punct(txt: str) -> str:
    """Confie à DejaVu les signes absents de Vazirmatn (tiret, ·, |, «»)."""
    out, buf = [], ""
    for ch in txt:
        if ch in "\u2014\u2013\u00b7\u2022|«»":
            if buf:
                out.append(buf)
                buf = ""
            out.append(f'<span class="vbar">{ch}</span>')
        else:
            buf += ch
    if buf:
        out.append(buf)
    return "".join(out)




TEXT_CSS = """
@font-face{font-family:V;src:url(vazirmatn-400.ttf);font-weight:400}
@font-face{font-family:V;src:url(vazirmatn-800.ttf);font-weight:800}
@font-face{font-family:D;src:url(dejavu-sans.ttf);font-weight:400}
@font-face{font-family:D;src:url(dejavu-sans.ttf);font-weight:800}
*{font-family:V,D;margin:0;padding:0;line-height:1.32}
/* signes absents de Vazirmatn : DejaVu les dessine */
.vbar{font-family:D}
"""
FONTS = Path(__file__).resolve().parents[1] / "public/fonts"


def _num(v, default=0.0) -> float:
    if v is None:
        return default
    m = re.match(r"^\s*(-?[\d.]+)", str(v))
    return float(m.group(1)) if m else default


def _color(v, default=None):
    """'#rrggbb' | 'white' | 'none' → tuple RGB ou None."""
    if v is None:
        return default
    v = v.strip()
    if v in ("none", "transparent", ""):
        return None
    named = {"white": (1, 1, 1), "black": (0, 0, 0)}
    if v in named:
        return named[v]
    if v.startswith("#"):
        h = v[1:]
        if len(h) == 3:
            h = "".join(c * 2 for c in h)
        try:
            return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
        except ValueError:
            return default
    return default


def _opacity_fill(fill, opacity):
    if fill is None:
        return None
    o = 1.0
    if opacity not in (None, ""):
        o = _num(opacity, 1.0)
    o = max(0.0, min(1.0, o))
    return tuple(c * o + 1.0 * (1 - o) for c in fill)


class SvgRenderer:
    def __init__(self, svg_path: Path, width_pt: float, rtl_align: bool = False):
        self.path = svg_path
        self.tree = ET.parse(svg_path)
        self.root = self.tree.getroot()
        vb = (self.root.get("viewBox") or "").replace(",", " ").split()
        if len(vb) == 4:
            self.vx, self.vy, self.vw, self.vh = (float(x) for x in vb)
        else:
            self.vx, self.vy = 0.0, 0.0
            self.vw = _num(self.root.get("width"), 960)
            self.vh = _num(self.root.get("height"), 540)
        self.scale = width_pt / self.vw
        self.width_pt = width_pt
        # Mode « figures de collection » : un libellé par boîte, calé à gauche
        # dans une boîte d'une ligne. Les figures produites par
        # `figures-pust-hassas-fa.py` utilisent ce mode (anchor=start, texte RTL).
        self.rtl_align = rtl_align
        self.height_pt = self.vh * self.scale
        self.archive = pymupdf.Archive(str(FONTS))
        # Mesure de largeur réelle (Vazirmatn) — plus fiable qu'une moyenne
        # par caractère, et sans dépendre du shaping arabe pour la marge.
        try:
            self.font_m = pymupdf.Font(fontfile=str(FONTS / "vazirmatn-400.ttf"))
            self.font_d = pymupdf.Font(fontfile=str(FONTS / "dejavu-sans.ttf"))
        except Exception:
            self.font_m = self.font_d = None
        self.containers: list[tuple[float, float, float, float]] = []

    # -- boîtes de colonne ---------------------------------------------
    def _container(self, x, y):
        best = None
        for (x0, y0, x1, y1) in self.containers:
            if x0 - 0.5 <= x <= x1 + 0.5 and y0 - 0.5 <= y <= y1 + 0.5:
                area = (x1 - x0) * (y1 - y0)
                if best is None or area < best[0]:
                    best = (area, x0, y0, x1, y1)
        return None if best is None else best[1:]

    def _collect_containers(self, node, ox=0.0, oy=0.0):
        for el in node:
            tag = el.tag.replace(NS, "")
            if tag == "g":
                tr = el.get("transform") or ""
                m = re.search(r"translate\(\s*(-?[\d.]+)[,\s]+(-?[\d.]+)?\s*\)", tr)
                dx = float(m.group(1)) if m else 0.0
                dy = (float(m.group(2)) if m and m.group(2) else 0.0)
                self._collect_containers(el, ox + dx, oy + dy)
            elif tag == "rect":
                f = el.get("fill")
                if f and f != "none" and _num(el.get("height")) > 12:
                    x0 = _num(el.get("x")) + ox
                    y0 = _num(el.get("y")) + oy
                    self.containers.append((x0, y0, x0 + _num(el.get("width")),
                                            y0 + _num(el.get("height"))))

    # -- texte ----------------------------------------------------------
    def _text_html(self, el) -> tuple[str, float, float, float, float]:
        """Retourne (html, x_left, y_top, w, h) en points."""
        content = "".join(el.itertext()).strip()
        if not content:
            return "", 0, 0, 0, 0
        size = _num(el.get("font-size"), 20) * self.scale
        anchor = el.get("text-anchor", "start")
        x = (_num(el.get("x")) - self.vx) * self.scale
        y = (_num(el.get("y"), 0) - self.vy) * self.scale
        fill = _color(el.get("fill"), (0, 0, 0))
        weight = "800" if el.get("font-weight") in ("bold", "700", "800", "900") else "400"

        xs = _num(el.get("x"))
        ys = _num(el.get("y")) - _num(el.get("font-size"), 20) * 0.35
        cont = self._container(xs, ys)

        # Largeur estimée du texte (pas de retour à la ligne : on dimensionne
        # la boîte pour que la ligne tienne, sinon MuPDF la casse au mauvais
        # endroit et l'ordre RTL des fragments se mélange).
        if self.font_m is not None:
            # largeur réelle, glyphe par glyphe, avec la police de secours pour
            # les caractères absents de Vazirmatn (·, %, ‹, →…)
            # largeur réelle : mesure de la chaîne entière (les formes liées
            # cursives sont plus larges que la somme des glyphes isolés)
            est = self.font_m.text_length(content, fontsize=size)
            acc = 0.0
            for ch in content:
                f = self.font_m if self.font_m.has_glyph(ord(ch)) else self.font_d
                acc += f.text_length(ch, fontsize=size)
            est = max(est, acc * 1.18)
        else:
            est = 0.0
            for ch in content:
                if ch == " ":
                    est += size * 0.30
                elif "\u0600" <= ch <= "\u06ff" or ch in "\u200c":
                    est += size * 0.52
                else:
                    est += size * 0.56
        est = max(est * 1.04, size * 1.2)
        h = size * 1.85
        top = y - size * 1.02

        pad = 3.0
        if cont:
            cx0 = max(0.0, (cont[0] - self.vx) * self.scale + pad)
            cx1 = min(self.width_pt, (cont[2] - self.vx) * self.scale - pad)
        else:
            cx0, cx1 = 0.0, self.width_pt
        room = max(12.0, cx1 - cx0)
        est = min(est, room)

        if self.rtl_align:
            # Une boîte par libellé : la ligne est calée sur `x` et ne doit pas
            # descendre sous son ancre (`y` reste le repère visuel).
            if anchor == "middle":
                left = min(max(cx0, x - est / 2), cx1 - est)
                w = est
            elif anchor == "end":
                left = max(cx0, x - est)
                w = est
            else:
                left = min(max(cx0, x - est), cx1 - est)
                w = est
            cy1 = (cont[3] - self.vy) * self.scale if cont else self.height_pt
            h = min(size * 1.60, max(size * 1.4, cy1 - (y - size * 1.02)))
            top = y - size * 1.02
        elif anchor == "middle":
            left = min(max(cx0, x - est / 2), cx1 - est)
        elif anchor == "end":
            left = min(max(cx0, x), cx1 - est)
        else:  # start : la ligne s'étend vers la gauche depuis x
            left = max(cx0, min(x - est, cx1 - est))
        w = est if not self.rtl_align else w

        color = "#%02x%02x%02x" % tuple(int(round(c * 255)) for c in (fill or (0, 0, 0)))
        # NOTE : sous direction:rtl, le moteur HTML de MuPDF inverse les
        # valeurs de text-align ; « left » produit donc un alignement à droite.
        align = {"middle": "center", "end": "left"}.get(anchor, "left")
        # Ancrage explicite : un libellé « middle » ne doit pas être décalé par
        # un conteneur voisin (la boîte est déjà centrée sur x).
        if anchor == "middle":
            html_align = "center"
        html = (f'<div style="font-size:{size:.2f}pt;font-weight:{weight};color:{color};'
                f'text-align:{html_align if anchor == "middle" else align};direction:rtl;'
                f'white-space:nowrap;">{_fix_punct(_esc(content))}</div>')
        return html, left, top, w, h

    # -- rendu ----------------------------------------------------------
    def render(self) -> pymupdf.Document:
        doc = pymupdf.open()
        page = doc.new_page(width=self.width_pt, height=self.height_pt)
        page.draw_rect(page.rect, color=None, fill=(1, 1, 1))
        shape = page.new_shape()
        texts: list[tuple[str, float, float, float, float]] = []
        self._collect_containers(self.root)
        self._walk(self.root, page, shape, texts, 0.0, 0.0)
        shape.finish(color=None, fill=None)
        shape.commit()
        for html, left, top, w, h in texts:
            if w <= 4 or html == "":
                continue
            # La détection de « conteneur » peut décaler un libellé hors de la
            # page (x négatif) : on le ramène dans la zone imprimable.
            if left < 2.0:
                left = 2.0
            if left + w > self.width_pt - 2.0:
                left = max(2.0, self.width_pt - 2.0 - w)
            rect = pymupdf.Rect(left, max(0.0, top), left + w, min(self.height_pt, top + h))
            if rect.is_empty:
                continue
            page.insert_htmlbox(rect, html, css=TEXT_CSS, archive=self.archive, scale_low=1)
        return doc

    def _walk(self, node, page, shape, texts, ox, oy):
        for el in node:
            tag = el.tag.replace(NS, "")
            if tag in ("defs", "style", "title", "desc", "marker"):
                continue
            if tag == "g":
                tr = el.get("transform") or ""
                dx = dy = 0.0
                m = re.search(r"translate\(\s*(-?[\d.]+)[,\s]+(-?[\d.]+)?\s*\)", tr)
                if m:
                    dx = float(m.group(1))
                    dy = float(m.group(2)) if m.group(2) else 0.0
                self._walk(el, page, shape, texts, ox + dx, oy + dy)
                continue
            if tag == "text":
                html, left, top, w, h = self._text_html(el)
                if html:
                    texts.append((html, left + ox * self.scale, top + oy * self.scale, w, h))
                continue
            self._shape_el(el, tag, shape, ox, oy)

    def _shape_el(self, el, tag, shape, ox, oy):
        sc = self.scale
        fill = _opacity_fill(_color(el.get("fill"), None), el.get("fill-opacity"))
        stroke = _color(el.get("stroke"), None)
        width = _num(el.get("stroke-width"), 1.6) * sc
        if fill is None and stroke is None:
            return

        def pt(x, y):
            return pymupdf.Point((x + ox - self.vx) * sc, (y + oy - self.vy) * sc)

        if tag == "rect":
            r = pymupdf.Rect(pt(_num(el.get("x")), _num(el.get("y"))),
                             pt(_num(el.get("x")) + _num(el.get("width")),
                                _num(el.get("y")) + _num(el.get("height"))))
            shape.draw_rect(r)
            shape.finish(color=stroke, fill=fill, width=width)
        elif tag == "circle":
            shape.draw_circle(pt(_num(el.get("cx")), _num(el.get("cy"))), _num(el.get("r")) * sc)
            shape.finish(color=stroke, fill=fill, width=width)
        elif tag == "ellipse":
            c = pt(_num(el.get("cx")), _num(el.get("cy")))
            shape.draw_oval(pymupdf.Rect(c.x - _num(el.get("rx")) * sc, c.y - _num(el.get("ry")) * sc,
                                         c.x + _num(el.get("rx")) * sc, c.y + _num(el.get("ry")) * sc))
            shape.finish(color=stroke, fill=fill, width=width)
        elif tag == "line":
            shape.draw_line(pt(_num(el.get("x1")), _num(el.get("y1"))),
                            pt(_num(el.get("x2")), _num(el.get("y2"))))
            shape.finish(color=stroke or (0, 0, 0), width=width)
        elif tag in ("polyline", "polygon"):
            pts = [(float(a), float(b)) for a, b in
                   re.findall(r"(-?[\d.]+)[,\s]+(-?[\d.]+)", el.get("points") or "")]
            if len(pts) < 2:
                return
            path_pts = [pt(x, y) for x, y in pts]
            shape.draw_polyline(path_pts + ([path_pts[0]] if tag == "polygon" else []))
            shape.finish(color=stroke or ((0, 0, 0) if tag == "polygon" else None),
                         fill=fill, width=width)
        elif tag == "path":
            d = el.get("d") or ""
            curves = _parse_path(d)
            if curves:
                for seg in curves:
                    if seg[0] == "L":
                        shape.draw_line(pt(*seg[1]), pt(*seg[2]))
                    elif seg[0] == "C":
                        shape.draw_bezier(pt(*seg[1]), pt(*seg[2]), pt(*seg[3]), pt(*seg[4]))
                    elif seg[0] == "Z":
                        continue
                shape.finish(color=stroke or (0, 0, 0),
                             fill=(fill if fill is not None else None), width=width,
                             closePath=False)


def _parse_path(d: str):
    """Analyse un attribut « d » : suite de M / L / C / Z en coordonnées absolues."""
    tokens = re.findall(r"[MLCZmlcz]|-?[\d.]+", d)
    segs = []
    i = 0
    cur = None
    cmd = None
    while i < len(tokens):
        t = tokens[i]
        if re.match(r"[MLCZmlcz]", t):
            cmd = t.upper()
            i += 1
            if cmd == "Z":
                segs.append(("Z",))
                continue
        nums = []
        while i < len(tokens) and not re.match(r"[MLCZmlcz]", tokens[i]):
            nums.append(float(tokens[i]))
            i += 1
        if cmd == "M" and len(nums) >= 2:
            cur = (nums[0], nums[1])
            segs.append(("M", cur))
        elif cmd == "L" and len(nums) >= 2 and cur:
            nxt = (nums[0], nums[1])
            segs.append(("L", cur, nxt))
            cur = nxt
        elif cmd == "C" and len(nums) >= 6 and cur:
            p1, p2, p3 = (nums[0], nums[1]), (nums[2], nums[3]), (nums[4], nums[5])
            segs.append(("C", cur, p1, p2, p3))
            cur = p3
    return segs


def _esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


_CACHE: dict[tuple[str, int], pymupdf.Document] = {}


def svg_page(svg_path: Path, width_pt: float, rtl_align: bool = False) -> pymupdf.Document:
    key = (str(svg_path), int(width_pt), bool(rtl_align))
    if key not in _CACHE:
        _CACHE[key] = SvgRenderer(svg_path, width_pt, rtl_align=rtl_align).render()
    return _CACHE[key]
