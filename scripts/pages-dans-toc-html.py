#!/usr/bin/env python3
# scripts/pages-dans-toc-html.py — افزودن شمارهٔ صفحهٔ واقعی (از PDF) به فهرست livre.html
# استفاده: python3 scripts/pages-dans-toc-html.py <book-dir>
import sys, os, re, json, html
import pymupdf

book = sys.argv[1].rstrip('/')
pdf_path = os.path.join(book, os.path.basename(book) + '.pdf')
html_path = os.path.join(book, 'livre.html')

doc = pymupdf.open(pdf_path)
pages = {}
for lvl, title, page in doc.get_toc():
    t = ' '.join(title.split())
    pages.setdefault(t, page)

s = open(html_path, encoding='utf-8').read()
missing = []

def repl(m):
    href, label = m.group(1), m.group(2)
    key = ' '.join(html.unescape(re.sub(r'<[^>]+>', '', label)).split())
    p = pages.get(key)
    if p is None:
        missing.append(key)
        return m.group(0)
    return f'<li><a href="{href}"><span class="toc-t">{label}</span><span class="toc-p">{p}</span></a></li>'

s2, n = re.subn(r'<li><a href="(#c[^"]+)">(.*?)</a></li>', repl, s)
# استایل شمارهٔ صفحه
if '.toc-p' not in s2:
    s2 = s2.replace('</style>', '''
.toc ol li a{display:flex;justify-content:space-between;gap:.75em;align-items:baseline;text-decoration:none}
.toc .toc-t{flex:1 1 auto}
.toc .toc-p{flex:0 0 auto;color:#5a6a63;font-variant-numeric:tabular-nums;font-size:.92em}
.toc .toc-p::after{content:""}
</style>''')
open(html_path, 'w', encoding='utf-8').write(s2)
print(json.dumps({'toc_items': n, 'matched': n - len(missing), 'missing': missing[:5],
                  'pages_in_pdf': len(doc)}, ensure_ascii=False))
