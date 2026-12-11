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

# ---- بازسازی مدخل‌ها: بافر تا رسیدن به خطی با شمارهٔ صفحهٔ معتبر -------------
rows, buf = [], None
for pno in toc_pages:
    for blk in doc[pno].get_text('dict')['blocks']:
        for ln in blk.get('lines', []):
            txt = ''.join(sp['text'] for sp in ln['spans']).strip()
            if not txt:
                continue
            if buf is None:
                buf = [pno, list(ln['bbox']), txt]
            else:
                buf[2] += txt
                b = buf[1]
                buf[1] = [min(b[0], ln['bbox'][0]), min(b[1], ln['bbox'][1]),
                          max(b[2], ln['bbox'][2]), max(b[3], ln['bbox'][3])]
            m = re.match(r'^(.*?)([۰-۹]{1,3})$', buf[2])
            if m and len(re.sub(r'\s+', '', m.group(1))) >= 6:
                rows.append((buf[0], tuple(buf[1]), to_int(m.group(2))))
                buf = None

# ---- هم‌ترازی ترتیبی با نشانک‌ها -------------------------------------------
# سه نشانک نخست (عنوان کتاب، پیش‌گفتار، مقدمه) در فهرست ردیف تک‌خطی ندارند
FIRST = 3
added, miss = 0, []
first_page = entries[FIRST][1]
rows = [r for r in rows if r[2] >= first_page]
i = FIRST
for pno, bbox, n in rows:
    while i < len(entries) and entries[i][1] < n:
        miss.append((entries[i][0], entries[i][1]))
        i += 1
    if i < len(entries) and entries[i][1] == n:
        if not dry:
            doc[pno].insert_link({'kind': pymupdf.LINK_GOTO,
                                  'from': pymupdf.Rect(56, bbox[1] - 1.8, 539, bbox[3] + 1.8),
                                  'page': n - 1, 'to': pymupdf.Point(56, 60)})
        added += 1
        i += 1

if not dry:
    doc.saveIncr()
print(f'{added}/{len(entries)} پیوند روی {len(toc_pages)} صفحهٔ فهرست؛ '
      f'جامانده: {[(t, p) for t, p in miss]}')
