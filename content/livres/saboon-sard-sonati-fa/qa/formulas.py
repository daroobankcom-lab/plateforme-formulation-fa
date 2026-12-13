#!/usr/bin/env python3
"""Build educational formula tables from explicitly sourced, rounded SAP factors."""
from decimal import Decimal as D, ROUND_HALF_UP
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
OILS = {
    'olive': {'fa':'روغن زیتون (غیرتفاله، خوراکی یا آرایشی با COA)', 'naoh':'0.135','koh':'0.190','source':'R15','cross':'R13','profile':'اولئیک غالب؛ کف کرمی و ملایمت نسبی، سختی محدود'},
    'coconut': {'fa':'روغن نارگیل ۷۶ درجه (جامد، نه کسری/فراکشنه)', 'naoh':'0.183','koh':'0.257','source':'R15','cross':'R14','profile':'لوریک و میریستیک؛ کف سریع، سختی و پاک‌کنندگی بیشتر'},
    'palm': {'fa':'روغن پالم (گوشت میوه، نه هستهٔ پالم)', 'naoh':'0.142','koh':'0.199','source':'R15','cross':'R14','profile':'پالمیتیک؛ سختی و کف کرمی؛ منشأ و تأمین باید ثبت شود'},
    'castor': {'fa':'روغن کرچک (روغن ثابت، نه اسانس)', 'naoh':'0.128','koh':'0.180','source':'R15','cross':'R16','profile':'ریسینولئیک؛ پایداری کف، سهم زیاد می‌تواند چسبندگی دهد'},
    'shea': {'fa':'کرهٔ شی (غیرکسری، با COA)', 'naoh':'0.128','koh':'0.179','source':'R15','cross':None,'profile':'اولئیک و استئاریک؛ ملایمت نسبی و کمک به ساختار'},
    'cocoa': {'fa':'کرهٔ کاکائو (غیرکسری)', 'naoh':'0.138','koh':'0.194','source':'R15','cross':None,'profile':'استئاریک و پالمیتیک؛ سختی و دوام، خطر ترک در سهم زیاد'},
    'sunflower': {'fa':'روغن آفتابگردان (معمولی، نه high-oleic)', 'naoh':'0.135','koh':'0.189','source':'R15','cross':'R14','profile':'لینولئیک در نوع معمولی؛ نرم‌کنندگی نسبی و حساسیت به اکسیداسیون'},
}
SPECS = [
 {'id':'F1','title':'صابون پایهٔ تک‌روغنی زیتون','chapter':13,'oils':{'olive':1000},'alkali':'NaOH','assay':'0.98','discount':'0.05','water':'330.00','method':'سرد؛ قالب کم‌عمق و عایق ملایم','temp':'روغن و لیم هر دو ۳۵–۴۵ °C؛ اختلاف کمتر از ۱۰ °C','cure':'۶ تا ۸ هفته برای پایش؛ روزهای ۱، ۷، ۱۴، ۲۸ و ۴۲ ثبت شود؛ زمان به‌تنهایی معیار پذیرش نیست','errors':'نرمی و ردیابی دیر در زیتون خالص؛ دما و آب را در بچ بعدی کنترل کنید؛ تغییر فرمول در همان بچ ممنوع','qc':'قلیای سوزآور آزاد، pH محلول، جرم، ظاهر و کف در آب سخت ثابت؛ نمونهٔ مرکز و لبه','focus':'پایهٔ شاهد برای مقایسهٔ روغن‌ها؛ کف کرمی نه حجیم','design':'زیتون به‌تنهایی برای آموزش اثر اولئیک انتخاب شد، نه برای ادعای پوست حساس. این فرمول فاقد اسانس، رنگ و پودر است.'},
 {'id':'F2','title':'صابون متعادل چندروغنی','chapter':13,'oils':{'olive':500,'coconut':200,'palm':200,'castor':100},'alkali':'NaOH','assay':'0.98','discount':'0.05','water':'300.00','method':'سرد؛ ذوب پالم در بن‌ماری ملایم؛ ردیابی سبک','temp':'روغن و لیم ۳۵–۴۵ °C؛ پالم کاملاً ذوب و یکنواخت','cure':'حداقل ۴ هفته پایش و معمولاً ۶ هفته برای ارزیابی؛ ادامه تا پایداری جرم و آزمون معتبر','errors':'اثر کرچک در درصد بالا و پالم در دمای پایین؛ برش و نشانه‌های چسبندگی ثبت شود','qc':'قلیای آزاد، pH، جرم، سختی، کف و ظاهر؛ نمونه از مرکز و لبه','focus':'تعادل کف، سختی و ملایمت نسبی؛ مرجع مقایسه برای جایگزینی پالم','design':'نارگیل برای کف و پالم برای سختی‌اند؛ کرچک سهم محدود دارد. نسبت‌ها در فاز روغنی انتخاب شده‌اند، نه در کل بچ.'},
 {'id':'F3','title':'کف بیشتر با کنترل خشکی','chapter':13,'oils':{'olive':400,'coconut':250,'shea':200,'castor':100,'cocoa':50},'alkali':'NaOH','assay':'0.98','discount':'0.05','water':'300.00','method':'سرد؛ ذوب شی و کاکائو، ردیابی سبک و عایق ملایم','temp':'۳۵–۴۵ °C؛ کره‌ها کاملاً ذوب و دمای مخلوط کنترل شود','cure':'۴ تا ۶ هفته پایش؛ ادامه تا پایداری جرم و آزمون معتبر','errors':'نارگیل بالاتر می‌تواند خشک‌کننده باشد؛ ترک و دانه‌های کره بررسی شوند؛ بدون ادعای ملایمت بالینی','qc':'آزمون کف در آب ثابت، قلیای آزاد، pH، سختی و بو؛ ارزیابی خشکی فقط با آزمون محصول تأییدشده','focus':'افزایش کف سریع در مقایسه با F1؛ کنترل خشکی فقط فرض طراحی است','design':'شی و زیتون برای تعدیل حس انتخاب شدند؛ بدون دادهٔ مصرف‌کننده «کنترل خشکی» ادعای محصول نیست.'},
 {'id':'F4','title':'سختی و دوام بیشتر','chapter':13,'oils':{'olive':350,'coconut':200,'palm':250,'cocoa':150,'castor':50},'alkali':'NaOH','assay':'0.98','discount':'0.05','water':'280.00','method':'سرد؛ ذوب چربی‌های سخت؛ ردیابی سبک و قالب کم‌عمق','temp':'۴۰–۴۵ °C برای فاز روغنی و لیم؛ دمای فاز روغنی زیر دمای دود','cure':'۴ تا ۶ هفته پایش؛ ادامه اگر جرم ناپایدار یا ترک دارد','errors':'تبلور زودرس و ترک با کاکائو؛ دمای روغن و قالب را ثبت کنید؛ اصلاح در بچ بعدی','qc':'قلیای آزاد، سختی، سایش، ظاهر، جرم و کف در آب ثابت','focus':'ساختار سخت‌تر در طراحی؛ دوام واقعی باید در آزمون سایش سنجیده شود','design':'سهم پالم و کاکائو برای ساختار انتخاب شده است؛ مقدار کرچک پایین نگه داشته شد تا چسبندگی محدود شود.'},
 {'id':'F5','title':'فرمول بدون پالم و بدون هستهٔ پالم','chapter':13,'oils':{'olive':450,'coconut':200,'shea':200,'sunflower':100,'castor':50},'alkali':'NaOH','assay':'0.98','discount':'0.05','water':'320.00','method':'سرد؛ جایگزینی پالم با شی و تنظیم آب؛ عایق ملایم','temp':'۳۵–۴۵ °C؛ روغن آفتابگردان در پایان فاز روغنی','cure':'۶ تا ۸ هفته پایش؛ پایداری اکسیداسیون جداگانه بررسی شود','errors':'نرمی اولیه یا لکهٔ نارنجی؛ نسبت روغن حساس را در بچ بعدی کاهش دهید','qc':'قلیای آزاد، pH، جرم، ظاهر، بوی کهنگی و کف؛ بررسی روغن آفتابگردان ورودی','focus':'بدون روغن پالم؛ جایگزینی سختی باید با آزمون تأیید شود','design':'عدم پالم یک مشخصهٔ فرمول است، نه ادعای زیست‌محیطی یا سلامت. روغن نارگیل و شی جایگزین مستقیم پالم نیستند.'},
 {'id':'F6','title':'خمیر پتاسیمی آموزشی (نه صابون مایع آماده)','chapter':13,'oils':{'olive':700,'coconut':200,'castor':100},'alkali':'KOH','assay':'0.90','discount':'0.00','water':'404.80','method':'گرم/خمیر؛ پخت کنترل‌شده و هم‌زدن تا همگنی؛ بدون رقیق‌سازی در جدول','temp':'ترکیب ۴۵–۵۵ °C؛ پخت با کنترل و بدون جوش شدید؛ ظرفیت و تهویه تأیید شود','cure':'خمیر بسته‌بندی‌نشده؛ استراحت پایش ۷ تا ۱۴ روز، سپس تصمیم بر مبنای آزمون؛ رقیق‌سازی و پایداری جداگانه','errors':'کدری یا چسبندگی خمیر، قلیای آزاد یا جدایش فاز؛ رقیق‌سازی خودسرانه یا فروش ممنوع','qc':'قلیای سوزآور آزاد، pH و همگنی؛ پیش از هر رقیق‌سازی، ارزیابی میکروبی و حفاظت لازم است','focus':'مقایسهٔ قلیای پتاسیمی و حل‌پذیری؛ صفر درصد تخفیف، نه دستور برای مصرف','design':'KOH جداگانه از ستون KOH منبع خوانده شده است. این خمیر محصول مایع آماده نیست و آب اضافه برای رقیق‌سازی در جدول نیست.'},
 {'id':'F7','title':'صابون معطر با کنترل اسانس','chapter':13,'oils':{'olive':500,'coconut':200,'shea':200,'castor':100},'alkali':'NaOH','assay':'0.98','discount':'0.05','water':'300.00','additives':[{'id':'fragrance','fa':'اسانس ترکیبیِ دارای گواهی دستهٔ ۹ (مادهٔ آموزشی فرضی؛ برند یا مجوزی ادعا نمی‌شود)','grams':'5.00'}],'method':'سرد؛ اسانس فقط پس از ردیابی سبک و با گواهی دستهٔ ۹','temp':'۳۵–۴۰ °C هنگام افزودن اسانس؛ از شعله و جرقه دور','cure':'۴ تا ۶ هفته پایش؛ ارزیابی بو و رنگ در روزهای ۱، ۱۴، ۲۸ و ۴۲','errors':'تغییر رنگ، تسریع ردیابی یا بو؛ گواهی و سازگاری را پیش از بچ بررسی کنید','qc':'قلیای آزاد، pH، بو، رنگ و سازگاری؛ آستانهٔ آلرژن و سقف IFRA بر اساس محصول نهایی','focus':'۵ گرم اسانس در ۱۰۰۰ گرم روغن؛ مثال محاسباتی با سقف فرضی ۰٫۸٪ محصول نهایی','design':'۵ گرم، ۰٫۵٪ روغن و حدود ۰٫۳۵٪ بچ مرطوب است؛ سقف واقعی از گواهی ماده و بازار تعیین می‌شود، نه از این مثال.'},
 {'id':'F8','title':'فرمول مقایسهٔ سرد و گرم (یک فرمول، دو فرآیند)','chapter':13,'oils':{'olive':600,'coconut':200,'cocoa':100,'castor':100},'alkali':'NaOH','assay':'0.98','discount':'0.05','water':'320.00','method':'دو بچ همسان: F8-C سرد و F8-H گرم؛ فرمول و مواد یکسان','temp':'سرد ۳۵–۴۵ °C؛ گرم ترکیب ۴۵–۵۵ °C و پخت کنترل‌شده بدون جوش شدید','cure':'سرد ۴ تا ۶ هفته پایش؛ گرم ۲ تا ۴ هفته پایش؛ پایان هر دو مشروط به آزمون','errors':'در گرم، تبخیر آب و چسبندگی؛ در سرد، ژل نامتقارن؛ ثبت جداگانهٔ تلفات و زمان','qc':'قلیای آزاد، pH، جرم، سختی، کف و ظاهر در دو بچ؛ جدول مقایسهٔ هم‌زمان','focus':'فقط فرآیند متغیر است؛ هیچ ادعای برتری بدون داده','design':'برای مقایسه، روغن، قلیا، آب و ابزار باید یکسان باشند. پخت گرم ممکن است به آب جبرانی نیاز داشته باشد؛ آن آب بخشی از فرمول اولیه نیست و باید ثبت شود.'},
]

def q(value): return D(value).quantize(D('.01'), rounding=ROUND_HALF_UP)
def pct(masses):
    total=sum(masses.values()); raw={k:mass*D(100)/total for k,mass in masses.items()}
    out={k:raw[k].quantize(D('.01'), rounding='ROUND_DOWN') for k in masses}
    missing=int((D(100)-sum(out.values()))*100)
    ranking=sorted(masses,key=lambda k:raw[k]-out[k],reverse=True)
    for k in ranking[:missing]: out[k]+=D('.01')
    assert sum(out.values())==D('100.00')
    return out

def build():
    result=[]
    for spec in SPECS:
        oils={k:D(v) for k,v in spec['oils'].items()}; oil_total=sum(oils.values())
        assert oil_total==D(1000)
        alk=spec['alkali'].lower(); n0=sum((v*D(OILS[k][alk]) for k,v in oils.items()),D(0)); n1=n0*(1-D(spec['discount'])); assay=D(spec['assay']); commercial=n1/assay; display=q(commercial); water=D(spec['water']); additions={x['id']:D(x['grams']) for x in spec.get('additives',[])}
        masses={**oils, alk:display,'water':water,**additions}; total=sum(masses.values()); percentages=pct(masses)
        # The actual active amount is determined by the displayed commercial mass, not by hidden rounding.
        active=display*assay
        result.append({**spec,'oilTotal':str(oil_total),'n0':str(n0),'n1':str(n1),'commercialExact':str(commercial),'commercial':str(display),'activeFromCommercial':str(active),'water':str(water),'waterToPure':str(water/n1),'concentrationPure':str(n1/(n1+water)*100),'concentrationCommercial':str(display/(display+water)*100),'wetMass':str(total),'oilPercent':{k:str(v/oil_total*100) for k,v in oils.items()},'wholePercent':{k:str(v) for k,v in percentages.items()},'masses':{k:str(v) for k,v in masses.items()}})
    return {'schema':'saboon-sard-sonati-fa/educational-formulas-v2','status':'educational_unmanufactured_untested_not_for_sale','molarMasses':{'NaOH':'39.997','KOH':'56.1056'},'reference':'R15','crossReferences':['R12','R13','R14','R16'],'oils':OILS,'formulas':result}

def display6(x): return D(x).quantize(D('.000001'), rounding=ROUND_HALF_UP)
def display3(x): return D(x).quantize(D('.001'), rounding=ROUND_HALF_UP)
def fa(x):
    return str(x).replace('.','٫').translate(str.maketrans('0123456789','۰۱۲۳۴۵۶۷۸۹'))

def md(data):
    notes=json.loads((ROOT/'qa'/'formula_notes.json').read_text(encoding='utf-8'))
    out=ROOT/'chapitres'/'13-kargah-panj-formool-saboon.md'
    head='# ۱۳. کارگاه: هشت فرمول قابل محاسبه و مقایسه\n\n'+notes['intro']+'\n\n## ۱۳–۰ روش خواندن جدول‌ها و ایمنی مشترک\n\n'+notes['method']+'\n\n![مقایسهٔ هشت فرمول کارگاه؛ جدول‌های این فصل دادهٔ محاسباتی F1 تا F8 را تعریف می‌کنند.](../images/svg/moghaayeseh-panj-formool-saboon.svg)\n\n'
    out.write_text(head,encoding='utf-8')
    for f in data['formulas']:
        lines=[f"## ۱۳–{fa(int(f['id'][1:]))} {f['id']} — {f['title']}", '',f"**هدف طراحی.** {f['design']}", '',f"**مبنای وزن.** جدول اول: ۱۰۰۰ گرم روغن = ۱۰۰٫۰۰٪ فاز روغنی. جدول دوم: بچ مرطوب = ۱۰۰٫۰۰٪؛ قلیا و آب داخل جمع‌اند؛ گردکردن درصدها با بزرگ‌ترین باقی‌مانده انجام شده است.", '', '| مادهٔ روغنی | درصد فاز روغنی | جرم (گرم) | SAP '+f['alkali']+' (g/g) | منبع | نقش و مشخصه |','|---|---:|---:|---:|---|---|']
        for k,grams in f['oils'].items():
            o=OILS[k]; lines.append(f"| {o['fa']} | {fa(q(D(f['oilPercent'][k])))}٪ | {fa(q(D(grams)))} | {fa(o[f['alkali'].lower()])} | [{o['source']}] | {o['profile']} |")
        lines.extend([f"| **جمع فاز روغنی** | **۱۰۰٫۰۰٪** | **۱۰۰۰٫۰۰** | — | — | — |",'', '| ماده در بچ مرطوب | جرم (گرم) | درصد کل بچ | توضیح |','|---|---:|---:|---|'])
        for k,grams in f['oils'].items(): lines.append(f"| {OILS[k]['fa']} | {fa(f'{D(grams):.2f}')} | {fa(f['wholePercent'][k])}٪ | فاز روغنی |")
        alk=f['alkali']; lines.append(f"| {alk} تجاری (خلوص {fa(D(f['assay'])*100)}٪) | {fa(f['commercial'])} | {fa(f['wholePercent'][alk.lower()])}٪ | قلیای فعالِ توزین‌شده: {fa(display6(f['activeFromCommercial']))} گرم |")
        lines.append(f"| آب فرایند (مقطر) | {fa(f['water'])} | {fa(f['wholePercent']['water'])}٪ | آب کل این جدول؛ بدون آب رقیق‌سازی اضافه |")
        for a in f.get('additives',[]): lines.append(f"| {a['fa']} | {fa(a['grams'])} | {fa(f['wholePercent'][a['id']])}٪ | پس از ردیابی سبک؛ تأیید ماده و بازار پیش از ساخت |")
        lines.extend([f"| **جمع کل بچ مرطوب** | **{fa(f['wetMass'])}** | **۱۰۰٫۰۰٪** | قلیا و آب هر دو داخل جمع‌اند |",'', '| محاسبه یا کنترل | مقدار و تفسیر |','|---|---|',f"| قلیای نظری N₀ | {fa(display3(f['n0']))} گرم {alk} خالص |",f"| تخفیف (superfat) | {fa(D(f['discount'])*100)}٪؛ N₁ = N₀ × (۱ − {fa(f['discount'])}) = {fa(display3(f['n1']))} گرم |",f"| وزن تجاری قلیا | N₁ ÷ {fa(f['assay'])} = {fa(display6(f['commercialExact']))} گرم پیش از گردکردن؛ توزین: {fa(f['commercial'])} گرم |",f"| آب / قلیای خالصِ هدف | {fa(q(D(f['waterToPure'])))}؛ آب / قلیای تجاری = {fa(q(D(f['water'])/D(f['commercial'])))} |",f"| غلظت محلول لیم (وزنی) | {fa(q(D(f['concentrationPure'])))}٪ بر پایهٔ قلیای خالص؛ {fa(q(D(f['concentrationCommercial'])))}٪ بر پایهٔ مادهٔ تجاری |",f"| روش و دما | {f['method']}؛ {f['temp']} |",f"| عمل‌آوری | {f['cure']} |",f"| آزمون و معیار پذیرش | {f['qc']}؛ قلیای آزاد: ISO 456:1973، نتیجهٔ معتبر و حد داخلیِ مصوب پیش از آزادسازی؛ pH به‌تنهایی کافی نیست |",f"| خطا و اصلاح | {f['errors']} |",f"| وضعیت واقعی | ساخته نشده، آزمون نشده، برای مصرف یا فروش تأیید نشده |",'',f"**تفسیر طراحی.** {f['focus']}. منبع SAP: [R15]؛ دادهٔ تکمیلی زیتون [R13]{'; کرچک [R16]' if 'castor' in f['oils'] else ''}.", ''])
        note=notes[f['id']]
        lines.extend(['',f"### {note['title']}",''])
        for paragraph in note['paragraphs']: lines.extend([paragraph,''])
        with out.open('a',encoding='utf-8') as file: file.write('\n'.join(lines)+'\n')
    with out.open('a',encoding='utf-8') as file:
        for i,section in enumerate(notes.get('closing',[]),9):
            file.write(f'## ۱۳–{fa(i)} {section["title"]}\n\n'+'\n\n'.join(section['text'])+'\n\n')
    out.write_text(out.read_text(encoding='utf-8').rstrip()+'\n',encoding='utf-8')

if __name__=='__main__':
    data=build(); (ROOT/'donnees'/'formules-educatives.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8'); md(data)
