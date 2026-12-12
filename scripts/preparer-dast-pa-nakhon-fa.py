#!/usr/bin/env python3
"""Build an isolated editorial candidate; never overwrite the customer edition.
Run with a Python environment containing pymupdf. No publication/merge action.
"""
from pathlib import Path
from decimal import Decimal
import hashlib
import importlib.util
import json
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
SLUG = 'dast-pa-nakhon-fa'
BOOK = ROOT / 'content/livres' / SLUG
OUT = BOOK / 'production'

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def main():
    import pymupdf
    OUT.mkdir(exist_ok=True)
    customer = BOOK / f'{SLUG}.pdf'
    before = digest(customer)
    meta = json.loads((BOOK / 'meta.json').read_text())
    formulas = json.loads((OUT / 'formules.json').read_text())
    checks = []
    for f in formulas:
        total = sum((Decimal(str(x['percent'])) for x in f['ingredients']), Decimal(0))
        assert total == Decimal(100), (f['id'], total)
        assert all(Decimal(str(x['percent'])) > 0 for x in f['ingredients'])
        checks.append({'id': f['id'], 'sum': str(total), 'tested': False})
    assert len(formulas) >= 12
    # Stage a complete book tree, keeping existing illustration paths intact.
    with tempfile.TemporaryDirectory(prefix='dast-editorial-') as tmp:
        stage_root = Path(tmp)
        stage = stage_root / 'content/livres' / SLUG
        stage.mkdir(parents=True)
        shutil.copytree(BOOK / 'chapitres', stage / 'chapitres')
        shutil.copytree(BOOK / 'images', stage / 'images')
        for source in (OUT / 'chapitres').glob('*.md'):
            shutil.copy2(source, stage / 'chapitres' / source.name)
        appendix = stage / 'chapitres/17-pivashtha.md'
        appendix.write_text(appendix.read_text() + '\n\n' + (OUT / 'routines-addition.md').read_text())
        portrait = ROOT / 'public/images/auteur/dr-aria-moradkhani.jpg'
        assert portrait.exists(), 'Real author photograph is required'
        shutil.copy2(portrait, stage / 'images/auteur.jpg')
        order = meta['chapitres'][:]
        author = 'chapitres/99-darbareh-nevisande.md'
        order.remove(author)
        order.insert(0, author)
        meta['chapitres'] = order
        meta['objectifPages'] = '۳۰۰ تا ۳۵۰ صفحهٔ واقعی A4؛ هدف ۳۲۰ تا ۳۳۰'
        meta['statut'] = 'پیش‌نویس تحریریه؛ تأیید انتشار نشده'
        meta['couverture'] = f'images/couverture/couverture-{SLUG}.jpg'
        meta['sousTitre'] = 'راهنمای علمی آناتومی، مراقبت تخصصی، فرمولاسیون و حفظ سلامت پوست و ناخن'
        (stage / 'meta.json').write_text(json.dumps(meta, ensure_ascii=False, indent=2)+'\n')
        cover_spec = importlib.util.spec_from_file_location('book_cover', ROOT / 'scripts/couverture/famille.py')
        cover_renderer = importlib.util.module_from_spec(cover_spec)
        cover_spec.loader.exec_module(cover_renderer)
        cover_renderer.REPO = stage_root
        cover_renderer.AUTHOR_SUB = 'متخصص فرمولاسیون محصولات آرایشی و مراقبت شخصی'
        cover_renderer.BADGE = 'پیش‌نویس تحریریه؛ تأیید انتشار نشده'
        cover_output = OUT / meta['couverture']
        cover_output.parent.mkdir(parents=True, exist_ok=True)
        cover_renderer.draw_cover(SLUG, dict(meta, couleur='argile'), cover_output)
        shutil.copy2(cover_output, stage / meta['couverture'])
        # Renderer is reused unchanged; only its input tree is redirected.
        spec = importlib.util.spec_from_file_location('book_pdf', ROOT / 'scripts/construire-livre-pdf.py')
        renderer = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(renderer)
        renderer.REPO = stage_root
        cover = stage / meta['couverture']
        assert cover.exists(), cover
        pdf = OUT / 'candidate.pdf'
        info = renderer.build_pdf(SLUG, pdf, cover)
        with pymupdf.open(pdf) as doc:
            pages = len(doc)
            a4 = all(abs(p.rect.width - 595.276) < 1 and abs(p.rect.height - 841.89) < 1 for p in doc)
            # Structural only: does not substitute for raster/visual review.
            empty = [i+1 for i,p in enumerate(doc) if not p.get_text().strip() and not p.get_images() and not p.get_drawings()]
            bookmarks = len(doc.get_toc())
        # Same staged Markdown and order for the HTML edition.
        css = OUT / 'candidate.css'
        subprocess.run([sys.executable, str(ROOT/'scripts/construire-livre-html.py'), str(stage), str(css)], check=True)
        html = (stage / 'livre.html').read_text()
        html = html.replace('src="images/', 'src="../images/')
        html = html.replace(f'src="../images/couverture/couverture-{SLUG}.jpg"',
                            f'src="images/couverture/couverture-{SLUG}.jpg"')
        html = html.replace('src="../images/auteur.jpg"', 'src="../../../../public/images/auteur/dr-aria-moradkhani.jpg"')
        (OUT / 'candidate.html').write_text(html)
        texts = [(stage / rel).read_text() for rel in order]
        image_refs = re.findall(r'!\[[^\]]*\]\(([^)]+)\)', '\n'.join(texts))
        meta['stats'] = {'mots': sum(len(re.findall(r'\S+',t)) for t in texts), 'pagesReellesPdf': pages,
                         'tableaux': sum(len(re.findall(r'^\|\s*:?-{3,}',t,re.M)) for t in texts),
                         'svg': sum(src.lower().endswith('.svg') for src in image_refs),
                         'photos': sum(not src.lower().endswith('.svg') and 'auteur' not in src for src in image_refs),
                         'portrait': sum('auteur' in src for src in image_refs),
                         'mainInstructionalChapters': 13, 'conclusionSections': 1, 'appendixSections': 1,
                         'formulas': len(formulas)}
        (OUT / 'candidate-meta.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n')
        assert digest(customer) == before, 'Customer PDF was unexpectedly changed'
        report = {'status':'EDITORIAL_CANDIDATE_NOT_RELEASED','customer_pdf_sha256':before,
                  'customer_pdf_unchanged':True,'candidate_pdf_sha256':digest(pdf),
                  'pages':pages,'a4':a4,'empty_pages_structural':empty,'bookmarks':bookmarks,
                  'word_count_whitespace':meta['stats']['mots'],'formulas':checks,
                  'page_target_pass':300 <= pages <= 350,'portrait_source':str(portrait.relative_to(ROOT)),
                  'external_reference_verification':False,'independent_scientific_review':False,
                  'visual_qa':False,'laboratory_validation':False,'publication_allowed':False,
                  'renderer':info}
        (OUT/'qa.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
        print(json.dumps(report,ensure_ascii=False,indent=2))

if __name__ == '__main__':
    main()
