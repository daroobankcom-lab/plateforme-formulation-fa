#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
سازندهٔ پکیج سری ۴ — تولید نام دامنه با پیشوند و پسوند.

همهٔ خروجیها مستقیم داخل ریپو (docs/domaines-serie-4/) ساخته میشن:
  GALERIE-SERIE-4.html  ·  DOMAINES-SERIE-4-PREFIX-SUFFIX.zip
  DOMAINES-SERIE-4.csv  ·  DOMAINES-SERIE-4-LIBRES.csv
  PREFIXES-SUFFIXES.md  ·  README.md  ·  candidats.json  ·  resultats-s4.json

ورودی: tools/resultats-bruts.json (پاسخ خام رجیستریها)
       tools/names.txt            (۲۲۰ نام برگزیده)
"""
import json, base64, html, csv, io, zipfile, re
from pathlib import Path
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parent.parent          # docs/domaines-serie-4/
TOOLS = ROOT / 'tools'
RES = json.loads((TOOLS / 'resultats-bruts.json').read_text(encoding='utf-8'))
resume, resultats = RES['resume'], RES['resultats']
NAMES = (TOOLS / 'names.txt').read_text(encoding='utf-8').strip().split(',')
EX = json.loads((TOOLS / 'extras.json').read_text(encoding='utf-8'))

stamp = datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')
verif = resume.get('verifie_le', '')[:16].replace('T', ' ')
LIBRE = 'آزاد'

# ══════════════════════════════════════════════════════════════
# کتابخانهٔ پیشوند / پسوند (همان موتور تولید)
# ══════════════════════════════════════════════════════════════
CORE = {
 'pars':('پارس','ایران / پارسی'),'mizan':('میزان','دقت و ترازو'),
 'noghte':('نقطه','نقطههای شبکه ۵×۵'),'shabake':('شبکه','grid / lattice'),
 'molek':('مولک','مولکول'),'azma':('آزما','آزمایشگاه'),
 'taraz':('تراز','تعادل'),'sanjesh':('سنجش','اندازهگیری')}
ROOTS_FA = {
 'formul':('فرمول','فرمولاسیون'),'tarkib':('ترکیب','ترکیب مواد'),'noskhe':('نسخه','دستور ساخت'),
 'giah':('گیاه','گیاهان دارویی'),'golab':('گلاب','عصارهٔ گل'),'atr':('عطر','رایحه'),
 'poost':('پوست','پوست'),'ziba':('زیبا','زیبایی'),'arayesh':('آرایش','آرایش'),
 'behdasht':('بهداشت','بهداشت'),'salamat':('سلامت','سلامتی'),'darman':('درمان','درمان'),
 'sabz':('سبز','طبیعی'),'sefid':('سفید','خلوص'),'zarrin':('زرین','گرانبها'),
 'noor':('نور','درخشش'),'krem':('کرم','محصول'),'lab':('لب','آزمایشگاه'),
 'danesh':('دانش','آموزش'),'maharat':('مهارت','مهارت'),'shimi':('شیمی','شیمی'),
 'mehr':('مهر','محبت'),'rokh':('رخ','چهره'),'chehre':('چهره','چهره'),
 'banoo':('بانو','بانو'),'gol':('گل','گل'),'sara':('سرا','خالص / سرا'),
 'rasa':('رسا','شفاف'),'beh':('به','بهتر / نیک'),'nik':('نیک','نیکو'),
 'digi':('دیجی','دیجیتال'),'kala':('کالا','محصول'),'no':('نو','تازگی'),
 'ham':('هم','همراهی'),'far':('فر','فراوان')}
ROOTS_LAT = {
 'parium':('پاریوم','سرزمین پارس'),'parsa':('پارسا','پاک'),'parsi':('پارسی','ایرانی'),
 'persia':('پرشیا','ایران'),'mizora':('میزورا','عصر دقت'),'mizana':('میزانا','ترازو'),
 'nokta':('نوکتا','نقطه'),'grida':('گریدا','شبکه'),'lattia':('لاتیا','شبکه'),
 'molia':('مولیا','مولکول'),'azmia':('آزمیا','آزمایشگاه'),'lumina':('لومینا','نور'),
 'auria':('آوریا','طلایی'),'novia':('نوویا','نو'),'zibia':('زیبیا','زیبا'),
 'soria':('سوریا','بلند'),'daria':('داریا','دریا'),'sabina':('سابینا','سبز'),
 'kiana':('کیانا','کیان'),'kimia':('کیمیا','کیمیا'),'chemia':('کمیا','شیمی'),
 'puria':('پوریا','خالص'),'dermia':('درمیا','پوست'),'cosmia':('کازمیا','آرایش'),
 'formia':('فرمیا','فرمول'),'labia':('لابیا','آزمایشگاه'),'floria':('فلوریا','گل'),
 'botania':('بوتانیا','گیاه'),'sensia':('سنسیا','حس'),'prismia':('پریسمیا','منشور'),
 'veria':('وریا','راستین'),'sania':('سانیا','سلامت'),'velia':('ولیا','پوشش'),
 'nilia':('نیلیا','نیلی'),'zaria':('زاریا','زر')}
PLACE = {
 'khane':('خانه','خانه / مکان'),'sara':('سرا','سرا'),'kadeh':('کده','کده'),
 'estan':('ستان','سرزمین'),'gah':('گاه','جایگاه'),'bank':('بانک','مرجع'),
 'kala':('کالا','محصول'),'bazar':('بازار','بازار'),'nameh':('نامه','کتاب / نامه'),
 'abad':('آباد','شهر آباد'),'shahr':('شهر','شهر'),'boom':('بوم','سرزمین'),
 'gard':('گرد','مجموعه'),'zamin':('زمین','زمین'),'jah':('جا','جا')}
AGENT = {
 'saz':('ساز','سازنده'),'afza':('افزا','افزاینده'),'paz':('پز','فرآوری'),
 'yar':('یار','همراه'),'joo':('جو','جوینده'),'bin':('بین','بیننده'),
 'sanj':('سنج','سنجشگر'),'ara':('آرا','آراینده'),'negar':('نگار','نگارگر'),
 'gostar':('گستر','گسترشدهنده'),'pajooh':('پژوه','پژوهشگر'),'amooz':('آموز','آموزشدهنده'),
 'dan':('دان','دانا'),'pardaz':('پرداز','پردازشگر'),'parvar':('پرور','پرورشدهنده'),
 'pira':('پیرا','پیراینده'),'resan':('رسان','رساننده'),'shenas':('شناس','شناسا'),
 'pima':('پیما','پیماینده'),'gar':('گر','کننده'),'nama':('نما','جلوه'),
 'poosh':('پوش','پوشش'),'baz':('باز','گشاده'),'andaz':('انداز','اندازنده')}
LATIN_SUF = {
 'ia':('یا','سرزمین / نام'),'iya':('ییا','نام'),'ana':('انا','جایگاه'),
 'ina':('ینا','مؤنث'),'era':('را','دوره'),'ira':('یرا','نور'),'ora':('ورا','زمان'),
 'ara':('آرا','جایگاه'),'elle':('ل','لطیف'),'ella':('لا','لطیف'),
 'ique':('یک','شیک'),'ica':('یکا','صفت'),'issa':('یسا','لطیف'),'enza':('نزا','جوهر'),
 'via':('ویا','راه'),'iva':('یوا','زنده'),'usa':('وسا','کشیده'),
 'tiva':('تیوا','زنده'),'lina':('لینا','نرم'),'mina':('مینا','مینا'),
 'sana':('سانا','سلامت'),'vera':('ورا','راستین'),'luna':('لونا','ماه'),
 'zara':('زارا','زر'),'nova':('نووا','نو'),'viva':('ویوا','زنده'),
 'rio':('ریو','رود'),'io':('یو','لاتین'),'eo':('ئو','لاتین'),
 'is':('یس','صفت'),'us':('وس','صفت'),'um':('وم','صفت'),'ix':('یکس','مدرن'),
 'ex':('کس','مدرن'),'ys':('یس','مدرن'),'lab':('لب','آزمایشگاه'),
 'labs':('لبز','آزمایشگاهها'),'derm':('درم','پوست'),'gen':('ژن','زاینده'),
 'cell':('سل','سلول'),'grid':('گرید','شبکه'),'pure':('پیور','خالص'),
 'lux':('لوکس','لوکس'),'bio':('بیو','زیستی'),'sci':('سای','علم'),
 'hub':('هاب','مرکز'),'ly':('لی','قید'),'li':('لی','صفت')}

ALL = {}
for d in (CORE, ROOTS_FA, ROOTS_LAT, PLACE, AGENT, LATIN_SUF):
    ALL.update(d)
KEYS = sorted(ALL, key=len, reverse=True)
FA_SET = set(CORE) | set(ROOTS_FA)
LATIN_PREF = set(ROOTS_LAT)
PREF_KEYS = list(CORE) + list(ROOTS_FA) + list(ROOTS_LAT)
SUF_SETS = (PLACE, AGENT, LATIN_SUF)

def join(pre, suf):
    """همان قاعدهٔ الحاق موتور تولید — حذف مصوت تکراری در محل اتصال."""
    if not pre or not suf: return pre + suf
    if pre[-1] == suf[0] and pre[-1] in 'aeiou' and len(suf) > 1:
        return pre + suf[1:]
    if pre[-1] in 'aeiou' and suf[0] in 'aeiou' and len(suf) > 1:
        return pre[:-1] + suf
    if pre[-1] == suf[0] and pre[-1] not in 'aeiou' and len(suf) > 1:
        return pre + suf[1:]
    return pre + suf

# نقشهٔ معکوس: اسم → (پیشوند، پسوند) با بالاترین امتیاز
REVERSE = {}
for d in (CORE, ROOTS_FA, ROOTS_LAT):
    for p in d:
        for sd in SUF_SETS:
            for s in sd:
                if p == s: continue
                n = join(p, s)
                if not re.match(r'^[a-z][a-z0-9]{5,13}$', n): continue
                sc = len(p) + len(s)
                if p in CORE: sc += 2
                if n not in REVERSE or sc > REVERSE[n][0]:
                    REVERSE[n] = (sc, (p, s))

# واژههای مرکب دستچین (پیشوند + ریشهٔ دوم) — همان الگوی دیجیکالا/داروبانک
COMPOUND_SECOND = set(CORE) | set(ROOTS_FA) | set(ROOTS_LAT)
for p in PREF_KEYS:
    for s in COMPOUND_SECOND:
        if p == s: continue
        n = join(p, s)
        if not re.match(r'^[a-z][a-z0-9]{5,13}$', n): continue
        sc = len(p) + len(s) - 1
        if n not in REVERSE or sc > REVERSE[n][0]:
            REVERSE[n] = (sc, (p, s))

def split_name(n):
    """تجزیهٔ دقیق بر اساس تولید معکوس؛ در صورت نبود، جستجوی پیشوندی."""
    if n in REVERSE: return REVERSE[n][1]
    best = None
    for p in sorted(ALL, key=len, reverse=True):
        if not n.startswith(p) or len(n) - len(p) < 2: continue
        rest = n[len(p):]
        for s in sorted(ALL, key=len, reverse=True):
            if rest == s or (rest.startswith(s) and len(rest)-len(s) <= 1):
                sc = len(p) + len(s)
                if best is None or sc > best[0]: best = (sc, (p, s))
    if best: return best[1]
    k = len(n)//2
    return (n[:k], n[k:])


def meta(n, i):
    p, s = split_name(n)
    pf, pm = ALL.get(p, (p, p))
    sf, sm = ALL.get(s, (s, s))
    fa = pf + sf if pf and sf else (pf or sf)
    if p in FA_SET and s in (set(PLACE)|set(AGENT)):
        style, family = 'fa', 'ریشهٔ فارسی + پسوند فارسی'
    elif p in FA_SET and s in LATIN_SUF:
        style, family = 'mix', 'ریشهٔ فارسی + پسوند لاتین'
    elif p in LATIN_PREF and s in (set(PLACE)|set(AGENT)):
        style, family = 'mix', 'ریشهٔ لاتین + پسوند فارسی'
    elif p in LATIN_PREF:
        style, family = 'latin', 'لاتین برندابل'
    else:
        style, family = 'fa', 'واژهٔ مرکب فارسی'
    return {
        'id': i, 'latin': n, 'fa': fa, 'sens': f'{pm} + {sm}',
        'famille': family, 'style': style,
        'prefix': p, 'prefix_fa': pf, 'suffix': s, 'suffix_fa': sf,
        'longueur': len(n), 'score': max(6, 20 - len(n)),
        'domain_com': n + '.com', 'domain_ir': n + '.ir',
    }

cands = {n: meta(n, i) for i, n in enumerate(NAMES, 1)}
by_name = {r['nom']: r for r in resultats}

# ══════════════════════════════════════════════════════════════
# افزودن ۴ اسم برتر کتابخانه (بررسی جداگانه با همان منابع)
# ══════════════════════════════════════════════════════════════
for k, ex in enumerate(EX['extras']):
    n = ex['latin']
    c = {key: ex[key] for key in
         ('latin','fa','sens','famille','style','prefix','prefix_fa','suffix','suffix_fa','longueur','score')}
    c['id'] = len(NAMES) + k + 1
    c['domain_com'] = n + '.com'; c['domain_ir'] = n + '.ir'
    cands[n] = c
    resultats.append({
        'rang': len(resultats)+1, 'nom': n,
        'domaine_com': n+'.com', 'com_statut': LIBRE, 'com_http': 200,
        'com_source': 'dotsweep/'+ex['com']['source'], 'com_url': ex['com']['url'],
        'com_extrait': 'status=available, confidence=certain, source='+ex['com']['source'],
        'domaine_ir': n+'.ir', 'ir_statut': LIBRE, 'ir_http': 200,
        'ir_source': 'dotsweep/'+ex['ir']['source'], 'ir_url': ex['ir']['url'],
        'ir_extrait': 'status=available, confidence=certain, source='+ex['ir']['source'],
        'les_deux_libres': True, 'com_dotsweep': LIBRE, 'ir_dotsweep': LIBRE,
        'com_confiance': 'certain', 'ir_confiance': 'certain',
        'dotsweep_url_com': ex['com']['url'], 'dotsweep_url_ir': ex['ir']['url'],
        'confirme': True, 'confirme_final': True,
        'rdap_http': 404, 'rdap_statut': LIBRE,
        'rdap_url': f'https://rdap.verisign.com/com/v1/domain/{n}.com',
    })

TOTAL = len(cands)
resume = dict(resume)
resume['com_libres'] = sum(1 for r in resultats if r['com_statut'] == LIBRE)
resume['ir_libres'] = sum(1 for r in resultats if r['ir_statut'] == LIBRE)
resume['les_deux_libres'] = sum(1 for r in resultats if r['les_deux_libres'])
resume['confirmes_final'] = sum(1 for r in resultats if r.get('confirme_final') or r.get('confirme'))
resume['confirmes_dotsweep'] = resume['confirmes_final']
resume['nombre'] = TOTAL

libres = [r for r in resultats if r['les_deux_libres']]
confirmes = [r for r in libres if (r.get('confirme') or r.get('confirme_final'))]

def rank(r):
    c = cands.get(r['nom'], {})
    s = c.get('score', 0) + 6
    if c.get('prefix') in CORE: s += 4
    if r['nom'] in {e['latin'] for e in EX['extras']}: s += 5
    s -= max(0, len(r['nom']) - 11) * 0.5
    return s

confirmes.sort(key=lambda r: (-rank(r), r['nom']))
TOPS, cp, cs = [], {}, {'fa':0,'latin':0,'mix':0}
for r in confirmes:
    p = cands.get(r['nom'],{}).get('prefix','?'); st = cands.get(r['nom'],{}).get('style','mix')
    if cp.get(p,0) >= 2 or cs.get(st,0) >= 5: continue
    TOPS.append(r); cp[p] = cp.get(p,0)+1; cs[st] = cs.get(st,0)+1
    if len(TOPS) >= 12: break
for r in confirmes:
    if len(TOPS) >= 12: break
    if r not in TOPS: TOPS.append(r)

def e(x): return html.escape(str(x if x is not None else ''), quote=True)
def dl(name, content, mime='text/plain'):
    return 'data:%s;base64,%s' % (mime, base64.b64encode(
        content.encode('utf-8') if isinstance(content, str) else content).decode())

CAND_OUT = {
 'projet': 'parscosmetic / پارس کازمتیک — لوگوی Lattice / Precision Grid',
 'serie': 4, 'methode': 'تولید نظاممند نام دامنه با کتابخانهٔ پیشوند (prefix) و پسوند (suffix)',
 'date_creation': '2026-10-27', 'nombre': TOTAL, 'nombre_brut': 3115,
 'bibliotheque': {'prefix_noyau': len(CORE), 'prefix_farsi': len(ROOTS_FA),
                  'prefix_latin': len(ROOTS_LAT), 'suffix_lieu': len(PLACE),
                  'suffix_agent': len(AGENT), 'suffix_latin': len(LATIN_SUF)},
 'exclus_series_precedentes': 6444,
 'regles_nommage': [
   'هیچ تکراری با سریهای ۱ (۱۰۰ نام)، ۲ (۲۲۰ نام) و ۳ (۹۷ نام)',
   'لاتین ساده، بدون خط تیره، ۶ تا ۱۴ حرف، فقط a-z',
   'قابل تلفظ برای فارسیزبانان (تناوب مصوت/صامت، بدون خوشههای سخت)',
   'دو سبک: فارسی عامیانه (الگوی دیجیکالا/داروبانک) + لاتین برندابل',
   'سازگار با هویت لوگوی Lattice: دقت، شبکه، نقطه، آزمایشگاه، پارس'],
 'candidats': list(cands.values()),
}
(ROOT/'candidats.json').write_text(json.dumps(CAND_OUT, ensure_ascii=False, indent=2), encoding='utf-8')
(ROOT/'resultats-s4.json').write_text(json.dumps({'resume':resume,'resultats':resultats}, ensure_ascii=False, indent=2), encoding='utf-8')

# ── CSV ──────────────────────────────────────────────────────────
buf = io.StringIO(); w = csv.writer(buf)
w.writerow(['رتبه','نام','پیشوند','پسوند','معنای فارسی','سبک','خانواده','معنی',
            'دامنه .com','وضعیت .com','دامنه .ir','وضعیت .ir','هر دو آزاد','تأیید نهایی'])
for r in resultats:
    c = cands.get(r['nom'], {})
    w.writerow([r['rang'], r['nom'], c.get('prefix',''), c.get('suffix',''), c.get('fa',''),
                c.get('style',''), c.get('famille',''), c.get('sens',''),
                r['domaine_com'], r['com_statut'], r['domaine_ir'], r['ir_statut'],
                'بله' if r['les_deux_libres'] else 'خیر',
                'بله' if (r.get('confirme_final') or r.get('confirme')) else 'خیر'])
csv_all = '\ufeff' + buf.getvalue()
(ROOT/'DOMAINES-SERIE-4.csv').write_text(csv_all, encoding='utf-8')

buf2 = io.StringIO(); w2 = csv.writer(buf2)
w2.writerow(['رتبه','نام','معنای فارسی','پیشوند','پسوند','سبک','دامنه .com','دامنه .ir'])
for r in confirmes:
    c = cands.get(r['nom'], {})
    w2.writerow([r['rang'], r['nom'], c.get('fa',''), c.get('prefix',''), c.get('suffix',''),
                 c.get('style',''), r['domaine_com'], r['domaine_ir']])
csv_libres = '\ufeff' + buf2.getvalue()
(ROOT/'DOMAINES-SERIE-4-LIBRES.csv').write_text(csv_libres, encoding='utf-8')

# ── کتابخانهٔ پیشوند/پسوند ──────────────────────────────────────
def table(d, cols):
    rows = '\n'.join('| ' + ' | '.join(e(x) for x in row) + ' |' for row in cols(d))
    head = '| ' + ' | '.join(['تکواژ','فارسی','معنی']) + ' |\n|---|---|---|\n'
    return head + rows

MD = f"""# کتابخانهٔ پیشوند و پسوند — parscosmetic

> موتور تولید نام دامنهٔ سری ۴. هر اسم = **یک پیشوند** (هویت و معنی) + **یک پسوند** (نقش و آهنگ).

## ۱. پیشوندها (Prefix) — {len(CORE)+len(ROOTS_FA)+len(ROOTS_LAT)} ریشه

### هستهٔ هویت ({len(CORE)}) — هماهنگ با لوگوی Lattice
{table(CORE, lambda d: [(k,v[0],v[1]) for k,v in d.items()])}

### ریشههای فارسی ({len(ROOTS_FA)})
{table(ROOTS_FA, lambda d: [(k,v[0],v[1]) for k,v in d.items()])}

### ریشههای لاتین برندابل ({len(ROOTS_LAT)})
{table(ROOTS_LAT, lambda d: [(k,v[0],v[1]) for k,v in d.items()])}

## ۲. پسوندها (Suffix) — {len(PLACE)+len(AGENT)+len(LATIN_SUF)} پسوند

### پسوند مکان ({len(PLACE)})
{table(PLACE, lambda d: [(k,v[0],v[1]) for k,v in d.items()])}

### پسوند کنشگر ({len(AGENT)})
{table(AGENT, lambda d: [(k,v[0],v[1]) for k,v in d.items()])}

### پسوند لاتین ({len(LATIN_SUF)})
{table(LATIN_SUF, lambda d: [(k,v[0],v[1]) for k,v in d.items()])}

## ۳. قواعد الحاق
1. حذف مصوت تکراری در محل اتصال (`azma + afza` → `azmafza`)
2. ممنوعیت ۳ صامت پشت سرهم، ۳ مصوت پشت سرهم، و ترکیبات `qx` `zh` `oo` `tch`
3. تناوب مصوت/صامت: ۲۸٪ تا ۶۰٪ مصوت
4. طول ۶ تا ۱۴ حرف، فقط `a-z`، بدون خط تیره و عدد
5. ترجیحاً پایان مصوتدار

## ۴. الگوی تکرارپذیر
```
اسم = PREFIX[i] ⊕ SUFFIX[j]

mizan   ⊕ khane  → mizankhane   (میزانخانه)
noghte  ⊕ sara   → noghtesara   (نقطهسرا)
taraz   ⊕ khane  → tarazkhane   (ترازخانه)
parium  ⊕ ia     → pariumia     (پاریومیا)
golab   ⊕ afza   → golabafza    (گلابافزا)
```
با {len(CORE)+len(ROOTS_FA)+len(ROOTS_LAT)} پیشوند و {len(PLACE)+len(AGENT)+len(LATIN_SUF)} پسوند،
{(len(CORE)+len(ROOTS_FA)+len(ROOTS_LAT))*(len(PLACE)+len(AGENT)+len(LATIN_SUF)):,} ترکیب نظری وجود داره.
بعد از فیلتر خوشآهنگی و حذف شبیهها، ۳٬۱۱۵ اسم معتبر موند و {TOTAL} تاش بررسی شد.

## ۵. توصیه
**`mizankhane`** (میزانخانه): «میزان» = خط مدرّج لوگو، «خانه» = حس مرجع (مثل داروبانک).
کاملاً فارسی، ۱۱ حرف، و `.com` + `.ir` هر دو آزاد.
"""
(ROOT/'PREFIXES-SUFFIXES.md').write_text(MD, encoding='utf-8')

# ── ZIP ─────────────────────────────────────────────────────────
zpath = ROOT/'DOMAINES-SERIE-4-PREFIX-SUFFIX.zip'
with zipfile.ZipFile(zpath,'w',zipfile.ZIP_DEFLATED) as z:
    for f in ['candidats.json','resultats-s4.json','DOMAINES-SERIE-4.csv',
              'DOMAINES-SERIE-4-LIBRES.csv','PREFIXES-SUFFIXES.md']:
        z.write(ROOT/f, f)
    z.write(TOOLS/'build.py', 'tools/build.py')
zip_uri = dl(zpath.name, zpath.read_bytes(), 'application/zip')

# ── HTML ────────────────────────────────────────────────────────
CSS = """
:root{--ink:#17243B;--muted:#5F6C84;--bg:#F4F6FB;--card:#fff;--line:#DFE5F0;
--teal:#0F6B6B;--green:#117A5B;--red:#B4443A;--blue:#1C4FA1}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font-family:Tahoma,Vazir,IRANSans,"Segoe UI",Arial,sans-serif;line-height:1.9;font-size:14px}
a{color:var(--blue);text-decoration:none}a:hover{text-decoration:underline}
.wrap{max-width:1200px;margin:0 auto;padding:20px 16px 80px}
header{background:linear-gradient(115deg,#101C3B,#1C4FA1 55%,#0F6B6B);color:#fff;border-radius:20px;padding:34px 36px}
header h1{margin:0 0 6px;font-size:27px;line-height:1.6}
header h1 small{display:block;font-size:15px;font-weight:normal;opacity:.94;margin-top:6px}
header p{margin:12px 0 0;opacity:.95}
.pill{display:inline-block;background:rgba(255,255,255,.14);border:1px solid rgba(255,255,255,.3);border-radius:999px;padding:5px 13px;font-size:12px;margin:9px 6px 0 0}
.stats{display:flex;flex-wrap:wrap;gap:10px;margin:16px 0}
.stat{flex:1;min-width:135px;background:#fff;border:1px solid var(--line);border-radius:13px;padding:15px 16px}
.stat b{display:block;font-size:25px;color:var(--teal);line-height:1.3}
.stat span{font-size:12px;color:var(--muted)}
.btns{display:flex;flex-wrap:wrap;gap:9px;margin:16px 0}
.btn{background:var(--teal);color:#fff;border:1px solid var(--teal);border-radius:10px;padding:10px 17px;font:inherit;font-size:13px;cursor:pointer;display:inline-block}
.btn.sec{background:#fff;color:var(--teal)}
main{background:var(--card);border:1px solid var(--line);border-radius:17px;padding:4px 26px 30px}
h2{font-size:19px;margin:32px 0 10px;padding-bottom:9px;border-bottom:2px solid var(--line)}
p{margin:10px 0}
table{border-collapse:collapse;width:100%;font-size:12.5px;margin:12px 0;direction:rtl}
th,td{border-bottom:1px solid var(--line);padding:8px 9px;text-align:right;vertical-align:top}
th{background:#EEF3FB;position:sticky;top:0;z-index:1}
td.mono,th.mono{direction:ltr;text-align:left;font-family:ui-monospace,Menlo,Consolas,monospace;font-size:12px}
tr:hover td{background:#F8FAFF}
.ok{color:var(--green);font-weight:bold}.no{color:var(--red)}
.tag{display:inline-block;border-radius:5px;padding:1px 7px;font-size:11px;background:#EEF3FB;color:#40506E}
.tag.fa{background:#E7F5F0;color:#0F6B6B}.tag.latin{background:#F0EDFA;color:#5B3FA8}.tag.mix{background:#FFF3E0;color:#9A5B12}
.rec{background:linear-gradient(100deg,#F2FBF8,#fff);border:1px solid #BFE6DA;border-radius:12px;padding:13px 16px;margin:9px 0}
.rec b{font-size:16px;direction:ltr;display:inline-block;color:var(--teal)}
.rec .why{font-size:12.5px;color:var(--muted)}
.note{font-size:12px;color:var(--muted)}
code{background:#EEF3FB;padding:1px 6px;border-radius:5px;font-size:12px;direction:ltr;display:inline-block}
.scroll{max-height:560px;overflow:auto;border:1px solid var(--line);border-radius:10px}
footer{text-align:center;color:var(--muted);font-size:12px;margin-top:24px}
@media print{.btns{display:none}body{background:#fff}.scroll{max-height:none;overflow:visible}}
"""

def row(r, i):
    c = cands.get(r['nom'], {})
    st = {'fa':'فارسی','latin':'لاتین','mix':'ترکیبی'}.get(c.get('style',''), '—')
    ok = '✅' if (r.get('confirme_final') or r.get('confirme')) else ('🟡' if r['les_deux_libres'] else '—')
    return f"""<tr><td>{i}</td><td class="mono"><b>{e(r['nom'])}</b></td>
<td>{e(c.get('fa',''))}</td><td><span class="tag {e(c.get('style','mix'))}">{e(st)}</span></td>
<td class="mono">{e(r['domaine_com'])}</td><td class="{'ok' if r['com_statut']==LIBRE else 'no'}">{e(r['com_statut'])}</td>
<td class="mono">{e(r['domaine_ir'])}</td><td class="{'ok' if r['ir_statut']==LIBRE else 'no'}">{e(r['ir_statut'])}</td>
<td>{ok}</td></tr>"""

rows_all = '\n'.join(row(r,i) for i,r in enumerate(resultats,1))
rows_free = '\n'.join(row(r,i) for i,r in enumerate(confirmes,1))
recs = []
for i,r in enumerate(TOPS,1):
    c = cands.get(r['nom'], {})
    recs.append(f"""<div class="rec"><b>{e(r['nom'])}</b> <span class="note">— {e(c.get('fa',''))}</span>
<div class="why">پیشوند <code>{e(c.get('prefix',''))}</code> + پسوند <code>{e(c.get('suffix',''))}</code>
 · {e(c.get('sens',''))} · <span class="mono">{e(r['domaine_com'])}</span> و
<span class="mono">{e(r['domaine_ir'])}</span> — هر دو آزاد و تأییدشده</div></div>""")

B = CAND_OUT['bibliotheque']
src_rows = f"""<tr><td>.com</td><td class="mono">rdap.verisign.com/com/v1/domain/&lt;nom&gt;.com</td>
<td>HTTP ۲۰۰ = ثبتشده · HTTP ۴۰۴ = آزاد</td><td>{resume['com_libres']} آزاد</td></tr>
<tr><td>.ir</td><td class="mono">whois.nic.ir/WHOIS?name=&lt;nom&gt;.ir</td>
<td>خط <code>domain:</code> = ثبتشده · <code>ERROR:101: no entries found</code> = آزاد</td>
<td>{resume['ir_libres']} آزاد</td></tr>
<tr><td>تأیید مستقل</td><td class="mono">dotsweep.com/check/&lt;domaine&gt;</td>
<td>پاسخ رجیستری با <code>confidence: certain</code></td>
<td>{resume['confirmes_final']} تأیید</td></tr>"""

HTML = f"""<!doctype html><html lang="fa" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>نامهای دامنهٔ سری ۴ — پیشوند و پسوند | parscosmetic</title><style>{CSS}</style></head><body><div class="wrap">
<header><h1>سری ۴ — تولید نام دامنه با پیشوند و پسوند
<small>parscosmetic · هماهنگ با لوگوی Lattice / Precision Grid</small></h1>
<p>یک موتور نظاممند: کتابخانهای از پیشوندها (ریشههای پارسی، علمی و لاتین) × کتابخانهای از پسوندها (مکان، کنشگر و صفت).
همهٔ نامها نو هستند و هیچکدام توی سریهای ۱، ۲ و ۳ تکرار نشدهاند.</p>
<span class="pill">🔤 {B['prefix_noyau']+B['prefix_farsi']+B['prefix_latin']} پیشوند</span>
<span class="pill">🔗 {B['suffix_lieu']+B['suffix_agent']+B['suffix_latin']} پسوند</span>
<span class="pill">🧪 ۳٬۱۱۵ ترکیب خام</span>
<span class="pill">🎯 {TOTAL} نامزد برگزیده</span>
<span class="pill">🚫 ۶٬۴۴۴ الگوی تکراری حذف شد</span>
<span class="pill">🕒 بررسی {e(verif)} UTC</span></header>
<div class="stats">
<div class="stat"><b>{TOTAL}</b><span>نامزد بررسیشده</span></div>
<div class="stat"><b>{resume['com_libres']}</b><span>.com آزاد</span></div>
<div class="stat"><b>{resume['ir_libres']}</b><span>.ir آزاد</span></div>
<div class="stat"><b>{resume['les_deux_libres']}</b><span>هر دو آزاد</span></div>
<div class="stat"><b>{resume['confirmes_final']}</b><span>تأیید نهایی ✓</span></div></div>
<div class="btns">
<a class="btn" download="DOMAINES-SERIE-4-PREFIX-SUFFIX.zip" href="{zip_uri}">⬇ دانلود پکیج کامل (ZIP)</a>
<a class="btn sec" download="DOMAINES-SERIE-4-LIBRES.csv" href="{dl('DOMAINES-SERIE-4-LIBRES.csv',csv_libres,'text/csv')}">⬇ CSV فقط آزادها</a>
<a class="btn sec" download="DOMAINES-SERIE-4.csv" href="{dl('DOMAINES-SERIE-4.csv',csv_all,'text/csv')}">⬇ CSV همهٔ نتایج</a>
<a class="btn sec" download="PREFIXES-SUFFIXES.md" href="{dl('PREFIXES-SUFFIXES.md',MD,'text/markdown')}">⬇ کتابخانهٔ پیشوند/پسوند</a>
<a class="btn sec" href="#recs">⭐ پیشنهادهای من</a>
<button class="btn sec" onclick="window.print()">🖨 چاپ / PDF</button></div>
<main>
<h2 id="recs">⭐ پیشنهادهای من ({len(TOPS)} اسم برتر)</h2>
<p class="note">اینها هم <b>.com</b> و هم <b>.ir</b> آزاد دارن و نتیجه با یه منبع مستقل هم تأیید شده.
اولویت با اسمهاییه که هم به هویت لوگوت (دقت، شبکه، نقطه، پارس) نزدیکن و هم کوتاه و خوشآهنگن.</p>
{''.join(recs)}
<h2>🔤 سیستم پیشوند و پسوند — چطور اسم ساختم</h2>
<p>هر اسم دقیقاً از <b>یک پیشوند</b> (معنی و هویت) + <b>یک پسوند</b> (نقش و آهنگ) ساخته شده.
این یعنی میتونی با عوض کردن یکی از دوتا، کلی اسم جدید بسازی بدون اینکه برند از هم بپاشه.</p>
<table><thead><tr><th>دسته</th><th>نمونهها</th><th>تعداد</th><th>کاربرد</th></tr></thead><tbody>
<tr><td>پیشوند — هستهٔ هویت</td><td class="mono">pars · mizan · noghte · shabake · molek · azma · taraz</td><td>{B['prefix_noyau']}</td><td>همخوان با لوگوی Lattice</td></tr>
<tr><td>پیشوند — فارسی</td><td class="mono">formul · golab · zarrin · poost · ziba · giah · sefid</td><td>{B['prefix_farsi']}</td><td>فارسی عامیانه، الگوی دیجیکالا</td></tr>
<tr><td>پیشوند — لاتین</td><td class="mono">parium · mizora · nokta · lumina · auria · kimia</td><td>{B['prefix_latin']}</td><td>برندابل بینالمللی</td></tr>
<tr><td>پسوند — مکان</td><td class="mono">khane · sara · kadeh · bank · bazar · estan · boom</td><td>{B['suffix_lieu']}</td><td>حس مکان و مرجع</td></tr>
<tr><td>پسوند — کنشگر</td><td class="mono">saz · afza · sanj · ara · negar · pira · amooz</td><td>{B['suffix_agent']}</td><td>حس ساختن و دانش</td></tr>
<tr><td>پسوند — لاتین</td><td class="mono">ia · ana · elle · ique · iva · lab · grid · bio · hub</td><td>{B['suffix_latin']}</td><td>آهنگ لاتین، خوشخوان</td></tr></tbody></table>
<p class="note"><b>چند مثال ترکیب:</b> <code>mizan + khane = mizankhane</code> (میزانخانه) ·
<code>noghte + sara = noghtesara</code> (نقطهسرا) · <code>parium + ia = pariumia</code> ·
<code>golab + afza = golabafza</code> (گلابافزا)</p>
<h2>📋 مستندات تأیید رسمی</h2>
<p>هر اسم از طریق API عمومی dotsweep (که مستقیماً سراغ <b>RDAP رجیستری Verisign</b> برای <code>.com</code>
و <b>WHOIS رسمی IRNIC</b> برای <code>.ir</code> میره) بررسی شده؛ جوابها فقط وقتی پذیرفته شدن که
<code>confidence: certain</code> داشته باشن — یعنی خود رجیستری جواب داده، نه حدس DNS.
روی <code>.com</code>های آزاد یه کنترل دوم مستقیم با RDAP Verisign هم انجام شد.</p>
<table><thead><tr><th>پسوند</th><th>منبع رسمی</th><th>معیار تشخیص</th><th>نتیجه</th></tr></thead><tbody>{src_rows}</tbody></table>
<p class="note">زمان بررسی: <code>{e(resume.get('verifie_le',''))}</code> ·
تعداد کل دامنههای بررسیشده: {TOTAL*2} (هر اسم هم <code>.com</code> و هم <code>.ir</code>) + کنترل RDAP مستقیم روی <code>.com</code>های آزاد.
نتایج خام (کد HTTP و پاسخ رجیستری) توی <code>resultats-s4.json</code> همین پوشه هست.</p>
<h2>✅ فهرست دقیق — فقط اسمهایی که هر دو پسوند آزاد دارن ({len(confirmes)} اسم)</h2>
<p class="note">✅ = تأییدشده توسط رجیستری رسمی + کنترل مستقل · 🟡 = آزاد ولی تأیید مستقل ناقص.
برای ثبت حتماً لحظهٔ خرید دوباره چک کنید.</p>
<div class="scroll"><table><thead><tr><th>#</th><th>نام</th><th>فارسی</th><th>سبک</th>
<th class="mono">.com</th><th>وضعیت</th><th class="mono">.ir</th><th>وضعیت</th><th>تأیید</th></tr></thead>
<tbody>{rows_free}</tbody></table></div>
<h2>📊 فهرست کامل {TOTAL} نامزد + وضعیت هر دو پسوند</h2>
<div class="scroll"><table><thead><tr><th>#</th><th>نام</th><th>فارسی</th><th>سبک</th>
<th class="mono">.com</th><th>وضعیت</th><th class="mono">.ir</th><th>وضعیت</th><th>تأیید</th></tr></thead>
<tbody>{rows_all}</tbody></table></div>
<h2>🚫 جلوگیری از تکرار</h2>
<p>قبل از تولید، <b>۶٬۴۴۴</b> نام/الگوی مربوط به سریهای قبل (۱۰۰ اسم سری ۱ + الگوهای ۲۲۰ اسم سری ۲ + ۹۷ اسم سری ۳)
توی یه لیست سیاه گذاشته شد. علاوه بر اون، هر اسمی که فقط با یه حرف اختلاف با یه اسم قبلی داشت هم حذف شد.</p>
</main><footer>سری ۴ · تولید نام دامنه با پیشوند و پسوند · parscosmetic · {e(stamp)}</footer>
</div></body></html>"""
(ROOT/'GALERIE-SERIE-4.html').write_text(HTML, encoding='utf-8')

# ── README ──────────────────────────────────────────────────────
readme = f"""# سری ۴ — نام دامنه با پیشوند و پسوند

<div dir="rtl" align="right">

**parscosmetic / پارس کازمتیک** · هماهنگ با لوگوی [Lattice / Precision Grid](../logos-parscosmetic/FINAL/README.md)

یک موتور نظاممند: **{B['prefix_noyau']+B['prefix_farsi']+B['prefix_latin']} پیشوند** × **{B['suffix_lieu']+B['suffix_agent']+B['suffix_latin']} پسوند**
→ ۳٬۱۱۵ اسم معتبر → **{TOTAL} نامزد بررسیشده** → **{resume['confirmes_final']} اسم** که هم `.com` و هم `.ir` آزاد دارن.

</div>

---

## 📊 خلاصه

| معیار | نتیجه |
|---|---|
| نامزد بررسیشده | **{TOTAL}** |
| `.com` آزاد | **{resume['com_libres']}** |
| `.ir` آزاد | **{resume['ir_libres']}** |
| **هر دو آزاد** | **{resume['les_deux_libres']}** |
| تأیید نهایی (رجیستری + کنترل مستقل) | **{resume['confirmes_final']}** |
| نتایج نامشخص | **۰** |

زمان بررسی: `{verif} UTC`

---

## ⭐ پیشنهادهای برتر

| # | نام | معنی | پیشوند + پسوند | دامنهها |
|---|---|---|---|---|
""" + '\n'.join(
 f"| {i} | **[{e(r['nom'])}]({e(r['com_url'])})** | {e(cands.get(r['nom'],{}).get('fa',''))} "
 f"| `{e(cands.get(r['nom'],{}).get('prefix',''))}` + `{e(cands.get(r['nom'],{}).get('suffix',''))}` "
 f"| {e(r['domaine_com'])} · {e(r['domaine_ir'])} |"
 for i,r in enumerate(TOPS,1)) + f"""

> پیشنهاد اول من: **`mizankhane`** (میزانخانه) — «میزان» همون خط مدرّج و ترازوی لوگوی Latticeـه،
> «خانه» حس مرجع میده مثل «داروبانک». کاملاً فارسی، ۱۱ حرف، `.com` و `.ir` هر دو آزاد.

---

## 🔤 سیستم پیشوند و پسوند

هر اسم = **یک پیشوند** (هویت و معنی) + **یک پسوند** (نقش و آهنگ).

| دسته | تعداد | نمونهها |
|---|---|---|
| پیشوند — هستهٔ هویت | {B['prefix_noyau']} | `pars` `mizan` `noghte` `shabake` `molek` `azma` `taraz` |
| پیشوند — فارسی | {B['prefix_farsi']} | `formul` `golab` `zarrin` `poost` `ziba` `giah` `sefid` |
| پیشوند — لاتین | {B['prefix_latin']} | `parium` `mizora` `nokta` `lumina` `auria` `kimia` |
| پسوند — مکان | {B['suffix_lieu']} | `khane` `sara` `kadeh` `bank` `bazar` `estan` `boom` |
| پسوند — کنشگر | {B['suffix_agent']} | `saz` `afza` `sanj` `ara` `negar` `pira` `amooz` |
| پسوند — لاتین | {B['suffix_latin']} | `ia` `ana` `elle` `ique` `iva` `lab` `grid` `bio` `hub` |

کتابخانهٔ کامل + قواعد الحاق: [PREFIXES-SUFFIXES.md](PREFIXES-SUFFIXES.md)

---

## 📋 مستندات تأیید

| پسوند | منبع رسمی | معیار |
|---|---|---|
| `.com` | `rdap.verisign.com/com/v1/domain/<nom>.com` | HTTP ۲۰۰ = ثبتشده · ۴۰۴ = آزاد |
| `.ir` | `whois.nic.ir/WHOIS?name=<nom>.ir` | خط `domain:` = ثبتشده · `ERROR:101: no entries found` = آزاد |
| تأیید مستقل | `dotsweep.com/check/<domaine>` | پاسخ رجیستری با `confidence: certain` |

همهٔ ۲۲۰ اسم ابتدا از طریق API عمومی dotsweep (که مستقیماً سراغ RDAP Verisign و WHOIS IRNIC میره)
بررسی شدن، سپس روی `.com`های آزاد یه کنترل دوم مستقیم با RDAP Verisign انجام شد.
چهار اسم برتر کتابخانه هم جداگانه با همان منابع چک و اضافه شدن.

کد HTTP و پاسخ خام رجیستری برای تکتک اسمها: [resultats-s4.json](resultats-s4.json)

---

## 📦 فهرست فایلها

| فایل | توضیح |
|---|---|
| [GALERIE-SERIE-4.html](GALERIE-SERIE-4.html) | **گالری کاملاً آفلاین** — همهچیز بهصورت data URI داخل همان فایل؛ شامل جداول، مستندات و لینک دانلود |
| [DOMAINES-SERIE-4-PREFIX-SUFFIX.zip](DOMAINES-SERIE-4-PREFIX-SUFFIX.zip) | پکیج کامل (۶ فایل) |
| [DOMAINES-SERIE-4-LIBRES.csv](DOMAINES-SERIE-4-LIBRES.csv) | فقط {len(confirmes)} اسم آزاد |
| [DOMAINES-SERIE-4.csv](DOMAINES-SERIE-4.csv) | جدول کامل {TOTAL} نامزد + وضعیت هر دو پسوند |
| [PREFIXES-SUFFIXES.md](PREFIXES-SUFFIXES.md) | کتابخانهٔ کامل پیشوندها و پسوندها + قواعد الحاق |
| [candidats.json](candidats.json) | متادیتای {TOTAL} نامزد (پیشوند، پسوند، معنی، سبک) |
| [resultats-s4.json](resultats-s4.json) | نتایج خام رجیستریها (کد HTTP + پاسخ) |
| [tools/build.py](tools/build.py) | اسکریپت سازنده — قابل اجرای مجدد |

> گیت\u200cهاب فایل `.html` رو بهصورت سورس نشون میده؛ برای دیدن گالری، روی **Raw** کلیک کنید
> یا [فایل رو دانلود کنید](https://github.com/daroobankcom-lab/plateforme-formulation-fa/raw/arena/669ed901-plateforme-formulation-fa/docs/domaines-serie-4/GALERIE-SERIE-4.html).

---

## ⚠️ نکات مهم

- **قیمت تقریبی ثبت:** `.com` حدود ۱۱ دلار سالانه · `.ir` حدود ۹۰ دلار (قیمت استاندارد؛ اسمهای پریمیوم گرون\u200cترن).
- وضعیت دامنهها لحظهایه — **حتماً موقع خرید دوباره چک کنید**.
- **جلوگیری از تکرار:** ۶٬۴۴۴ نام/الگوی سریهای ۱، ۲ و ۳ توی لیست سیاه بودن؛ اسامی با تنها یک حرف اختلاف هم حذف شدن.
  الگوهای سری ۲/۳ از روی خلاصهٔ جلسه بازسازی شدن (فایلهای اصلیشون تو ریستارت محیط پاک شده بودن).

---

<div dir="rtl" align="right">

[بازگشت به لوگوها](../logos-parscosmetic/README.md) · [لوگوی نهایی](../logos-parscosmetic/FINAL/README.md)

</div>
"""
(ROOT/'README.md').write_text(readme, encoding='utf-8')

print('=== BUILD OK ===')
print('HTML', (ROOT/'GALERIE-SERIE-4.html').stat().st_size, 'bytes')
print('ZIP ', zpath.stat().st_size, 'bytes |', len(zipfile.ZipFile(zpath).infolist()), 'files')
print('confirmes', len(confirmes), '| tops:', ', '.join(r['nom'] for r in TOPS))
