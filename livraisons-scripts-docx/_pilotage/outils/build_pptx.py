#!/usr/bin/env python3
"""Construit un PPTX 16:9 à partir d'un descripteur JSON.

Usage : build_pptx.py <deck.json> <sortie.pptx>

Types de diapositive : cover, section, bullets, figure, table, quote, end.
"""
import json, sys, os
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

FORET = RGBColor(0x1D, 0x56, 0x48)
FORET_F = RGBColor(0x12, 0x33, 0x28)
SAFRAN = RGBColor(0xD9, 0x9A, 0x2B)
SAFRAN_F = RGBColor(0xB0, 0x76, 0x18)
PORCELAINE = RGBColor(0xF9, 0xF7, 0xF2)
BLANC = RGBColor(0xFF, 0xFF, 0xFF)
ENCRE = RGBColor(0x10, 0x1F, 0x1B)
GRIS = RGBColor(0x56, 0x65, 0x5D)
GRIS_C = RGBColor(0x7C, 0x8A, 0x82)
MINT = RGBColor(0xEA, 0xF0, 0xEC)
POLICE = "Georgia"

W, H = Inches(13.333), Inches(7.5)

# État global de mise en page (persan : lecture de droite à gauche)
RTL = {"on": False, "police": "Tahoma"}


def _bidi(p):
    """Active l'écriture bidirectionnelle sur un paragraphe."""
    pPr = p._p.get_or_add_pPr()
    pPr.set("rtl", "1")


def fond(slide, couleur):
    r = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, W, H)
    r.fill.solid(); r.fill.fore_color.rgb = couleur
    r.line.fill.background(); r.shadow.inherit = False
    return r


def bande(slide, couleur, x, y, w, h):
    r = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, h)
    r.fill.solid(); r.fill.fore_color.rgb = couleur
    r.line.fill.background(); r.shadow.inherit = False
    return r


def txt(slide, texte, x, y, w, h, taille=18, couleur=ENCRE, gras=False,
        italique=False, align=PP_ALIGN.LEFT, police=POLICE, interligne=1.15,
        espace_apres=6, ancre=MSO_ANCHOR.TOP):
    if RTL["on"]:
        police = RTL["police"]
        align = PP_ALIGN.RIGHT
    tb = slide.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = ancre
    blocs = texte if isinstance(texte, list) else [texte]
    for i, bloc in enumerate(blocs):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        if RTL["on"]:
            _bidi(p)
        p.line_spacing = interligne
        p.space_after = Pt(espace_apres)
        # segments **gras**
        import re
        for seg in re.split(r'(\*\*[^*]+\*\*)', bloc):
            if not seg: continue
            r = p.add_run()
            if seg.startswith('**') and seg.endswith('**'):
                r.text = seg[2:-2]; r.font.bold = True
            else:
                r.text = seg; r.font.bold = gras
            r.font.size = Pt(taille); r.font.color.rgb = couleur
            r.font.name = police; r.font.italic = italique
    return tb


def puces(slide, items, x, y, w, h, taille=17):
    tb = slide.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame; tf.word_wrap = True
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        if RTL["on"]:
            p.alignment = PP_ALIGN.RIGHT
            _bidi(p)
        p.line_spacing = 1.2
        p.space_after = Pt(10)
        import re
        for seg in re.split(r'(\*\*[^*]+\*\*)', item):
            if not seg: continue
            r = p.add_run()
            if seg.startswith('**') and seg.endswith('**'):
                r.text = seg[2:-2]; r.font.bold = True
            else:
                r.text = seg; r.font.bold = False
            r.font.size = Pt(taille); r.font.color.rgb = ENCRE
            r.font.name = RTL["police"] if RTL["on"] else POLICE
        p.level = 0
        r0 = p.runs[0]
        r0.text = "▪  " + r0.text
    return tb


def pied(slide, texte, numero, sombre=False):
    c = RGBColor(0xC9, 0xD3, 0xCD) if sombre else GRIS_C
    if RTL["on"]:
        # pagination en chiffres persans, texte du pied à droite
        numero = str(numero).translate(str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹"))
        txt(slide, str(numero), Inches(0.55), H - Inches(0.55), Inches(0.8), Inches(0.3),
            taille=9.5, couleur=c)
        txt(slide, texte, Inches(1.5), H - Inches(0.55), Inches(11.3), Inches(0.3),
            taille=9.5, couleur=c, align=PP_ALIGN.RIGHT)
        return
    txt(slide, texte, Inches(0.55), H - Inches(0.55), Inches(10), Inches(0.3),
        taille=9.5, couleur=c)
    txt(slide, str(numero), W - Inches(1.1), H - Inches(0.55), Inches(0.6), Inches(0.3),
        taille=9.5, couleur=c, align=PP_ALIGN.RIGHT)


def build(deck_path, out_path):
    d = json.load(open(deck_path, encoding="utf-8"))
    if d.get("decks"):
        fusion = {"formation": d.get("formation", ""), "footer": d.get("footer", ""),
                  "rtl": d.get("rtl", False),
                  "assets": d.get("assets", ""),
                  "assets_photos": d.get("assets_photos", ""), "slides": []}
        for f in d["decks"]:
            if not os.path.isabs(f):
                f = os.path.join(os.path.dirname(os.path.abspath(deck_path)), f)
            sub = json.load(open(f, encoding="utf-8"))
            for sl in sub["slides"]:
                if sl.get("type") in ("end",):
                    continue
                if sl.get("type") == "cover" and fusion["slides"]:
                    continue
                fusion["slides"].append(sl)
        for sl in d.get("slides", []):
            fusion["slides"].append(sl)
        d = fusion
    RTL["on"] = bool(d.get("rtl"))
    prs = Presentation()
    prs.slide_width, prs.slide_height = W, H
    vierge = prs.slide_layouts[6]
    n = 0
    for s in d["slides"]:
        t = s.get("type", "bullets")
        sl = prs.slides.add_slide(vierge)
        n += 1
        notes = s.get("notes", "")

        if t == "cover":
            fond(sl, FORET)
            bande(sl, SAFRAN, 0, 0, Inches(0.14), H)
            txt(sl, d.get("formation", ""), Inches(0.9), Inches(0.75), Inches(11.5), Inches(0.4),
                taille=13, couleur=SAFRAN, gras=True)
            txt(sl, s["title"], Inches(0.9), Inches(1.35), Inches(11.5), Inches(2.5),
                taille=40, couleur=BLANC, gras=True, interligne=1.08)
            txt(sl, s.get("subtitle", ""), Inches(0.9), Inches(4.05), Inches(10.8), Inches(1.2),
                taille=18, couleur=RGBColor(0xD5, 0xE0, 0xDA), interligne=1.3)
            if s.get("meta"):
                txt(sl, s["meta"], Inches(0.9), H - Inches(1.05), Inches(11), Inches(0.4),
                    taille=11, couleur=RGBColor(0xB9, 0xC8, 0xC1))

        elif t == "section":
            fond(sl, PORCELAINE)
            bande(sl, FORET, 0, 0, Inches(0.14), H)
            txt(sl, s.get("num", ""), Inches(0.9), Inches(1.35), Inches(3), Inches(1.75),
                taille=76, couleur=MINT, gras=True)
            txt(sl, s["title"], Inches(0.9), Inches(3.0), Inches(11), Inches(1.6),
                taille=34, couleur=FORET, gras=True, interligne=1.1)
            if s.get("subtitle"):
                txt(sl, s["subtitle"], Inches(0.9), Inches(4.7), Inches(10.5), Inches(1),
                    taille=16, couleur=GRIS, interligne=1.3)
            pied(sl, d.get("footer", ""), n)

        elif t == "bullets":
            fond(sl, PORCELAINE)
            bande(sl, FORET, 0, 0, W, Inches(0.09))
            txt(sl, s["title"], Inches(0.75), Inches(0.5), Inches(11.9), Inches(1.0),
                taille=27, couleur=FORET, gras=True, interligne=1.06)
            bande(sl, SAFRAN, Inches(0.78), Inches(1.42), Inches(1.1), Inches(0.045))
            puces(sl, s.get("bullets", []), Inches(0.78), Inches(1.75),
                  Inches(11.8), Inches(4.9), taille=s.get("size", 17))
            if s.get("note"):
                txt(sl, s["note"], Inches(0.78), H - Inches(1.15), Inches(11.5), Inches(0.45),
                    taille=11, couleur=SAFRAN_F, italique=True)
            pied(sl, d.get("footer", ""), n)

        elif t == "figure":
            fond(sl, BLANC)
            txt(sl, s["title"], Inches(0.75), Inches(0.42), Inches(11.9), Inches(0.8),
                taille=24, couleur=FORET, gras=True)
            img = s["image"]
            if not os.path.isabs(img):
                img = os.path.join(d.get("assets", ""), img)
            from PIL import Image
            iw, ih = Image.open(img).size
            maxw, maxh = Inches(11.9), Inches(4.75)
            ratio = min(maxw / iw, maxh / ih)
            w, h = int(iw * ratio), int(ih * ratio)
            sl.shapes.add_picture(img, int((W - w) / 2), Inches(1.45), width=w, height=h)
            if s.get("caption"):
                txt(sl, s["caption"], Inches(0.9), Inches(1.45) + h + Inches(0.12),
                    Inches(11.5), Inches(0.6), taille=12, couleur=GRIS, italique=True,
                    align=PP_ALIGN.CENTER)
            pied(sl, d.get("footer", ""), n)

        elif t == "table":
            fond(sl, PORCELAINE)
            txt(sl, s["title"], Inches(0.75), Inches(0.42), Inches(11.9), Inches(0.8),
                taille=24, couleur=FORET, gras=True)
            entetes = s.get("head") or s.get("headers"); lignes = s["rows"]
            if RTL["on"]:
                entetes = list(reversed(entetes))
                lignes = [list(reversed(l)) for l in lignes]
            ncol = len(entetes); nrow = len(lignes) + 1
            hauteur = Inches(0.34) + Inches(0.32) * len(lignes)
            forme = sl.shapes.add_table(nrow, ncol, Inches(0.75), Inches(1.45),
                                        Inches(11.85), hauteur)
            tbl = forme.table
            for j, e in enumerate(entetes):
                c = tbl.cell(0, j)
                c.text = ""
                p = c.text_frame.paragraphs[0]
                r = p.add_run(); r.text = e
                r.font.bold = True; r.font.size = Pt(s.get("head_size", 12))
                r.font.color.rgb = FORET
                r.font.name = RTL["police"] if RTL["on"] else POLICE
                if RTL["on"]:
                    p.alignment = PP_ALIGN.RIGHT; _bidi(p)
                c.fill.solid(); c.fill.fore_color.rgb = MINT
                c.margin_left = c.margin_right = Inches(0.08)
                c.vertical_anchor = MSO_ANCHOR.MIDDLE
            for i, ligne in enumerate(lignes, start=1):
                for j, val in enumerate(ligne):
                    c = tbl.cell(i, j)
                    c.text = ""
                    p = c.text_frame.paragraphs[0]
                    r = p.add_run(); r.text = str(val)
                    r.font.size = Pt(s.get("size", 11)); r.font.color.rgb = ENCRE
                    r.font.name = RTL["police"] if RTL["on"] else POLICE
                    if RTL["on"]:
                        p.alignment = PP_ALIGN.RIGHT; _bidi(p)
                    c.fill.solid()
                    c.fill.fore_color.rgb = BLANC if i % 2 else PORCELAINE
                    c.margin_left = c.margin_right = Inches(0.08)
                    c.vertical_anchor = MSO_ANCHOR.MIDDLE
            if s.get("note"):
                txt(sl, s["note"], Inches(0.78), H - Inches(1.0), Inches(11.5), Inches(0.4),
                    taille=11, couleur=GRIS, italique=True)
            pied(sl, d.get("footer", ""), n)

        elif t == "photo":
            fond(sl, BLANC)
            img = s["image"]
            if not os.path.isabs(img):
                img = os.path.join(d.get("assets_photos") or d.get("assets", ""), img)
            from PIL import Image
            iw, ih = Image.open(img).size
            ratio = min(W / iw, H / ih)
            w, h = int(iw * ratio), int(ih * ratio)
            sl.shapes.add_picture(img, int((W - w) / 2), int((H - h) / 2), width=w, height=h)
            if s.get("title"):
                bande(sl, FORET, 0, 0, W, Inches(0.9))
                txt(sl, s["title"], Inches(0.6), Inches(0.22), Inches(11.5), Inches(0.55),
                    taille=22, couleur=BLANC, gras=True)
            if s.get("caption"):
                bande(sl, RGBColor(0x12, 0x33, 0x28), 0, H - Inches(0.8), W, Inches(0.8))
                txt(sl, s["caption"], Inches(0.6), H - Inches(0.72), Inches(11.9), Inches(0.6),
                    taille=12, couleur=RGBColor(0xD5, 0xE0, 0xDA), italique=True)
            if s.get("note"):
                txt(sl, s["note"], Inches(0.6), Inches(1.0), Inches(11), Inches(0.4),
                    taille=11, couleur=SAFRAN_F, italique=True)

        elif t == "quote":
            fond(sl, FORET)
            txt(sl, "« " + s["text"] + " »", Inches(1.2), Inches(1.9), Inches(10.9), Inches(2.6),
                taille=28, couleur=BLANC, italique=True, interligne=1.25)
            txt(sl, s.get("author", ""), Inches(1.2), Inches(4.8), Inches(10), Inches(0.5),
                taille=14, couleur=SAFRAN)
            pied(sl, d.get("footer", ""), n, sombre=True)

        elif t == "end":
            fond(sl, FORET)
            bande(sl, SAFRAN, 0, 0, Inches(0.14), H)
            txt(sl, s["title"], Inches(0.9), Inches(2.25), Inches(11.6), Inches(1.75),
                taille=32, couleur=BLANC, gras=True, interligne=1.12)
            txt(sl, s.get("subtitle", ""), Inches(0.9), Inches(4.15), Inches(10.5), Inches(1.5),
                taille=16, couleur=RGBColor(0xD5, 0xE0, 0xDA), interligne=1.3)
            pied(sl, d.get("footer", ""), n, sombre=True)

        if notes:
            sl.notes_slide.notes_text_frame.text = notes

    prs.save(out_path)
    print(f"{os.path.basename(out_path)} : {n} diapositives")


if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2])
