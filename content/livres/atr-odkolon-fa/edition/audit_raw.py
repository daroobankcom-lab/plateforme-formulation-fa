"""Replay the source-workbook aggregation and compare it to the checked-in panel."""
import json
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
BOOK=HERE.parent
sys.path.insert(0,str(HERE))
from aggregate import group


def normalize(value):
    if isinstance(value,dict):
        return {str(key):normalize(item) for key,item in value.items()}
    if isinstance(value,(list,tuple)):
        return [normalize(item) for item in value]
    return value


def main(source_dir):
    pairs=[line.split('|') for line in (BOOK/'donnees/pairs.txt').read_text().splitlines()]
    ids=[int(code) for row in pairs for code in row[:2]]
    if len(pairs)!=99 or len(ids)!=198 or len(set(ids))!=198:
        raise AssertionError('The pair table must contain 99 pairs and 198 unique IDs')
    replay=dict(group(Path(source_dir),ids))
    checked=json.loads((BOOK/'donnees/panel.json').read_text())
    replay,checked=normalize(replay),normalize(checked)
    differences=[]
    if set(replay)!=set(checked):
        differences.append(('ID sets',sorted(set(replay)^set(checked))))
    for key in sorted(set(replay)&set(checked)):
        if replay[key]!=checked[key]:
            fields=[field for field in set(replay[key])|set(checked[key])
                    if replay[key].get(field)!=checked[key].get(field)]
            differences.append((key,fields))
    if differences:
        raise AssertionError(f'Raw-workbook replay differs in {len(differences)} places: {differences[:12]}')
    conditions=sum(len(record['levels']) for record in replay.values())
    print(f'RAW REPLAY PASS: {len(replay)} molecule records, {conditions} molecule–dilution summaries; exact after JSON type normalization.')


if __name__=='__main__':
    if len(sys.argv)!=2:
        raise SystemExit('Usage: python edition/audit_raw.py /path/to/workbook-and-molecules.csv')
    main(sys.argv[1])
