#!/usr/bin/env python3
"""Read-only book QA: recompute worksheet, inspect actual embedded assets and PDF."""
from pathlib import Path
from html.parser import HTMLParser
from fractions import Fraction as F
from hashlib import sha256
from xml.etree import ElementTree as ET
import base64, json, re, fitz
root=Path(__file__).resolve().parents[1];slug='formulation-cosmetique-fa';book=root/'content/livres'/slug
meta=json.loads((book/'meta.json').read_text()); chapters=[(book/name).read_text() for name in meta['chapitres']]; titles=[s.splitlines()[0][2:] for s in chapters];md='\n'.join(chapters)
assert len(chapters)==32 and len(set(titles))==32 and set(meta['chapitres'])=={str(p.relative_to(book)) for p in book.glob('chapitres/*.md')}
case=chapters[25].split('## برگهٔ موازنه')[1].split('## خلاصه')[0]; tr=str.maketrans('۰۱۲۳۴۵۶۷۸۹٫','0123456789.')
rows=[(name,*map(F,values)) for name,*values in re.findall(r'^\| (.*?) \| ([0-9.]+) \| ([0-9.]+) \| ([0-9.]+) \|$',case.translate(tr).replace("**", ""),re.M)]; assert len(rows)==5
for _,pct,small,large in rows: assert small==pct*250/100 and large==8*small
assert [sum(r[i] for r in rows[:-1]) for i in (1,2,3)]==[100,250,2000]==list(rows[-1][1:]);water,stock=rows[0][3],rows[2][3];active=stock/2;assert active==20 and water+active==1892 and water+stock-active/F('0.25')==1832
assert F(1940,2000)*100==97;answers=chapters[29].translate(tr)
for v in (F(500)*F('0.875'),round(100*(F(15)-10)/(15-4),1), round(190*F('0.714'),1)):
 assert str(float(v)) in answers
assert str(round(24/(2**1.5),2)) in answers;assert len(re.findall('^## تمرین [۰-۹]+',chapters[29],re.M))==10;assert chapters[24].count('**تصمیم پیشنهادی.**')==6
assets=re.findall(r'!\[.*?\]\((\.\./images/[^)]+)\)',md);assert len(set(assets))==len(assets)==11;expected=[(book/meta['couverture']).read_bytes()]+[(book/'chapitres'/a).read_bytes() for a in assets]
for p in book.glob('images/svg/*.svg'): assert ET.parse(p).getroot().find('{*}title') is not None and 'data:font/woff2' in p.read_text()
class Reader(HTMLParser):
 def __init__(self): super().__init__();self.images=[];self.ids=[];self.anchors=[];self.figs=0;self.captions=0
 def handle_starttag(self,t,a):
  a=dict(a)
  if t=='img':self.images.append(base64.b64decode(a['src'].split(',',1)[1],validate=True));assert a.get('alt')
  if 'id' in a:self.ids.append(a['id'])
  if t=='a' and a['href'].startswith('#'):self.anchors.append(a['href'][1:])
  if t=='figure':self.figs+=1
  if t=='figcaption':self.captions+=1
  assert not (t in ['link','iframe','script'] and ('src' in a or 'href' in a))
html=book/'livre.html'; reader=Reader();reader.feed(html.read_text());assert reader.images==expected and reader.figs==reader.captions==11;assert len(reader.ids)==len(set(reader.ids)) and set(reader.anchors)<=set(reader.ids)
refs=set(re.findall(r'^### (R\d+) —',chapters[30],re.M));assert refs==set(re.findall(r'\[(R\d+)\]',md)) and len(refs)==10
pdf=root/'content/books'/slug/(slug+'.pdf');doc=fitz.open(pdf);toc=doc.get_toc();assert [x[1] for x in toc]==[meta['titre']]+titles
report=json.loads((root/f'rapports/2026-12-03-build-{slug}.json').read_text());assert len(doc)==report['pages'];assert [x[2] for x in toc[1:]]==[l['page']+1 for i in [2,3] for l in doc[i].get_links()]==[int(p) for _,p in report['browser']['tocPages']]
assert doc.metadata['title']==meta['titre'] and doc.metadata['author']==meta['auteur'] and len(doc[0].get_images())==1
links=0
for i,page in enumerate(doc):
 assert abs(page.rect.width-595.28)<1 and abs(page.rect.height-841.89)<1
 if i:
  assert int(page.get_text(clip=fitz.Rect(250,800,345,842)).strip())==i+1
  assert 'ARIA MORADKHANI' in page.get_text() and len(page.get_text(clip=fitz.Rect(0,0,600,795)).strip())>100 and '\ufffd' not in page.get_text()
 for block in page.get_text('blocks'):assert (page.rect+(-1,-1,1,1)).contains(fitz.Rect(block[:4])),i+1
 for link in page.get_links():
  links+=1;assert (link['kind']==fitz.LINK_GOTO and 0<=link['page']<len(doc)) or (link['kind']==fitz.LINK_URI and link['uri'].startswith('https://'))
assert links==report['links_total'];item=next(x for x in json.loads((root/'data/books.json').read_text()) if x['slug']==slug);assert item['pages']==meta['stats']['pagesFinales']==len(doc) and item['sommaire']==titles and item['fichier']==pdf.name
print(json.dumps(dict(slug=slug,pages=len(doc),sections=len(titles),links=links,bookmarks=len(toc),references=len(refs),figures=reader.figs,cases=6,solved_exercises=10,balance_g=[250,2000],active_in_large_batch_g=int(active),total_water_g=int(water+active),pdf_sha256=sha256(pdf.read_bytes()).hexdigest(),html_sha256=sha256(html.read_bytes()).hexdigest()),ensure_ascii=False,indent=2))
