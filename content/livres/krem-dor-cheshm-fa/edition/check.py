"""Finish a candidate in the QA directory and audit its rendered PDF and HTML.

Pass --published to check the installed assets and catalog against the same QA
run, without writing a PDF. No network, publishing, or medical validation here.
"""
from base64 import b64decode
from collections import Counter
from decimal import Decimal
from hashlib import sha256
import json
import re
import sys
import unicodedata
from xml.etree import ElementTree

from bs4 import BeautifulSoup
from markdown_it import MarkdownIt
import pymupdf as pdf

from prepare import BOOK, META, ROOT, SUBTITLE, TITLE, fa, sources, workdir

SCALE = 72 / 96  # CSS pixels to PDF points
# Use Chromium's shaped glyphs, not the sometimes incomplete ActualText of ligatures.
TEXT = pdf.TEXTFLAGS_TEXT | pdf.TEXT_IGNORE_ACTUALTEXT


def load(path):
    return json.loads(path.read_text())


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def inventory(text):
    # PDF extraction may reverse RTL runs and produce Arabic presentation forms.
    text = unicodedata.normalize('NFKD', text).replace('ە', 'ه')
    return Counter(c for c in text if c.isalnum())


def word_count(html):
    # Count running content just once, without running titles, TOC duplicates,
    # SVG labels, ID badges or link identifiers. Persian half spaces join words.
    text = ' '.join(str(s) for s in html.select('article:not(.contents) .flow') )
    fragment = BeautifulSoup(text,'html.parser')
    for node in fragment.select('svg, small, .cite, .biblio a, figcaption b'):
        node.decompose()
    words = re.sub(r'(?<=\d)[٫٬](?=\d)', '', fragment.get_text(' '))
    words = ''.join(c for c in words if not unicodedata.combining(c))
    return len(re.findall(r'[^\W_]+(?:\u200c[^\W_]+)*',words))


def outline(plan):
    rows = []
    for item in plan['bookmarks']:
        dest = plan['destinations'][item['id']]
        y = max(0, SCALE * dest['y'] - 12)
        rows.append([item['level'], item['title'], dest['page']+1, y])
    return rows


def finish(src, dst, toc):
    with pdf.open(src) as doc:
        doc.set_toc(toc, collapse=1)
        doc.set_metadata(dict(doc.metadata, title=TITLE, author=META['auteur'], subject=SUBTITLE))
        catalog = doc.pdf_catalog()
        doc.xref_set_key(catalog, 'Lang', '(fa-IR)')
        doc.xref_set_key(catalog, 'ViewerPreferences', '<</Direction/R2L>>')
        doc.xref_set_key(catalog, 'PageMode', '/UseOutlines')
        doc.save(dst, garbage=4, deflate=True)


def check_manuscript(html):
    # Check all paragraphs, heading levels and cells *in order*, including notes.
    # This catches mistakes in grouping or pagination, independently of PDF shaping.
    def blocks(node):
        for e in node.find_all(['p','h1','h2','h3','td','th']):
            if e.img:  # image-only paragraph: handled by the caption/asset checks
                continue
            text = re.sub(r'\[(R\d{2})\]',r'\1', e.text)
            yield e.name, ' '.join(text.split())
    markdown = MarkdownIt('commonmark',{'html':False}).enable('table')
    expected = []
    captions = []
    for src in sources():
        source = BeautifulSoup(markdown.render(src.read_text()), 'html.parser')
        expected.extend(blocks(source))
        if not src.name.startswith('99-'):
            captions.extend(i['alt'] for i in source.select('img'))
    actual = [block for flow in html.select('article:not(.contents) .flow') for block in blocks(flow)]
    for i,(original, rendered) in enumerate(zip(expected, actual, strict=True)):
        assert original==rendered,(i,original,rendered)
    for desc,figure in zip(captions,html.select('figure'),strict=True):
        if figure.img:
            desc+=' تصویر شبیه‌سازی‌شدهٔ آموزشی است.'
        assert figure.figcaption.text.endswith(' ـ '+desc)
    glossary=[row for table in html.select('table') if table.find_previous('h1')['id']=='s20'
              for row in table.select('tbody tr')]
    for i in range(2):
        assert len(set(t.select('td')[i].text for t in glossary))==len(glossary)==160


def check_book(html, doc, plan, toc):
    pages = html.select('main > article')
    assert 250 <= len(doc) == len(pages) == len(plan['pages'])
    assert html.html['dir']=='rtl' and html.html['lang']=='fa' and not html.select('script,link')
    assert doc.metadata['title']==html.title.text==TITLE
    assert doc.metadata['author']==META['auteur'] and doc.metadata['subject']==SUBTITLE
    assert doc.xref_get_key(doc.pdf_catalog(), 'Lang')[1]=='fa-IR'
    assert not doc.is_repaired and not doc.needs_pass and not plan['svgs']
    assert all(s in pages[2].text for s in [META['auteur'],'PharmD دانشگاه تهران','متخصص فرمولاسیون'])
    assert pages[2].select_one('.portrait img') and pages[3].find(id='toc')
    chapters = [p.read_text().splitlines()[0].removeprefix('# ') for p in sources()]
    assert chapters == [h.text for h in html.select('.open h1')]
    assert all(chapters[i+1].startswith(fa(i)+'. ') for i in range(1,19))
    headers = html.select('.flow h1,.flow h2')
    assert [(h['id'],h.text) for h in headers] == [(m['id'],m['title']) for m in plan['bookmarks'][1:]]
    assert len(html.select('h2[id^=s19-]'))==10
    assert doc.get_toc()==[b[:3] for b in toc]
    for mark, real in zip(toc, doc.get_toc(simple=False),strict=True):
        assert real[3]['page'] == mark[2]-1 and abs(real[3]['to'].y-mark[3]) < 1
    ids = [el['id'] for el in html.select('[id]')]
    assert len(set(ids))==len(ids) and set(ids)==set(plan['destinations'])
    assert [e['href'] for e in html.select('.entry a')] == ['#'+h['id'] for h in headers if h['id']!='toc']
    entries=html.select('.biblio h3')
    assert [r['id'] for r in entries]==[f'R{v:02d}' for v in range(1,len(entries)+1)]
    assert {a['href'][1:] for a in html.select('.cite')}=={r['id'] for r in entries}
    addresses = [a['href'].lower() for a in html.select('.biblio a')]
    assert len(set(addresses))==len(addresses)
    for ref in html.select('.biblio a'):
        href=ref['href']
        assert href.startswith('https://')
        if ref.text.startswith('DOI: '):
            assert re.fullmatch(r'10\.\d{4,9}/\S+',ref.text[5:]) and href=='https://doi.org/'+ref.text[5:]
        if ref.text.startswith('PMID: '):
            assert href==f'https://pubmed.ncbi.nlm.nih.gov/{ref.text[6:]}/'
    # Every source table is printed once; every SVG and photograph is local.
    assert len(html.select('table'))==sum(p.read_text().count('\n|---|') for p in sources())
    assert len(html.select('figure img'))==6
    svg_files=list((BOOK/'images/svg').glob('*.svg'))
    assert sorted(s['id'] for s in html.select('svg'))==sorted('img-'+p.stem for p in svg_files)
    for path in svg_files:
        assert ElementTree.parse(path).getroot().findtext('{*}title')
    jpg_files = [BOOK/META['couverture'], ROOT/'public/images/auteur/dr-aria-moradkhani.jpg',
                 *(BOOK/'images/photos').glob('*.jpg')]
    assert sorted(digest(p) for p in jpg_files)==sorted(sha256(b64decode(i['src'].split(',')[1])).hexdigest() for i in html.select('img'))
    assert all(img.get('alt') for img in html.select('img'))
    return pages


def read_cell(page, rect):
    clip = pdf.Rect(*(v * SCALE for v in rect))
    return ' '.join(page.get_text(clip=clip, flags=TEXT).split())


def check_links(page, article, layout, destinations):
    wanted=Counter(a['href'] for a in article.find_all('a'))
    assert wanted==Counter(item['href'] for item in layout['links'])
    remaining=layout['links'].copy()
    for link in page.get_links():
        assert page.rect.contains(link['from']) and not link['from'].is_empty
        if link['kind']==pdf.LINK_URI:
            href=link['uri']
        else:
            label=link['nameddest']
            target=destinations[label]
            assert link['page']==target['page'], (page.number+1,label)
            # Chromium names use bottom-up PDF destination coordinates.
            assert abs(page.rect.height-link['to'].y-SCALE*target['y'])<1, label
            href='#'+label
        # The right action must also coincide with the right piece of text.
        for item in remaining:
            if item['href']==href and all(abs(v*SCALE-pt)<1.5 for v,pt in zip(item['rect'],link['from'],strict=True)):
                remaining.remove(item)
                break
        else:
            raise AssertionError((page.number+1,href,link['from']))
    assert not remaining,(page.number+1,remaining)
    for a,box in zip(article.select('.entry a'),layout['folios'],strict=True):
        dest=a['href'][1:]
        assert a.span.text==article.find_parent('main').find(id=dest).text
        assert a.select_one('.folio').text==read_cell(page,box)==fa(destinations[dest]['page']+1),dest


def check_pages(doc, pages, plan):
    fonts = {}
    extracted = []
    for n, (page, article, info) in enumerate(zip(doc,pages,plan['pages'],strict=True),1):
        width,height=page.rect.width,page.rect.height
        assert abs(width-210*72/25.4)<1 and abs(height-297*72/25.4)<1 and not page.rotation,n
        assert not info['bad'] and .55 <= info['usage'] <= 1.002, (n, info['bad'])
        if n>2:
            assert article.footer.b.text==fa(n) and article.footer.a['href']=='#toc'
            assert not article.select('.flow > :last-child:is(.heading,.open)')
        assert len(article.select('table'))==info['tables']
        for f in page.get_fonts():
            fonts[f[0]]=f[3].split('+')[-1]
        images=page.get_image_info()
        assert len(images)==len(article.select('img')), n
        for image in images:
            assert page.rect.contains(pdf.Rect(image['bbox'])),n
        for span in page.get_texttrace():
            assert page.rect.contains(pdf.Rect(span['bbox'])),(n,span['bbox'])
            assert all(gid!=0 or chr(cp).isspace() for cp,gid,*_ in span['chars']),n
        for block in page.get_text('blocks'):
            assert page.rect.contains(pdf.Rect(block[:4])), (n,block)
        for t in article.select('svg title'): # accessibility labels aren't painted text
            t.decompose()
        txt=page.get_text(flags=TEXT)
        assert not re.search(r'[$\x00\ufffd]|\[R\d+\]|\*\*|\!\[|\|---|file://|/tmp/',txt),n
        expected,actual=inventory(article.text),inventory(txt)
        assert expected==actual,(n,expected-actual,actual-expected)
        assert (n==1 and images) or actual.total()>60, (n,actual.total())
        assert min(page.get_pixmap(dpi=22,colorspace=pdf.csGRAY).samples) < 160,n
        check_links(page,article,info,plan['destinations'])
        for table,boxes in zip(article.select('.recipe'), info['formulas'],strict=True):
            assert table.find_previous('h2').parent.parent is article.select_one('.flow')
            cells=[[read_cell(page,cell) for cell in row] for row in boxes]
            extracted.append((n,cells))
    assert set(fonts.values())=={'Vazirmatn-Regular','Vazirmatn-ExtraBold'},fonts
    assert all(doc.extract_font(xref)[-1] for xref in fonts)
    return extracted


def num(text):
    assert re.fullmatch(r'[۰-۹]+٫[۰-۹]{2}',text),text
    return Decimal(text.replace('٫','.'))


def totals(rows):
    percents=[num(r[2]) for r in rows]
    grams=[num(r[3]) for r in rows]
    assert all(p>0 and p*10==g for p,g in zip(percents,grams,strict=True))
    assert sum(percents[:-1])==percents[-1]==100 and sum(grams[:-1])==grams[-1]==1000
    return percents[-1],grams[-1]


def check_formulas(html, extracted):
    data=load(BOOK/'formules.json')
    designs,stocks=data['designs'],data['stocks']
    assert data['validated'] is False and data['batch_g']==1000
    assert len(designs)==len(extracted)==8
    balance=data['mass_balance']
    assert Decimal(balance['reserve_from_direct_aqua_g'])==10
    assert not Decimal(balance['extra_adjuster_at_reference_g']) and not balance['optional_ingredients']
    for name,stock in stocks.items():
        assert list(stock)==name.split(', ') and sum(map(Decimal,stock.values()))==100
    md='\n'.join(p.read_text() for p in sources() if p.name.startswith(('13-','14-')))
    # Appendix 3 totals are a second representation, by phase, not a recipe.
    appendix=html.find(id='s19-3').find_next('table')
    phase_table={row.td.text:[c.text for c in row.select('td')[1:]] for row in appendix.select('tbody tr')}
    assert list(phase_table)==[d['id'] for d in designs]
    purchases=Counter()
    analytical_water=Decimal(0)
    results=[]
    for i,(design,table,(page,cells)) in enumerate(zip(designs,html.select('.recipe'),extracted,strict=True),1):
        code=f'F{i:02d}'
        assert design['id']==code
        title=code+' — '+design['title']
        assert table.find_previous('h2').text==title
        section=md.split('## '+title+'\n')[1].split('\n## ')[0]
        assert design['ph_target'] in section and all(x in section for x in ['پاسکال','pH','چشم','پمپ','پایداری','فنوکسی‌اتانول'])
        raw=section.strip().split('\n\n')[0].splitlines()
        written=[[v.strip() for v in line.strip('|').split('|')] for line in raw[2:]]
        printed=[[td.text for td in row.select('td')] for row in table.select('tbody tr')]
        assert written==printed,code
        pct,grams=totals(cells)
        assert totals(written)==totals(printed)==(pct,grams)
        assert len(cells)==len(written)==len(design['rows'])+1
        phase_grams=Counter()
        expanded=Counter()
        for row,values,rendered in zip(design['rows'],written[:-1],cells[:-1],strict=True):
            phase,inci,percent,g,grade=values
            assert [phase,inci,grade]==[row['phase'],row['inci'],row['grade']]
            assert num(percent)==Decimal(row['pct'])
            assert values[:4]==rendered[:4] and inventory(grade)==inventory(rendered[4]),(code,values,rendered)
            phase_grams[phase]+=num(g)
            purchases[(inci,grade)]+=num(g)
            for name,part in stocks.get(inci,{inci:'100'}).items():
                expanded[name]+=num(g)*Decimal(part)/100
        subtotal=[fa(phase_grams[k]) if k in phase_grams else '—' for k in 'ABCD']
        assert subtotal+[fa(grams)]==phase_table[code],code
        assert sum(expanded.values())==grams
        analytical_water+=expanded['Aqua']
        if code=='F06':
            assert expanded['Acetyl Hexapeptide-8']==Decimal('.020')
            assert expanded['Caprylyl Glycol']==Decimal('.20') and expanded['Aqua']==Decimal('924.48')
        if code=='F07':
            assert expanded['Sodium Hydroxide']==Decimal('1.18') and expanded['Aqua']==Decimal('917.52')
        results.append(dict(id=code,page=page,inputs=len(cells)-1,pct=str(pct),grams=str(grams)))
    assert len(purchases)==29 and sum(purchases.values())==8000
    assert sum(g for (inci,_),g in purchases.items() if inci=='Aqua')==Decimal('6973.60')
    assert analytical_water==7024
    return results


def main():
    qa=workdir()
    published='--published' in sys.argv
    plan=load(qa/'layout.json')
    toc=outline(plan)
    folder=BOOK if published else qa
    html_file=folder/'livre.html'
    pdf_file=folder/(BOOK.name+'.pdf')
    if not published:
        finish(qa/'print.pdf',pdf_file,toc)
    html=BeautifulSoup(html_file.read_text(),'html.parser')
    with pdf.open(pdf_file) as doc:
        pages=check_book(html,doc,plan,toc)
        check_manuscript(html)
        formula_cells=check_pages(doc,pages,plan)
        formulas=check_formulas(html,formula_cells)
        stats=dict(mots=word_count(html),tableaux=len(html.select('table')),svg=len(html.select('svg')),
                   photos=len(html.select('figure img')),chapitres=18,sections=len(html.select('.flow h2')),
                   pagesReelles=len(doc),pagesReellesPdf=len(doc),formules=len(formulas),
                   sources=len(html.select('.biblio')),doi=len(html.select('a[href^="https://doi.org/"]')),
                   pmid=len(html.select('a[href^="https://pubmed.ncbi.nlm.nih.gov/"]')),appendices=len(html.select('h2[id^=s19-]')),glossaire=160,
                   signets=len(toc),liensInternes=len(html.select('a[href^="#"]')),
                   liensExternes=len(html.select('a[href^="https://"]')))
    report=dict(slug=BOOK.name,stats=stats,formulas=formulas,min_usage=min(p['usage'] for p in plan['pages'][2:]),
                pdf_sha256=digest(pdf_file),html_sha256=digest(html_file))
    if published:
        # The PDF timestamp and document ID may change across runs. Compare the
        # installed PDF to its release checksum and the HTML to a fresh pagination.
        assert digest(qa/'livre.html')==report['html_sha256']
        assert META['pdfSha256']==report['pdf_sha256'] and META['stats']==stats
        entry,=[b for b in load(ROOT/'data/books.json') if b['slug']==BOOK.name]
        assert entry['pages']==stats['pagesReellesPdf'] and entry['fichier']==pdf_file.name
        assert entry['titre']==TITLE and entry['sousTitre']==SUBTITLE==META['sousTitre']
        assert entry['sommaire']==[h.text for h in html.select('.open h1')]
        assert META['chapitres']==[str(p.relative_to(BOOK)) for p in sources()]
    else:
        (qa/'qa.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__=='__main__':
    main()
