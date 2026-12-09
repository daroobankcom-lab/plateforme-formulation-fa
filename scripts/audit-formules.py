#!/usr/bin/env python3
# scripts/audit-formules.py — ممیزی حساب جدول‌های درصدی کتاب‌ها
# کاربرد:  python3 scripts/audit-formules.py            (همهٔ کتاب‌ها، خلاصه)
#          python3 scripts/audit-formules.py <slug> ...  (جزئیات کتاب‌های مشخص)
# منطق: ستون درصد (٪ / % / درصد) هر جدول را جمع می‌زند، ردیف‌های «جمع/مجموع/تکمیل»،
#        جدول‌های هزینه (قیمت/هزینه/COGS) و جدول‌های HLB را کنار می‌گذارد و نتیجه را با ۱۰۰ مقایسه می‌کند.
# هشدار: «hors 100» همیشه نقص نیست — جدول انتخاب/مقایسه/مرجع هم ممکن است ستون درصد داشته باشد.
#         هر مورد باید دستی بازبینی شود.
import re, glob, os, sys

FA = '۰۱۲۳۴۵۶۷۸۹'
TOT = re.compile(r'جمع|مجموع|تکمیل|Total', re.I)
COST = re.compile(r'قیمت|هزینه|COGS|€|\$|دلار|یورو|سود|مارجین')

def norm(s):
    s = ''.join(str(FA.index(c)) if c in FA else c for c in s)
    return s.replace('٫', '.').replace('٬', '').replace('،', '')

def nums(s):
    return [float(x) for x in re.findall(r'\d+(?:\.\d+)?', norm(s))]

def scan(slug):
    out = []
    for p in sorted(glob.glob(f'content/livres/{slug}/chapitres/*.md')):
        lines = open(p, encoding='utf-8').read().split('\n')
        h = ''
        i = 0
        while i < len(lines):
            line = lines[i]
            if line.startswith('## '):
                h = line[3:]
            if line.lstrip().startswith('|') and i + 1 < len(lines) and re.match(r'^\s*\|?[\s:|-]+\|?\s*$', lines[i+1]):
                j, block = i, []
                while j < len(lines) and lines[j].lstrip().startswith('|'):
                    if len(block) > 1 and re.match(r'^\s*\|?[\s:|-]+\|?\s*$', lines[j]):
                        break
                    block.append(lines[j]); j += 1
                head = [c.strip() for c in block[0].strip('|').split('|')]
                joined = ' '.join(head)
                if any(re.search(r'٪|%|درصد', c) for c in head) and not COST.search(joined) and 'HLB' not in joined:
                    col = next(k for k, c in enumerate(head) if re.search(r'٪|%|درصد', c))
                    lo = hi = 0.0; n = 0
                    for row in block[2:]:
                        cells = [c.strip() for c in row.strip('|').split('|')]
                        if cells and any(TOT.search(re.sub(r'[*_ ]', '', c)) for c in cells[:2]):
                            continue
                        if col >= len(cells):
                            continue
                        cell = cells[col]
                        if re.search(r'q\.?s|تا ۱۰۰|تا 100|به مقدار|مطابق|—|–', cell):
                            continue
                        v = nums(cell)
                        if not v:
                            continue
                        lo += min(v); hi += max(v); n += 1
                    if n >= 4:
                        ok = (abs(lo - 100) < 0.35 and abs(hi - 100) < 0.35) or (lo < 100 < hi)
                        out.append((os.path.basename(p), h, n, round(lo, 2), round(hi, 2), ok))
                i = j
                continue
            i += 1
    return out

def main():
    args = sys.argv[1:]
    if args:
        for slug in args:
            print('=' * 24, slug)
            for f, h, n, lo, hi, ok in scan(slug):
                print(f'{f[:12]:12s} {h[:38]:40s} n={n:2d} {lo:8.2f}/{hi:8.2f} {"OK" if ok else "CHECK"}')
        return
    tot = hors = 0
    for d in sorted(glob.glob('content/livres/*/')):
        slug = os.path.basename(d.rstrip('/'))
        rows = scan(slug)
        bad = [r for r in rows if not r[5]]
        tot += len(rows); hors += len(bad)
        if bad:
            print(f'{slug:40s} {len(bad):2d} hors 100 / {len(rows):2d} tableaux')
    print(f'\nTOTAL: {tot} tableaux examinés, {hors} à revoir (voir détail par livre)')

if __name__ == '__main__':
    main()
