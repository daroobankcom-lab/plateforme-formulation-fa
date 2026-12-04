#!/usr/bin/env python3
"""Independently audit the typeset workshop tables against source materials.

Use fractions (not the chapter generator), and derive mass balance from the
printed rows. Active loads are nominal for the specified neat raw materials;
these checks say nothing about the SPF or market authorization of a product.
"""
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / 'content/livres/zad-aftab-spf-fa'
data = json.loads((BOOK / 'donnees/formules-atelier.json').read_text(), parse_float=str)
chapter = next((BOOK / 'chapitres').glob('11-*')).read_text()
trans = str.maketrans('۰۱۲۳۴۵۶۷۸۹٫', '0123456789.')
limits = {'Zinc Oxide': 25, 'Titanium Dioxide': 25, 'Octocrylene': 10,
          'Ethylhexyl Triazone': 5, 'Ethylhexyl Salicylate': 5,
          'Butyl Methoxydibenzoylmethane': 5, 'Diethylamino Hydroxybenzoyl Hexyl Benzoate': 10}
summary = {}
for f, expected_qs, expected_active in zip(data['formulas'], ['63.45','40.7','58.95','59.7','26.5'], [15,16,16,17,20], strict=True):
    fid = f['id']
    section = re.search(r'^## [^\n]*طرح '+fid+r' — (.*?)(?=^## )', chapter, re.M|re.S)[1]
    rows = re.findall(r'^\| ([A-D]) \| (.*?) \| (.*?) \| (.*?) \| (.*?) \| (.*?) \|$', section, re.M)
    phases = defaultdict(F); mass = F(); active = {}; balance = []
    for (phase,name,basis,pct,g,role), material in zip(rows, f['ingredients'], strict=True):
        assert (phase,name,basis,role) == tuple(material[k] for k in ('phase','inci','basis','role'))
        pct, g = F(pct.translate(trans)), F(g.translate(trans))
        assert pct == F(str(material['percent'])) and g == F(data['batch_g'])*pct/100 and g > 0, name
        phases[phase] += pct; mass += g
        if 'q.s.' in role: balance.append(pct)
        if name in limits:
            assert '۱۰۰٪' in basis and pct <= limits[name] and name not in active
            active[name] = pct
    printed = {k:F(v.translate(trans)) for k,v in re.findall(r'([A-D]) = ([۰-۹٫]+)', section)}
    assert phases == printed and mass == 1000 and sum(phases.values()) == 100
    assert balance == [F(expected_qs)] and sum(active.values()) == expected_active
    summary[fid] = dict(rows=len(rows), grams=int(mass), qs_pct=float(balance[0]),
                        phase_pct={k:float(v) for k,v in phases.items()}, nominal_filter_pct={k:float(v) for k,v in active.items()})
assert list(summary) == ['F01','F02','F03','F04','F05']
print(json.dumps(summary, indent=2))
