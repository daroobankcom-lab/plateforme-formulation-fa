#!/usr/bin/env python3
"""Read-only integration, numerical and page checks (requires PyMuPDF)."""
from collections import defaultdict
from fractions import Fraction as F
from hashlib import sha256
from html.parser import HTMLParser
from pathlib import Path
from xml.etree import ElementTree
import base64
import json
import re
import fitz

ROOT=Path(__file__).resolve().parents[1]
slug='kerm-powder-pooshesh-fa'
book=ROOT/'content/livres'/slug
meta=json.loads((book/'meta.json').read_text())
text=[(book/name).read_text() for name in meta['chapitres']]
titles=[s.splitlines()[0][2:] for s in text]
chapter=text[12]; data_path=book/meta['sourceFormules']; data=json.loads(data_path.read_text());fa=str.maketrans('۰۱۲۳۴۵۶۷۸۹٫','0123456789.')
number=lambda n:F(n.translate(fa));summaries=[]
assert len(data['designs'])==5 and data['batch_g']==1000
assert len(meta['chapitres'])==19 and set(meta['chapitres'])=={str(p.relative_to(book)) for p in book.glob('chapitres/*.md')}
paste=data['paste'];parts={k:F(v) for k,v in paste['pct'].items()};assert sum(parts.values())==100
printed={n:number(v) for n,v in re.findall(r'^\| ([^|]+) \| ([۰-۹٫]+) \|$',chapter.split('## F1')[0],re.M)};assert printed==parts
for idx,f in enumerate(data['designs'],1):
    assert f['id']==f'F{idx}'
    sect=chapter.split('## '+f['id']+' — ')[1].split('\n## ')[0]
    grams=defaultdict(F);mass=F(); total=F(); pm=F()
    rows=re.findall(r'^\| ([ABP]) \| ([^|]+?) \| ([^|]+?) \| ([^|]+?) \|$',sect,re.M)
    for (ph,inci,pc,g),raw in zip(rows,f['rows'],strict=True):
        g,pct=number(g),number(pc);assert g==pct*10 and g>0
        assert (ph,inci,pct)==(raw['group'],raw['material'],F(raw['pct']))
        total+=pct;mass+=g
        if inci==paste['name']:
            pm+=g
            for k,v in parts.items():grams[k]+=g*v/100
        else:grams[inci]+=g
    ci=sum(g for k,g in grams.items() if k.startswith('CI '));water=grams['Aqua']
    assert total==100 and mass==sum(grams.values())==1000 and ci==pm/2
    assert ci==[70,70,90,110,100][idx-1] and water==list(map(F,['712.5','640','652','565.5','0']))[idx-1]
    vals=list(map(number,re.findall(r'([۰-۹٫]+) گرم',next(l for l in sect.splitlines() if l.startswith('**بازکردن خمیر:')))))
    assert vals==[ci,grams['CI 77891'],water]
    summaries.append(dict(id=f['id'],batch_g=int(mass),paste_g=int(pm),pigments_g=int(ci),water_g=float(water),white_pigment_g=float(grams['CI 77891'])))
assert F(36,45)==F('.80') and F(42,50)==F('.84') and 2**2+1**2+2**2==3**2
md='\n'.join(text);assets=re.findall(r'!\[.*?\]\((\.\./images/[^)]+)\)',md);expected=[(book/'chapitres'/a).read_bytes() for a in assets];expected.insert(0,(book/meta['couverture']).read_bytes());assert len(set(assets))==len(assets)==22
for svg in book.glob('images/svg/*.svg'):assert ElementTree.parse(svg).getroot().find('{*}title') is not None
class Reader(HTMLParser):
    def __init__(self):super().__init__();self.images=[];self.ids=[];self.anchors=[];self.downloads=[]
    def handle_starttag(self,t,a):
        a=dict(a)
        if t=='img':self.images.append(base64.b64decode(a['src'].split(',',1)[1],validate=True))
        if 'id' in a:self.ids.append(a['id'])
        if t=='a' and a.get('href','').startswith('#'):self.anchors.append(a['href'][1:])
        if t=='a' and 'download' in a:self.downloads.append(base64.b64decode(a['href'].split(',',1)[1]))
        assert not (t in ['link','iframe','script'] and ('src' in a or 'href' in a))
html=book/'livre.html';reader=Reader();reader.feed(html.read_text());assert reader.images==expected and reader.downloads==[data_path.read_bytes()];assert len(reader.ids)==len(set(reader.ids)) and set(reader.anchors)<=set(reader.ids)
refs=set(re.findall(r'^### (R\d+) —',text[16],re.M));assert refs==set(re.findall(r'\[(R\d+)\]',md)) and len(refs)==11
pdf=ROOT/'content/books'/slug/(slug+'.pdf');doc=fitz.open(pdf);toc=doc.get_toc();assert [x[1] for x in toc]==[meta['titre']]+titles
build=json.loads((ROOT/f'rapports/2026-12-03-build-{slug}.json').read_text());marks=[v[2] for v in toc[1:]];assert marks==[l['page']+1 for l in doc[2].get_links()]==[int(x[1]) for x in build['browser']['tocPages']];assert doc.metadata['title']==meta['titre'] and doc.metadata['author']==meta['auteur'];assert len(doc[0].get_images())==1 and not doc[0].get_text().strip();assert len(doc)==build['pages']
links=0
for i,page in enumerate(doc):
    assert abs(page.rect.width-595.28)<1 and abs(page.rect.height-841.89)<1
    if i:
        assert int(page.get_text(clip=fitz.Rect(0,800,page.rect.width,page.rect.height)).strip())==i+1
        assert len(page.get_text().strip())>100 and '\ufffd' not in page.get_text(), i+1
    for b in page.get_text('blocks'):assert (page.rect+(-1,-1,1,1)).contains(fitz.Rect(b[:4])),(i+1,b[:4])
    for link in page.get_links():
        links+=1;assert (link['kind']==fitz.LINK_GOTO and 0<=link['page']<len(doc)) or (link['kind']==fitz.LINK_URI and link['uri'].startswith('https://'))
assert links==build['links_total']; catalog=json.loads((ROOT/'data/books.json').read_text());item=catalog[34];assert item['slug']==slug and item['pages']==meta['stats']['pagesFinales']==len(doc);assert item['sommaire']==titles and item['fichier']==pdf.name and item['sousTitre']==meta['sousTitre']
print(json.dumps(dict(slug=slug,pages=len(doc),bookmarks=len(toc),links=links,references=len(refs),illustrations=len(assets),formulas=summaries,pdf_sha256=sha256(pdf.read_bytes()).hexdigest(),html_sha256=sha256(html.read_bytes()).hexdigest()),ensure_ascii=False,indent=2))
