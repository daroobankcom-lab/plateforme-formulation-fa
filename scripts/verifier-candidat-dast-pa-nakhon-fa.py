#!/usr/bin/env python3
"""Independent structural checks. --release additionally enforces release gates."""
from pathlib import Path
from decimal import Decimal
from html.parser import HTMLParser
import argparse
import hashlib
import json
import re
import sys
import pymupdf

ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / 'content/livres/dast-pa-nakhon-fa'
OUT = BOOK / 'production'

class Document(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.images = []
        self.links = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'id' in a:
            assert a['id'] not in self.ids, 'Duplicate HTML id'
            self.ids.add(a['id'])
        if tag == 'img': self.images.append(a['src'])
        if tag == 'a' and a.get('href','').startswith('#'): self.links.append(a['href'][1:])

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--release', action='store_true')
    args = parser.parse_args()
    qa = json.loads((OUT/'qa.json').read_text())
    baseline = json.loads((OUT/'source-audit.json').read_text())
    for source in baseline['source_files']:
        assert hashlib.sha256((BOOK/source['path']).read_bytes()).hexdigest() == source['sha256'], source['path']
    meta = json.loads((OUT/'candidate-meta.json').read_text())
    h = Document()
    text = (OUT/'candidate.html').read_text()
    h.feed(text)
    assert all((OUT / image).resolve().is_file() for image in h.images), h.images
    assert all(anchor in h.ids for anchor in h.links)
    headings = re.findall(r'<h1 id="[^"]+">(.*?)</h1>', text)
    assert headings[0] == 'دربارهٔ نویسنده'
    assert headings[2].startswith('۱. چرا دست، پا')
    formulas = json.loads((OUT/'formules.json').read_text())
    chapter = (OUT/'chapitres/13-kargah-panj-formool.md').read_text()
    for f in formulas:
        assert sum((Decimal(i['percent']) for i in f['ingredients']),Decimal(0)) == 100
        section = chapter.split('## '+f['id']+' — ')[1].split('\n## ')[0]
        for i in f['ingredients']:
            row = f"| {i['phase']} | {i['inci']} | {i['percent']} | {i['role']} |"
            assert row in section, (f['id'], i['inci'])
    assert hashlib.sha256((BOOK/'dast-pa-nakhon-fa.pdf').read_bytes()).hexdigest() == qa['customer_pdf_sha256']
    pdf = OUT/'candidate.pdf'
    assert hashlib.sha256(pdf.read_bytes()).hexdigest() == qa['candidate_pdf_sha256']
    with pymupdf.open(pdf) as d:
        assert len(d) == qa['pages'] == meta['stats']['pagesReellesPdf']
        assert all(abs(p.rect.width-595.276)<1 and abs(p.rect.height-841.89)<1 for p in d)
        assert len(d.get_toc()) == len(meta['chapitres'])+1
        assert d.metadata['author'] == meta['auteur']
        assert d.get_toc()[1][1] == 'دربارهٔ نویسنده'
        assert all(1 <= row[2] <= len(d) for row in d.get_toc())
        assert all(1 <= link.get('page',0)+1 <= len(d) for p in d for link in p.get_links() if link['kind']==pymupdf.LINK_GOTO)
    print('PASS: local images, HTML anchors, author placement, formula data/Markdown parity, 12 exact totals, PDF hash, A4, bookmarks, metadata, unchanged customer PDF')
    if args.release:
        gates = {'page_target':300<=qa['pages']<=350,
                 'external_references':qa['external_reference_verification'],
                 'scientific_review':qa['independent_scientific_review'],
                 'visual_qa':qa['visual_qa'],'publication_allowed':qa['publication_allowed']}
        failed = [name for name,passed in gates.items() if not passed]
        if failed:
            print('RELEASE BLOCKED: '+', '.join(failed),file=sys.stderr)
            return 1
    return 0

if __name__ == '__main__':
    sys.exit(main())
