"""Book-scoped preflight and candidate-artifact gate; never reads/writes official outputs."""
from collections import Counter
from decimal import Decimal
import json
import re
import sys
from pathlib import Path

from bs4 import BeautifulSoup
import pymupdf

HERE = Path(__file__).resolve().parent
BOOK = HERE.parent
sys.path.insert(0, str(HERE))
import plates
import workshop


def fail(condition, message):
    if not condition:
        raise AssertionError(message)


def audit_pair_claims(pairs, panel):
    """Lock the high-risk quantitative contrasts that required human correction."""
    by_pair = {frozenset(row[:2]): row for row in pairs}

    def note(a, b):
        return by_pair[frozenset((str(a), str(b)))][3]

    def shared(a, b):
        return set(panel[str(a)]['levels']) & set(panel[str(b)]['levels'])

    def mean(mid, dilution):
        return Decimal(str(panel[str(mid)]['levels'][str(dilution)]['average']))

    def detected(mid, dilution):
        return panel[str(mid)]['levels'][str(dilution)]['detected']

    checks = 0
    text = note(273, 298)
    fail('۱:۱٬۰۰۰' in text and 'به‌مراتب بیشتر' in text and
         shared(273, 298) == {'10', '1000'} and
         detected(298, 1000) == 49 and detected(273, 1000) == 29,
         'Pair 273|298 must describe the larger 1:1,000 detection count accurately')
    checks += 1

    text = note(102, 103)
    fail(shared(102, 103) == {'1000'} and '10' not in panel['102']['levels'] and
         mean(103, 10) == Decimal('77.47') and mean(102, 1000) == Decimal('61.24') and
         mean(103, 1000) == Decimal('51.22') and 'هم‌غلظت نیست' in text,
         'Pair 102|103 must distinguish the unmatched strongest dilution from the shared one')
    checks += 1

    text = note(93, 99)
    fail(shared(93, 99) == {'1000'} and mean(99, 10) == Decimal('80.75') and
         mean(93, 1000) == Decimal('60.42') and mean(99, 1000) == Decimal('24.96') and
         'هم‌نام نیستند' in text and 'میانگین الکل بیشتر است' in text,
         'Pair 93|99 must distinguish unmatched maxima from the common dilution')
    checks += 1

    text = note(171, 24)
    fail(mean(171, 1000) == Decimal('61.02') and mean(24, 1000) == Decimal('60.93') and
         '۶۱٫۰۲' in text and '۶۰٫۹۳' in text and 'هر دو ۶۱' in text,
         'Pair 171|24 rounded-mean statement changed')
    checks += 1

    text = note(343, 339)
    fail(mean(343, 1000) == Decimal('70.55') and mean(339, 1000) == Decimal('71.29') and
         '۷۰٫۵۵' in text and '۷۱٫۲۹' in text and 'هر دو ۷۱' in text,
         'Pair 343|339 rounded-mean statement changed')
    checks += 1

    text = note(331, 333)
    fail(shared(331, 333) == {'1000'} and mean(331, 1000) == Decimal('60.29') and
         mean(333, 1000) == Decimal('32.98') and mean(333, 10) > mean(331, 1000) and
         'بیشینه‌های ثبت‌شده در رقت‌های متفاوت‌اند' in text and
         'متیل‌فوروات از اتیل‌فوروات بیشتر است' in text,
         'Pair 331|333 must distinguish the shared-dilution order from unmatched maxima')
    checks += 1

    text = note(323, 480)
    fail(shared(323, 480) == {'1000'} and mean(323, 1000) == Decimal('22.09') and
         mean(323, 100000) == Decimal('31.35') and
         detected(323, 100000) < detected(323, 1000) and
         'میانگین شدت در رقت دوم بالاتر رفته' in text,
         'Pair 323|480 must preserve the limonene mean/detection divergence')
    checks += 1

    text = note(235, 144)
    fail(mean(235, 100000) > mean(235, 1000) and
         detected(235, 100000) > detected(235, 1000) and
         'در رقت دوم هم تشخیص و هم میانگین بیشتری' in text,
         'Pair 235|144 dilution reversal statement changed')
    checks += 1

    text = note(356, 408)
    fail(detected(408, 1000) == 26 and '۲۶ نفر از ۵۵ نفر' in text and
         'نه بلانکِ بی‌بو' in text,
         'Pair 356|408 must retain the water-stimulus denominator and caveat')
    checks += 1

    text = note(311, 313)
    fail(mean(311, 1000) > mean(313, 1000) and mean(311, 100000) < mean(313, 100000) and
         'وارونه شده است' in text,
         'Pair 311|313 must retain the cross-dilution rank reversal')
    checks += 1

    text = note(50, 143)
    fail(mean(143, 10) > mean(50, 10) and mean(143, 1000) < mean(50, 1000) and
         'برعکس است' in text,
         'Pair 50|143 must retain the cross-dilution rank reversal')
    checks += 1

    text = note(145, 168)
    fail(mean(145, 1000) > mean(168, 1000) and mean(145, 100000) < mean(168, 100000) and
         'در یک‌هزارم شدت ایزوآمیل بالاتر و در یک‌صدهزارم پایین‌تر است' in text,
         'Pair 145|168 must retain the cross-dilution rank reversal')
    checks += 1

    text = note(447, 461)
    drop_guaiacol = mean(447, 100000) - mean(447, 10000000)
    drop_derivative = mean(461, 100000) - mean(461, 10000000)
    fail(drop_derivative > drop_guaiacol and 'افت میانگین بیشتری برای مشتق متیله دارد' in text,
         'Pair 447|461 dilution-drop comparison changed')
    checks += 1

    text = note(47, 352)
    fail(detected(47, 1000) == 52 and detected(352, 1000) == 36 and
         '۵۲ نفر' in text and '۳۶ نفر' in text,
         'Pair 47|352 detection counts changed')
    checks += 1
    return checks


def preflight():
    chapters = sorted((BOOK/'chapitres').glob('[0-9][0-9]-*.md'))
    titles = {p.name[:2]:p.read_text().splitlines()[0][2:] for p in chapters}
    fail(len(titles) == len(chapters), 'Duplicate chapter prefix')
    fail(all(p.read_text().splitlines()[0].startswith('# ') for p in chapters), 'Bad chapter H1')
    main = [n for n in titles if 1 <= int(n) <= 16]
    fail(len(main) == 16 and main == [f'{i:02}' for i in range(1,17)], 'The book must have 16 numbered main chapters')
    for n in ('00','17','18','19','20','21'):
        fail(n in titles, f'Missing front matter or appendix {n}')
    fail([p.name[:2] for p in chapters] == sorted(titles), 'Chapter order')
    for chapter in chapters:
        lines=chapter.read_text().splitlines()
        for i in range(1,len(lines)-1):
            embedded_table=(lines[i].startswith('|') and lines[i-1].startswith('|') and
                            lines[i+1].startswith('|') and not lines[i+1].strip('|:- '))
            fail(not embedded_table, f'Adjacent Markdown tables need a blank separator: {chapter.name}:{i+1}')

    refs = {}
    for line in (BOOK/'donnees/sources.txt').read_text().splitlines():
        if not line or line.startswith('## '):
            continue
        cells = line.split('|')
        fail(len(cells) == 4 and cells[0].isdigit(), f'Bad source row: {line[:80]}')
        fail(cells[0] not in refs, f'Duplicate source ID {cells[0]}')
        refs[cells[0]] = cells[1]
    citations, assets = set(), set()
    allowed_markers = {'@@author','@@materials','@@caps','@@atlas','@@sources'}
    for chapter in chapters:
        text = chapter.read_text()
        citations.update(re.findall(r'\[(\d{1,3})\]', text))
        for match in re.finditer(r'!\[[^\]]*\]\(([^)]+)\)', text):
            rel = match.group(1)
            path = (chapter.parent/rel).resolve()
            fail(path.is_relative_to(BOOK/'images') and path.is_file(), f'Missing/unsafe image in {chapter.name}: {rel}')
            assets.add(path)
        for marker in re.findall(r'^@@[^\s]+', text, re.M):
            fail(marker in allowed_markers or re.fullmatch(r'@@F[1-9]', marker),
                 f'Unknown generator marker {marker} in {chapter.name}')
    missing = citations-set(refs)
    fail(not missing, f'Citations without bibliography entries: {sorted(missing)}')

    data = json.loads((BOOK/'donnees/atelier.json').read_text())
    fail(data['status'] == 'پیشنهادی و نیازمند بررسی اسناد ایمنی', 'Formula safety disclaimer changed')
    fail(len(data['forms']) == 9, 'Expected nine complete teaching designs')
    for form in data['forms']:
        conc = {k:Decimal(v) for k,v in form['concentrate'].items()}
        product = {k:Decimal(v) for k,v in form['product'].items()}
        fail(sum(conc.values()) == sum(product.values()) == Decimal('100'), f"{form['id']} mass balance")
        rendered = workshop.formula(form)
        fail('۱۰۰٫۰۰' in rendered, f"{form['id']} did not render its 100% balance")
    workshop.register()
    workshop.screening()

    pairs = [row.split('|') for row in (BOOK/'donnees/pairs.txt').read_text().splitlines()]
    fail(len(pairs) == 99 and all(len(row) == 4 for row in pairs), 'Pair table shape')
    pair_ids = [item for row in pairs for item in row[:2]]
    fail(len(pair_ids) == len(set(pair_ids)) == 198, 'Pairs must use 198 distinct molecules')
    panel = json.loads((BOOK/'donnees/panel.json').read_text())
    fail(set(panel) == set(pair_ids), 'Panel and comparison identities differ')
    pair_claims = audit_pair_claims(pairs, panel)
    expected = {'10':(47,2344), '1000':(181,8440), '100000':(151,5474), '10000000':(17,557)}
    condition_count = Counter()
    detections = Counter()
    for mid,row in panel.items():
        fail(row['cas'].count('-') == 2, f'Bad CAS formatting: {mid}')
        levels = row['levels']
        fail(len(levels) == 2, f'Expected two dilutions: {mid}')
        for dilution, stat in levels.items():
            condition_count[dilution] += 1
            detections[dilution] += stat['detected']
            fail(0 <= stat['detected'] <= 55, f'Detection denominator: {mid}/{dilution}')
            fail(len(stat['hist']) == 10 and sum(stat['hist']) == 55, f'Intensity histogram: {mid}/{dilution}')
            fail(0 <= stat['average'] <= 100, f'Mean intensity: {mid}/{dilution}')
            fail(len(stat['quartiles']) == 3 and all(0 <= x <= 100 for x in stat['quartiles']),
                 f'Intensity quantiles: {mid}/{dilution}')
            fail(stat['pleasant'] is None or 0 <= stat['pleasant'] <= 100, f'Pleasantness: {mid}/{dilution}')
            fail(len(stat['terms']) == 4 and all(0 <= int(t) < 20 and 0 < n <= stat['detected'] for t,n in stat['terms']),
                 f'Descriptor denominator: {mid}/{dilution}')
    fail(dict(condition_count) == {k:v[0] for k,v in expected.items()}, f'Dilution counts changed: {condition_count}')
    fail(dict(detections) == {k:v[1] for k,v in expected.items()}, f'Detection totals changed: {detections}')
    intersections = Counter(tuple(sorted(set(panel[a]['levels']) & set(panel[b]['levels']))) for a,b,_,_ in pairs)
    fail(intersections == Counter({('1000','100000'):49, ('10','1000'):10, ('1000',):26,
                                   ('100000',):10, ('100000','10000000'):3, ():1}),
         f'Pair overlap counts changed: {intersections}')
    atlas = (BOOK/'chapitres/17-atlas.md').read_text()
    fail('از ۹۹ مقایسه، ۶۲ جفت دو رقت مشترک دارند، ۳۶ جفت یک رقت مشترک' in atlas and
         '۵۹ جفت' not in atlas and '۳۹ جفت' not in atlas,
         'Atlas overlap prose disagrees with computed pair counts')
    dilutions_2 = [(k,r) for k,r in panel.items() if '1000' in r['levels'] and '100000' in r['levels']]
    increases = [(k,r['name']) for k,r in dilutions_2 if r['levels']['100000']['average'] > r['levels']['1000']['average']]
    equals = [(k,r['name']) for k,r in dilutions_2 if r['levels']['100000']['average'] == r['levels']['1000']['average']]
    fail(len(dilutions_2) == 134 and {k for k,_ in increases} == {'235','323','370'} and not equals,
         f'Intensity crossover audit changed: increases={increases}, equals={equals}')
    fail('هیچ‌یک از میانگین‌های گرد‌شدهٔ این ۱۳۴ نقطه دقیقاً روی خط برابری نیست' in atlas,
         'Atlas must report zero rounded mean ties')
    label = (BOOK/'chapitres/14-etiquette.md').read_text()
    for limit in ('۲٪','۰٫۵٪','۰٫۳٪','۰٫۰۰۱٪','۰٫۱٪'):
        fail(limit in label, f'Missing verified hexyl-salicylate limit: {limit}')
    fail((BOOK/'images/svg/intensity.svg').is_file(), 'Missing calculated intensity chart')
    return dict(chapters=len(main), appendices=4, formulas=len(data['forms']), pairs=len(pairs),
                pair_claims=pair_claims, molecules=len(panel), conditions=sum(condition_count.values()), citations=len(citations),
                references=len(refs), images=len(assets), increases=len(increases))


def check_candidate(folder):
    folder = Path(folder).resolve()
    pdf_path, html_path = folder/'atr-odkolon-fa.pdf', folder/'livre.html'
    layout_path = folder/'layout.json'
    fail(pdf_path.is_file() and html_path.is_file() and layout_path.is_file(), 'Candidate files missing')
    layout = json.loads(layout_path.read_text())
    fail(layout['pages'] >= 250, f"Actual PDF below the required 250 pages: {layout['pages']}")
    fail(not layout['errors'], f"Browser layout overflow/link errors: {layout['errors'][:4]}")
    fail(layout['mobileWidth'] <= 375, f"Mobile horizontal overflow: {layout['mobileWidth']}")
    soup = BeautifulSoup(html_path.read_text(), 'html.parser')
    ids = [tag['id'] for tag in soup.select('[id]')]
    fail(len(ids) == len(set(ids)), 'Duplicate HTML anchors')
    all_ids = set(ids)
    broken = [a.get('href') for a in soup.select('a[href^="#"]') if a['href'][1:] not in all_ids]
    fail(not broken, f'Broken HTML anchors: {broken[:8]}')
    fail(all(img.get('alt','').strip() for img in soup.select('img')), 'Image without alt text')
    sheets = soup.select('section.sheet')
    fail(len(sheets) == layout['pages'], 'HTML/PDF page count mismatch')
    text_words = 0
    for page in soup.select('section.sheet'):
        content = page.select_one('.content')
        if content:
            text_words += len(content.get_text(' ', strip=True).split())
    with pymupdf.open(pdf_path) as doc:
        fail(len(doc) == layout['pages'], 'PDF/Puppeteer page count mismatch')
        for n,page in enumerate(doc):
            rect=page.rect
            fail(abs(rect.width-595) < 1 and abs(rect.height-842) < 1, f'Page is not A4: {n+1} {rect}')
            if n:
                words = len(page.get_text().split())
                fail(words >= 120, f'Underfilled content page ({words} words): {n+1}')
        toc=doc.get_toc()
        fail(len(toc) >= 20, 'Bookmarks missing')
        h1=[t for level,t,_ in toc if level==1]
        fail(any('۱۶.' in t for t in h1) and any('پیوست' in t for t in h1), 'Main/appendix headings missing from bookmarks')
        links=sum(len(page.get_links()) for page in doc)
        fail(links > 500, f'PDF hyperlinks unexpectedly sparse: {links}')
        fonts=set()
        for page in doc:
            for f in page.get_fonts(full=True):
                fonts.add(f[3].lower())
        fail(any('vazirmatn' in f for f in fonts) and any('dejavu' in f for f in fonts), f'Embedded fonts missing: {fonts}')
        lang=doc.language
        fail(lang == 'fa' and doc.xref_get_key(doc.pdf_catalog(),'Lang') == ('string','fa'), f'PDF language metadata: {lang}')
        page_text='\n'.join(page.get_text() for page in doc)
        for required in ('تصمیم','پیوست الف','دفتر','واژه','کاربردی','موازنه'):
            fail(required in page_text, f'Content missing from extracted PDF: {required}')
        for prefix in ('۱۶. تصمیم دربارهٔ بچ','پیوست الف','پیوست ب','پیوست پ','پیوست ت'):
            fail(any(level == 1 and title.startswith(prefix) for level,title,_ in toc),
                 f'Missing main/appendix bookmark: {prefix}')
    return dict(pages=layout['pages'], html_words=text_words, layout_errors=len(layout['errors']),
                mobile_width=layout['mobileWidth'], pdf_links=links, bookmarks=len(toc), fonts=sorted(fonts))


if __name__ == '__main__':
    summary=preflight()
    print('BOOK PREFLIGHT PASS:', json.dumps(summary,ensure_ascii=False))
    if len(sys.argv)>1:
        print('CANDIDATE GATE PASS:', json.dumps(check_candidate(sys.argv[1]),ensure_ascii=False))
