"""Render this volume only. Python 3, markdown-it-py and lxml. No writes to the customer PDF.
Run without arguments before printing; repeat with a JSON map of PDF page numbers.
"""
import json
import re
import sys
from html import escape
from pathlib import Path

from lxml.html import Element, fromstring, tostring
from markdown_it import MarkdownIt

HERE = Path(__file__).resolve().parent
BOOK = HERE.parent
TITLE = 'مراقبت پوستی پس از درمان‌های زیبایی'
SUBTITLE = 'شناخت سد پوستی، نشانه‌های هشدار و بازگشت مرحله‌ای به مراقبت روزانه'
AUTHOR = 'دکتر آریا مرادخانی'
MARKDOWN = MarkdownIt('commonmark').enable('table').disable('html_block').disable('html_inline')
FA = '۰۱۲۳۴۵۶۷۸۹'
CITATION = re.compile(r'\[([۰-۹]+(?:، [۰-۹]+)*)\]')


def fa(value):
    return str(value).translate(str.maketrans('0123456789', FA))


def cite(match):
    links = [f'<a href="#r{int(n)}">{n}</a>' for n in match[1].split('، ')]
    return '<span class="cite">[' + '، '.join(links) + ']</span>'


def bibliography(tree):
    for strong in tree.xpath('./p/strong'):
        no = int(strong.text.split()[0])
        p = strong.getparent()
        parts = list(p.itersiblings())[:3]
        card = Element('div', {'class': 'ref', 'id': f'r{no}'})
        p.addprevious(card)
        card.extend([p, *parts])
        parts[0].set('dir', 'ltr')
        link = parts[1].find('a')
        link.set('dir', 'ltr')
        if not link.text.startswith('10.'):
            link.text = link.get('href')


def chapter(path, counter):
    n = int(path.name[:2])
    slug = path.stem.split('-', 1)[1]
    regular = 0 < n < 90
    anchor = f'ch{n}' if regular else slug
    label = 'فصل ' + fa(n) if regular else ('ابزار مراجعه' if n else 'آغاز کتاب')
    html = MARKDOWN.render(path.read_text(encoding='utf-8'))
    tree = fromstring('<article>' + CITATION.sub(cite, html) + '</article>')
    tree.set('id', anchor)
    heading = tree.find('h1')
    title = heading.text
    heading.addprevious(fromstring(f'<div class="kicker">{label}</div>'))
    if slug == 'author':
        person = fromstring('<div id="person"><img src="../../../public/images/auteur/dr-aria-moradkhani.jpg" alt="'+AUTHOR+'"><div></div></div>')
        name, tagline = tree.xpath('./p')[:2]
        name.set('class', 'by')
        heading.addnext(person)
        person[1].extend([name, tagline])
    if slug == 'manabe':
        bibliography(tree)
    for i, h in enumerate(tree.iter('h2'), 1):
        h.set('id', f'{anchor}-{i}')
    for q in tree.iter('blockquote'):
        if q.text_content().strip().startswith('فوریت'):
            q.set('class', 'danger')
    for t in tree.iter('table'):
        columns = t.xpath('.//th')
        for th in columns:
            th.set('scope', 'col')
        t.set('class', 'formula' if 'INCI' in columns[1].text_content() and columns[0].text == 'فاز' else f'cols{len(columns)}')
        wrap = Element('div', {'class':'grid'})
        t.addprevious(wrap)
        wrap.append(t)
    result = tostring(tree, encoding='unicode')
    for img in tree.xpath('./p/img'):
        src = img.get('src').removeprefix('../')
        alt = escape(img.get('alt'), quote=True)
        media = BOOK / src
        assert media.exists(), media
        is_svg = src.endswith('.svg')
        kind = 'شکل' if is_svg else 'تصویر'
        counter[kind] += 1
        number = fa(counter[kind])
        if is_svg:
            graphic = media.read_text().strip()
        else:
            graphic = f'<img src="{src}" alt="{alt}">'
            alt += ' تصویر آموزشی شبیه‌سازی شده است.'
        figure = f'<figure>{graphic}<figcaption><strong>{kind} {number}.</strong> {alt}</figcaption></figure>'
        result = result.replace(tostring(img.getparent(), encoding='unicode', with_tail=False), figure)
    return anchor, title, fa(n) if regular else '—', result


def compose(pages):
    counter = {'شکل':0, 'تصویر':0}
    parts = [chapter(p, counter) for p in sorted((BOOK / 'chapitres').glob('*.md'))]
    css = (HERE / 'page.css').read_text()
    toc = ['<nav id="toc"><div class="kicker">'+TITLE+'</div><h1>فهرست</h1>']
    for anchor, title, num, _ in parts:
        page = fa(pages.get(anchor, '۰۰۰'))
        toc.append(f'<a href="#{anchor}"><b>{num}</b><span>{title}</span><i class="builder"></i><span class="num">{page}</span></a>')
        css += f'#{anchor}{{page:p{anchor}}}@page p{anchor}{{@top-right{{content:"{title}";font:bold 9pt Vazir;direction:rtl;color:#086862}}}}\n'
    toc.append('</nav>')
    chapters = [part[-1] for part in parts]
    chapters.insert(1, '\n'.join(toc))
    body = '\n'.join(chapters)
    doc = f'''<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{TITLE}</title>
<meta name="description" content="{SUBTITLE}">
<meta name="author" content="{AUTHOR}">
<meta property="og:type" content="book">
<meta property="og:title" content="{TITLE}">
<meta property="og:image" content="images/couverture/couverture.jpg">
<style>
{css}</style>
</head>
<body>
<div class="screen"><a href="#toc">فهرست</a><a href="#ch1">هشدارها</a><a href="#vazhe">واژه‌نامه</a><a href="#manabe">منابع</a></div>
<main>
<div id="cover"><img src="images/couverture/couverture.jpg" alt="{TITLE}، {AUTHOR}"></div>
{body}
</main>
</body>
</html>
'''
    (BOOK / 'livre.html').write_text(doc, encoding='utf-8')


if __name__ == '__main__':
    compose(json.loads(Path(sys.argv[1]).read_text()) if len(sys.argv)>1 else {})
