#!/usr/bin/env python3
"""Independent arithmetic and source checks; intentionally does not import formulas.py."""
from fractions import Fraction as F
from pathlib import Path
from decimal import Decimal, ROUND_HALF_UP
import argparse,json,re,hashlib

ROOT=Path(__file__).resolve().parents[1]
# Independent specification: source R15 rounded columns, not a conversion of one column to another.
SAP={'olive':('0.135','0.190'),'coconut':('0.183','0.257'),'palm':('0.142','0.199'),'castor':('0.128','0.180'),'shea':('0.128','0.179'),'cocoa':('0.138','0.194'),'sunflower':('0.135','0.189')}
FORMULAS=[
 ('F1',{'olive':1000},'NaOH','0.98','0.05','330','0','135','128.25','130.87','1460.87'),
 ('F2',{'olive':500,'coconut':200,'palm':200,'castor':100},'NaOH','0.98','0.05','300','0','145.3','138.035','140.85','1440.85'),
 ('F3',{'olive':400,'coconut':250,'shea':200,'castor':100,'cocoa':50},'NaOH','0.98','0.05','300','0','145.05','137.7975','140.61','1440.61'),
 ('F4',{'olive':350,'coconut':200,'palm':250,'cocoa':150,'castor':50},'NaOH','0.98','0.05','280','0','146.45','139.1275','141.97','1421.97'),
 ('F5',{'olive':450,'coconut':200,'shea':200,'sunflower':100,'castor':50},'NaOH','0.98','0.05','320','0','142.85','135.7075','138.48','1458.48'),
 ('F6',{'olive':700,'coconut':200,'castor':100},'KOH','0.90','0','404.80','0','202.4','202.4','224.89','1629.69'),
 ('F7',{'olive':500,'coconut':200,'shea':200,'castor':100},'NaOH','0.98','0.05','300','5','142.5','135.375','138.14','1443.14'),
 ('F8',{'olive':600,'coconut':200,'cocoa':100,'castor':100},'NaOH','0.98','0.05','320','0','144.2','136.99','139.79','1459.79'),
]

def d(x): return Decimal(x.numerator)/Decimal(x.denominator) if isinstance(x,F) else Decimal(str(x))
def rounded(x): return d(x).quantize(Decimal('.01'),rounding=ROUND_HALF_UP)
def assert_eq(a,b,context):
 if d(a)!=d(b): raise AssertionError(f'{context}: {a} != {b}')

def main():
 parser=argparse.ArgumentParser(); parser.add_argument('--report',default='publication-formula-audit.json',help='output evidence filename inside qa/'); args=parser.parse_args()
 data=json.loads((ROOT/'donnees/formules-educatives.json').read_text()); sources=json.loads((ROOT/'donnees/sources.json').read_text())
 assert data['status']=='educational_unmanufactured_untested_not_for_sale'
 assert len(data['formulas'])==8
 assert set(data['oils'])==set(SAP)
 for key,(na,ko) in SAP.items():
  assert data['oils'][key]['naoh']==na and data['oils'][key]['koh']==ko
  assert data['oils'][key]['source']=='R15'
 result=[]
 for spec,stored in zip(FORMULAS,data['formulas']):
  ident,oils,alk,assay,discount,water,additive,n0_expected,n1_expected,commercial_expected,total_expected=spec
  assert stored['id']==ident
  assert stored['alkali']==alk and d(stored['assay'])==d(assay) and d(stored['discount'])==d(discount)
  assert sum(oils.values())==1000
  assert stored['oils']==oils
  col=0 if alk=='NaOH' else 1
  n0=sum((F(str(grams))*F(SAP[key][col]) for key,grams in oils.items()),F(0))
  n1=n0*(1-F(discount)); commercial=n1/F(assay); commercial_display=rounded(commercial)
  assert_eq(n0,n0_expected,ident+' theoretical hardcoded')
  assert_eq(n1,n1_expected,ident+' discounted hardcoded')
  assert_eq(commercial_display,commercial_expected,ident+' commercial hardcoded')
  assert_eq(n0,stored['n0'],ident+' theoretical stored')
  assert_eq(n1,stored['n1'],ident+' discounted stored')
  assert abs(d(stored['commercialExact'])-d(commercial))<Decimal('0.0000001')
  assert_eq(commercial_display,stored['commercial'],ident+' commercial stored')
  active=F(str(commercial_display))*F(assay)
  assert_eq(active,stored['activeFromCommercial'],ident+' active after weighing')
  masses={**{k:F(str(v)) for k,v in oils.items()},alk.lower():F(str(commercial_display)),'water':F(water)}
  if F(additive): masses['fragrance']=F(additive)
  total=sum(masses.values(),F(0)); assert_eq(total,total_expected,ident+' total hardcoded'); assert_eq(total,stored['wetMass'],ident+' total stored')
  assert sum((F(v) for v in stored['oilPercent'].values()),F(0))==100
  assert sum((F(v) for v in stored['wholePercent'].values()),F(0))==100
  for key,value in masses.items():
   assert_eq(value,stored['masses'][key],ident+' mass '+key)
   exact=value/total*100
   if key in stored['wholePercent']:
    assert abs(d(stored['wholePercent'][key])-d(exact))<=Decimal('0.01')
  assert abs(d(stored['concentrationPure'])-d(n1/(n1+F(water))*100))<Decimal('0.0000001')
  assert abs(d(stored['concentrationCommercial'])-d(F(str(commercial_display))/(F(str(commercial_display))+F(water))*100))<Decimal('0.0000001')
  assert abs(d(stored['waterToPure'])-d(F(water)/n1))<Decimal('0.0000001')
  result.append({'id':ident,'theoretical':str(d(n0)),'discounted':str(d(n1)),'commercial':str(commercial_display),'active':str(d(active)),'wet':str(d(total)),'wholePercentSum':'100.00','status':'independent_fraction_arithmetic_pass'})
 chapter=(ROOT/'chapitres/13-kargah-panj-formool-saboon.md').read_text()
 for ident,*_ in FORMULAS:
  assert re.search(r'^## ۱۳–[۰-۹]+ '+ident+r' —',chapter,re.M),ident
 assert '۱۴۴۳٫۱۴' in chapter and '۱۴۴۶٫۴۵' not in chapter
 assert '۱۴۶۰٫۸۷' in chapter and '۱۶۲۹٫۶۹' in chapter
 assert set(sources)=={f'R{i:02d}' for i in range(1,42)}
 assert all(v.get('url','').startswith(('https://','http://')) for v in sources.values())
 bibliography=(ROOT/'chapitres/17-manabe.md').read_text()
 for key,value in sources.items():
  assert f'**[{key}]**' in bibliography and value['url'] in bibliography,key
 citations=set()
 for path in (ROOT/'chapitres').glob('*.md'):
  citations.update(re.findall(r'\[(R\d{2})\]',path.read_text()))
 assert citations==set(sources),citations ^ set(sources)
 meta=json.loads((ROOT/'meta.json').read_text())
 assert meta['chapitres'][0].endswith('99-darbareh-nevisande.md')
 assert meta['chapitres'][1].endswith('00-pishgoftar.md')
 assert len(meta['chapitres'])==20 and all((ROOT/p).is_file() for p in meta['chapitres'])
 official_pdf_sha256=hashlib.sha256((ROOT/'saboon-sard-sonati-fa.pdf').read_bytes()).hexdigest()
 official_html_sha256=hashlib.sha256((ROOT/'livre.html').read_bytes()).hexdigest()
 assert official_pdf_sha256==meta['published']['sha256']
 assert official_html_sha256==meta['published']['htmlSha256']
 report={'status':'pass','method':'independent Fractions, not generator import; hardcoded expected values plus stored JSON checks','formulas':result,'sources':len(sources),'citation_ids':sorted(citations),'manufactured_or_tested':False,'official_pdf_sha256':official_pdf_sha256,'official_html_sha256':official_html_sha256}
 (ROOT/'qa'/args.report).write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
 print(json.dumps(report,ensure_ascii=False,indent=2))

if __name__=='__main__': main()
