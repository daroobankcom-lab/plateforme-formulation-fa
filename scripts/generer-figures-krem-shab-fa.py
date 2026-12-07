#!/usr/bin/env python3
"""Persian print diagrams; all labels use the bundled font in offline image contexts."""
from pathlib import Path
from html import escape
from base64 import b64encode
import math

root=Path(__file__).resolve().parents[1]
out=root/'content/livres/krem-shab-fa/images/svg'
font=b64encode((root/'public/fonts/vazirmatn-400.woff2').read_bytes()).decode()
ink='#2c3040'; purple='#39486e'; ochre='#b57945';cream='#f9f5ef'
def tx(x,y,s,size=22,color=ink,anchor='start'):
    return f'<text direction="rtl" x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{color}">{escape(s)}</text>'
def rect(x,y,w,h,c,rx=0):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{c}"/>'
def save(k,title,body,foot,h):
    (out/(k+'.svg')).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="{h}" viewBox="0 0 960 {h}" font-family="Vazirmatn, sans-serif"><title>{escape(title)}</title><style>@font-face{{font-family:Vazirmatn;src:url(data:font/woff2;base64,{font}) format("woff2")}}</style>'+rect(0,0,960,h,cream)+rect(0,0,960,70,purple)+rect(906,20,5,29,'#e1b981')+tx(887,47,title,27,'white')+body+tx(909,h-21,foot,18,purple)+'</svg>\n')
def chart(k,title,items,foot):
    b='';
    for i,(label,detail) in enumerate(items):
        y=89+56*i;b+=rect(43,y,871,50,'#ffffff',5)+rect(652,y,262,50,'#e4e8f3',5)+tx(891,y+33,label,21,purple)+tx(630,y+33,detail,20)
    save(k,title,b,foot,146+56*len(items))
def chain(k,title,items,foot):
    b='';
    for i,(a,c) in enumerate(items):
        x=709-i*227;b+=rect(x,111,205,121,'#dcebe2',6)+tx(x+102,160,a,23,purple,'middle')+tx(x+102,200,c,17,ink,'middle');
        if i<3:b+=f'<path d="M{x-3} 170 h-15 m6 -6 l-6 6 6 6" stroke="{ochre}" fill="none" stroke-width="2"/>'
    save(k,title,b,foot,307)
chain('ritm-shabaneh-roozi-pust','در مطالعهٔ شبانه، کدام ساعت؟',[('ساعت دیواری', 'زمان ثبت'), ('خواب فرد', 'زمان بیداری'), ('آخرین مصرف', 'فاصله تا سنجش'), ('محیط', 'دما و رطوبت')],'دو خوانش در ساعت هشت، برای دو برنامهٔ خواب لزوماً هم\u200cارز نیستند.')
chart('abreftgi-va-dama-shab','تغییر زمان، سه کمیت جدا',[('دمای سطح', 'گرمی محیط و محل تماس مهم\u200cاند.'), ('اتلاف آب', 'شار بخار؛ عرق می\u200cتواند خوانش را مخدوش کند.'), ('آب لایهٔ شاخی', 'به روش و حضور محصول باقیمانده حساس است.')],'این شکل منحنی زیستی یا دادهٔ ۲۴ ساعته نیست؛ راهنمای تفسیر است.')
# Two emulsions with identical schematic droplet geometry and opposite phases.
body=''
for x,background,drop,title in [(52,'#e9c49a','#83a9c8','آب در روغن'),(498,'#83a9c8','#e9c49a','روغن در آب')]:
    body+=rect(x,87,408,139,background,10)
    for dx,dy,r in [(43,46,17),(105,96,21),(155,35,16),(213,74,23),(281,108,15),(305,33,19),(362,77,17)]:
        body+=f'<circle cx="{x+dx}" cy="{87+dy}" r="{r}" fill="{drop}" stroke="white" stroke-width="2"/>'
    body+=tx(x+204,265,title,25,ink,'middle')
save('memari-ow-wo','فاز پیوسته کدام است؟',body,'آبی: آب؛ کرم‌رنگ: روغن. اندازه و تعداد قطره‌ها شماتیک‌اند.',325)
chart('naghsheh-sad-se-joz','سه جزء را از سه ادعا جدا کنید',[('سرامید', 'هویت گرید، عیار و توان پراکندگی.'), ('کلسترول', 'وجود در لیست با آرایش لایه\u200cای یکسان نیست.'), ('اسید چرب آزاد', 'نوع زنجیره و سهم مولی را مشخص کنید.')],'جمع درصدهای جرمی، نسبت مولی یا اثبات ترمیم نیست.')
chart('panj-payeh-ghani','نرم\u200cکننده\u200cها یک نقش یکسان ندارند',[('اسکوالان و تری\u200cگلیسرید', 'نرم\u200cکننده\u200cهای مایع؛ لغزش و انتقال را مقایسه کنید.'), ('شی و کرهٔ کاکائو', 'چربی\u200cهای نیمه\u200cجامد؛ تاریخچهٔ سردشدن مهم است.'), ('جوجوبا', 'استرهای مومی؛ نام روغن کافی برای پیش\u200cبینی حس نیست.')],'بافت را در فرمول نهایی و بستهٔ واقعی مقایسه کنید.')
chart('selseleh-ratinoid','نام دقیق مشتق را بخوانید',[('استر رتینیل', 'جرم استر با جرم رتینول برابر نیست.'), ('رتینول و رتینال', 'دو مولکول متفاوت با داده\u200cهای جداگانه\u200cاند.'), ('ترتینوئین', 'دارو است؛ مطالعهٔ آن آزمون کرم آرایشی نیست.')],'این فهرست، نردبان دوز یا رتبه\u200cبندی قطعی تحمل نیست.')
chain('protokol-tahamol-ratinol','تصمیم هنگام خواندن برچسب رتینول',[('هویت', 'کدام مشتق؟'), ('کاربرد', 'برای کدام محل؟'), ('راهنما', 'برچسب نهایی'), ('عارضه', 'قطع و پیگیری')],'افزایش دفعات یا درصد، تکلیف شبانه نیست.')
chart('naghsheh-peptidha','از نام پپتید تا فرضیهٔ آزمون',[('هویت', 'توالی یا نام دقیق و شکل شیمیایی.'), ('ورودی', 'جرم محلول، عیار و حامل\u200cهای همراه.'), ('شاهد', 'حامل جبران\u200cشده و پایهٔ همسان.'), ('پیامد', 'تغییر اندازه\u200cگیری\u200cشده، نه سازوکار پیشنهادی.')],'«دو درصد محلول» با «دو درصد مولکول خالص» فرق دارد.')
chart('niasinamid-va-tahamol','چگونه ادعای یک درصد را بخوانیم؟',[('عدد روی ورودی', 'درصد مادهٔ خام یا درصد خالص؟'), ('شرایط مطالعه', 'شاهد، محل و مدت مشابه بوده\u200cاند؟'), ('نتیجهٔ قابل انتقال', 'فرمول و جمعیت با مورد ما چه فرقی دارند؟')],'درصد، متغیر طراحی است؛ مقیاس تحمل فردی نیست.')
chart('mavad-namonaseb-shab','سه دلیل متفاوت برای کنارگذاشتن یک جزء',[('نامرتبط', 'پیامد هدف را پشتیبانی نمی\u200cکند.'), ('ناسازگار', 'قوام، عیار یا حفاظت در ماتریس تغییر می\u200cکند.'), ('نامناسب برای کاربرد', 'مواجهه یا برچسب موردنظر قابل دفاع نیست.')],'حذف باید دلیل مشخص داشته باشد؛ طبیعی یا مصنوعی بودن معیار کافی نیست.')
chain('memari-formool-saramid','نقشهٔ فرایند برای یک امولسیون لیپیدی',[('ورودی', 'گرید و توزین'), ('ساختار', 'پراکندگی فازها'), ('سردشدن', 'ثبت منحنی دما'), ('تحویل', 'نمونه و بسته')],'این نقشه دستور دما و دور همزن نیست.')
chart('basteh-mohafez','بسته را با آزمون پاسخ\u200cگو کنید',[('نفوذ نور', 'فرمول در بستهٔ فروش و شاهد محافظ بررسی شود.'), ('فضای خالی', 'مقدار پرکنی و دفعات بازشدن ثبت شود.'), ('خروج از بسته', 'جرم هر نوبت و باقی\u200cماندهٔ غیرقابل برداشت ثبت شود.')],'نام «بدون هوا» مدرک حفظ عیار نیست.')
chain('protokol-sanjesh-sobh','چهار گام از ادعا تا خوانش',[('پرسش', 'پیامد اصلی'), ('مقایسه', 'پایه و تخصیص'), ('خوانش', 'محیط ثابت'), ('گزارش', 'تفاوت و عدم قطعیت')],'تغییر نسبت به خط پایه، اختلاف با شاهد نیست.')
chart('taghvim-shabaneh-haftegi','دفتر مشاهده به جای نسخهٔ هفتگی',[('خط پایه', 'محصول معمول و حس صبح ثبت شود.'), ('تغییر', 'در صورت نیاز، تنها یک تغییر قابل پیگیری.'), ('پیگیری', 'محیط، زمان و عارضه ثبت شود.'), ('تصمیم', 'ادامه طبق برچسب، قطع یا مشورت.')],'این طرح تقویم مصرف رتینول یا لایه\u200cبردار نیست.')
chart('kargah-panj-formool-shab','پنج طراحی برای پنج پرسش',[('سرامید', 'لیپیدها در پایه چگونه توزیع می\u200cشوند؟'), ('رتینول', 'چه مقدار خالص و چه مقدار حامل وارد می\u200cشود؟'), ('پپتید و نیاسین\u200cآمید', 'کدام شاهد سهم دو جزء را جدا می\u200cکند؟'), ('اوره و گلیسرین', 'آب سطح و چسبندگی چگونه جدا سنجیده می\u200cشوند؟'), ('ژل\u200cکرم', 'آیا خروج از پمپ تکرارپذیر است؟')],'این\u200cها پرسش\u200cهای طراحی هستند، نه نتایج آزمون.')
chart('se-sath-shaved','سه فاصله میان ماده و ادعا',[('سازوکار', 'فرضیه\u200cای برای طراحی آزمون می\u200cدهد.'), ('دادهٔ فرمول', 'فقط همان نسخه، بسته و شرایط را توصیف می\u200cکند.'), ('دادهٔ کاربرد', 'جمعیت، شاهد، زمان و پیامد تعیین\u200cکننده\u200cاند.')],'برای ادعای برتریِ شب، مطالعهٔ صرفاً شبانه کافی نیست.')

# Worked examples: plot values with a common zero and explicit units.
import json
for slug,title,unit,rows,caption in json.loads((out.parents[1]/'donnees/graphes-exercices.json').read_text()):
    body=tx(906,106,unit,19,purple);maximum=max(row[1] for row in rows)
    for i,(label,value) in enumerate(rows):
        y=123+47*i;body+=rect(105,y,value*490/maximum,29,'#677b9c',3)+tx(900,y+23,label,19)+tx(90,y+23,str(value).translate(str.maketrans('0123456789','۰۱۲۳۴۵۶۷۸۹')),19)
    save(slug,title,body,caption,185+len(rows)*47)

# Original vector plates. Full units and qualifications are printed in the adjacent
# HTML figcaption; keep the plotted legend short enough to read at paperback scale.
def circle(x,y,r,col,stroke='none',width=0):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" stroke="{stroke}" stroke-width="{width}"/>'
def path(d,col,width,fill='none'):
    return f'<path d="{d}" fill="{fill}" stroke="{col}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>'
blue='#97c7dc'; oil='#e9c38f'; line='#42637d'; gold='#bc7840'
def anatomy(kind):
    b=''; h=365
    if kind=='lamella':
        b+=rect(140,92,680,182,blue,8)
        for y in (112,166,220):
            b+=rect(144,y,672,26,oil)
            for x in range(155,808,18):
                b+=path(f'M{x} {y+3}l-2 10 3 8 M{x+5} {y+23}l2 -8 -3 -7',gold,2)+circle(x,y,4,line)+circle(x+5,y+26,4,line)
        b+=tx(480,306,'آبی: آب میان لایه‌ها     ·     طلایی: بخش آب‌گریز',20,ink,'middle')
    elif kind=='wo':
        b+=rect(115,92,730,175,oil,8)
        for x,y,r in [(161,131,18),(240,199,29),(359,142,30),(468,218,24),(570,143,32),(681,223,21),(759,170,26)]:b+=circle(x,y,r,blue,line,3)
        b+=tx(480,306,'قطره‌های آب در یک ماتریس پیوستهٔ روغنی',21,ink,'middle')
    elif kind=='gel':
        b+=rect(120,92,720,178,oil,8)
        for i in range(7):
            x=142+i*90;b+=path(f'M{x} 249 q72 -54 26 -93 t81 -51',line,4)+path(f'M{x} 110 q-22 48 44 75 t13 64',line,3)
        b+=tx(480,306,'شبکهٔ ساختاردهنده در فاز روغنی',20,ink,'middle')
    elif kind=='pickering':
        b+=rect(120,90,720,190,blue,8)+circle(480,183,78,oil)
        for i in range(26):
            theta=2*math.pi*i/26;b+=circle(480+78*math.cos(theta),183+78*math.sin(theta),8,line)
        for x,y in [(190,140),(230,230),(760,190),(695,119)]:b+=circle(x,y,8,line)
        b+=tx(480,313,'ذرات تیره: ذرات مرزی و آزاد     ·     مرکز: قطرهٔ روغن',20,ink,'middle')
    elif kind=='film':
        b+=rect(100,225,760,45,'#b5a295',3)+rect(108,196,210,29,blue,4)+rect(365,203,72,22,blue,4)+rect(453,208,120,17,blue,4)
        for x,r in [(680,8),(714,18),(758,13),(813,19)]:b+=path(f'M{x-r} 225 Q{x} {224-r*2} {x+r} 225 Z',line,1,blue)
        b+=tx(480,310,'پوشش یکنواخت  ·  شکاف میان قطعات فیلم  ·  جزیره‌های جدا',20,ink,'middle')
    elif kind=='core':
        b+=rect(105,90,750,180,'#c3e0e8',8)+circle(480,180,77,'#769da8',line,3)+circle(480,180,41,oil)
        b+=tx(790,168,'پوستهٔ آب‌گرفته',20)+path('M650 164 L548 150',line,2)+tx(310,198,'مرکز خشک',20)+path('M328 192 L437 181',line,2)
        b+=tx(480,308,'برش یک کلوخهٔ فرضی هنگام آب‌گیری',20,ink,'middle')
    elif kind=='drops':
        for x in (100,365,630):b+=rect(x,94,230,171,blue,8)
        for x,y,r in [(701,164,24),(747,171,22),(723,204,23),(786,198,22),(450,175,49),(528,216,17),(139,128,20),(179,123,17),(213,134,18),(253,122,18),(292,130,17)]:b+=circle(x,y,r,oil,'white',2)
        for x,t in [(215,'خامه‌ای‌شدن'),(480,'ادغام'),(745,'تجمع')]:b+=tx(x,306,t,22,ink,'middle')
    else: raise ValueError(kind)
    return b,h
for plate in json.loads((out.parents[1]/'donnees/planches.json').read_text()):
    k,title,kind,items=map(plate.get,('slug','title','kind','items')); tag='طرح و محاسبهٔ آموزشی · کرم شب'
    if kind=='schema':
        body,height=anatomy(items);save(k,title,body,tag,height)
    elif kind=='chain':chain(k,title,items,tag)
    elif kind=='matrix':chart(k,title,items,tag)
    else:
        assert kind=='bars'; body=''; maxv=max(float(v) for _,v in items)
        for i,(label,raw) in enumerate(items):
            y=108+48*i; val=float(raw);body+=tx(908,y+18,label,20)+rect(104,y,val*437/maxv,24,['#567c97','#b98453','#658c82'][i%3],3)+tx(93,y+19,raw.translate(str.maketrans('0123456789.','۰۱۲۳۴۵۶۷۸۹٫')),19)
        body+=path(f'M103 94 V{104+48*(len(items)-1)+36}',line,2);save(k,title,body,tag,173+48*len(items))

# Paired panels use independent y scales so that even a unit error of 100x is legible.
# The shared x axis uses the actual input, not the row number in the exercise.
for case in json.loads((out.parent.parent/'donnees/modeles-comparatifs.json').read_text()):
    points=case['points']; xmin=points[0][0]; xmax=points[-1][0]; body=''
    for n,label in [(1,'تعریف جدول'),(2,'فرض جایگزین')]:
        left=87+(n-1)*456; top=148; width=345; height=188
        values=[p[n] for p in points]; lo=min(0,min(values)); hi=max(0,max(values))
        if hi==lo: hi=lo+1
        coords=[(left+width*(p[0]-xmin)/(xmax-xmin),top+height*(hi-p[n])/(hi-lo)) for p in points]
        def tick(v):return f'{v:.4g}'.translate(str.maketrans('0123456789.-','۰۱۲۳۴۵۶۷۸۹٫−'))
        body+=rect(left,top,width,height,'white')+tx(left+width,113,label,23)
        for frac in (0,.5,1):
            yy=top+height*frac; body+=rect(left,yy,width,1,'#bac2c9')+tx(left-8,yy+5,tick(hi-frac*(hi-lo)),15)
        color=['#24594f','#96552f'][n-1];dash='' if n==1 else 'stroke-dasharray="7 4"'
        body+='<polyline points="'+' '.join(f'{x:.2f},{y:.2f}' for x,y in coords)+f'" fill="none" stroke="{color}" stroke-width="3" {dash}/>'
        for x,y in coords:body+=f'<circle cx="{x:.2f}" cy="{y:.2f}" r="4" fill="{color}"/>'
        for i in (0,len(points)//2,-1): body+=tx(coords[i][0],top+height+24,tick(points[i][0]),16,anchor='middle')
    body+=tx(910,399,'افقی: '+case['x_label'],20)+tx(910,431,'خروجیِ تعریف جدول: '+case['y_label'],20)
    save(case['slug'],case['title'],body,'سناریوی آموزشی · محور عمودیِ هر پنل مستقل است',480)
