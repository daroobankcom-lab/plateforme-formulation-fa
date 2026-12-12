"""Render both mass balances and the direct-contribution safety screen from the same data."""
from decimal import Decimal as D
from pathlib import Path
import json
import re
from plates import fa

SOURCE = Path(__file__).resolve().parents[1]/'donnees/atelier.json'
DATA = json.loads(SOURCE.read_text())
M = DATA['ingredients']


def fmt(x):
    return fa(f'{x:.2f}' if x == round(x, 2) else format(x.normalize(), 'f'))


def table(head, rows, cls=''):
    return (f'<div class="wrap {cls}"><table><thead><tr><th>'+'</th><th>'.join(head.split('|'))+
            '</th></tr></thead><tbody>'+''.join('<tr><td>'+'</td><td>'.join(r)+'</td></tr>' for r in rows)+
            '</tbody></table></div>')


def inci(i):
    return f'<bdi dir="ltr">{M[i]["name"]}</bdi>'


def cas(i):
    return f'<bdi dir="ltr">{M[i]["cas"]}</bdi>'


def validate_id(number):
    assert re.fullmatch(r'[0-9]{2,7}-[0-9]{2}-[0-9]',number), number
    c = list(map(int,number.replace('-', '')))
    assert sum(n*digit for n,digit in enumerate(c[-2::-1],1))%10 == c[-1], number


def register():
    def row(i, item):
        for number in item['cas'].split(' + '):
            validate_id(number)
        rule = item.get('ifra')
        rule_id = 'نمایه [3]' if 'ifra' in item else 'پایه'
        if rule:
            rule_id = f"{rule['std']} [{int(rule['std'])+100}]"
        if 'annex_III' in item:
            rule_id += ' · III/'+str(item['annex_III'])
        if 'annex_V' in item:
            rule_id = 'V/'+str(item['annex_V'])+' [8]'
        return [i, inci(i), cas(i), item['role'], rule_id]
    return ''.join(table('کد|نام فنی یا INCI|شناسهٔ CAS|نقش طراحی|ردیابی',
                         [row(i,it) for i,it in list(M.items())[n:m]],'register')
                   for n,m in [(0,6),(6,12),(12,17),(17,21)])


def screening():
    keys = ['2','4','7B','5A','9']
    rows = []
    for i in M:
        rule = M[i].get('ifra')
        if rule and 'max_pct' in rule:
            rows.append([inci(i),rule['std']+f" [{int(rule['std'])+100}]"]+
                        [fa(rule['max_pct'][c]) for c in keys])
    return table('دامنهٔ ماده|سند|'+'|'.join(keys),rows)


def formula(form):
    name,cat = form['id'],form['category']
    a,b = ({k:D(v) for k,v in form[t].items()} for t in ['concentrate','product'])
    assert sum(a.values()) == sum(b.values()) == 100
    assert min(*a.values(),*b.values()) > 0
    batch = D(DATA['batch_g'])/100
    use = b['A']
    rows,limits,allergens,pv = [],[],[],[]
    for i,x in a.items():
        raw = M[i]
        y = x*use/100
        rows.append([i,inci(i),cas(i),fmt(x),fmt(y),fmt(y*batch)])
        rule = raw['ifra']
        if y > D('.001') and 'annex_III' in raw:
            allergens.append((y,inci(i)+' ('+fa(raw['annex_III'])+')'))
        if not rule:
            continue
        ref = f"[{100+int(rule['std'])}]"
        if 'pv_lt_mmol_L' in rule:
            pv.append(inci(i)+' '+ref)
        else:
            cap = D(rule['max_pct'][cat])
            assert y <= cap, (name,i,cat,y,cap)
            limits.append([i+' '+ref,fmt(y),fa(rule['max_pct'][cat]),fmt(cap-y),fa(f'{100*y/cap:.2f}')])
    assert sum(D(x)*use/100*batch for x in a.values()) == use*batch
    rows.append(['جمع','عطرمایهٔ خالص','—','۱۰۰٫۰۰',fmt(use),fmt(use*batch)])
    html = f'''<h2 class="formula" id="{name}"><bdi>{name}</bdi> · {form['title']}</h2>
    <div class="brief"><b>{DATA['status']}</b><br>{form['use']} · ردهٔ <bdi dir="ltr">IFRA {cat}</bdi> [2]</div>
    <h3>الف · ترکیب کنسانتره و انتقال به بچ نهایی</h3>'''
    html += table('کد|نام ماده|CAS|٪ در الف|٪ نهایی|گرم در بچ',rows,'mass concentrate')
    rows = []
    for i,x in b.items():
        if i=='A':
            rows.append(['A','کنسانترهٔ همین نسخه','فقط یک بار',fmt(x),fmt(x*batch)])
            continue
        assert 'ifra' not in M[i]
        if 'eu_max_pct' in M[i]:
            assert x <= D(M[i]['eu_max_pct'])
        rows.append([i,inci(i),cas(i),fmt(x),fmt(x*batch)])
    rows.append(['جمع','محصول نهایی','—','۱۰۰٫۰۰',fmt(batch*100)])
    html += '<h3>ب · فرمول کامل محصول، به صورت تحویلی</h3>'
    html += table('کد|ماده یا مخلوط|CAS|٪ جرمی|گرم در بچ',rows,'mass product')
    e = b.get('E96',0)
    w = b.get('W',0)
    if e:
        html += f'<p class="calc">پس از تفکیک ذخیره: اتانول {fmt(e*D(".96"))}٪ و کل آب {fmt(w+e*D(".04"))}٪؛ از آب کل، {fmt(e*D(".04")*batch)} گرم از ذخیره می‌آید.</p>'
    if limits:
        html += f'<h3>سهم مستقیم از سقف‌های ردهٔ <bdi dir="ltr">{cat}</bdi>؛ همه در محصول</h3>'
        html += table('ماده و سند|موجود ٪|سقف ٪|فاصله، واحد درصد|٪ سقف مصرفی',limits, 'checks')
    if pv:
        html += '<p class="small"><strong>مشخصهٔ باز:</strong> '+' و '.join(pv)+'؛ شاهد عدد پراکسید ماده، کمتر از ۲۰ میلی‌مول بر لیتر، لازم است.</p>'
    html += '<p class="small"><strong>نام‌های بالای آستانهٔ ماندنی، سهم مستقیم و شمارهٔ ردیف پیوست سه:</strong> '+ '، '.join(n for _,n in sorted(allergens,reverse=True))+' [8] [9].</p>'
    return html


def replace(text):
    text = text.replace('@@materials',register()).replace('@@caps',screening())
    for f in DATA['forms']:
        if '@@'+f['id'] in text:
            text = text.replace('@@'+f['id'],formula(f))
    return text
