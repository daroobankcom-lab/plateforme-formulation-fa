"""From repository root, after npm ci and installing markdown, beautifulsoup4 and PyMuPDF:
python content/livres/vitamine-c-fa/edition/compose.py .venv/qa/edition
Produces candidates only. Copy both files to the book directory *after* verification.
"""
from base64 import b64encode
from html import escape
import json
from pathlib import Path
import re
import subprocess
import sys

from bs4 import BeautifulSoup
import markdown
import pymupdf as fitz

ED = Path(__file__).resolve().parent
BOOK = ED.parent
ROOT = BOOK.parents[2]
META = json.loads((BOOK / 'meta.json').read_text())
FA = str.maketrans('0123456789', '۰۱۲۳۴۵۶۷۸۹')


def fonts():
    dist = ROOT / 'node_modules/@fontsource/vazirmatn'
    css = ''
    for weight in (400, 800):
        def inline(m):
            data = b64encode((dist / m[1]).read_bytes()).decode()
            return 'src:url(data:font/woff2;base64,' + data + ');'
        css += re.sub(r'src: url\(([^)]+\.woff2)\).*?;', inline, (dist / f'{weight}.css').read_text())
    return '/* ' + (dist / 'LICENSE').read_text().strip() + ' */\n' + css


def chapter(rel):
    path = BOOK / rel
    key = path.name[:2]
    md = path.read_text()
    # The same links and labels are present in the reflowable and print versions.
    def citation(m):
        return f'<a class="cite" href="#ref{m[1]}">[{m[1].translate(FA)}]</a>'
    if key != '16':
        md = re.sub(r'\[([0-9]+)\](?!\()', citation, md)
    else:
        md = re.sub(r'PMID: (\d+)\.', r'[PMID: \1](https://pubmed.ncbi.nlm.nih.gov/\1/).', md)
        md = re.sub(r'DOI: (10\.\S+)', r'<a href="https://doi.org/\1">DOI: \1</a>', md)
    html = markdown.markdown(md, extensions=['tables'])
    soup = BeautifulSoup(html, 'html.parser')
    for p in list(soup.find_all('p')):
        if key == '16' and (m := re.match(r'^\[(\d+)\] ', p.get_text())):
            ref = soup.new_tag('div', attrs={'class':'source', 'id':'ref'+m[1]})
            desc = p.find_next_sibling()
            assert desc is not None and desc.name == 'p', m[1]
            p['dir'] = 'rtl' if m[1] == '53' else 'ltr'
            p.insert_before(ref)
            ref.append(p.extract())
            ref.append(desc.extract())
        elif p.find('img'):
            img = p.img
            img['src'] = img['src'].removeprefix('../')
            assert (BOOK / img['src']).exists(), img
            p.name = 'figure'
            if key == '99':
                p['class'] = 'portrait'
            else:
                cap = p.find_next_sibling()
                assert cap.name == 'p' and cap.em, cap
                cap.name = 'figcaption'
                cap.em.unwrap()
                p.append(cap.extract())
        elif p.code and p.get_text(strip=True) == p.code.get_text(strip=True):
            p['class'] = 'equation'
    for t in soup.find_all('table'):
        t.wrap(soup.new_tag('div', attrs={'class':'matrix', 'tabindex':'0'}))
        for row in t.find_all('tr'):
            for cell in row.find_all(['td','th']):
                if not re.search(r'[آ-ی]',cell.get_text()) and re.search('[a-zA-Z]',cell.get_text()):
                    cell['dir'] = 'ltr'
                if cell.name == 'th':
                    cell['scope'] = 'col'
        if 'INCI' in t.tr.get_text() and 'وزنی' in t.tr.get_text():
            t['class'] = 'recipe'
    titles = []
    for j, h in enumerate(soup.select('h1,h2')):
        h['id'] = f'b{key}-{j}'
        titles.append((h['id'],h.get_text(strip=False)))
    assert len(soup.select('h1')) == 1
    return f'<section class="part part{key}">\n{soup}\n</section>', titles


def compose(dest):
    sections, groups = zip(*(chapter(x) for x in META['chapitres']))
    toc = '<nav class="part" aria-label="فهرست"><h1 id="contents">فهرست مطالب</h1>'
    for group in groups:
        for i, (link, label) in enumerate(group):
            toc += f'\n<a class="toc {"sub" if i else "major"}" href="#{link}"><span>{escape(label)}</span><i></i><b></b></a>'
    toc += '</nav>'
    title = escape(META['titre'])
    html = f'''<!doctype html>
<html lang="fa" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="author" content="{escape(META['auteur'])}">
<style>{fonts()}\n{(ED/'livre.css').read_text()}</style></head>
<body><main>
<div class="cover" id="cover"><a href="#contents"><img src="{META['couverture']}" alt="{title}"></a></div>
{sections[0]}
{toc}
''' + '\n'.join(sections[1:]) + '\n</main><a class="back" href="#contents">فهرست</a>\n</body></html>\n'
    (dest/'livre.html').write_text(html)
    subprocess.run(['node',str(ED/'paginate.mjs'),str(dest)],check=True)
    result = json.loads((dest/'layout.json').read_text())
    pdf = fitz.open(dest/'print.pdf')
    assert len(pdf) == len(result['pages']), (len(pdf),len(result['pages']))
    # Use the actual fragment locations rather than the renderer’s inferred outline.
    toc = [[1,META['titre'],1]] + result['outline']
    pdf.set_toc(toc, collapse=1)
    pdf.set_metadata({'title':META['titre'], 'author':META['auteur'], 'subject':META['sousTitre'],
                      'creator':'داروبانک', 'producer':'Chromium / PyMuPDF'})
    pdf.xref_set_key(pdf.pdf_catalog(),'Lang','(fa-IR)')
    pdf.xref_set_key(pdf.pdf_catalog(),'ViewerPreferences','<</Direction/R2L>>')
    pdf.save(dest/'vitamine-c-fa.pdf',garbage=4,deflate=True)
    print('A4:',len(pdf),'Outline:',len(toc),'Links:',sum(len(p.get_links()) for p in pdf))
    print('Chapters:',[e[2] for e in toc if e[0]==1])
    print('Main metrics:',result['stats'])


if __name__ == '__main__':
    target = Path(sys.argv[1]).resolve()
    if target == BOOK or BOOK in target.parents:
        raise SystemExit('Choose a separate QA directory, not the published book.')
    target.mkdir(exist_ok=True,parents=True)
    compose(target)
