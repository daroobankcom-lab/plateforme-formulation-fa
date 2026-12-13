#!/usr/bin/env python3
"""Build the self-contained official edition; --candidate reproduces isolated QA evidence."""
from pathlib import Path
import argparse, base64, collections, hashlib, html, json, mimetypes, re, subprocess
from bs4 import BeautifulSoup, NavigableString
from markdown_it import MarkdownIt
import pymupdf as fitz

ROOT=Path(__file__).resolve().parents[1]
REPO=ROOT.parents[2]
QA=ROOT/'qa'
META=json.loads((ROOT/'meta.json').read_text(encoding='utf-8'))
SOURCES=json.loads((ROOT/'donnees/sources.json').read_text(encoding='utf-8'))
PERSIAN=str.maketrans('0123456789','۰۱۲۳۴۵۶۷۸۹')
LATIN=str.maketrans('۰۱۲۳۴۵۶۷۸۹','0123456789')
CANDIDATE=False
HTML=ROOT/'livre.html'
PDF=ROOT/'saboon-sard-sonati-fa.pdf'
REPORT=QA/'publication-build-report.json'


def configure(candidate=False):
    global CANDIDATE,HTML,PDF,REPORT
    CANDIDATE=candidate
    HTML=QA/'candidate.html' if candidate else ROOT/'livre.html'
    PDF=QA/'candidate.pdf' if candidate else ROOT/'saboon-sard-sonati-fa.pdf'
    REPORT=QA/('build-report.json' if candidate else 'publication-build-report.json')


def fa(value): return str(value).translate(PERSIAN)
def data(path):
    path=Path(path); mime=mimetypes.guess_type(path.name)[0] or 'application/octet-stream'
    return f'data:{mime};base64,'+base64.b64encode(path.read_bytes()).decode()

def source_title(relative):
    text=(ROOT/relative).read_text(encoding='utf-8')
    match=re.search(r'^#\s+(.+)$',text,re.M)
    if not match: raise ValueError(f'Missing H1: {relative}')
    return match.group(1).strip()


def citations(soup):
    for strong in soup.select('.bibliography strong'):
        m=re.fullmatch(r'\[(R\d{2})\]',strong.get_text(strip=True))
        if m: strong['id']='ref-'+m.group(1)
    defined={x['id'] for x in soup.select('.bibliography strong[id]')}
    if defined!={f'ref-R{i:02}' for i in range(1,42)}:
        raise ValueError(f'Bibliography mismatch: {defined ^ {f"ref-R{i:02}" for i in range(1,42)}}')
    for node in list(soup.find_all(string=re.compile(r'\[R\d{2}\]'))):
        if node.find_parent(['a','code','pre']) or node.find_parent('strong',id=True): continue
        parts=re.split(r'(\[R\d{2}\])',str(node)); frag=soup.new_tag('span')
        for part in parts:
            m=re.fullmatch(r'\[(R\d{2})\]',part)
            if m:
                link=soup.new_tag('a',href='#ref-'+m.group(1),**{'class':'citation'}); link.string=part; frag.append(link)
            elif part: frag.append(NavigableString(part))
        node.replace_with(*frag.contents)


def chapter_html(relative,index):
    md=(ROOT/relative).read_text(encoding='utf-8')
    parsed=BeautifulSoup(MarkdownIt('commonmark').enable('table').render(md),'html.parser')
    title=parsed.find('h1'); title['id']=f'chapter-title-{index:02}'
    for h in parsed.find_all(['h2','h3']):
        if not h.get('id'): h['id']=f'section-{index:02}-{len(parsed.find_all(id=True))}'
        if h.name=='h2' and re.search(r'خلاصه و (?:منابع فصل|مسیر مطالعه)',h.get_text()): h['class']=h.get('class',[])+['summary-heading']
        if h.name=='h2' and re.search(r'F[1-8]\s+—',h.get_text()):
            formula=re.search(r'F([1-8])\s+—',h.get_text()).group(1)
            marker=parsed.new_tag('span',**{'class':'pdf-marker formula-marker','dir':'ltr','aria-hidden':'true'})
            marker.string=f'SABOONFORMULA{int(formula):02}'; h.insert(0,marker)
            h['class']=h.get('class',[])+['formula-heading']
    for img in list(parsed.find_all('img')):
        src=img.get('src',''); path=(ROOT/'chapitres'/src).resolve()
        if not path.is_file(): raise FileNotFoundError(path)
        if not (path.is_relative_to(ROOT) or path.is_relative_to(REPO/'public/images/auteur')): raise ValueError(path)
        img['src']=data(path); img['loading']='eager'; img['decoding']='sync'
        if '/photos/' in src: img['class']=img.get('class',[])+['photo']
        elif '/auteur/' in src: img['class']=img.get('class',[])+['author-photo']
        else: img['class']=img.get('class',[])+['diagram']
        parent=img.parent
        if parent and parent.name=='p' and len(parent.contents)==1:
            figure=parsed.new_tag('figure'); caption=parsed.new_tag('figcaption'); caption.string=img.get('alt','')
            parent.replace_with(figure); figure.append(img); figure.append(caption)
    for table in parsed.find_all('table'):
        wrapper=parsed.new_tag('div',**{'class':'table-wrap'}); table.replace_with(wrapper); wrapper.append(table)
    return str(parsed)


def css():
    regular=data(REPO/'public/fonts/vazirmatn-400.woff2'); bold=data(REPO/'public/fonts/vazirmatn-800.woff2')
    return f'''@font-face{{font-family:Vazirmatn;src:url({regular}) format('woff2');font-weight:400;font-style:normal}}@font-face{{font-family:Vazirmatn;src:url({bold}) format('woff2');font-weight:700 900;font-style:normal}}
:root{{--ink:#173c34;--teal:#27685a;--gold:#b58e49;--paper:#fffefa;--line:#cbd7d0;--muted:#52645b;--red:#8e3e34}}
*{{box-sizing:border-box}}html{{scroll-behavior:smooth}}body{{margin:0;background:#e4ebe6;color:#20372f;font-family:Vazirmatn,Tahoma,Arial,sans-serif;font-size:18px;line-height:1.9;text-rendering:optimizeLegibility}}
a{{color:#205f52;text-decoration-thickness:1px;text-underline-offset:3px}}.screen-tools{{position:sticky;top:0;z-index:20;display:flex;gap:16px;align-items:center;justify-content:space-between;padding:10px 22px;background:#173c34;color:#fff;font-size:13px}}.screen-tools a{{color:#fff;text-decoration:none}}.screen-tools button{{font:inherit;color:#173c34;background:#f7f3e9;border:0;border-radius:6px;padding:6px 16px;cursor:pointer}}
.cover{{width:min(840px,100%);margin:30px auto;background:#173c34;color:#fff;box-shadow:0 12px 42px #173c3430;overflow:hidden}}.cover img{{display:block;width:100%;aspect-ratio:1;object-fit:cover}}.cover-band{{padding:28px 36px 34px;text-align:center;border-top:6px solid var(--gold)}}.cover-band h1{{font-size:31px;line-height:1.6;margin:0 0 12px}}.cover-band p{{margin:0;font-size:17px;color:#eee5d4}}
.paper{{width:min(980px,100%);margin:30px auto;padding:58px 66px 70px;background:var(--paper);box-shadow:0 8px 32px #173c3418}}.title-page{{min-height:760px;display:flex;flex-direction:column;justify-content:center;border-top:8px solid var(--gold);border-bottom:1px solid var(--line);padding:36px 6px}}.eyebrow{{font-size:14px;color:var(--teal);font-weight:800}}.title-page h1{{font-size:39px;line-height:1.55;color:var(--ink);margin:28px 0 18px}}.title-page .subtitle{{font-size:19px;line-height:2;color:#42564e;margin:0 0 34px}}.byline{{font-size:20px;font-weight:800;color:var(--ink);border-right:4px solid var(--gold);padding-right:18px}}.byline small{{display:block;font-size:14px;font-weight:400;color:var(--muted)}}.safety-notice{{margin-top:40px;padding:20px 24px;border:1px solid #d8a89f;border-right:6px solid var(--red);border-radius:8px;background:#faeeea;color:#6f302a;font-size:15px}}.safety-notice strong{{display:block;font-size:18px;margin-bottom:6px}}.edition-note{{margin-top:22px;font-size:13px;color:var(--muted)}}
.toc h1{{font-size:30px;color:var(--ink);border-bottom:3px solid var(--gold);padding-bottom:14px;margin:0 0 24px}}.toc ol{{list-style:none;padding:0;margin:0}}.toc li{{margin:0;border-bottom:1px dotted #bdc9c2}}.toc a{{display:flex;align-items:baseline;gap:10px;padding:9px 2px;color:var(--ink);text-decoration:none;line-height:1.55;font-size:14px}}.toc-title{{flex:1}}.toc-page{{direction:rtl;min-width:42px;text-align:left;font-variant-numeric:tabular-nums;color:var(--teal);font-weight:800}}.toc-note{{font-size:12px;color:var(--muted);margin-top:18px}}
.chapter{{position:relative;margin-top:52px}}.chapter>h1{{font-size:29px;line-height:1.6;color:var(--ink);margin:0 0 28px;padding:17px 20px 18px;border-right:7px solid var(--gold);background:#e8f0eb;border-radius:6px}}.chapter h2{{font-size:21px;line-height:1.75;color:var(--ink);margin:34px 0 13px;padding-bottom:6px;border-bottom:1px solid var(--line)}}.chapter h3{{font-size:18px;color:var(--teal);margin:26px 0 10px}}.chapter p{{margin:0 0 15px;text-align:justify}}.chapter ul,.chapter ol{{padding-right:26px;padding-left:8px;margin:8px 0 18px}}.chapter li{{margin:4px 0}}.chapter strong{{color:#152f29}}.chapter a.citation{{font-size:.75em;font-weight:800;text-decoration:none;white-space:nowrap;color:var(--teal)}}
.table-wrap{{margin:18px 0 24px;overflow-x:auto}}table{{width:100%;border-collapse:collapse;font-size:13px;line-height:1.7;background:#fff}}thead{{display:table-header-group}}th{{background:var(--ink);color:#fff;font-weight:800;text-align:right;padding:9px 10px;border:1px solid #45635b}}td{{padding:8px 10px;border:1px solid var(--line);vertical-align:top;overflow-wrap:anywhere}}tbody tr:nth-child(even){{background:#f5f7f3}}tr{{break-inside:avoid}}td code{{white-space:normal}}
figure{{margin:26px 0 30px;padding:12px;background:#fff;border:1px solid var(--line);border-radius:9px;break-inside:avoid}}figure img{{display:block;width:100%;height:auto;margin:0 auto;border-radius:4px}}figure img.photo{{aspect-ratio:16/9;object-fit:cover}}figure img.author-photo{{width:210px;max-width:58%;aspect-ratio:4/5;object-fit:cover;border-radius:8px}}figcaption{{font-size:12px;line-height:1.8;color:var(--muted);margin-top:10px;padding:0 5px;text-align:right}}
pre{{direction:ltr;text-align:left;unicode-bidi:embed;white-space:pre-wrap;overflow-wrap:anywhere;background:#152f29;color:#f4f3e9;padding:18px 20px;border-radius:7px;font:13px/1.75 ui-monospace,Consolas,monospace;margin:18px 0 22px}}code{{direction:ltr;unicode-bidi:embed;font-family:ui-monospace,Consolas,monospace;font-size:.9em}}p code,li code,td code{{background:#edf1ec;color:#173c34;padding:1px 4px;border-radius:3px}}pre code{{background:none;color:inherit;padding:0}}blockquote{{margin:20px 0;padding:14px 20px;border-right:5px solid var(--gold);background:#f5f2e9;color:#344b42}}blockquote p:last-child{{margin-bottom:0}}hr{{border:0;border-top:1px solid var(--line);margin:32px 0}}.book-end{{margin-top:50px;padding-top:22px;border-top:2px solid var(--gold);font-size:13px;color:var(--muted)}}.pdf-marker{{display:none}}
@page{{size:A4;margin:18mm 19mm 22mm 19mm}}@page cover{{size:A4;margin:0}}
@media print{{html,body{{background:#fff!important}}body{{font-size:16.5pt;line-height:2.15;color:#20372f;-webkit-print-color-adjust:exact;print-color-adjust:exact}}.screen-tools,.book-end{{display:none!important}}.paper{{width:auto;max-width:none;margin:0;padding:0;background:#fff;box-shadow:none}}.cover{{page:cover;width:210mm;height:297mm;margin:0;box-shadow:none;break-after:page}}.cover img{{width:210mm;height:210mm;aspect-ratio:auto}}.cover-band{{height:87mm;padding:10mm 12mm 8mm;border-top:2mm solid var(--gold)}}.cover-band h1{{font-size:25pt;margin:0 0 5mm}}.cover-band p{{font-size:13pt}}.pdf-body .cover{{display:none!important}}.title-page{{height:247mm;min-height:0;break-after:page;padding:12mm 3mm 8mm}}.title-page h1{{font-size:29pt;margin:12mm 0 6mm}}.title-page .subtitle{{font-size:15pt;line-height:1.9}}.byline{{font-size:16pt}}.byline small{{font-size:11pt}}.safety-notice{{font-size:11pt;margin-top:10mm;padding:5mm}}.safety-notice strong{{font-size:13pt}}.edition-note{{font-size:9pt}}.toc{{break-after:page}}.toc h1{{font-size:23pt;margin-bottom:7mm}}.toc a{{font-size:10.5pt;padding:1.8mm 1px;line-height:1.5}}.toc-note{{display:none}}.chapter{{break-before:page;margin:0}}.chapter>h1{{font-size:23pt;margin:0 0 8mm;padding:4mm 5mm}}.chapter h2{{font-size:17pt;margin:8mm 0 4mm;break-after:avoid}}.chapter h3{{font-size:14pt;break-after:avoid}}.chapter p{{font-size:16.5pt;margin:0 0 4mm;orphans:3;widows:3}}.chapter ul,.chapter ol{{margin:2mm 0 4mm}}.chapter li{{orphans:2;widows:2}}.table-wrap{{overflow:visible;margin:4mm 0 5mm}}table{{font-size:10.5pt;line-height:1.65}}th,td{{padding:2.2mm 2.4mm}}figure{{margin:5mm 0 6mm;padding:3mm;break-inside:avoid}}figcaption{{font-size:9pt;line-height:1.7;margin-top:2mm}}figure img.author-photo{{width:55mm;max-width:58%}}pre{{font-size:10pt;line-height:1.7;padding:4mm;margin:4mm 0;break-inside:avoid}}blockquote{{break-inside:avoid}}.pdf-marker{{display:block;position:absolute;top:0;right:0;direction:ltr;text-align:left;white-space:nowrap;font-size:3px;line-height:3px;color:#fff}}.formula-heading{{break-before:page}}.formula-marker{{position:static;display:inline;font-size:3px;line-height:3px}}.summary-heading{{margin-top:4mm!important;margin-bottom:2.5mm!important;font-size:15pt!important}}.summary-heading+p{{font-size:15pt!important;line-height:1.9!important;orphans:2;widows:2}}.author p{{font-size:15pt;line-height:1.85;margin-bottom:3mm}}.author h2{{font-size:15pt;margin:5mm 0 2.5mm}}.author figure{{margin:3mm 0 4mm}}.author figure img.author-photo{{width:45mm}}.preface p{{font-size:15pt;line-height:1.8;margin-bottom:3mm}}.preface h2{{margin:4mm 0 2mm}}.bibliography p{{font-size:12pt;line-height:1.75}}.bibliography a[href^="http"]{{overflow-wrap:anywhere;word-break:break-word}}.bibliography strong{{font-size:12.5pt}}a{{color:inherit;text-decoration:none}}.chapter a.citation{{color:var(--teal)}}}}
'''


def cover_html():
    return f'''<section class="cover" id="cover" aria-label="جلد کتاب"><img src="{data(ROOT/META['couverture'])}" alt="جلد صابون سرد و صابون سنتی"><div class="cover-band"><h1>{html.escape(META['titre'])}</h1><p>دکتر آریا مرادخانی · مجموعهٔ فرمولاسیون و بهداشت</p></div></section>'''


def build_html(page_map=None):
    page_map=page_map or {}; chapters=[]; toc=[]
    for index,relative in enumerate(META['chapitres']):
        title=source_title(relative); ident=f'chapitre-{index:02}'; extra=' bibliography' if relative.endswith('17-manabe.md') else (' front-matter author' if index==0 else (' front-matter preface' if index==1 else ''))
        marker=f'<span class="pdf-marker" dir="ltr" aria-hidden="true">SABOONCHAPTER{index:02}</span>'
        chapters.append(f'<section class="chapter{extra}" id="{ident}" data-source="{html.escape(relative)}">{marker}{chapter_html(relative,index)}</section>')
        number=page_map.get(f'{index:02}','···'); number=fa(number) if isinstance(number,int) else number
        toc.append(f'<li><a href="#{ident}"><span class="toc-title">{html.escape(title)}</span><span class="toc-page" data-page-for="{index:02}">{number}</span></a></li>')
    edition_line='فایل نامزد برای بازبینی؛ PDF مشتری تغییر نکرده است.' if CANDIDATE else 'فایل رسمی برای دانلود؛ فرمول‌ها صرفاً آموزشی‌اند.'
    toc_line='شماره‌ها مطابق صفحات PDF نامزدند' if CANDIDATE else 'شماره‌ها مطابق صفحات PDF رسمی‌اند'
    description='نسخهٔ علمی نامزد؛ هشت فرمول آموزشی ساخته و آزمون نشده‌اند.' if CANDIDATE else 'نسخهٔ علمی رسمی؛ هشت فرمول آموزشی ساخته و آزمون نشده‌اند.'
    footer='پایان نسخهٔ نامزد' if CANDIDATE else 'پایان نسخهٔ رسمی'
    title=f'''<section class="title-page" id="titre"><div class="eyebrow">مجموعهٔ فرمولاسیون و بهداشت · بازبینی علمی ۲۰۲۶</div><h1>{html.escape(META['titre'])}</h1><p class="subtitle">{html.escape(META['sousTitre'])}</p><div class="byline">دکتر آریا مرادخانی<small>PharmD دانشگاه تهران، متخصص فرمولاسیون محصولات آرایشی و مراقبت شخصی</small></div><div class="safety-notice"><strong>مرز آموزشی و ایمنی</strong>هشت فرمول آموزشی ساخته نشده‌اند، آزمون نشده‌اند و برای مصرف یا فروش تأیید نشده‌اند. کار با NaOH و KOH نیازمند SDS، PPE، تهویه و آب‌کشی اضطراری است. pH به‌تنهایی جای قلیای آزاد نیست.</div><div class="edition-note">نسخهٔ علمی ۱۲ دسامبر ۲۰۲۶ · ۱۵ فصل اصلی و سه پیوست · ۱۶ نقشهٔ علمی · ۶ عکس شبیه‌سازی‌شدهٔ آموزشی<br>{edition_line}</div></section>'''
    toc_html='<nav class="toc" id="sommaire" aria-label="فهرست مطالب"><h1>فهرست مطالب</h1><ol>'+''.join(toc)+'</ol><p class="toc-note">'+toc_line+'؛ عنوان‌ها و ارجاع‌های [R…] قابل کلیک‌اند. دربارهٔ نویسنده پس از جلد، عنوان و فهرست آمده است.</p></nav>'
    source=f'<!doctype html><html lang="fa" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(META["titre"])}</title><meta name="author" content="{html.escape(META["auteur"])}"><meta name="description" content="{description}"><style>{css()}</style></head><body><div class="screen-tools"><a href="#sommaire">فهرست مطالب</a><span>نسخهٔ خودکفا · تصاویر و فونت داخلی</span><button type="button" onclick="window.print()">چاپ / PDF</button></div>{cover_html()}<main class="paper">{title}{toc_html}{"".join(chapters)}<footer class="book-end">{footer} · saboon-sard-sonati-fa · ۲۰۲۶-۱۲-۱۲</footer></main></body></html>'
    soup=BeautifulSoup(source,'html.parser'); citations(soup)
    for link in soup.select('a[href^="http"]'):
        link['target']='_blank'; link['rel']='noopener noreferrer'
    HTML.write_text('<!doctype html>'+str(soup),encoding='utf-8')
    return soup


def extract_map(path):
    doc=fitz.open(path); chapters={}; formulas={}
    for index,page in enumerate(doc):
        text=page.get_text('text')
        for marker in re.findall(r'SABOONCHAPTER(\d{2})',text):
            if marker in chapters: raise ValueError(f'Duplicate chapter marker {marker}')
            chapters[marker]=index+2
        for marker in re.findall(r'SABOONFORMULA(\d{2})',text):
            if marker in formulas: raise ValueError(f'Duplicate formula marker {marker}')
            formulas[marker]=index+2
    if set(chapters)!={f'{i:02}' for i in range(len(META['chapitres']))}: raise ValueError(f'Chapter markers: {chapters}')
    if set(formulas)!={f'{i:02}' for i in range(1,9)}: raise ValueError(f'Formula markers: {formulas}')
    return chapters,formulas


def render(body,cover):
    browser_report=QA/('browser-report.json' if CANDIDATE else 'publication-browser-report.json')
    subprocess.run(['node',str(QA/'render.mjs'),str(HTML),str(body),str(cover),str(browser_report)],cwd=REPO,check=True)


def merge(cover,body,chapters,formulas):
    cover_doc=fitz.open(cover); body_doc=fitz.open(body); output=fitz.open(); output.insert_pdf(cover_doc,links=False); output.insert_pdf(body_doc,links=False)
    if len(cover_doc)!=1: raise ValueError('Cover must be one page')
    link_counts=collections.Counter(); bad=[]
    for i,page in enumerate(body_doc):
        for link in page.get_links():
            kind=link.get('kind'); dest=link.copy(); dest.pop('id',None); dest.pop('xref',None)
            if kind in (fitz.LINK_GOTO,fitz.LINK_NAMED):
                target=link.get('page',-1)
                if not 0<=target<len(body_doc): bad.append({'page':i+2,'link':link}); continue
                dest['kind']=fitz.LINK_GOTO; dest['page']=target+1
            elif kind==fitz.LINK_URI: pass
            else: continue
            output[i+1].insert_link(dest); link_counts[kind]+=1
    if bad: raise ValueError(f'Bad internal links: {bad[:5]}')
    font=(REPO/'public/fonts/vazirmatn-400.ttf').read_bytes(); fm=fitz.Font(fontbuffer=font)
    for i,page in enumerate(output):
        if i==0: continue
        label=fa(i+1); width=fm.text_length(label,fontsize=8.5)
        page.insert_font(fontname='VazirFooter',fontbuffer=font); page.insert_text(((page.rect.width-width)/2,page.rect.height-15),label,fontname='VazirFooter',fontsize=8.5,color=(0.24,0.34,0.30))
    toc=[[1,META['titre'],1]]
    for i,relative in enumerate(META['chapitres']): toc.append([1,source_title(relative),chapters[f'{i:02}']])
    for i in range(1,9):
        title=re.search(r'^## ۱۳–'+fa(i)+r' (.+)$',(ROOT/'chapitres/13-kargah-panj-formool-saboon.md').read_text(),re.M).group(1)
        toc.append([2,title,formulas[f'{i:02}']])
    # Place formula bookmarks immediately after chapter 13, rather than after appendices.
    chapter_index=next(i for i,p in enumerate(META['chapitres']) if p.endswith('13-kargah-panj-formool-saboon.md'))
    toc[chapter_index+2:chapter_index+2]=toc[-8:]; del toc[-8:]
    subject='نسخهٔ نامزد علمی؛ هشت فرمول آموزشی ساخته نشده، آزمون نشده و برای مصرف یا فروش تأیید نشده‌اند.' if CANDIDATE else 'نسخهٔ رسمی علمی؛ هشت فرمول آموزشی ساخته نشده، آزمون نشده و برای مصرف یا فروش تأیید نشده‌اند.'
    creator='isolated saboon-sard-sonati-fa candidate pipeline' if CANDIDATE else 'saboon-sard-sonati-fa official edition pipeline'
    output.set_toc(toc,collapse=0); output.set_metadata({'title':META['titre'],'author':META['auteur'],'subject':subject,'keywords':'صابون سرد، SAP، NaOH، KOH، ایمنی، کنترل کیفیت، آموزش فارسی','creator':creator,'producer':'Chromium + PyMuPDF'}); output.set_language('fa'); output.set_pagemode('UseOutlines')
    output.save(PDF,garbage=4,deflate=True); output.close(); cover_doc.close(); body_doc.close(); return dict(link_counts)


def compare_candidate(doc):
    candidate=fitz.open(QA/'candidate.pdf'); text=[]; images=[]; links=[]; placements=0
    def image_hashes(document,page):
        return [hashlib.sha256(document.extract_image(item[0])['image']).hexdigest() for item in page.get_images(full=True)]
    def link_data(page):
        return sorted([(link.get('kind'),link.get('page'),link.get('uri'),tuple(round(value,2) for value in link.get('from',()))) for link in page.get_links()],key=str)
    for index,(old,new) in enumerate(zip(candidate,doc),1):
        old_text=old.get_text(); new_text=new.get_text()
        if index==2:
            old_text='\n'.join(line for line in old_text.splitlines() if 'فایل نامزد' not in line)
            new_text='\n'.join(line for line in new_text.splitlines() if 'فایل رسمی' not in line)
        if old_text!=new_text: text.append(index)
        old_images=image_hashes(candidate,old); new_images=image_hashes(doc,new); placements+=len(new_images)
        if old_images!=new_images: images.append(index)
        if link_data(old)!=link_data(new): links.append(index)
    old_html=(QA/'candidate.html').read_text(encoding='utf-8'); new_html=HTML.read_text(encoding='utf-8')
    for old,new in {'فایل نامزد برای بازبینی؛ PDF مشتری تغییر نکرده است.':'فایل رسمی برای دانلود؛ فرمول‌ها صرفاً آموزشی‌اند.','شماره‌ها مطابق صفحات PDF نامزدند':'شماره‌ها مطابق صفحات PDF رسمی‌اند','نسخهٔ علمی نامزد؛ هشت فرمول آموزشی ساخته و آزمون نشده‌اند.':'نسخهٔ علمی رسمی؛ هشت فرمول آموزشی ساخته و آزمون نشده‌اند.','پایان نسخهٔ نامزد':'پایان نسخهٔ رسمی'}.items(): old_html=old_html.replace(old,new)
    result={'pagesEqual':len(candidate)==len(doc),'textDifferencesAfterPublicationLabels':text,'imageDifferences':images,'linkDifferences':links,'bookmarksEqual':candidate.get_toc()==doc.get_toc(),'htmlIdenticalAfterFourPublicationLabels':old_html==new_html,'imagePlacements':placements}
    candidate.close(); return result


def qa(chapters,formulas,links,prepare=False):
    doc=fitz.open(PDF); sizes=collections.Counter((round(p.rect.width,2),round(p.rect.height,2)) for p in doc); pages=len(doc); checks=[]; comparison=None
    def check(name,ok,detail=None): checks.append({'name':name,'pass':bool(ok),'detail':detail})
    check('All pages are A4',all(abs(w-595.28)<.8 and abs(h-841.89)<.8 for w,h in sizes),{str(k):v for k,v in sizes.items()})
    check('At least 250 real A4 pages',pages>=250,pages); check('Target 300–350 pages',300<=pages<=350,pages); check('Exact 302-page edition',pages==302,pages)
    check('Cover is page 1',len(doc[0].get_images(full=True))>=1 and 'SABOONCHAPTER' not in doc[0].get_text(),{'images':len(doc[0].get_images(full=True))})
    footer=[]; blank=[]; outside=[]; density=[]
    for i,p in enumerate(doc):
        text=p.get_text('text'); clean=re.sub(r'SABOON(?:CHAPTER|FORMULA)\d{2}','',text); clean=clean.replace(fa(i+1),''); density.append({'page':i+1,'chars':len(re.sub(r'\s+','',clean))})
        if i>0:
            actual=p.get_text('text',clip=fitz.Rect(0,p.rect.height-45,p.rect.width,p.rect.height)).strip()
            if actual!=fa(i+1): footer.append({'page':i+1,'actual':actual,'expected':fa(i+1)})
        if i>0 and len(re.sub(r'\s+','',clean))<35 and not p.get_images(full=True): blank.append(i+1)
        for block in p.get_text('dict').get('blocks',[]):
            if block.get('type')!=0: continue
            for line in block.get('lines',[]):
                for span in line.get('spans',[]):
                    x0,y0,x1,y1=span['bbox']
                    if x0<-.75 or y0<-.75 or x1>p.rect.width+.75 or y1>p.rect.height+.75: outside.append({'page':i+1,'text':span.get('text','')[:80]})
    check('Persian footer on every non-cover page',not footer,footer[:15]); check('No unexpected blank pages',not blank,blank); check('No text outside MediaBox',not outside,outside[:15])
    check('All chapter markers and formulas found',len(chapters)==20 and len(formulas)==8,{'chapters':chapters,'formulas':formulas})
    toc=doc.get_toc(); check('Chapter and formula bookmarks',len(toc)==29,{'count':len(toc),'first':toc[:4],'last':toc[-3:]})
    internal=sum(1 for p in doc for l in p.get_links() if l.get('kind')==fitz.LINK_GOTO); external=sum(1 for p in doc for l in p.get_links() if l.get('kind')==fitz.LINK_URI)
    check('Internal citations and TOC links',internal>100,internal); check('External source links',external>=35,external)
    check('PDF metadata and language',doc.metadata.get('title')==META['titre'] and doc.metadata.get('author')==META['auteur'] and doc.xref_get_key(doc.pdf_catalog(),'Lang')[1]=='fa' and 'آزمون نشده' in doc.metadata.get('subject',''),doc.metadata)
    official_pdf_hash=hashlib.sha256((ROOT/'saboon-sard-sonati-fa.pdf').read_bytes()).hexdigest()
    official_html_hash=hashlib.sha256((ROOT/'livre.html').read_bytes()).hexdigest()
    candidate_pdf_hash=hashlib.sha256((QA/'candidate.pdf').read_bytes()).hexdigest()
    candidate_html_hash=hashlib.sha256((QA/'candidate.html').read_bytes()).hexdigest()
    if prepare:
        check('Publication hashes captured for metadata synchronization',bool(official_pdf_hash and official_html_hash),{'pdf':official_pdf_hash,'html':official_html_hash})
    else:
        check('Official PDF matches published metadata',official_pdf_hash==META.get('published',{}).get('sha256',''),official_pdf_hash)
        check('Official HTML matches published metadata',official_html_hash==META.get('published',{}).get('htmlSha256',''),official_html_hash)
    check('Historical candidate evidence unchanged',candidate_pdf_hash==META['candidate']['sha256'] and candidate_html_hash==META['candidate']['htmlSha256'],{'pdf':candidate_pdf_hash,'html':candidate_html_hash})
    if not CANDIDATE:
        soup=BeautifulSoup(HTML.read_text(encoding='utf-8'),'html.parser')
        check('Official edition labels and educational safety',soup.select_one('.edition-note').get_text().find('فایل رسمی')>=0 and 'نامزد' not in soup.select_one('.edition-note').get_text() and 'نامزد' not in doc.metadata.get('subject','') and 'رسمی' in doc.metadata.get('subject','') and 'مصرف یا فروش' in soup.select_one('.safety-notice').get_text(),{'html':soup.select_one('.edition-note').get_text(),'pdf':doc.metadata.get('subject')})
        comparison=compare_candidate(doc)
        check('Scientific content, images, links and bookmarks identical to historical candidate except publication labels',comparison['pagesEqual'] and not comparison['textDifferencesAfterPublicationLabels'] and not comparison['imageDifferences'] and not comparison['linkDifferences'] and comparison['bookmarksEqual'] and comparison['htmlIdenticalAfterFourPublicationLabels'],comparison)
    texts=[(ROOT/relative).read_text(encoding='utf-8') for relative in META['chapitres']]
    stats={'words':sum(len(re.findall(r'\S+',text)) for text in texts),'tables':sum(len(re.findall(r'^\|\s*:?-{2,}',text,re.M)) for text in texts)}
    if not CANDIDATE:
        check('Published metadata matches measured page/word/table counts',META['stats']['pagesReelles']==pages and META['stats']['pagesReellesPdf']==pages and META['published']['pages']==pages and META['stats']['mots']==stats['words'] and META['stats']['tableaux']==stats['tables'],{'pages':pages,**stats})
    else:
        check('Candidate metadata matches measured page/word/table counts',META['stats']['candidatePages']==pages and META['stats']['mots']==stats['words'] and META['stats']['tableaux']==stats['tables'],{'pages':pages,**stats})
    report={'status':'pass' if all(x['pass'] for x in checks) else 'review','edition':'candidate' if CANDIDATE else 'official','pages':pages,'sizes':{str(k):v for k,v in sizes.items()},'chapters':chapters,'formulas':formulas,'checks':checks,'links':links,'density':density,'candidate_sha256':candidate_pdf_hash,'candidate_html_sha256':candidate_html_hash,'official_sha256':official_pdf_hash,'official_html_sha256':official_html_hash,'artifact_sha256':hashlib.sha256(PDF.read_bytes()).hexdigest(),'artifact_html_sha256':hashlib.sha256(HTML.read_bytes()).hexdigest(),'candidate_content_comparison':comparison,'stats':stats}
    REPORT.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    previews=QA/'previews'; previews.mkdir(exist_ok=True)
    selected={1,2,3,4,5,chapters['00'],chapters['01'],chapters['02'],chapters['13'],formulas['01'],formulas['08'],chapters['17'],pages}
    for n in sorted(selected):
        if 1<=n<=pages: doc[n-1].get_pixmap(matrix=fitz.Matrix(.65,.65),alpha=False).save(previews/f'page-{n:03}.png')
    print(json.dumps({k:v for k,v in report.items() if k!='density'},ensure_ascii=False,indent=2)); return report


def main():
    parser=argparse.ArgumentParser(); parser.add_argument('--official',action='store_true',help='official paths (default)'); parser.add_argument('--candidate',action='store_true',help='historical isolated QA paths'); parser.add_argument('--html-only',action='store_true'); parser.add_argument('--qa-only',action='store_true'); parser.add_argument('--prepare',action='store_true',help='initial publication: capture hashes before synchronizing metadata'); args=parser.parse_args()
    if args.official and args.candidate: parser.error('--official and --candidate are mutually exclusive')
    if args.prepare and (args.candidate or args.qa_only): parser.error('--prepare is only for an initial official build')
    configure(args.candidate)
    if args.qa_only:
        report=json.loads(REPORT.read_text()); result=qa(report['chapters'],report['formulas'],report['links']);
        if not all(check['pass'] for check in result['checks']): raise SystemExit(2)
        return
    build_html()
    if args.html_only: print(HTML); return
    tmp=QA/'tmp'; tmp.mkdir(exist_ok=True); body=tmp/'body.pdf'; cover=tmp/'cover.pdf'; previous=None
    for i in range(1,6):
        render(body,cover); chapters,formulas=extract_map(body); print(f'Pagination pass {i}: {len(fitz.open(body))} body pages; {chapters}',flush=True)
        build_html(chapters)
        if previous==(chapters,formulas): break
        previous=(chapters,formulas)
    else: raise RuntimeError('TOC pagination did not stabilize')
    render(body,cover); verified=extract_map(body)
    if verified!=(chapters,formulas): raise RuntimeError('Final pagination differs from serialized TOC')
    links=merge(cover,body,chapters,formulas); report=qa(chapters,formulas,links,args.prepare)
    if not all(check['pass'] for check in report['checks']): raise SystemExit(2)

if __name__=='__main__': main()
