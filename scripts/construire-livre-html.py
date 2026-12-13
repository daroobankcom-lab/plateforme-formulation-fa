#!/usr/bin/env python3
# scripts/construire-livre-html.py — ساخت livre.html از chapitres/*.md + meta.json
# الگو: content/livres/aloe-vera-fa/livre.html (ساختار .couverture/.page-titre/.toc + h1های مستقیمِ body)
# سازگار با scripts/generer-tous-pdf.mjs (file:// + پرس‌وجوی .toc ol li a و body > h1)

import json, re, sys, html, os, glob

BOOK_DIR = sys.argv[1] if len(sys.argv) > 1 else 'content/livres/emulsionha-paedari-fa'
STYLE_PATH = sys.argv[2] if len(sys.argv) > 2 else os.path.join(BOOK_DIR, 'livre-style.css')

if os.path.basename(os.path.abspath(BOOK_DIR)) in ('grooming-mardane-fa', 'shampoo-zed-shure-fa'):
    raise SystemExit('این عنوان با build.py و خروجی نامزد کنترل‌شده ساخته می‌شود؛ از بازنویسی livre.html رسمی با سازندهٔ عمومی خودداری شد.')

meta = json.load(open(os.path.join(BOOK_DIR, 'meta.json'), encoding='utf-8'))
titre = meta['titre']; sous = meta.get('sousTitre', ''); auteur = meta.get('auteur', '')
couverture = meta.get('couverture', '')

def esc(s):
    return html.escape(s, quote=True)

def inline(s):
    s = esc(s)
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
    s = re.sub(r'\[([^]\n]+)\]\(([^\s)]+)\)', lambda m: f'<a href="{m.group(2)}">{m.group(1)}</a>', s)
    s = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'(?<!\*)\*([^*\s][^*]*)\*(?!\*)', r'<em>\1</em>', s)
    return s

def img_html(alt, src):
    src = src.strip()
    w = ''
    if ' =' in src:
        s2, wpart = src.rsplit(' =', 1)
        if wpart.strip().isdigit():
            src, w = s2.strip(), f' width="{wpart.strip()}"'
    src = src.replace('../images/', 'images/')
    wattr = (w + ' ') if w else ''
    return f'<figure class="illustration">\n  <img alt="{esc(alt)}" src="{esc(src)}" {wattr}/>\n</figure>'

def table_html(rows):
    # rows: list of list of cell strings (row separator حذف شده)
    head = rows[0]; body = rows[1:]
    formula = 'درصد وزنی' in head and any('جزء' in cell for cell in head)
    out = ['<div class="table-scroll formula">' if formula else '<div class="table-scroll">', '<table>', '<thead><tr>']
    out += [f'<th>{inline(c)}</th>' for c in head]
    out.append('</tr></thead>')
    out.append('<tbody>')
    for r in body:
        out.append('<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in r) + '</tr>')
    out.append('</tbody></table></div>')
    return '\n'.join(out)

def split_row(line):
    line = line.strip()
    if line.startswith('|'): line = line[1:]
    if line.endswith('|'): line = line[:-1]
    return [c.strip() for c in line.split('|')]

NUM = r'(?:[۰-۹0-9]+)[.)]'

def li_dir(text):
    """Une entrée surtout latine (référence bibliographique) doit être composée
    de gauche à droite, sinon le rendu rogne la fin de ligne."""
    plain = re.sub(r'<[^>]+>', '', text)
    latin = len(re.findall(r'[A-Za-z]', plain))
    rtl = len(re.findall(r'[\u0600-\u06ff]', plain))
    return ' dir="ltr" class="li-ltr"' if latin > rtl else ''


def md_to_html(md, chapter_id=''):
    # Preserve bold spans that were wrapped across editorial source lines.
    md = re.sub(r'\*\*([^*]+?)\*\*',
                lambda m: '**' + re.sub(r'\s*\n\s*', ' ', m.group(1)) + '**',
                md, flags=re.S)
    lines = md.splitlines()
    out = []
    i = 0
    n = len(lines)
    while i < n:
        line = lines[i]
        if not line.strip():
            i += 1; continue
        if re.match(r'^<!--.*-->$', line.strip()):
            i += 1; continue
        # heading
        m = re.match(r'^(#{1,4})\s+(.*)$', line)
        if m:
            lvl = len(m.group(1)); txt = m.group(2).strip()
            ref = re.match(r'^(R[0-9]{2})\s*—', txt)
            if ref:
                hid = 'ref-' + ref.group(1)
            elif chapter_id:
                hid = chapter_id + '-s' + str(i + 1)
            else:
                hid = ''
            attr = f' id="{hid}"' if hid else ''
            out.append(f'<h{lvl}{attr}>{inline(txt)}</h{lvl}>')
            i += 1; continue
        # blockquote (including multiline source)
        if line.lstrip().startswith('>'):
            quote = []
            while i < n and lines[i].lstrip().startswith('>'):
                quote.append(re.sub(r'^\s*>\s?', '', lines[i]))
                i += 1
            out.append(f'<blockquote><p>{inline(" ".join(quote))}</p></blockquote>')
            continue
        # image (تنها در خط)
        m = re.match(r'^!\[([^\]]*)\]\(([^)]+)\)\s*$', line.strip())
        if m:
            out.append(img_html(m.group(1), m.group(2)))
            i += 1; continue
        # table
        if line.strip().startswith('|'):
            rows = []
            while i < n and lines[i].strip().startswith('|'):
                cells = split_row(lines[i])
                if not re.match(r'^:?-{3,}:?$', cells[0].strip() or '---'):
                    rows.append(cells)
                i += 1
            if rows:
                out.append(table_html(rows))
            continue
        # bullet list
        if re.match(r'^[-*]\s+', line.strip()):
            out.append('<ul>')
            while i < n and re.match(r'^[-*]\s+', lines[i].strip()):
                item = re.match(r'^[-*]\s+(.*)$', lines[i].strip()).group(1)
                i += 1
                while i < n and lines[i].strip() and lines[i].startswith(('  ', '\t')) and not re.match(r'^[-*]\s+', lines[i].strip()):
                    item += ' ' + lines[i].strip(); i += 1
                out.append(f'<li{li_dir(item)}>{inline(item)}</li>')
            out.append('</ul>')
            continue
        # ordered list (فارسی/لاتین)
        if re.match(rf'^{NUM}\s+', line.strip()):
            out.append('<ol>')
            while i < n and re.match(rf'^{NUM}\s+', lines[i].strip()):
                item = re.match(rf'^{NUM}\s+(.*)$', lines[i].strip()).group(1)
                i += 1
                while i < n and lines[i].strip() and lines[i].startswith(('  ', '\t')) and not re.match(rf'^{NUM}\s+', lines[i].strip()):
                    item += ' ' + lines[i].strip(); i += 1
                out.append(f'<li{li_dir(item)}>{inline(item)}</li>')
            out.append('</ol>')
            continue
        # hr
        if re.match(r'^-{3,}$', line.strip()):
            out.append('<hr />'); i += 1; continue
        # paragraph (خطوط پیوسته)
        para = [line.strip()]
        i += 1
        while i < n and lines[i].strip() and not re.match(r'^(#{1,4}\s|>|\||!\[|[-*]\s|' + NUM + r'\s)', lines[i].strip()):
            # خط پیوسته: جملهٔ ادامه‌دار (شروع با «،» یا بدون نقطهٔ پایانی)
            para.append(lines[i].strip())
            i += 1
        # ادغام هوشمند: اگر خط قبل با «—» یا «،» یا بدون نقطه تمام شده، بچسبان
        text = ''
        for p in para:
            if text and not re.search(r'[.!?!:؛»]\s*$', text):
                text += ' ' + p
            else:
                text = (text + '\n' + p) if text else p
        # پاراگراف چندخطی: خطوط را با <br> در جای زاویهٔ ادامه نگه می‌داریم؟ ساده: فقط متن
        out.append(f'<p>{inline(text)}</p>')
    return '\n'.join(out)

def slugify(s, idx):
    s = re.sub(r'[^\u0600-\u06ff\w\s-]', '', s)
    s = re.sub(r'[\s_]+', '-', s).strip('-')
    return f'c{idx}-{s}'[:80]

# ── متن پیشین و فصل‌ها
chapters = meta.get('chapitres') or [p['chapter'] for p in meta.get('parts', [])]
# frontMatter est une liste de chapitres pour certains livres, un dict de
# métadonnées (préface, copyright…) pour d'autres : on n'itère que les listes.
_fm = meta.get('frontMatter', [])
front_matter = _fm if isinstance(_fm, list) else []
# frontMatter sous forme de dict : pages de droits / d'identification /
# « à propos de l'auteur » + préface, à rendre comme sections dédiées.
fm_dict = _fm if isinstance(_fm, dict) else {}
toc_entries = []
front_html = []
chapter_html = []

def render_chapter(rel, idx, destination):
    path = os.path.join(BOOK_DIR, rel)
    md = open(path, encoding='utf-8').read().strip()
    lines = md.splitlines()
    title = re.sub(r'^#\s+', '', lines[0]).strip()
    body_md = '\n'.join(lines[1:])
    sid = f'{meta["chapterIdPrefix"]}-{idx:02d}' if meta.get('chapterIdPrefix') else slugify(title, idx)
    toc_entries.append((sid, title))
    destination.append(f'<section class="chapter" id="{sid}"><h1>{inline(title)}</h1>\n{md_to_html(body_md, sid)}</section>')

# la page « à propos de l'auteur » est rendue depuis frontMatter.about :
# on ne la compte pas deux fois dans les chapitres
_about = fm_dict.get('about')
if _about:
    chapters = [c for c in chapters if c != _about]
# la préface n'est pas listée dans `chapitres` : on la place en tête
if fm_dict.get('preface') and fm_dict['preface'] not in front_matter:
    front_matter = [fm_dict['preface']] + front_matter

for idx, rel in enumerate(front_matter):
    render_chapter(rel, idx, front_html)
# séparateurs de parties (comme les pages de partie du PDF)
_parts = meta.get('parts') or []
_part_par_chapitre = {}
for _i, _p in enumerate(_parts):
    if _p.get('chapter'):
        _part_par_chapitre.setdefault(_p['chapter'], (_i, _p))
_parts_html = []

for idx, rel in enumerate(chapters, start=len(front_matter)):
    if rel in _part_par_chapitre:
        _pi, _p = _part_par_chapitre[rel]
        _pid = f'partie-{_pi + 1}'
        _parts_html.append(
            f'<section class="page-partie" id="{_pid}">\n'
            f'  <p class="pa-label">بخش</p>\n'
            f'  <h1>{inline(_p.get("title", ""))}</h1>\n'
            f'  <p class="pa-sub">{inline(_p.get("subtitle", ""))}</p>\n'
            f'  <p class="pa-ch">{esc(_p.get("chapters", ""))}</p>\n'
            f'</section>')
        toc_entries.append((_pid, _p.get('title', '')))
        chapter_html.append(_parts_html[-1])
    render_chapter(rel, idx, chapter_html)

# ── pages de droits, d'identification et « à propos de l'auteur » ──
fm_pages = ''
if fm_dict:
    _droit = ''.join(f'<p>{esc(l)}</p>\n' for l in fm_dict.get('copyright') or [])
    fm_pages += f'''<section class="page-copyright">
  <div class="cr-rule"></div>
  <h2>{esc(titre)}</h2>
  <p class="cr-sub">{esc(sous)}</p>
  <p class="cr-author">{esc(auteur)}</p>
  <p class="cr-col">{esc(meta.get('edition', ''))}</p>
{_droit}</section>
'''
    _ident = fm_dict.get('identification') or []
    if _ident:
        _rows = ''.join(f'<tr><td class="k">{esc(k)}</td><td class="v">{esc(v)}</td></tr>\n'
                        for k, v in _ident)
        fm_pages += f'''<section class="page-identification">
  <h2>شناسنامهٔ کتاب</h2>
  <div class="id-rule"></div>
  <table>
{_rows}</table>
  <p class="id-foot">این شناسنامه برای فهرست‌نویسی کتابخانه‌ای و ارجاع دقیق به نسخهٔ چاپی/دیجیتال تدوین شده است. شمارهٔ استاندارد بین‌المللی کتاب (ISBN) تنها پس از تخصیص رسمی توسط ناشر درج می‌شود و در این نسخه، عددی جایگزین آن نشده است.</p>
</section>
'''
    if _about:
        _aphoto = ''
        _pr = fm_dict.get('photo', '')
        if _pr:
            _base = os.path.basename(_pr)
            _local = os.path.join(BOOK_DIR, 'images', 'auteur', _base)
            if not os.path.exists(_local) and os.path.exists(_pr):
                os.makedirs(os.path.dirname(_local), exist_ok=True)
                with open(_pr, 'rb') as _fi, open(_local, 'wb') as _fo:
                    _fo.write(_fi.read())
            if os.path.exists(_local):
                _aphoto = f'  <img alt="تصویر نویسنده" src="images/auteur/{esc(_base)}" />\n'
        _amd = open(os.path.join(BOOK_DIR, _about), encoding='utf-8').read().strip()
        _amd = re.sub(r'^#\s+.+\n', '', _amd, count=1)
        _abio = md_to_html(_amd)
        fm_pages += f'''<section class="page-auteur">
  <h2>دربارهٔ نویسنده</h2>
{_aphoto}  <p class="au-name">{esc(auteur)}</p>
  <p class="au-role">{esc(meta.get('auteurTitre', ''))}</p>
  <div class="au-rule"></div>
{_abio}</section>
'''

# ── فهرست
toc_pages = meta.get('tocPages') or {}
def toc_page(sid, title):
    value = str(toc_pages.get(sid, toc_pages.get(title, '')))
    return value.translate(str.maketrans('0123456789', '۰۱۲۳۴۵۶۷۸۹')) if meta.get('langue') == 'fa' else value
toc_items = ''.join(f'<li><a href="#{sid}"><span class="toc-t">{esc(title)}</span><span class="toc-p">{esc(toc_page(sid, title))}</span></a></li>\n' for sid, title in toc_entries)
toc_section = f'''<section class="toc fm-toc">
  <h1>فهرست مطالب</h1>
  <ol>
{toc_items}</ol>
</section>'''

# ── صفحات پیش‌گفتار (در صورت وجود pageAuteur در meta) ──
pa = meta.get('pageAuteur') or {}
pa_sections = ''
if pa:
    edition = meta.get('edition', '')
    droit = ('تمامی حقوق مادی و معنوی این اثر متعلق به نویسنده است. هیچ بخشی از این کتاب '
             'بدون اجازهٔ کتبی نویسنده، به هر شکلی قابل بازتولید یا توزیع نیست.')
    mention = ('فرمول‌ها و روش‌های این کتاب جنبهٔ آموزشی دارند و پیش از عرضهٔ تجاری، باید '
               'از نظر ایمنی، پایداری و انطباق با مقررات بازار هدف ارزیابی شوند. این کتاب '
               'جایگزین مشورت پزشکی نیست.')
    photo_html = ''
    photo_rel = pa.get('photo', '')
    if photo_rel:
        base = os.path.basename(photo_rel)
        local = os.path.join(BOOK_DIR, 'images', 'auteur', base)
        if not os.path.exists(local) and os.path.exists(photo_rel):
            os.makedirs(os.path.dirname(local), exist_ok=True)
            with open(photo_rel, 'rb') as fi, open(local, 'wb') as fo:
                fo.write(fi.read())
        if os.path.exists(local):
            photo_html = f'  <img alt="تصویر نویسنده" src="images/auteur/{esc(base)}" />\n'
    bio_html = ''.join(f'  <p class="au-bio">{esc(b)}</p>\n' for b in pa.get('bio') or [])
    pa_sections = f'''<section class="page-copyright">
  <div class="cr-rule"></div>
  <h2>{esc(titre)}</h2>
  <p class="cr-sub">{esc(sous)}</p>
  <p class="cr-author">{esc(auteur)}</p>
  <p class="cr-col">{esc(edition)}</p>
  <p>{esc(droit)}</p>
  <p>{esc(mention)}</p>
  <p class="cr-foot">{esc(pa.get('collection', ''))}</p>
</section>
<section class="page-auteur">
  <p class="au-series">{esc(pa.get('collection', ''))}</p>
  <h2>دربارهٔ نویسنده</h2>
{photo_html}  <p class="au-name">{esc(auteur)}</p>
  <p class="au-role">{esc(meta.get('auteurTitre', ''))}</p>
  <div class="au-rule"></div>
{bio_html}</section>
'''

# ترتیب: جلد ← صفحهٔ عنوان ← (حقوق ← نویسنده) ← متن پیشین ← پیش‌گفتار ← فهرست ← بقیه
_head = ([pa_sections] if pa_sections else []) + ([fm_pages] if fm_pages else [])
if meta.get('tocBeforeContent'):
    body_parts = _head + [toc_section] + (front_html if front_html else []) + chapter_html
elif front_html:
    body_parts = _head + [chr(10).join(front_html), toc_section, chr(10).join(chapter_html)]
else:
    body_parts = (_head + chapter_html[:1] + [toc_section] + chapter_html[1:]
                  if chapter_html else _head + [toc_section])

# ── front matter éventuel placé AVANT le sommaire (meta.frontMatterAvantSommaire)
n_fm = int(meta.get('frontMatterAvantSommaire', 0) or 0)
n_fm = max(0, min(n_fm, len(chapter_html)))
fm_html = chr(10).join(chapter_html[:n_fm])
rest_html = chr(10).join(chapter_html[n_fm:])

css = (open(STYLE_PATH, encoding='utf-8').read()
       if os.path.exists(STYLE_PATH) else '')
# فونت بدنه: وزیرمتن برای فارسی
css = css.replace("body { font-family: Georgia, 'Times New Roman', serif;",
                  "body { font-family: Vazirmatn, Tahoma, 'Noto Naskh Arabic', 'DejaVu Sans', serif;")

html_doc = f'''<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{esc(titre)}</title>
<meta name="description" content="{esc((sous or titre)[:157])}" />
<meta name="author" content="{esc(auteur)}" />
<meta property="og:type" content="book" />
<meta property="og:title" content="{esc(titre)}" />
<meta property="og:description" content="{esc((sous or titre)[:157])}" />
<meta property="og:image" content="{esc(couverture)}" />
<meta name="book:title:english" content="{esc(meta.get('titreAnglais', ''))}" />
<meta name="robots" content="index, follow" />
<link rel="stylesheet" href="livre-style.css" />
</head>
<body>
<section class="couverture">
  <img alt="جلد کتاب {esc(titre)}" src="{esc(couverture)}" />
  <h1>{esc(titre)}</h1>
  <p class="sous">{esc(sous)}</p>
  <p class="auteur">{esc(auteur)}</p>
</section>
<section class="page-titre">
  <h1>{esc(titre)}</h1>
  <p class="sous">{esc(sous)}</p>
  <p class="titre-en">{esc(meta.get('titreAnglais', ''))}</p>
  <p class="auteur">{esc(auteur)}</p>
  <p class="auteur-titre">{esc(meta.get('auteurTitre', ''))}</p>
</section>
{chr(10).join(body_parts)}
</body>
</html>
'''

out_path = os.path.join(BOOK_DIR, 'livre.html')
html_doc = '\n'.join(line.rstrip() for line in html_doc.split('\n'))
open(out_path, 'w', encoding='utf-8').write(html_doc)
print(f'livre.html ساخته شد: {out_path} ({len(html_doc):,} بایت، {len(chapters)} فصل)')
