#!/usr/bin/env python3
"""Audits manuscript integrity and the acceptance gate for the hair-serum book."""
from __future__ import annotations
import argparse, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / 'content/livres/serm-mo-aminoasid-fa'
DIGITS = str.maketrans('۰۱۲۳۴۵۶۷۸۹٫٬', '0123456789,.')

def formula_totals(path: Path):
    text = path.read_text(encoding='utf-8')
    parts = re.split(r'(?=^## فرمول \d+)', text, flags=re.M)[1:]
    results = []
    for part in parts:
        if len(results) >= 15: break
        title = part.splitlines()[0]
        vals = []
        in_formula_table = False
        for line in part.splitlines():
            if line.startswith('|'):
                in_formula_table = True
                cells = [c.strip() for c in line.strip().strip('|').split('|')]
                if len(cells) < 4 or cells[0] not in {'A','B','C','D'}: continue
                raw = cells[2].translate(DIGITS).replace(',', '.')
                if re.fullmatch(r'\d+(?:\.\d+)?', raw): vals.append(float(raw))
            elif in_formula_table:
                break
        results.append((title, round(sum(vals), 6), len(vals)))
    return results

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--pdf', type=Path)
    ap.add_argument('--expected-pages', type=int, default=250)
    a=ap.parse_args()
    errors=[]
    meta=json.loads((BOOK/'meta.json').read_text(encoding='utf-8'))
    catalog=json.loads((ROOT/'data/books.json').read_text(encoding='utf-8'))
    entry=next((b for b in catalog if b.get('slug')=='serm-mo-aminoasid-fa'),None)
    if not entry: errors.append('catalog record missing')
    files=meta.get('frontMatter',[])+meta.get('chapitres',[])
    missing=[x for x in files if not (BOOK/x).is_file()]
    if missing: errors.append(f'missing source files: {missing}')
    main_chapters=meta.get('chapitresPrincipaux',[])
    if len(main_chapters)!=20: errors.append(f'expected 20 main chapters, got {len(main_chapters)}')
    formula=BOOK/'chapitres/18-15-formool-kamel.md'
    totals=formula_totals(formula)
    if len(totals)!=15: errors.append(f'expected 15 complete formula tables, got {len(totals)}')
    for title,total,n in totals:
        if abs(total-100)>0.0001: errors.append(f'formula sum != 100%: {title}: {total} ({n} numeric entries)')
    for rel in files:
        if not (BOOK/rel).is_file(): continue
        text=(BOOK/rel).read_text(encoding='utf-8')
        for doi in re.findall(r'(?i)\bdoi\s*:\s*(10\.\d{4,9}/[-._;()/:A-Z0-9]+)',text):
            normalized = doi.rstrip('.,;:)')
            if ' ' in normalized or not re.fullmatch(r'10\.\d{4,9}/[-._;()/:A-Z0-9]+', normalized, re.I): errors.append(f'malformed DOI in {rel}: {doi}')
    html=BOOK/'livre.html'; css=BOOK/'livre-style.css'
    if not html.exists() or not css.exists(): errors.append('HTML or external stylesheet missing')
    elif 'فهرست مطالب' not in html.read_text(encoding='utf-8') or 'livre-style.css' not in html.read_text(encoding='utf-8'):
        errors.append('generated HTML missing TOC or stylesheet link')
    cover=BOOK/'images/couverture/couverture-serm-mo-aminoasid-fa.jpg'
    if not cover.exists(): errors.append('print cover missing')
    print(f'Manuscript: {meta.get("stats",{}).get("mots")} whitespace words in source; {len(main_chapters)} main chapters; {len(totals)} formula sheets')
    for i,(_,total,_) in enumerate(totals,1): print(f'  formula {i:02}: {total:.1f}%')
    if a.pdf:
        import pymupdf
        d=pymupdf.open(a.pdf)
        print(f'PDF: {len(d)} physical pages; first page {d[0].rect.width:.1f} × {d[0].rect.height:.1f} pt; bookmarks {len(d.get_toc())}')
        content_pages=[]
        excluded=[]
        for i,p in enumerate(d):
            r=p.rect
            if abs(r.width-595.276)>1 or abs(r.height-841.89)>1: errors.append(f'page {i+1} is not A4')
            text_chars=len(p.get_text().strip())
            image_area=0.0
            for info in p.get_image_info(xrefs=True):
                box=pymupdf.Rect(info['bbox'])
                intersection=box & r
                if not intersection.is_empty:
                    image_area=max(image_area, intersection.get_area())
            image_fraction=image_area/max(r.get_area(),1)
            # The designed full-page image cover is excluded from the content-page gate.
            is_cover=(i==0 and text_chars<20 and image_fraction>=0.85)
            if is_cover:
                excluded.append((i+1,'cover'))
                continue
            # Text-light pages may count only when they contain a substantial instructional figure.
            if text_chars<100 and image_fraction<0.20:
                excluded.append((i+1,'low-content'))
                errors.append(f'low-content/blank page {i+1} excluded from page acceptance')
                continue
            content_pages.append(i+1)
        print(f'PDF content pages (excluding cover/low-content): {len(content_pages)}; excluded: {excluded}')
        if len(content_pages)<a.expected_pages: errors.append(f'page acceptance FAIL: {len(content_pages)} < {a.expected_pages} content pages')
        if not d.get_toc(): errors.append('PDF bookmarks missing')
        else:
            toc_titles=[x[1] for x in d.get_toc()]
            front_tokens=['شناسنامه','درباره','پیش']
            positions=[]
            for token in front_tokens:
                hit=next((x[2] for x in d.get_toc() if token in x[1]),None)
                if hit is None: errors.append(f'front matter bookmark missing: {token}')
                else: positions.append(hit)
            if positions and positions != sorted(positions): errors.append('front matter order incorrect')
        for i,page in enumerate(d):
            txt=page.get_text()
            if re.search(r"(?m)^#{1,6}\s|^\|[-: |]{3,}\|", txt): errors.append(f'raw Markdown syntax on PDF page {i+1}')
    if errors:
        print('FAIL:')
        for x in errors: print(' - '+x)
        return 1
    print('PASS: source/formula/integrity gates')
    return 0
if __name__=='__main__': raise SystemExit(main())
