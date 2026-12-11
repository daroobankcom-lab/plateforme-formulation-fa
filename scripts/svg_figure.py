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

import re
import xml.etree.ElementTree as ET
from pathlib import Path

import pymupdf

NS = "{http://www.w3.org/2000/svg}"

TEXT_CSS = """
@font-face{font-family:V;src:url(vazirmatn-400.ttf);font-weight:400}
@font-face{font-family:V;src:url(vazirmatn-800.ttf);font-weight:800}
*{font-family:V;margin:0;padding:0;line-height:1.32}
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
        # MuPDF traduit `text-align:right` en « fin de ligne » logique : en
        # direction RTL, le texte se colle alors au bord GAUCHE de la boîte et
        # tous les libellés d'une même boîte se superposent. `rtl_align=True`
        # demande l'alignement physique à droite (bord d'ancrage de `x`).
        self.rtl_align = rtl_align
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
        self.height_pt = self.vh * self.scale
        self.archive = pymupdf.Archive(str(FONTS))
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
        pad = 4.0
        if cont:
            cx0 = max(0.0, (cont[0] - self.vx) * self.scale + pad)
            cx1 = min(self.width_pt, (cont[2] - self.vx) * self.scale - pad)
            cy1 = (cont[3] - self.vy) * self.scale
        else:
            cx0, cx1, cy1 = 0.0, self.width_pt, self.height_pt

        if anchor == "middle":
            left = max(cx0, x - (x - cx0))
            w = min(cx1 - left, 2 * (x - cx0))
        elif anchor == "end":
            left = max(cx0, x - (x - cx0))
            w = x - left
        else:
            left = cx0
            w = x - left
        w = max(24.0, w)
        # Le texte est calé en BAS de sa boîte : avec le facteur historique 2.7,
        # un libellé d'une ligne descend de ~1,5 ligne sous son ancre `y`. En mode
        # `rtl_align` (figures de ce livre, un libellé par boîte), la boîte est
        # ramenée à une ligne pour que `y` reste le repère visuel.
        factor = 1.60 if self.rtl_align else 2.7
        h = min(size * factor, max(size * 1.4, cy1 - (y - size * 1.02)))
        top = y - size * 1.02

        color = "#%02x%02x%02x" % tuple(int(round(c * 255)) for c in (fill or (0, 0, 0)))
        if anchor == "middle":
            align = "center"
        else:
            align = "left" if self.rtl_align else "right"
        html = (f'<div style="font-size:{size:.2f}pt;font-weight:{weight};color:{color};'
                f'text-align:{align};direction:rtl">{_esc(content)}</div>')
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
            pts = [(float(a), float(b)) for a, b in re.findall(r"(-?[\d.]+)[,\s]+(-?[\d.]+)", d)]
            if len(pts) >= 2:
                shape.draw_polyline([pt(x, y) for x, y in pts])
                shape.finish(color=stroke or (0, 0, 0), fill=None, width=width)


def _esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


_CACHE: dict[tuple[str, int, bool], pymupdf.Document] = {}


def svg_page(svg_path: Path, width_pt: float, rtl_align: bool = False) -> pymupdf.Document:
    key = (str(svg_path), int(width_pt), bool(rtl_align))
    if key not in _CACHE:
        _CACHE[key] = SvgRenderer(svg_path, width_pt, rtl_align=rtl_align).render()
    return _CACHE[key]
