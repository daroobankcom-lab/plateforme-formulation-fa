#!/usr/bin/env python3
# scripts/lier-sommaire-pdf.py — پیوند کلیک‌پذیر روی ردیف‌های فهرست مطالب PDF
# استفاده: python3 scripts/lier-sommaire-pdf.py <book-dir> [--dry]
#
# روش: متن استخراج‌شده از فونت زیرمجموعهٔ فارسی، بعضی حروف را اشتباه نگاشت می‌کند؛
# پس تطبیق متنی انجام نمی‌شود. به‌جای آن، «شمارهٔ صفحهٔ چاپ‌شده در انتهای هر مدخل»
# با شمارهٔ صفحهٔ فصل‌ها در نشانک‌های PDF، به‌صورت ترتیبی، هم‌تراز می‌شود.
# مدخل‌های چندخطی با چسباندن خطوط تا رسیدن به خطی که با شمارهٔ صفحه تمام می‌شود
# بازسازی می‌شوند.
import sys, os, re, unicodedata
import pymupdf

book = sys.argv[1].rstrip('/')
dry = '--dry' in sys.argv
pdf = os.path.join(book, os.path.basename(book) + '.pdf')
doc = pymupdf.open(pdf)

FA = '۰۱۲۳۴۵۶۷۸۹'
def to_int(s):
    s = s.translate({ord(c): str(i) for i, c in enumerate(FA)})
    return int(s) if s.isdigit() else None

N = lambda s: re.sub(r'\s+', '', unicodedata.normalize('NFKC', s))
entries = [(t, p) for lvl, t, p in doc.get_toc() if lvl == 1]
HEAD = N('فهرست مطالب')[:8]
toc_pages = [i for i in range(doc.page_count) if N(doc[i].get_text())[:9].startswith(HEAD)]

# ---- جمع‌آوری خطوط فهرست (به ترتیب ظهور) ---------------------------------
lines = []                      # (bbox, text) — titre de page retiré
for pno in toc_pages:
    for blk in doc[pno].get_text('dict')['blocks']:
        for ln in blk.get('lines', []):
            txt = ''.join(sp['text'] for sp in ln['spans']).strip()
            if txt and N(txt) != N('فهرست مطالب'):
                lines.append((pno, list(ln['bbox']), txt))

# ---- هم‌ترازی ترتیبی با نشانک‌ها -------------------------------------------
# متن استخراج‌شده از فونت زیرمجموعه قابل‌اعتماد نیست، و عنوان‌ها خودشان عدد
# دارند («۲۶ فرمول»، «۱۰۰ درصد»). پس به ترتیب نشانک‌ها پیش می‌رویم: نخستین
# جایی که متن انباشته با «شمارهٔ همان نشانک» تمام شود، انتهای آن مدخل است.
# نشانک‌های «مادر» (که صفحه‌شان با نشانک بعدی یکی است) ردیف مستقل ندارند.
def first_row(entries):
    for i in range(len(entries) - 1):
        if entries[i][1] > 1 and entries[i + 1][1] != entries[i][1]:
            return i
    return 0

FIRST = first_row(entries)
added, miss = 0, []
k = 0
for idx in range(FIRST, len(entries)):
    title, page = entries[idx]
    target = str(page)                      # texte extrait ramené en ASCII
    buf, bbox, start_k = "", None, k
    found = None
    while k < len(lines):
        pno, bb, txt = lines[k]
        buf += txt
        bbox = bb if bbox is None else [min(bbox[0], bb[0]), min(bbox[1], bb[1]),
                                        max(bbox[2], bb[2]), max(bbox[3], bb[3])]
        k += 1
        flat = re.sub(r'\s+', '', buf).translate(
            {ord(c): str(i) for i, c in enumerate(FA)})
        if flat.endswith(target) and len(flat) - len(target) >= 4:
            found = (pno, bbox, page)
            break
        if len(flat) > 400:      # garde-fou : on a dépassé la ligne
            break
    if found:
        pno, bbox, page = found
        if not dry:
            doc[pno].insert_link({'kind': pymupdf.LINK_GOTO,
                                  'from': pymupdf.Rect(56, bbox[1] - 1.8, 539, bbox[3] + 1.8),
                                  'page': page - 1, 'to': pymupdf.Point(56, 60)})
        added += 1
    else:
        miss.append((title, page))
        k = start_k           # on retente au même endroit pour le suivant

if not dry:
    doc.saveIncr()
print(f'{added}/{len(entries) - FIRST} پیوند روی {len(toc_pages)} صفحهٔ فهرست؛ '
      f'جامانده: {[(t, p) for t, p in miss]}')
