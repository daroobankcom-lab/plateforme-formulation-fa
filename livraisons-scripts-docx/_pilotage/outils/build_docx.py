#!/usr/bin/env python3
"""Construit un DOCX conforme au standard de pagination (voir STANDARD-PAGES.md).

Usage : build_docx.py <source.md> <sortie.docx> ["Titre de pied"]
"""
import re, sys, os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

FORET = RGBColor(0x1D, 0x56, 0x48)
SAFRAN = RGBColor(0xB0, 0x76, 0x18)
GRIS = RGBColor(0x56, 0x65, 0x5D)
NOIR = RGBColor(0x10, 0x1F, 0x1B)
POLICE = "Georgia"
CORPS = 11
MOTS_PAR_PAGE = 342

def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear'); shd.set(qn('w:color'), 'auto'); shd.set(qn('w:fill'), hexcolor)
    tcPr.append(shd)

def set_borders(table):
    tbl = table._tbl
    tblPr = tbl.tblPr
    borders = OxmlElement('w:tblBorders')
    for edge in ('top','left','bottom','right','insideH','insideV'):
        el = OxmlElement(f'w:{edge}')
        el.set(qn('w:val'), 'single'); el.set(qn('w:sz'), '4')
        el.set(qn('w:space'), '0'); el.set(qn('w:color'), 'C9D3CD')
        borders.append(el)
    tblPr.append(borders)

def repeat_header(row):
    trPr = row._tr.get_or_add_trPr()
    el = OxmlElement('w:tblHeader'); el.set(qn('w:val'), 'true')
    trPr.append(el)

def inline(par, text, base_size=CORPS, color=NOIR, italic_all=False):
    """Rend **gras**, *italique* et `code` à l'intérieur d'un paragraphe."""
    tokens = re.split(r'(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`)', text)
    for tok in tokens:
        if not tok: continue
        if tok.startswith('**') and tok.endswith('**'):
            r = par.add_run(tok[2:-2]); r.bold = True
        elif tok.startswith('*') and tok.endswith('*') and len(tok) > 2:
            r = par.add_run(tok[1:-1]); r.italic = True
        elif tok.startswith('`') and tok.endswith('`'):
            r = par.add_run(tok[1:-1]); r.font.name = 'Consolas'
        else:
            r = par.add_run(tok)
        r.font.name = POLICE; r.font.size = Pt(base_size); r.font.color.rgb = color
        if italic_all: r.italic = True


def apply_rtl(doc):
    """Bascule le document en écriture de droite à gauche (persan, arabe)."""
    for par in doc.paragraphs:
        pPr = par._p.get_or_add_pPr()
        bidi = OxmlElement('w:bidi'); bidi.set(qn('w:val'), '1'); pPr.append(bidi)
        if par.alignment in (None, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.JUSTIFY):
            par.alignment = WD_ALIGN_PARAGRAPH.RIGHT if par.alignment != WD_ALIGN_PARAGRAPH.JUSTIFY else WD_ALIGN_PARAGRAPH.JUSTIFY
        elif par.alignment == WD_ALIGN_PARAGRAPH.LEFT:
            par.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    for tbl in doc.tables:
        for row in tbl.rows:
            for cell in row.cells:
                for par in cell.paragraphs:
                    pPr = par._p.get_or_add_pPr()
                    bidi = OxmlElement('w:bidi'); bidi.set(qn('w:val'), '1'); pPr.append(bidi)
                    par.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    for sec in doc.sections:
        for par in sec.footer.paragraphs:
            pPr = par._p.get_or_add_pPr()
            bidi = OxmlElement('w:bidi'); bidi.set(qn('w:val'), '1'); pPr.append(bidi)


def add_footer(section, texte):
    p = section.footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(texte + "  ·  page ")
    r.font.name = POLICE; r.font.size = Pt(8.5); r.font.color.rgb = GRIS
    fld = OxmlElement('w:fldSimple'); fld.set(qn('w:instr'), 'PAGE')
    p._p.append(fld)

def main(src, out, footer_text=""):
    rtl = '-FA' in os.path.basename(src) or 'rtl' in os.path.basename(out).lower()
    global POLICE
    if rtl:
        POLICE = 'Tahoma'
    md = open(src, encoding='utf-8').read().replace('\r\n', '\n')
    doc = Document()

    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21.59), Cm(27.94)
    for attr in ('left_margin','right_margin','top_margin','bottom_margin'):
        setattr(sec, attr, Cm(2.5))
    add_footer(sec, footer_text or os.path.basename(src))

    st = doc.styles['Normal']
    st.font.name = POLICE; st.font.size = Pt(CORPS); st.font.color.rgb = NOIR
    st.element.rPr.rFonts.set(qn('w:eastAsia'), POLICE)
    pf = st.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    pf.space_after = Pt(6); pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    for name, size, color, before, after in (('Heading 1', 16, FORET, 18, 8), ('Heading 2', 13, FORET, 12, 6)):
        h = doc.styles[name]
        h.font.name = POLICE; h.font.size = Pt(size); h.font.bold = True; h.font.color.rgb = color
        h.paragraph_format.space_before = Pt(before); h.paragraph_format.space_after = Pt(after)
        h.paragraph_format.keep_with_next = True
        h.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE

    lines = md.split('\n')
    i = 0
    while i < len(lines):
        line = lines[i].rstrip()
        if not line.strip():
            i += 1; continue

        if line.startswith('# '):
            p = doc.add_paragraph(); p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(0)
            inline(p, line[2:], base_size=22, color=FORET)
            for r in p.runs: r.bold = True
            i += 1; continue

        if line.startswith('## '):
            p = doc.add_paragraph(style='Heading 1'); inline(p, line[3:], base_size=16, color=FORET)
            for r in p.runs: r.bold = True
            i += 1; continue

        if line.startswith('### '):
            p = doc.add_paragraph(style='Heading 2'); inline(p, line[4:], base_size=13, color=FORET)
            for r in p.runs: r.bold = True
            i += 1; continue

        if line.startswith('[@SCREEN'):
            txt = re.sub(r'^\[@SCREEN:\s*|\]$', '', line).strip()
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(0.6)
            p.paragraph_format.space_before = Pt(4); p.paragraph_format.space_after = Pt(10)
            p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
            prefixe = "▸ روی پرده : " if rtl else "▸ À l'écran : "
            inline(p, prefixe + txt, base_size=9.5, color=SAFRAN, italic_all=True)
            i += 1; continue

        if line.lstrip().startswith('|'):
            bloc = []
            while i < len(lines) and lines[i].lstrip().startswith('|'):
                bloc.append(lines[i].strip()); i += 1
            rows = [[c.strip() for c in r.strip('|').split('|')] for r in bloc]
            rows = [r for r in rows if not all(re.fullmatch(r':?-{2,}:?', c) for c in r)]
            if rows:
                ncol = max(len(r) for r in rows)
                table = doc.add_table(rows=len(rows), cols=ncol)
                table.alignment = WD_TABLE_ALIGNMENT.CENTER
                table.autofit = True
                set_borders(table)
                for ri, row in enumerate(rows):
                    for ci in range(ncol):
                        cell = table.cell(ri, ci)
                        cell.text = ''
                        par = cell.paragraphs[0]
                        par.paragraph_format.space_after = Pt(2)
                        par.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
                        par.alignment = WD_ALIGN_PARAGRAPH.LEFT
                        val = row[ci] if ci < len(row) else ''
                        inline(par, val, base_size=9.5, color=NOIR)
                        if ri == 0:
                            for r in par.runs: r.bold = True
                            shade(cell, 'EAF0EC')
                repeat_header(table.rows[0])
                doc.add_paragraph().paragraph_format.space_after = Pt(2)
            continue

        if re.match(r'^\s*[-*] ', line):
            txt = re.sub(r'^\s*[-*] ', '', line)
            p = doc.add_paragraph(style='List Bullet')
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
            inline(p, txt)
            i += 1; continue

        if re.match(r'^\s*\d+\. ', line):
            p = doc.add_paragraph(style='List Number')
            p.paragraph_format.space_after = Pt(3)
            inline(p, re.sub(r'^\s*\d+\. ', '', line))
            i += 1; continue

        p = doc.add_paragraph()
        inline(p, line.strip())
        i += 1

    if rtl:
        apply_rtl(doc)
    doc.save(out)

    # statistiques
    from docx import Document as D2
    d2 = D2(out)
    mots = sum(len(x.text.split()) for x in d2.paragraphs)
    mots += sum(len(c.text.split()) for t in d2.tables for r in t.rows for c in r.cells)
    pages = mots / MOTS_PAR_PAGE
    if rtl:
        pages = len(md) / 2600.0
        print(f"{os.path.basename(out)} : {mots} mots ≈ {pages:.1f} pages (base RTL 2600 caractères/page)")
    else:
        print(f"{os.path.basename(out)} : {mots} mots ≈ {pages:.1f} pages (base {MOTS_PAR_PAGE} mots/page)")

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "")
