"""Original vector figures — schematic or calculated as indicated in the captions."""
from pathlib import Path
import math
from html import escape
import json

ROOT = Path(__file__).resolve().parents[1]
COLORS=['#0a7168','#a95023','#435991','#855a82']


def label(x,y,t,size=15,color='#103d41',persian=False,anchor='middle'):
    return (f'<text x="{x}" y="{y}" fill="{color}" text-anchor="{anchor}" font-size="{size}" '
            f'direction="{"rtl" if persian else "ltr"}">{escape(str(t))}</text>')


def stroke(x1,y1,x2,y2,col='#cedcd8',w=1):
    return f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{col}" stroke-width="{w}"/>'


def save(name,title,body,height=326):
    (ROOT/'images/svg'/f'{name}.svg').write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" role="img" viewBox="0 0 720 {height}" font-family="Vazir,Latin, sans-serif">\n'
        f'<title>{title}</title>\n<rect width="720" height="{height}" fill="#f8fbfa"/>\n'+ '\n'.join(body)+'\n</svg>\n')


def pathways(name,title,rows):
    body=[label(360,32,title,19,persian=True)]
    for i,(a,b,c) in enumerate(rows):
        y=52+i*54
        for j,t in enumerate((a,b,c)):
            x=600-240*j
            color=COLORS[i%4]
            body.append(f'<rect x="{x-101}" y="{y}" width="202" height="43" rx="4" fill="{color if not j else "white"}" stroke="{color}"/>')
            body.append(label(x,y+27,t,16,color if j else 'white',True))
            if j<2:
                body.append(f'<path d="M{x-108} {y+22}h-22l6 -5m-6 5l6 5" fill="none" stroke="{color}" stroke-width="2"/>')
    save(name,title,body,y+60)


def graph(name,ylabel,xlabel,xs,yticks,lines,dots=False,equality=False,persian_axes=False):
    if persian_axes:
        body=[label(687,25,ylabel,12,anchor='end',persian=True),label(395,317,xlabel,13,persian=True)]
    else:
        body=[label(66,25,ylabel,13,anchor='start'),label(395,317,xlabel,14)]
    x=lambda v:round(78+609*(v-xs[0])/(xs[-1]-xs[0]),2)
    y=lambda v:round(258-211*(v-yticks[0])/(yticks[-1]-yticks[0]),2)
    for t in xs:
        body.extend([stroke(x(t),47,x(t),258),label(x(t),282,t)])
    for t in yticks:
        body.extend([stroke(78,y(t),687,y(t)),label(64,y(t)+5,t,14,anchor='end')])
    if equality:
        body.append(f'<path d="M{x(xs[0])} {y(yticks[-1])}L{x(xs[-1])} {y(yticks[0])}" fill="none" stroke="#566a6b" stroke-width="1.5" stroke-dasharray="6 5"/>')
    for i,(a,seq) in enumerate(lines):
        c=COLORS[i]; start=270+150*i
        body.extend([stroke(start,20,start+24,20,c,3),label(start+30,25,a,14,c,anchor='start')])
        if dots:
            body.extend(f'<circle cx="{x(k)}" cy="{y(v)}" r="4" fill="{c}" opacity=".69"/>' for k,v in seq)
        else:
            points=' '.join(f'{x(k)},{y(v)}' for k,v in seq)
            body.append(f'<polyline fill="none" stroke="{c}" stroke-width="3" points="{points}"/>')
    save(name,ylabel+' / '+xlabel,body)


def main():
    rows=['EdC','EdT','EdP','Extrait']
    body=[label(375,31,'Ethanol-based fragrances   /   Typical usage (%)',17)]
    for i in range(0,41,5):
        body.extend([stroke(120+14*i,55,120+14*i,273),label(120+14*i,300,i)])
    for i,(a,b) in enumerate([(3,8),(5,15),(10,20),(15,40)]):
        y=65+52*i
        body+= [label(67,y+20,rows[i],17),f'<rect x="{120+14*a}" y="{y}" width="{14*(b-a)}" height="30" rx="4" fill="{COLORS[i]}"/>',label(120+7*(a+b),y+20,f'{a}–{b}',15,'white')]
    save('chahar-ghalzat-atr','بازه‌های هم‌پوشان بازار',body)
    graph('vapor','P* (kPa)','Temperature (°C)',[15,20,25,30,35,40],[0,4,8,12,16,20],[(name,[(t,10**(a-b/(c+t+273.15))/1000) for t in range(15,41)]) for name,a,b,c in [('Ethanol',10.33675,1648.22,-42.232),('Water',10.11564,1687.537,-42.98)]])
    graph('monhani-tabkhir-not','m(t) / m(0)','t (min)',[0,30,60,90,120,150,180],[0,.2,.4,.6,.8,1],[(f'k = {k}',[(t,math.exp(-k*t)) for t in range(181)]) for k in [.08,.02,.004]])
    graph('haram-not-boyayi','I (a.u.)','t (min)',[0,20,40,60,80,100,120],[0,1,2,3,4,5],[('A',[(t,4.5*math.exp(-t/14)) for t in range(121)]),('B',[(t,(1+0.23*t)*math.exp(-t/35)) for t in range(121)]),('C',[(t,(.9+t*.032)*math.exp(-t/135)) for t in range(121)])])
    graph('psychometric','P(correct)','log10 (c / c50)',[-3,-2,-1,0,1,2,3],[0,.2,.4,.6,.8,1],[('3-AFC',[(t/20,1/3+2/3/(1+10**(-t/20))) for t in range(-60,61)]),('Chance',[(-3,1/3),(3,1/3)])])
    pathways('khanevadeh-boyayi','از واژهٔ توصیفی به انتخاب نشانهٔ حسی',[('مرکباتی','پوست تازه','تلخیِ بخش سفید'),('گلی','گلبرگ رز','مرز با صابون'),('چوبی','تراشهٔ خشک','مرز با دود'),('کهربایی','شیرینی رزینی','مرز با وانیل خالص')])
    pathways('az-giah-ta-esans','چه چیزی همراه رایحه می‌آید؟',[('گل و بخار','میعان و جدایی فاز','سهم محلول در آب'),('پوست و فشار','جداسازی مکانیکی','موم و جزء کم‌فرّار'),('گل و حلال','کانکریت و ابسولوت','حلال باقیمانده'),('ماده و سیال فشرده','تغییر توان حل‌کنندگی','گزینش برش‌ها')])
    axis=[t/100 for t in range(401)]
    peak=lambda x,mu,sd:math.exp(-((x-mu)/sd)**2/2)
    graph('resolve','Signal (a.u.)','Time (min)',[0,.5,1,1.5,2,2.5,3,3.5,4],[0,.25,.5,.75,1,1.25],[('I',[(x,peak(x,1.6,.16)+.48*peak(x,1.88,.16)) for x in axis]),('II',[(x,peak(x,2.45,.13)+.48*peak(x,3.28,.14)) for x in axis])])
    graph('calibration','Area ratio','Concentration (mg/L)',[0,2,4,6,8,10],[0,.5,1,1.5,2,2.5],[('Calibrators',[(1,.22),(2,.42),(4,.82),(6,1.22),(8,1.62),(10,2.02)]),('Sample',[(5,1.02)])],True)
    graph('balance','Score','xB  (xA + xB = 1)',[0,.2,.4,.6,.8,1],[0,1,2,3,4,5,6],[('Linear',[(0,2),(1,4)]),('Mixture',[(i/100,2+2*i/100+8*i/100*(1-i/100)) for i in range(101)])])
    graph('zamanbandi-arzyabi-atr','Score','Time (min)',[0,30,60,90,120,150,180,210,240],[0,1,2,3,4,5],[('P',list(zip([0,15,60,120,240],[5,4,2,1,0]))),('Q',list(zip([0,15,60,120,240],[3,3,2.5,2,1])))])
    pathways('sakhtare-mahalool-atr','جست‌وجوی علت کدورت در محلول',[('بعد از آب','کاهش قدرت حلال','سری با آب کمتر'),('تنها در سرما','بلور یا جدایی فاز','برگشت و میکروسکوپ'),('بعد از پمپ','سازگاری قطعه','شاهدِ شیشه'),('بعد از حل‌یار','تغییر فاز تجمعی','سری دما و غلظت')])
    pathways('masir-mastishan','پایان استراحت؛ سه شاهد مستقل',[('ظاهر','کدورت و جرم ذره','پایداری پس از برگشت'),('ترکیب','نسبت نشانگر به شاهد','ردّ افت انتخابی'),('حس','مقایسهٔ کددار','حد اختلاف عملی')])
    graph('flux','J / J0','t (min)',[0,10,20,30,40,50,60],[0,.2,.4,.6,.8,1],[('R = 0.01',[(t,1/(1+.01*t)) for t in range(61)]),('R = 0.06',[(t,1/(1+.06*t)) for t in range(61)])])
    pathways('nofuz-nur-basteh','تفکیک نور از گرما و اثر قطعه',[('شیشهٔ شاهد','روشنایی مهارشده','اثر نور'),('همان شیشه','پوشش مات، هم‌دما','خط پایهٔ حرارتی'),('بستهٔ فروش','روشنایی یکسان','حفاظت کل بسته'),('بستهٔ فروش','تاریک، تماس با واشر','اثر قطعه در تاریکی')])
    pathways('nofuz-atr-dar-post','مسیرهای رقیب ماده پس از نشستن قطره',[('سطح آزاد','تبخیر','بخار در هوای نزدیک'),('لایهٔ شاخی','تقسیم و انتشار','انبار موقت یا عبور'),('سطح در تماس','انتقال به پارچه','سهم قابل بازیابی'),('بستر واکنش','تغییر شیمیایی','محصول تبدیل')])
    pathways('se-padideh-vakonesh-posti','سرنخ برای ارجاع، نه تشخیص از روی زمان',[('تحریک','آسیب مستقیم','دوز و سد پوستی'),('حساسیت تماسی','حافظهٔ ایمنی','سابقه و بازتماس'),('فوتوتوکسیسیته','ماده و نور مؤثر','نقشهٔ تابش'),('آلرژی نوری','پاسخ ایمنی وابسته به نور','ارزیابی تخصصی')])
    graph('imani-faza-tahviyeh','C / C0','Minutes after emission stops',[0,10,20,30,40,50,60],[0,.2,.4,.6,.8,1],[(f'{k} / h',[(t,math.exp(-k*t/60)) for t in range(61)]) for k in [1,3,6]])
    graph('photo','Lemon oil (%)','Bergamot oil (%)',[0,.1,.2,.3,.4],[0,.5,1,1.5,2],[('Sum = 1',[(0,2),(.4,0)])])
    pathways('astaneh-mavad-hassasiatza','سه تصمیم مستقل با یک نام ماده',[('مجموع واقعی','سقف همان کاربرد','وضعیت مصرف'),('شرط کیفی','روش و واحد معین','پذیرش گرید'),('نام تجمیعی','آستانهٔ همان بازار','تصمیم برچسب')])
    pathways('naghsheh-farayand-tolid','سرنوشت بچ را کدام داده روشن می‌کند؟',[('ورودی','هویت و سند گرید','اجازهٔ توزین'),('بالک','موازنه و یکنواختی','اجازهٔ انتقال'),('پس از صافی','بازیابی و ظاهر','اجازهٔ پرکنی'),('بستهٔ پر','عملکرد و سوابق','تصمیم واحد کیفیت')])
    forms=json.loads((ROOT/'donnees/atelier.json').read_text())['forms']
    body=[label(360,30,'Final composition   /   % w/w',18)]
    for i,f in enumerate(forms):
        p=f['product']; y=52+29*i
        vals=[float(p['A']),float(p.get('E96',0))*.96,float(p.get('W',0))+float(p.get('E96',0))*.04]
        body.append(label(46,y+13,f['id']))
        x=80
        for j,v in enumerate(vals+[max(0,100-sum(vals))]):
            body.append(f'<rect x="{x}" y="{y}" width="{v*6}" height="16" fill="{COLORS[j]}"/>'); x+=v*6
    for i,t in enumerate(['Accord','Ethanol','Water','Other']):
        body.extend([stroke(84+160*i,333,106+160*i,333,COLORS[i],9),label(114+160*i,338,t,15,anchor='start')])
    save('balances','موازنهٔ محصول',body,355)
    pathways('naghsheh-tasmim-atr','کدام مشاهده برای تصمیم مصرف‌کننده معتبر است؟',[('ترجیح بو','بلاتر و گذشت زمان','انتخاب حسی'),('آلرژی شناخته‌شده','برچسب و نظر درمانگر','پرهیز هدفمند'),('نشت یا تغییر بو','بچ و تاریخ و بسته','توقف و گزارش'),('تنگی نفس یا تورم گلو','قطع مواجهه','کمک فوری پزشکی')])
    panel=json.loads((ROOT/'donnees/panel.json').read_text())
    dots=[]
    for m in panel.values():
        levels=m['levels'];
        if '1000' in levels and '100000' in levels:
            dots.append([levels['1000']['average'],levels['100000']['average']])
    graph('intensity','میانگین شدت، رقت ۱:۱۰۰٬۰۰۰','میانگین شدت، رقت ۱:۱٬۰۰۰',[0,20,40,60,80,100],[0,20,40,60,80,100],[(f'n = {len(dots)}',dots)],True,equality=True,persian_axes=True)


if __name__ == '__main__': main()
