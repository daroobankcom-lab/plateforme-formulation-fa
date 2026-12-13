"""Recompute only non-identifying group summaries of Keller & Vosshall (2016)."""
from collections import Counter, defaultdict
from csv import DictReader
from hashlib import sha256
import json
from pathlib import Path
from statistics import median, quantiles, mean
import sys

from openpyxl import load_workbook
from rdkit import Chem
from rdkit.Chem import Descriptors

ROOT = Path(__file__).resolve().parents[1] / 'donnees'
ORIGINAL = 'efcb1b07558431c869c5578abcd3fa1e4405a38cc68a8b1c1621594c673d9f62'


def summarize(rows):
    assert len(rows) == 55
    seen = [r for r in rows if r[0] == 'I smell something']
    assert all(r[3] is None for r in rows if r not in seen)
    intensity = [r[3] or 0 for r in rows]  # Explicit non-detection = zero, not a missing answer.
    positive = [r[4] for r in seen]
    bins = Counter(min(i//10, 9) for i in intensity)
    counts = Counter(i for r in seen for i, x in enumerate(r[6:]) if x and x > 0)
    assert all(0 <= i <= 100 for i in intensity+positive)
    return dict(detected=len(seen), average=round(mean(intensity), 2),
                quartiles=quantiles(intensity, n=4, method='inclusive'),
                hist=[bins[i] for i in range(10)],
                pleasant=median(positive) if positive else None,
                terms=sorted(counts.items(), key=lambda t: (-t[1], t[0]))[:4])


def group(folder, ids):
    raw = folder/'12868_2016_287_MOESM1_ESM.xlsx'
    assert sha256(raw.read_bytes()).hexdigest() == ORIGINAL
    with (folder/'molecules.csv').open() as file:
        info = {int(r['']): r for r in DictReader(file) if int(r['']) in ids}
    by_name = {r["OdorName"].casefold(): i for i,r in info.items()}
    data = defaultdict(lambda: defaultdict(list))
    wb = load_workbook(raw, read_only=True, data_only=True)
    for r in wb.active.iter_rows(min_row=4, values_only=True):
        if r[3].casefold() in by_name:  # exclude the specifically marked replicate vials
            i = by_name[r[3].casefold()]
            assert info[i]['CAS'] == r[0], i
            dilution = int(r[4].split('/')[1].replace(',', ''))
            data[i][dilution].append(r[12:14] + (None,) + r[15:])
    wb.close()
    for i, row in info.items():
        assert len(data[i]) == 2, i
        smiles = row['CanonicalSMILES']
        mol = Chem.MolFromSmiles(smiles)
        assert mol and abs(Descriptors.MolWt(mol)-float(row['MolecularWeight'])) < .3, i
        yield i, dict(name=row['OdorName'], cas=row['CAS'], cid=int(row['CID']),
                      smiles=smiles, levels={d: summarize(data[i][d]) for d in sorted(data[i])})


if __name__ == '__main__':
    codes = [int(n) for line in (ROOT/'pairs.txt').read_text().splitlines()
             for n in line.split('|')[:2]]
    assert len(codes) == len(set(codes))
    results = dict(group(Path(sys.argv[1]), codes))
    assert set(results) == set(codes)
    (ROOT/'panel.json').write_text(json.dumps(results, indent=2, ensure_ascii=False)+'\n')
