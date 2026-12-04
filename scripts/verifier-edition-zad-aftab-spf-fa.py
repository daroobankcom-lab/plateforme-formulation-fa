#!/usr/bin/env python3
"""Validate the serialized sunscreen edition and its in-repository catalogue entry."""
from pathlib import Path
from hashlib import sha256
import re, json
import fitz

root=Path(__file__).resolve().parents[1]
slug='zad-aftab-spf-fa'
b=root/'content/livres'/slug
meta=json.loads((b/'meta.json').read_text())
chapters=[(b/n).read_text() for n in meta['chapitres']]
titles=[re.search('^# (.+)$',t,re.M)[1] for t in chapters]
ids=set(re.findall(r'^### (R\d\d) —',chapters[14],re.M))
assert ids=={f'R{i:02}' for i in range(1,49)} and set(re.findall(r'\[(R\d\d)\]',''.join(chapters))) <= ids
for asset in [*b.glob('images/svg/*.svg'),*b.glob('images/photos/*.jpg')]:
    src='../'+asset.relative_to(b).as_posix()
    assert ''.join(chapters).count(']('+src+')')==1 and chapters[15].count('`'+src+'`')==1, src
build=json.loads((root/f'rapports/2026-12-03-build-{slug}.json').read_text()); web=build['browser'];assert web['chapters']==17 and web['figures']==38 and web['images']==39 and not any(web[k] for k in ('missingAnchors','externalResources','brokenImages'))
pdf=root/'content/books'/slug/(slug+'.pdf'); d=fitz.open(pdf); toc=d.get_toc();pages=[build['chapter_pages'][f'{i:02d}'] for i in range(17)];assert [row[1] for row in toc]==[meta['titre']]+titles and [row[2] for row in toc]==[1]+pages
fa=str.maketrans('0123456789','۰۱۲۳۴۵۶۷۸۹');assert [x[1] for x in web['tocPages']]==[str(i).translate(fa) for i in pages]
assert [ln['page']+1 for ln in d[2].get_links()]==pages
for i,p in enumerate(d):
    assert abs(p.rect.width-595.28)<1 and abs(p.rect.height-841.89)<1
    if i:
        assert p.get_text(clip=fitz.Rect(0,800,p.rect.width,p.rect.height)).strip()==str(i+1).translate(fa)
        assert len(p.get_text().strip())>100 and '\ufffd' not in p.get_text()
    for box in p.get_text('blocks'):
        assert (p.rect+(-1,-1,1,1)).contains(fitz.Rect(box[:4])), (i+1,box[:4])
    for link in p.get_links():
        assert (link['kind']==fitz.LINK_URI and link['uri'].startswith(('https://','http://'))) or (link['kind']==fitz.LINK_GOTO and 0<=link['page']<len(d))
records=json.loads((root/'data/books.json').read_text());item=records[30]
assert item['slug']==slug and len(records)==55 and item['sommaire']==titles
assert item['pages']==meta['stats']['pagesFinales']==len(d)==build['pages'] and item['fichier']==pdf.name
assert (b/meta['couverture']).is_file() and d.metadata['title']==item['titre']
print(json.dumps(dict(book=slug,pages=len(d),figures=web['figures'],references=len(ids),bookmarks=len(toc),internal_links=build['internal_links'],external_links=build['uri_links'],pdf_sha256=sha256(pdf.read_bytes()).hexdigest(),html_sha256=sha256((b/'livre.html').read_bytes()).hexdigest(),catalogue_index=30),indent=2))
