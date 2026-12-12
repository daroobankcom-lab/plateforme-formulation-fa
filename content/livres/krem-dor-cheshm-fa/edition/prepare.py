"""Generate a self-contained, unpaginated book in a *separate* QA directory.

From repo root after npm ci (Node 22), with Python 3.11, markdown-it-py 4,
beautifulsoup4 4 and pymupdf 2.2 installed:
  python content/livres/krem-dor-cheshm-fa/edition/prepare.py /tmp/edition
  node content/livres/krem-dor-cheshm-fa/edition/paginate.mjs /tmp/edition
  python content/livres/krem-dor-cheshm-fa/edition/check.py /tmp/edition
"""
from pathlib import Path
from html import escape
import base64
import json
import re
import sys
from bs4 import BeautifulSoup as Soup
from markdown_it import MarkdownIt

HERE = Path(__file__).resolve().parent
BOOK = HERE.parent
ROOT = BOOK.parents[2]
META = json.loads((BOOK / 'meta.json').read_text())
TITLE = META['titre']
SUBTITLE = 'از زیست‌شناسی پلک تا ارزیابی شواهد و طراحی هشت فرمول پوستی'


def workdir():
    if not __debug__:
        raise RuntimeError('Run with Python assertions enabled.')
    directory = Path(sys.argv[1]).resolve()
    if directory == BOOK or BOOK in directory.parents:
        raise ValueError('Use an independent workspace, not the published book.')
    directory.mkdir(exist_ok=True, parents=True)
    return directory


def sources():
    src = BOOK/'chapitres'
    # An older variant in a subdirectory is archival, not a chapter.
    paths = sorted(src.glob('[0-9][0-9]-*.md'))
    assert [int(p.name[:2]) for p in paths] == [*range(22), 99]
    return [paths[-1], *paths[:-1]]


def fa(n):
    return str(n).translate(str.maketrans('0123456789.', '۰۱۲۳۴۵۶۷۸۹٫'))


def data(p):
    kind = 'image/jpeg' if p.suffix == '.jpg' else 'font/woff2'
    return f'data:{kind};base64,' + base64.b64encode(p.read_bytes()).decode('ascii')


def fonts():
    license_text = (ROOT/'node_modules/@fontsource/vazirmatn/LICENSE').read_text().strip()
    styles = [f"/*!\n{license_text}\n*/"]
    for weight in (400,800):
        for p in (ROOT/'public/fonts'/f'vazirmatn-{weight}.woff2',
                  ROOT/'node_modules/@fontsource/vazirmatn/files'/f'vazirmatn-latin-{weight}-normal.woff2'):
            styles.append(f'@font-face{{font-family:Vazirmatn;font-weight:{weight};src:url({data(p)})}}')
    return '\n'.join(styles)


def section(i):
    if i == 99: return 'پدیدآورنده'
    if i == 0: return 'راهنمای مطالعه'
    if i <= 6: return 'بخش یکم  /  شناخت ناحیه و ایمنی'
    if i <= 10: return 'بخش دوم  /  شواهد و انتخاب مواد'
    if i <= 12: return 'بخش سوم  /  طراحی محصول'
    if i <= 15: return 'بخش چهارم  /  کارگاه و کنترل کیفیت'
    if i <= 18: return 'بخش پنجم  /  ارزیابی و انتخاب'
    return 'ابزارهای مرجع'


def block(s, kind=''):
    return f'<div class="block {kind}">{s}</div>\n'


def formattable(el):
    rows = el.find_all('tr')
    cols = list(rows[0].stripped_strings)
    n = len(cols)
    assert all(len(r.find_all(['td','th'])) == n for r in rows),cols
    recipe = 'INCI' in cols
    widths = [10,32,12,13,33] if recipe else [100/n]*n
    if not recipe and n>=3:
        # Distribute width using typical text length, not the longest single cell.
        weights = [sum(len(r.find_all(['td','th'])[i].text) for r in rows)**.52 for i in range(n)]
        widths = [100*(.65*w/sum(weights)+.35/n) for w in weights]
    for j,c in enumerate(rows[0].find_all('th')):
        c['scope'] = 'col'
        c['style'] = f'width:{widths[j]:.3f}%'
    if recipe:
        # Keep header information when the mobile layout stacks the cells.
        for row in rows[1:]:
            for title,cell in zip(cols,row.select('td'),strict=True):
                cell['data-label'] = title
    for c in el.select('td'):
        if re.fullmatch('[۰-۹٫٬٪/ ]+', c.text): c['class']='num'
        elif re.fullmatch('[A-Za-z0-9 ./,()+-]+', c.text): c['class']='latin'
    return block(el,'grid'+(' recipe' if recipe else ''))


def image(path, el, no):
    p = (path.parent/el['src']).resolve()
    assert BOOK in p.parents and p.exists()
    if p.suffix == '.svg':
        source=p.read_text().replace('<svg ', f'<svg id="img-{p.stem}" ',1)
        source=f'<div class="diagram">{source}</div>'
        tag='شکل'
    else:
        source=f'<img src="{data(p)}" alt="{escape(el["alt"])}">'
        tag='عکس'
    suffix=' تصویر شبیه‌سازی‌شدهٔ آموزشی است.' if tag=='عکس' else ''
    cap=f'<figcaption><b>{tag} {no}</b> ـ {escape(el["alt"])}{suffix}</figcaption>'
    return block(f'<figure>{source}{cap}</figure>','figure')


def chapter(path, links):
    ix=path.name[:2]
    md=path.read_text().strip()
    parsed=MarkdownIt('commonmark',{'html':False}).enable('table').render(md)
    nodes=[x for x in Soup(parsed,'html.parser').children if x.name]
    assert nodes and nodes[0].name == 'h1' and sum(n.name == 'h1' for n in nodes)==1, path
    title=nodes[0].text
    main_id='s'+ix
    parts=[]
    subsections=images=0
    while nodes:
        el=nodes.pop(0)
        if el.name=='h1':
            el['id']=main_id
            links.append((main_id,el.text,1))
            parts.append(block(f'<small>{section(int(ix))}</small>{el}','open'))
        elif el.name=='h3' and ix=='21':
            code=el.text.split(' ')[0]
            assert re.fullmatch('R[0-9]+',code)
            el['id']=code
            cite=nodes.pop(0)
            cite['class']='latin'
            cite['lang']='en'
            cite['dir']='ltr'
            note=nodes.pop(0)
            assert note.name==cite.name=='p'
            parts.append(block(f'{el}{cite}{note}','biblio'))
        elif el.name in ['h2','h3']:
            if el.name=='h2':
                subsections+=1
                el['id']=f'{main_id}-{subsections}'
                links.append((el['id'],el.text,2))
            parts.append(block(el,'heading'))
        elif el.name=='table': parts.append(formattable(el))
        elif el.img:
            if ix=='99':
                bio=nodes.pop(0)
                photo=ROOT/'public/images/auteur/dr-aria-moradkhani.jpg'
                assert (path.parent/el.img['src']).resolve()==photo
                parts.append(block(f'<img src="{data(photo)}" alt="{META["auteur"]}">{bio}','portrait'))
            else:
                images+=1
                parts.append(image(path,el.img,f'{fa(int(ix))}٫{fa(images)}'))
        else:
            if el.name=='blockquote' and re.search('فوری|هشدار|ایمنی|اورژانس',el.text):el['class']='warning'
            parts.append(block(el))
    # Plain bracketed source IDs in the manuscript become live cross-references.
    body=re.sub(r'\[(R\d{2})\]',r'<a href="#\1" class="cite">\1</a>',''.join(parts))
    return f'<section id="c{ix}" data-title="{escape(title)}" class="sheet">{body}</section>'


def make(files):
    links=[]
    author,*chapters=[chapter(p,links) for p in files]
    toc=block('<h1 id="toc">فهرست مطالب</h1>','heading')
    for target,label,depth in links:
        row=f'<a href="#{target}"><span>{escape(label)}</span><span class="folio">۰۰۰</span></a>'
        toc+=block(row,'entry major' if depth==1 else 'entry')
    s=f'''<!DOCTYPE html>
<html lang="fa" dir="rtl"><head><meta charset="utf-8">
<title>{TITLE}</title>
<meta name="description" content="{SUBTITLE}">
<meta name="author" content="{META['auteur']}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>{fonts()}\n{(HERE/'print.css').read_text()}</style></head>
<body><main>
<article class="sheet cover" id="cover"><img alt="{TITLE}" src="{data(BOOK/META['couverture'])}"></article>
<article class="sheet titlepage" id="title"><small>مجموعهٔ فرمولاسیون و بهداشت  /  کتاب چهاردهم</small>
<h1>{TITLE}</h1><h2>{SUBTITLE}</h2>
<div class="by"><strong>{META['auteur']}</strong><br>ویراست دوم، ۲۰۲۶<br>نسخهٔ فارسی</div>
<aside>این اثر برای آموزش مراقبت از پوست و طراحی حرفه‌ای محصول است، نه تشخیص و درمان بیماری. نمونه‌های کارگاهی اعتبارسنجی نشده‌اند. از تماس فرآوردهٔ پوستی با چشم بپرهیزید. درد چشم، تغییر دید، قرمزی شدید یا تورم ناگهانی نیازمند ارزیابی فوری پزشکی است.</aside>
<a href="#toc">فهرست مطالب</a></article>
{author}
<section class="sheet contents" id="directory" data-title="فهرست مطالب">{toc}</section>
{''.join(chapters)}
</main></body></html>'''
    (workdir()/'unpaged.html').write_text(s)


if __name__ == '__main__':
    make(sources())
