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
        m = re.match(r'^(#{1,3})\s+(.*)$', line)
        if m:
            lvl = len(m.group(1)); txt = m.group(2).strip()
            out.append(f'<h{lvl}>{inline(txt)}</h{lvl}>')
            i += 1; continue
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
        while i < n and lines[i].strip() and not re.match(r'^(#{1,3}\s|\||!\[|[-*]\s|' + NUM + r'\s)', lines[i].strip()):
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

# ── ساخت فصل‌ها
chapters = meta['chapitres']
toc_entries = []
chapter_html = []
for idx, rel in enumerate(chapters):
    path = os.path.join(BOOK_DIR, rel)
    md = open(path, encoding='utf-8').read()
    md = md.strip()
    # عنوان فصل = خط اول h1
    first = md.splitlines()[0]
    title = re.sub(r'^#\s+', '', first).strip()
    body_md = '\n'.join(md.splitlines()[1:])
    sid = slugify(title, idx)
    toc_entries.append((sid, title))
    chapter_html.append(f'<h1 id="{sid}">{inline(title)}</h1>\n{md_to_html(body_md)}')

# ── صفحات ابتدایی اختیاری (حقوق نشر + معرفی نویسنده) از meta
liminaires = []
if meta.get('pageDroits'):
    pd = meta['pageDroits']
    rows = ''.join(
        f'<div class="lim-row"><span>{esc(k)}</span><b>{esc(v)}</b></div>'
        for k, v in (
            ('عنوان', pd.get('titre', titre)),
            ('نویسنده', pd.get('auteur', auteur)),
            ('مجموعه', pd.get('collection', '')),
            ('زبان', pd.get('langue', '')),
            ('ویرایش', pd.get('edition', meta.get('edition', ''))),
        ))
    mentions = ''.join(f'<li>{esc(m)}</li>' for m in pd.get('mention', []))
    liminaires.append(f'''<section class="page-droits">
  <h1>صفحهٔ حقوق نشر و اطلاعات کتاب</h1>
  <div class="lim-block">{rows}</div>
  <ul class="lim-list">{mentions}</ul>
  <p class="lim-foot">{esc(pd.get('conception', ''))} — {esc(pd.get('copyright', ''))}</p>
</section>''')
if meta.get('pageAuteur'):
    pa = meta['pageAuteur']
    bio = ''.join(f'<p>{esc(b)}</p>' for b in pa.get('bio', []))
    photo = pa.get('photo', '')
    photo_html = f'<img class="au-photo" alt="{esc(pa.get("nom", auteur))}" src="/{esc(photo)}" />' if photo else ''
    liminaires.append(f'''<section class="page-auteur">
  <h1>دربارهٔ نویسنده</h1>
  {photo_html}
  <p class="au-name">{esc(pa.get('nom', auteur))}</p>
  <p class="au-role">{esc(pa.get('titre', ''))}</p>
  <p class="au-spec">{esc(pa.get('specialite', ''))}</p>
  <div class="au-bio">{bio}</div>
</section>''')

# ── فهرست
toc_items = ''.join(f'<li><a href="#{sid}">{esc(title)}</a></li>\n' for sid, title in toc_entries)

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
/* ── صفحات ابتدایی اختیاری ── */
.page-droits,.page-auteur{{page-break-after:always;break-after:page;padding:18mm 6mm}}
.page-droits h1,.page-auteur h1{{font-size:17pt;color:#12261f;margin:0 0 6mm;
  border-bottom:2.4pt solid #8a5a12;padding-bottom:3mm}}
.lim-row{{display:flex;justify-content:space-between;padding:2.4mm 0;
  border-bottom:0.4pt dotted #c9d4cc;font-size:11pt}}
.lim-row span{{color:#5b6b63}}.lim-row b{{color:#1c2b25}}
.lim-list{{font-size:10.6pt;line-height:2;padding-right:7mm}}
.lim-foot{{font-size:9.6pt;color:#7a8a82;border-top:0.5pt solid #cfd8d1;
  padding-top:4mm;margin-top:8mm}}
.page-auteur{{text-align:center}}
.page-auteur h1{{text-align:center}}
.au-photo{{width:150px;height:187.5px;object-fit:cover;border-radius:6px;
  margin:6mm auto 4mm;display:block;border:1px solid #cfd8d1}}
.au-name{{font-size:16pt;font-weight:800;color:#12261f;margin:2mm 0 1mm}}
.au-role{{font-size:11.5pt;color:#3d5a4d;margin:0}}
.au-spec{{font-size:10.5pt;color:#5b6b63;margin:1mm 0 0}}
.au-bio{{max-width:150mm;margin:7mm auto 0;text-align:justify;font-size:11pt;
  line-height:2.1}}
.au-bio p{{margin:0 0 3.5mm}}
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
</section>
{chr(10).join(liminaires)}
{chr(10).join(chapter_html[:1])}
<section class="toc">
  <h1>فهرست مطالب</h1>
  <ol>
{toc_items}</ol>
</section>
{chr(10).join(chapter_html[1:])}
</body>
</html>
'''

out_path = os.path.join(BOOK_DIR, 'livre.html')
open(out_path, 'w', encoding='utf-8').write(html_doc)
print(f'livre.html ساخته شد: {out_path} ({len(html_doc):,} بایت، {len(chapters)} فصل)')
