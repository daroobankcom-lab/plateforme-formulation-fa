"""Comparative structure and sensory plates, based on aggregated, published observations."""
import base64
from html import escape
import json
from pathlib import Path
import re
from rdkit import Chem
from rdkit.Chem import Descriptors, rdMolDescriptors as rd
from rdkit.Chem.Draw import rdMolDraw2D

DATA = Path(__file__).resolve().parents[1]/'donnees'
TERMS = ('خوراکی', 'نان‌وشیرینی', 'شیرین', 'میوه', 'ماهی', 'سیر', 'ادویه', 'سرد',
         'ترش', 'سوخته', 'اسیدی', 'گرم', 'مُشکی', 'عرقی', 'آمونیاکی', 'پوسیده',
         'چوب', 'علف', 'گل', 'شیمیایی')


def fa(s):
    return str(s).translate(str.maketrans('0123456789.', '۰۱۲۳۴۵۶۷۸۹٫'))


def structure(smiles, name):
    mol = Chem.MolFromSmiles(smiles)
    # These are connectivity diagrams, not assignments of stereochemistry.
    Chem.RemoveStereochemistry(mol)
    drawer = rdMolDraw2D.MolDraw2DSVG(360, 158)
    opt = drawer.drawOptions()
    opt.clearBackground = False
    opt.unspecifiedStereoIsUnknown = True
    opt.bondLineWidth = 3.1
    opt.setAtomPalette({6: (.058,.21,.22), 8: (.78,.27,.13), 7: (.12,.3,.70), 16: (.65,.4,.05)})
    drawer.DrawMolecule(mol)
    drawer.FinishDrawing()
    svg = drawer.GetDrawingText()
    img = base64.b64encode(svg.encode()).decode()
    return mol, f'<img class="molecule" src="data:image/svg+xml;base64,{img}" alt="طرح اتصال {escape(name)}">'


def histogram(values, color):
    assert len(values) == 10 and sum(values) == 55
    alt = 'فراوانی شدت در ده بازه، از صفر: ' + '، '.join(map(fa, values))
    svg = f'<svg role="img" aria-label="{alt}" viewBox="0 0 260 100" dir="ltr">'
    for i in (0, 20, 40):
        y = 78-i*1.18
        svg += f'<path d="M 22 {y} h 234" stroke="#bbc9c8" stroke-width=".8"/><text x="10" y="{y+3}">{i}</text>'
    for i, count in enumerate(values):
        x, h = 24+i*23, count*1.18
        svg += f'<rect x="{x}" y="{78-h}" width="20" height="{h}" fill="{color}"/>'
        if count:
            svg += f'<text x="{x+10}" y="{75-h}">{count}</text>'
        if i%2 == 0:
            svg += f'<text x="{x-1}" y="93">{10*i}</text>'
    return svg+'<text x="247" y="93">100</text></svg>'


def molecule(row):
    name = row['name'].replace('( + )-', '(+)-')
    mol, drawing = structure(row['smiles'], name)
    stats = (f'{rd.CalcMolFormula(mol)} · {Descriptors.MolWt(mol):.2f} g/mol',
             f'cLogP {Descriptors.MolLogP(mol):.2f} · TPSA {rd.CalcTPSA(mol):.1f} Å²',
             f'HBD {rd.CalcNumHBD(mol)} · HBA {rd.CalcNumHBA(mol)} · DBE '
             f'{1+sum(({6:2,7:1}.get(a.GetAtomicNum(),0)-a.GetTotalNumHs()) for a in mol.GetAtoms())/2:g}')
    html = f'''<div class="compound"><div class="identity" dir="ltr"><b>{escape(name)}</b>
    <span>CAS {row['cas']} · CID {row['cid']}</span></div>
    <div class="chem">{drawing}<div dir="ltr">{'<br>'.join(stats)}</div></div><div class="levels">'''
    for (d, level), color in zip(row['levels'].items(), ('#08746d','#aa562c'), strict=True):
        assert 0 <= level['detected'] <= 55
        term_line = ' · '.join(f'{TERMS[t]} {fa(n)}' for t,n in level['terms'])
        quartiles = ' / '.join(f'{x:g}' for x in level['quartiles'])
        html += f'''<div class="level"><strong>رقت <bdi dir="ltr">1/{int(d):,}</bdi></strong>
        {histogram(level['hist'], color)}<div>تشخیص {fa(level['detected'])} از ۵۵　·　میانگین {fa(level['average'])}</div>
        <div>چارک‌ها <bdi dir="ltr">{fa(quartiles)}</bdi>　·　پسند {fa('%g' % level['pleasant'])}</div>
        <div class="terms">{term_line}</div></div>'''
    return html+'</div></div>'


def atlas():
    observations = json.loads((DATA/'panel.json').read_text())
    panels, entries = [], []
    for n, line in enumerate((DATA/'pairs.txt').read_text().splitlines(), 1):
        a,b,title,note = line.split('|')
        first, second = observations.pop(a), observations.pop(b)
        panels.append(f'''<article class="pair" id="pair{n}"><h2>{fa(n)} · {title}</h2>
        {molecule(first)}{molecule(second)}<p>{note}</p><div class="credit">شدت از ۰ تا ۱۰۰، محور عمودی: نفر　·　پسند: میانه بین پاسخ‌های مثبت　·　<a href="#s17">روش و حدود خواندن</a> [31]</div></article>''')
        for item in (first,second):
            entries.append((item['name'], n, item['cas']))
    assert not observations
    index = ['<h2 id="chem-index">نمایهٔ الفبایی محرک‌ها؛ نام آزمایش و شناسهٔ ماده</h2>']
    entries.sort(key=lambda entry: re.sub('[^a-z]', '', entry[0].lower()))
    for i in range(0,len(entries),2):
        index.append('<div class="idx" dir="ltr">'+''.join(
            f'<a href="#pair{n}"><b>{fa(n)}</b> <span>{escape(name)}</span> <small>{cas}</small></a>'
            for name,n,cas in entries[i:i+2])+'</div>')
    return '\n'.join(index+panels)
