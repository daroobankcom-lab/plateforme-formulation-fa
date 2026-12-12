"""Build a candidate outside the book. No published PDF or metadata is written here."""
from base64 import b64encode
from html import escape
import json
from pathlib import Path
import re
import subprocess
import sys

from bs4 import BeautifulSoup, Tag
from markdown_it import MarkdownIt
import pymupdf as pdf

import plates
import workshop

HERE = Path(__file__).resolve().parent
BOOK = HERE.parent
ROOT = BOOK.parents[2]
SLUG = BOOK.name
TITLE = 'عطر و ادکلن: ترکیبات، حساسیت و ساخت'
SUBTITLE = 'از شیمی و ادراک رایحه تا طراحی آکورد، ایمنی و کنترل بچ'
AUTHOR = 'دکتر آریا مرادخانی'
BYLINE = '<bdi dir="ltr">PharmD</bdi> دانشگاه تهران، متخصص فرمولاسیون محصولات آرایشی و مراقبت شخصی'
MD = MarkdownIt('commonmark', {'html': False}).enable('table')


def data(path):
    return b64encode(path.read_bytes()).decode()


def fonts():
    folder = ROOT/'public/fonts'
    return (''.join('@font-face{font-family:Vazir;font-weight:'+str(w)+';src:url(data:font/woff2;base64,'+
                    data(folder/f'vazirmatn-{w}.woff2')+')}\n' for w in [400,800])+
            '@font-face{font-family:Latin;src:url(data:font/ttf;base64,'+data(folder/'dejavu-sans.ttf')+')}\n')


def cover():
    # Stylized trace is illustrative. The structural formula is linalyl acetate.
    _,image = plates.structure('CC(=O)OC(C)(C=C)CCC=C(C)C','Linalyl acetate')
    return f'''<!doctype html><html lang="fa" dir="rtl"><meta charset="utf-8"><style>{fonts()}
    *{{box-sizing:border-box}}body{{margin:0;width:1248px;height:1765px;background:#0b3435;font:36px/1.5 Vazir,Latin;color:#fbf6e8}}
    .top{{height:655px;padding:70px 90px 0;position:relative}}.row{{display:flex;justify-content:space-between;align-items:center}}
    .line{{border-top:2px solid #a58d63;margin-top:30px}}.gold{{color:#ebc48d}}.title{{font-size:157px;font-weight:800;margin:30px 0 -25px}}
    .subtitle{{font-size:83px;font-weight:800}}.chem{{position:absolute;bottom:72px;left:85px;width:316px;text-align:center;letter-spacing:3px;font:19px Latin}}
    .molecule{{width:100%;filter:grayscale(1) brightness(0) invert(90%);margin-bottom:8px}}.photo{{display:block;width:1248px;height:848px;object-fit:cover}}
    .foot{{padding:47px 90px;height:262px}}.foot b{{font-size:57px}}.foot small{{font-size:30px}}.en{{font:22px/1.8 Latin;letter-spacing:4px;text-align:left}}
    </style><div class="top"><div class="row gold"><span>دانش فرمولاسیون</span><span dir="ltr" class="en">PERFUMERY　/　02</span></div>
    <div class="line"></div><div class="title">عطر و ادکلن</div><div class="subtitle gold">ترکیبات، حساسیت<br>و ساخت</div>
    <div class="chem" dir="ltr">{image}LINALYL ACETATE</div></div>
    <img class="photo" src="data:image/jpeg;base64,{data(BOOK/'images/couverture/nature-morte.jpg')}">
    <div class="row foot"><div><b>{AUTHOR}</b><br><small class="gold">متخصص فرمولاسیون محصولات آرایشی و مراقبت شخصی</small></div>
    <div dir="ltr" class="en gold">CHEMISTRY<br>SAFETY<br>FORMULATION</div></div></html>'''


def author():
    return f'''<div class="portrait"><img alt="{AUTHOR}" src="data:image/jpeg;base64,{data(ROOT/'public/images/auteur/dr-aria-moradkhani.jpg')}">
    <div><b>{AUTHOR}</b>{BYLINE}.</div></div><div class="sub">{TITLE}</div>'''


def sources():
    refs = []
    for line in (BOOK/'donnees/sources.txt').read_text().splitlines():
        if not line.strip(): continue
        if line.startswith('## '):
            refs.append('<h2>'+line[3:]+'</h2>')
            continue
        num,title,note,url = line.split('|')
        label = escape(title)
        if url:
            label = f'<a href="{escape(url)}">{label}</a>'
        refs.append(f'<article class="ref" id="r{num}"><div dir="ltr"><b>[{num}]</b><span dir="auto">{label}</span></div><p>{note}</p>'+
                    (f'<small>{escape(url)}</small>' if url else '')+'</article>')
    return ''.join(refs)


def manuscript(file):
    text = file.read_text().strip()
    pieces=[]
    for segment in re.split(r'(^@@\w+\s*$)',text,flags=re.M):
        if not segment.strip():continue
        if segment.startswith('@@'):
            key = segment.strip()[2:]
            special = {'atlas': plates.atlas,'author':author,'sources':sources}
            html = special[key]() if key in special else workshop.replace(segment.strip())
            if '@@' in html: raise ValueError(key)
            pieces.append(re.sub(r"\[(\d+)\]", r'<a class="cite" href="#r\1">[\1]</a>', html) if key!="sources" else html)
        else:
            parsed=MD.render(segment)
            # Numeric citations refer to exactly one entry in the annotated bibliography.
            parsed=re.sub(r'\[(\d+)\]',r'<a class="cite" href="#r\1">[\1]</a>',parsed)
            pieces.append(parsed)
    soup = BeautifulSoup(''.join(pieces),'html.parser')
    for img in soup.select('p > img'):
        src=img['src']
        path=(file.parent/src).resolve()
        assert path.is_relative_to(BOOK/'images')
        fig=soup.new_tag('figure')
        caption=soup.new_tag('figcaption')
        caption.string=img['alt']
        if path.suffix=='.jpg':
            fig['class']='photo'
            caption.string += ' تصویر شبیه‌سازی‌شدهٔ آموزشی است.'
            img['src']='data:image/jpeg;base64,'+data(path)
            img.parent.replace_with(fig)
            fig.append(img)
        else:
            # Keep Persian labels as selectable text in the SVG, with the same embedded fonts.
            svg=BeautifulSoup(path.read_text(),'html.parser').svg
            svg['aria-label']=img['alt']
            img.parent.replace_with(fig)
            fig.append(svg)
        fig.append(caption)
    for t in soup.select('table'):
        if t.parent == soup:
            t.wrap(soup.new_tag('div',attrs={'class':'wrap'}))
        for cell in t.select('td,th'):
            if not cell.find(True) and re.fullmatch(r'[a-zA-Z0-9.,+ /()\-=%<>:]+',cell.text):
                cell.string.wrap(soup.new_tag('bdi',dir='ltr'))
    return [str(x) for x in soup.contents if isinstance(x,Tag)]


def book(out):
    files=sorted((BOOK/'chapitres').glob('[0-9][0-9]-*.md'))
    titles={'s'+f.name[:2]:f.read_text().splitlines()[0][2:] for f in files}
    ids = list(titles)
    menu = ['<h1>فهرست کتاب</h1>']
    for id_, title in titles.items():
        menu.append(f'<a class="toc" data-target="{id_}" href="#{id_}"><span>{title}</span><b>۰۰۰</b></a>')
    menu.append('<p class="small">شماره‌ها با احتساب جلد است. در نسخهٔ دیجیتال، هر عنوان به متن، شماره‌های داخل کروشه به شناسنامهٔ منبع و پیوند پایین هر صفحه به این فهرست بازمی‌گردد.</p>')
    sections=[]
    def part(key,blocks):
        html = ''.join(f'<div class="block" data-part="{key}-{n}">{b}</div>\n' for n,b in enumerate(blocks))
        sections.append(f'<section id="{key}">{html}</section>')
    for file,key in zip(files,ids,strict=True):
        part(key,manuscript(file))
        if key=='s00':part('contents',menu)
    css=fonts()+(HERE/'book.css').read_text()+'\n.block{display:flow-root}figure svg{width:100%;height:auto;display:block}svg{font-family:Vazir,Latin}\n'
    download='data:application/json;base64,'+data(workshop.SOURCE)
    layout=f'''<!doctype html><html lang="fa" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
    <title>{TITLE}</title><meta name="author" content="{AUTHOR}"><meta name="description" content="{SUBTITLE}"><style>{css}</style></head>
    <body><nav class="tools"><a href="#contents">فهرست</a><a href="#s15">کارگاه</a><a href="#chem-index">نمایهٔ مواد</a><a href="#s21">منابع</a><a href="{download}" download="atelier.json">دادهٔ فرمول‌ها</a></nav>
    <main><section class="sheet cover" data-page="1"><img alt="{TITLE}"></section></main><div id="measure">{''.join(sections)}</div></body></html>'''
    (out/'body.html').write_text(layout)
    (out/'cover.html').write_text(cover())
    (out/'chapters.json').write_text(json.dumps(dict(zip([str(x.relative_to(BOOK)) for x in files],titles.values())), ensure_ascii=False,indent=2))


def press(out):
    stats=json.loads((out/'layout.json').read_text())
    with pdf.open(out/'press.pdf') as doc:
        assert len(doc)==stats['pages'], (len(doc),stats['pages'])
        doc.set_toc(stats['bookmarks'],collapse=1)
        doc.set_metadata(dict(title=TITLE,subject=SUBTITLE,author=AUTHOR,keywords='فرمولاسیون، عطر، رایحه، ایمنی، IFRA',creator='داروبانک · ویرایش دوم',producer=stats['browser']))
        doc.set_language('fa')
        doc.set_pagemode('UseOutlines')
        doc.xref_set_key(doc.pdf_catalog(),'ViewerPreferences','<</Direction/R2L /DisplayDocTitle true>>')
        doc.save(out/f'{SLUG}.pdf',garbage=3,deflate=True)


if __name__=='__main__':
    folder=Path(sys.argv[1]).resolve()
    if folder==BOOK or BOOK in folder.parents:
        raise SystemExit('Use an isolated QA directory outside the book.')
    folder.mkdir(parents=True,exist_ok=True)
    book(folder)
    subprocess.run(['node',str(HERE/'layout.mjs'),str(folder)],check=True)
    press(folder)
