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
slug='zed-cherook-peptide-fa'
book=ROOT/'content/livres'/slug
meta=json.loads((book/'meta.json').read_text())
text=[(book/name).read_text() for name in meta['chapitres']]
titles=[s.splitlines()[0][2:] for s in text]
chapter=text[13]; data_path=book/meta['sourceFormules']; data=json.loads(data_path.read_text());fa=str.maketrans('۰۱۲۳۴۵۶۷۸۹٫','0123456789.')
number=lambda n:F(n.translate(fa));summaries=[]
for f in data['forms']:
    sect=re.search(r'^## '+f['id']+r' — .*?\n(.*?)(?=^## )',chapter,re.M|re.S)[1]
    rows=re.findall(r'^\| ([ABC]) \| ([^|]+?) \| ([^|]+?) \| ([^|]+?) \| ([^|]+?) \|$',sect,re.M)
    phases=defaultdict(F);components=defaultdict(F);mass=F();water=None
    for (ph,inci,pc,grams,role),raw in zip(rows,f['ingredients'],strict=True):
        g=number(grams);pct=number(pc);mass+=g;phases[ph]+=pct
        assert (ph,inci,pct,role)==(raw['phase'],raw['inci'],F(raw['percent']),raw['role'])
        assert g>0 and g==data['batch_g']*pct/100
        if inci=='Aqua':assert water is None;water=g
        blend=data['blends'].get(inci,{inci:'100'});assert sum(map(F,blend.values()))==100
        for component,share in blend.items():components[component]+=g*F(share)/100
    assert sum(phases.values())==100 and mass==sum(components.values())==1000
    assert water==1000-sum(number(g) for _,name,_,g,_ in rows if name!='Aqua')
    assert {k:number(v) for k,v in re.findall(r'([ABC]): ([۰-۹٫]+)',sect)}==phases
    expected={'P1':('Acetyl Hexapeptide-8','0.015'),'P2':('Retinol','1'),'P3':('3-O-Ethyl Ascorbic Acid','30'),'P4':('Acetyl Hexapeptide-8','0.01'),'P5':('Niacinamide','40')}[f['id']]
    assert components[expected[0]]==F(expected[1]); summaries.append({'id':f['id'],'rows':len(rows),'batch_g':int(mass),'balance_water_g':float(water),'key_material':expected[0],'key_material_g':expected[1]})
assert len(summaries)==5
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
refs=set(re.findall(r'^### (R\d+) —',text[16],re.M));assert refs==set(re.findall(r'\[(R\d+)\]',md)) and len(refs)==16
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
assert links==build['links_total']; catalog=json.loads((ROOT/'data/books.json').read_text());item=catalog[31];assert item['slug']==slug and item['pages']==meta['stats']['pagesFinales']==len(doc);assert item['sommaire']==titles and item['fichier']==pdf.name and item['sousTitre']==meta['sousTitre']
print(json.dumps(dict(slug=slug,pages=len(doc),bookmarks=len(toc),links=links,references=len(refs),illustrations=len(assets),formulas=summaries,pdf_sha256=sha256(pdf.read_bytes()).hexdigest(),html_sha256=sha256(html.read_bytes()).hexdigest()),ensure_ascii=False,indent=2))
