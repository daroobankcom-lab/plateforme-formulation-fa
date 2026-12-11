#!/usr/bin/env python3
# scripts/construire-livre-html.py — ساخت livre.html از chapitres/*.md + meta.json
# الگو: content/livres/aloe-vera-fa/livre.html (ساختار .couverture/.page-titre/.toc + h1های مستقیمِ body)
# سازگار با scripts/generer-tous-pdf.mjs (file:// + پرس‌وجوی .toc ol li a و body > h1)

import json, re, sys, html, os, glob

BOOK_DIR = sys.argv[1] if len(sys.argv) > 1 else 'content/livres/emulsionha-paedari-fa'
STYLE_PATH = sys.argv[2] if len(sys.argv) > 2 else '/tmp/livre-style.css'

meta = json.load(open(os.path.join(BOOK_DIR, 'meta.json'), encoding='utf-8'))
titre = meta['titre']; sous = meta.get('sousTitre', ''); auteur = meta.get('auteur', '')
couverture = meta.get('couverture', '')

def esc(s):
    return html.escape(s, quote=False)

def inline(s):
    s = esc(s)
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
    s = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'(?<!\*)\*([^*\s][^*]*)\*(?!\*)', r'<em>\1</em>', s)
    return s

def img_html(alt, src):
    src = src.replace('../images/', 'images/')
    return f'<figure class="illustration">\n  <img alt="{esc(alt)}" src="{esc(src)}" />\n</figure>'

def table_html(rows):
    # rows: list of list of cell strings (row separator حذف شده)
    head = rows[0]; body = rows[1:]
    out = ['<div class="table-scroll">', '<table>', '<thead><tr>']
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

def md_to_html(md):
    lines = md.splitlines()
    out = []
    i = 0
    n = len(lines)
    while i < n:
        line = lines[i]
        if not line.strip():
            i += 1; continue
        # heading
        m = re.match(r'^(#{1,4})\s+(.*)$', line)
        if m:
            lvl = len(m.group(1)); txt = m.group(2).strip()
            out.append(f'<h{lvl}>{inline(txt)}</h{lvl}>')
            i += 1; continue
        # نقلقول
        if line.strip().startswith('>'):
            out.append('<blockquote>' + inline(line.strip().lstrip('> ').strip()) + '</blockquote>')
            i += 1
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
                out.append(f'<li>{inline(item)}</li>')
                i += 1
            out.append('</ul>')
            continue
        # ordered list (فارسی/لاتین)
        if re.match(rf'^{NUM}\s+', line.strip()):
            out.append('<ol>')
            while i < n and re.match(rf'^{NUM}\s+', lines[i].strip()):
                item = re.match(rf'^{NUM}\s+(.*)$', lines[i].strip()).group(1)
                out.append(f'<li>{inline(item)}</li>')
                i += 1
            out.append('</ol>')
            continue
        # hr
        if re.match(r'^-{3,}$', line.strip()):
            out.append('<hr />'); i += 1; continue
        # paragraph (خطوط پیوسته)
        para = [line.strip()]
        i += 1
        while i < n and lines[i].strip() and not re.match(r'^(#{1,4}\s|\||>|\[|[-*]\s|' + NUM + r'\s)', lines[i].strip()):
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

# ── ساخت صفحات آغازین، پیشگفتار، فهرست و متن اصلی
preliminaires = meta.get('pagesPreliminaires', [])
preface_rel = meta.get('preface', 'chapitres/00-pishgoftar.md')
photo_auteur = meta.get('photoAuteur', '')
chapters = [c for c in meta['chapitres'] if c != preface_rel]
toc_entries = []
sections_html = []
idx = 0


def render_section(rel, title, body_md, cls='', extra_top=''):
    global idx
    sid = slugify(title, idx)
    idx += 1
    toc_entries.append((sid, title))
    return (f'<section class="{cls}" id="{sid}">\n'
            f'<h1 id="{sid}-title">{inline(title)}</h1>\n'
            f'{extra_top}{md_to_html(body_md)}\n</section>')


for page in preliminaires:
    rel = page.get('fichier', '')
    md = open(os.path.join(BOOK_DIR, rel), encoding='utf-8').read().strip()
    lines = md.splitlines()
    title = re.sub(r'^#\s+', '', lines[0]).strip() if lines else page.get('titre', '')
    body = '\n'.join(lines[1:])
    extra = ''
    if page.get('type') == 'auteur' and photo_auteur:
        src = '/' + photo_auteur if photo_auteur.startswith('public/') else photo_auteur
        src = src.replace('public/', '', 1) if src.startswith('/public/') else src
        extra = ('<figure class="portrait"><img alt="Dr. Aria Moradkhani" '
                 f'src="{esc(src)}" /><figcaption>تصویر رسمی نویسنده</figcaption></figure>\n')
    sections_html.append(render_section(rel, title, body, 'front-matter', extra))

# پیشگفتار پیش از فهرست مطالب
preface_md = open(os.path.join(BOOK_DIR, preface_rel), encoding='utf-8').read().strip()
plines = preface_md.splitlines()
ptitle = re.sub(r'^#\s+', '', plines[0]).strip() if plines else 'پیشگفتار'
sections_html.append(render_section(preface_rel, ptitle, '\n'.join(plines[1:]), 'front-matter'))

# ── فهرست
toc_items = ''.join(f'<li><a href="#{sid}">{esc(title)}</a></li>\n' for sid, title in toc_entries)

# ── متن اصلی
for rel in chapters:
    md = open(os.path.join(BOOK_DIR, rel), encoding='utf-8').read().strip()
    lines = md.splitlines()
    title = re.sub(r'^#\s+', '', lines[0]).strip()
    body = '\n'.join(lines[1:])
    sections_html.append(render_section(rel, title, body, 'chapter'))

css = open(STYLE_PATH, encoding='utf-8').read()
# فونت بدنه: وزیرمتن برای فارسی
css = css.replace("body { font-family: Georgia, 'Times New Roman', serif;",
                  "body { font-family: Vazirmatn, Tahoma, 'Noto Naskh Arabic', 'DejaVu Sans', serif;")

html_doc = f'''<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="utf-8">
<title>{esc(titre)}</title>
<meta name="description" content="{esc((sous or titre)[:157])}" />
<meta name="author" content="{esc(auteur)}" />
<meta property="og:type" content="book" />
<meta property="og:title" content="{esc(titre)}" />
<meta property="og:description" content="{esc((sous or titre)[:157])}" />
<meta property="og:image" content="{esc(couverture)}" />
<meta name="robots" content="index, follow" />
<style>
{css}
</style>
</head>
<body>
<section class="couverture">
  <img alt="جلد کتاب" src="{esc(couverture)}" />
  <h1>{esc(titre)}</h1>
  <p class="sous">{esc(sous)}</p>
  <p class="auteur">{esc(auteur)}</p>
</section>
<section class="page-titre">
  <h1>{esc(titre)}</h1>
  <p class="sous">{esc(sous)}</p>
  <p class="auteur">{esc(auteur)}</p>
  <p class="edition">{esc(meta.get('edition', ''))}</p>
</section>
{chr(10).join(sections_html[:len(preliminaires)+1])}
<section class="toc">
  <h1>فهرست مطالب</h1>
  <ol>
{toc_items}</ol>
</section>
{chr(10).join(sections_html[len(preliminaires)+1:])}
</body>
</html>
'''

out_path = os.path.join(BOOK_DIR, 'livre.html')
open(out_path, 'w', encoding='utf-8').write(html_doc)
print(f'livre.html ساخته شد: {out_path} ({len(html_doc):,} بایت، {len(chapters)} فصل، {len(preliminaires)} صفحهٔ آغازین)')
