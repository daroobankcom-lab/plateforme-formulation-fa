#!/usr/bin/env python3
"""Read-only integration, numerical and page checks (requires PyMuPDF)."""
from collections import defaultdict
from fractions import Fraction as F
from hashlib import sha256
from html.parser import HTMLParser
from pathlib import Path
from xml.etree import ElementTree
from difflib import SequenceMatcher
import ast
import math
import operator
import unicodedata
import base64
import json
import re
import fitz

ROOT=Path(__file__).resolve().parents[1]
slug='krem-shab-fa'
book=ROOT/'content/livres'/slug
meta=json.loads((book/'meta.json').read_text())
text=[(book/name).read_text() for name in meta['chapitres']]
titles=[s.splitlines()[0][2:] for s in text]
section=lambda name:text[meta['chapitres'].index('chapitres/'+name+'.md')]
chapter=section('13-kargah-panj-formool'); data_path=book/meta['sourceFormules']; data=json.loads(data_path.read_text());fa=str.maketrans('۰۱۲۳۴۵۶۷۸۹٫','0123456789.')
number=lambda n:F(n.translate(fa));summaries=[]
assert len(data['designs'])==5 and data['batch_g']==1000
assert len(meta['chapitres'])==len(set(meta['chapitres']))==meta['stats']['sections'] and set(meta['chapitres'])=={str(p.relative_to(book)) for p in book.glob('chapitres/*.md')}
for idx,f in enumerate(data['designs'],1):
    assert f['id']==f'F{idx}'
    sect=chapter.split('## '+f['id']+' — ')[1].split('\n## ')[0]
    rows=re.findall(r'^\| ([^|]+?) \| ([۰-۹٫]+) \| ([۰-۹٫]+) \|$',sect,re.M)
    grams=defaultdict(F); total=F(); mass=F()
    for (inci,pc,g),raw in zip(rows,f['rows'],strict=True):
        g,pct=number(g),number(pc);assert g==pct*10 and g>0
        assert (inci,pct)==(raw['material'],F(raw['pct']))
        total+=pct;mass+=g
        parts=data['stocks'].get(inci,{inci:'100'});assert sum(map(F,parts.values()))==100
        for name,share in parts.items():grams[name]+=g*F(share)/100
    active=grams[f['focus']];water=grams['Aqua'];assert total==100 and mass==sum(grams.values())==1000
    assert active==list(map(F,['2','.5','.01','50','10']))[idx-1]
    summary=next(l for l in sect.splitlines() if l.startswith('**بازکردن ورودی‌ها:**'))
    assert list(map(number,re.findall(r'([۰-۹٫]+) گرم',summary)))==[water,active]
    assert number(re.search(r'([۰-۹٫]+)٪',summary)[1])==active/10
    summaries.append(dict(id=f['id'],batch_g=int(mass),focus=f['focus'],active_g=float(active),water_g=float(water)))
md='\n'.join(text);assets=re.findall(r'!\[.*?\]\((\.\./images/[^)]+)\)',md);expected=[(book/'chapitres'/a).read_bytes() for a in assets];expected.insert(0,(book/meta['couverture']).read_bytes());assert len(set(assets))==len(assets)==sum(meta['stats'][key] for key in ('svg','photos','portrait'))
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
refs=set(re.findall(r'^### (R\d+) —',section('16-manabe'),re.M));assert refs==set(re.findall(r'\[(R\d+)\]',md)) and len(refs)==meta['stats']['references']
pdf=ROOT/'content/books'/slug/(slug+'.pdf');doc=fitz.open(pdf);toc=doc.get_toc();assert [x[1] for x in toc]==[meta['titre']]+titles
build=json.loads((ROOT/f'rapports/2026-12-03-build-{slug}.json').read_text());marks=[v[2] for v in toc[1:]];assert marks==[l['page']+1 for idx in range(2,marks[0]-1) for l in doc[idx].get_links()]==[int(x[1]) for x in build['browser']['tocPages']];assert doc.metadata['title']==meta['titre'] and doc.metadata['author']==meta['auteur'];assert len(doc[0].get_images())==1 and not doc[0].get_text().strip();assert 300<=len(doc)==build['pages']<=400
links=0
for i,page in enumerate(doc):
    assert abs(page.rect.width-595.28)<1 and abs(page.rect.height-841.89)<1
    if i:
        assert int(page.get_text(clip=fitz.Rect(0,800,page.rect.width,page.rect.height)).strip())==i+1
        assert len(page.get_text().strip())>100 and '\ufffd' not in page.get_text() and 'NIGHTCHAPTER' not in page.get_text(), i+1
    for b in page.get_text('blocks'):assert (page.rect+(-1,-1,1,1)).contains(fitz.Rect(b[:4])),(i+1,b[:4])
    for link in page.get_links():
        links+=1;assert (link['kind']==fitz.LINK_GOTO and 0<=link['page']<len(doc)) or (link['kind']==fitz.LINK_URI and link['uri'].startswith('https://'))
assert links==build['links_total']; catalog=json.loads((ROOT/'data/books.json').read_text());item=catalog[36];assert item['slug']==slug and item['pages']==meta['stats']['pagesFinales']==len(doc);assert item['sommaire']==titles and item['fichier']==pdf.name and item['sousTitre']==meta['sousTitre']
assert [x[0] for x in toc[1:]]==[2 if re.match(r'^\d+٫\d+\.', t) else 1 for t in titles]
for n in range(1,14):
    lessons=[int(g[2]) for title in titles if (g:=re.match(r'^(\d+)٫(\d+)\.',title)) and int(g[1])==n]
    assert lessons==list(range(1,len(lessons)+1)), (n,lessons)
assert (book/meta['auteurPortrait']).read_bytes()==(ROOT/'public/images/auteur/dr-aria-moradkhani.jpg').read_bytes()
for i in range(2,marks[0]-1):
    assert all(abs(l['to'].y)<1 for l in doc[i].get_links()), 'TOC should land at page top'
for key in ('brokenImages','externalResources','missingAnchors'): assert not build['browser'][key]
assert build['browser']['font400'] and build['browser']['font800']
provenance=json.loads((book/meta['sourceProvenance']).read_text());seen=set()
for row in provenance:
    assert row['chapter'] in meta['chapitres'] and (ROOT/row['source']).is_file()
    if 'figure_originale' in row:
        figure=row['figure_originale'];assert (book/figure).is_file() and '../'+figure in (book/row['chapter']).read_text();seen.add(figure)
plates=json.loads((book/meta['sourcePlanches']).read_text());assert seen=={'images/svg/'+p['slug']+'.svg' for p in plates}
# This is a technical pass, not an originality or clinical-science attestation.
# Reuse is reported, never disguised by stripping the printed credit lines.
editorial=[row for row in provenance if 'revision' not in row]
assert all('منبع تحریریهٔ بخش اقتباسی' in (book/row['chapter']).read_text() for row in editorial)
# Compare each revised lesson to its *recorded* earlier source, not to the entire web.
articles={a['slug']:a for a in json.loads((ROOT/'data/articles.json').read_text())}
def strings(value):
    if isinstance(value,str): return value
    if isinstance(value,dict): return ' '.join(strings(v) for v in value.values())
    if isinstance(value,list): return ' '.join(map(strings,value))
    return ''
def tokens(s):
    s=unicodedata.normalize('NFKC',s).translate(str.maketrans('يك','یک')).replace('\u200c',' ')
    return re.findall(r'[^\W_]+',s.lower())
longest=0
for row in provenance:
    source=strings(articles[row['slug']]['blocs']) if row['source']=='data/articles.json' else (ROOT/row['source']).read_text()
    matched=SequenceMatcher(None,tokens(source),tokens((book/row['chapter']).read_text()),autojunk=False).find_longest_match().size
    longest=max(longest,matched)
    assert matched<12, (row['chapter'],'review shared passage',matched)
assert not editorial and len(provenance)==47

# Evaluate only the arithmetic language used in the bound, local worksheet data.
operations={ast.Add:operator.add,ast.Sub:operator.sub,ast.Mult:operator.mul,ast.Div:operator.truediv,ast.Pow:operator.pow}
functions={'max':max,'min':min,'abs':abs,'exp':math.exp,'cos':math.cos,'radians':math.radians,'sqrt':math.sqrt}
def calculate(node,x,y):
    if isinstance(node,ast.Constant) and type(node.value) in (float,int): return node.value
    if isinstance(node,ast.Name): return {'x':x,'y':y,'pi':math.pi}[node.id]
    if isinstance(node,ast.UnaryOp) and isinstance(node.op,ast.USub): return -calculate(node.operand,x,y)
    if isinstance(node,ast.BinOp): return operations[type(node.op)](calculate(node.left,x,y),calculate(node.right,x,y))
    if isinstance(node,ast.Call) and isinstance(node.func,ast.Name) and not node.keywords:
        return functions[node.func.id](*(calculate(arg,x,y) for arg in node.args))
    raise ValueError('Unexpected worksheet syntax')
models=json.loads((book/meta['sourceModeles']).read_text());cells=0
assert len(models)==len({r['slug'] for r in models})==74
for model in models:
    _,ch,lesson,idx=model['slug'].split('-')
    path=next((book/'chapitres').glob(f'{ch}-{lesson}-*.md'))
    subsection=path.read_text().split('\n## '+model['title']+'\n',1)[1].split('\n## ',1)[0]
    tables=re.findall(r'(?m)(?:^\|[^\n]+\|\n)+',subsection);assert len(tables)==2
    def data_rows(table):
        return [[float(n.strip().translate(fa).replace('−','-')) for n in line.strip('|').split('|')] for line in table.splitlines()[2:]]
    main,audit=map(data_rows,tables);cols=model['columns'];points=model['points'];expr,alt=[ast.parse(model[key],mode='eval').body for key in ('expression','alternative_expression')]
    assert len(main)==len(audit)==len(points) and model['fixed'] in cols
    close=lambda printed,calc:math.isclose(printed,calc,abs_tol=0.000050001,rel_tol=1e-12)
    for (x,*results),(xp,first,second) in zip(main,points):
        assert x==xp and len(results)==len(cols)
        assert all(close(v,calculate(expr,x,y)) for v,y in zip(results,cols)),model['slug']
        assert close(first,calculate(expr,x,model['fixed'])) and close(second,calculate(alt,x,model['fixed']))
        cells+=len(cols)
    wrong=[(int(i),x,y,z) for i,x,y,z in audit if not close(z,calculate(expr,x,y))];assert len(wrong)==1,model['slug']
    i,x,y,z=wrong[0];assert close(z,calculate(alt,x,y)) and int(re.search(r'کلید بازبینی\.\*\* در ردیف (\d+)',subsection)[1])==i
    assert f"../images/svg/{model['slug']}.svg" in subsection

assert len(plates)==sum(bool(row.get('figure_originale')) for row in provenance)
assert (book/meta['couverture']).name==f'couverture-{slug}.jpg'
assert reader.images[-1]==(book/meta['auteurPortrait']).read_bytes()
assert len(doc[-1].get_images())==1 and marks[-1]==len(doc)
assert len(doc[0].get_pixmap().samples)>0
report = dict(slug=slug,scope="completed book edit; production and local-source checks, not independent scientific review",pages=len(doc),sections=len(titles),bookmarks=len(toc),links=links,references=len(refs),tables=sum(s.count('\n|---') for s in text),illustrations=len(assets),svg=meta['stats']['svg'],photos=meta['stats']['photos'],portrait=meta['stats']['portrait'],editorial_adaptations=len(editorial),documented_revisions=len(provenance),longest_shared_token_run_with_recorded_source=longest,comparison_models=len(models),verified_model_table_cells=cells,formulas=summaries,pdf_sha256=sha256(pdf.read_bytes()).hexdigest(),html_sha256=sha256(html.read_bytes()).hexdigest())
print(json.dumps(report,ensure_ascii=False,indent=2))
