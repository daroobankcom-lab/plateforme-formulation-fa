#!/usr/bin/env python3
"""Draw offline, RTL vector teaching figures; no system font dependency."""
from pathlib import Path
from base64 import b64encode
from html import escape
from math import cos,sin,pi
repo=Path(__file__).resolve().parents[1]; dest=repo/'content/livres/formulation-cosmetique-fa/images/svg'; font=b64encode((repo/'public/fonts/vazirmatn-400.woff2').read_bytes()).decode(); ink='#164b47'; copper='#bf814e'; aqua='#a6d9d8'; oil='#eed49c'
def rect(x,y,w,h,c,r=0): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"/>'
def txt(x,y,s,sz=22,c=ink):return f'<text x="{x}" y="{y}" fill="{c}" font-size="{sz}" direction="rtl" text-anchor="middle">{escape(s)}</text>'
def circ(x,y,r,c):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
def path(d,c,w):return f'<path d="{d}" stroke="{c}" stroke-width="{w}" fill="none"/>'
def save(k,title,b,foot): (dest/(k+'.svg')).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="920" height="320" viewBox="0 0 920 320" font-family="Vazirmatn,sans-serif"><title>{title}</title><style>@font-face{{font-family:Vazirmatn;src:url(data:font/woff2;base64,{font}) format("woff2")}}</style>'+rect(0,0,920,320,'#f8f6ef')+rect(0,0,920,59,ink)+txt(460,39,title,27,'white')+b+txt(460,296,foot,18)+'</svg>\n')
def flow(k,t,items,foot):
 b=''
 for i,(a,d) in enumerate(items):
  x=690-221*i;b+=rect(x,100,199,131,'#e4eee7',8)+rect(x,100,199,6,copper)+txt(x+99,155,a)+txt(x+99,197,d,16)
  if i<3:b+=path(f'M{x-3} 163 h-16 l6 -6 m-6 6 l6 6',ink,2)
 save(k,t,b,foot)
b=rect(64,89,440,31,'#ddaa8f')+rect(64,120,440,79,'#e7c2b0')+rect(64,199,440,50,oil)
for i in range(5):b+=path(f'M76 {132+12*i} q42 -15 87 0 t91 0 t91 0 t91 0','#c18d78',3)
for i in range(9):b+=circ(88+48*i,224,18,'#f7e7bd')
for y,a in [(112,'اپیدرم؛ سطح بیرونی: لایهٔ شاخی'),(164,'درم؛ بافت پیوندی و عروق'),(232,'بافت زیرجلدی؛ زیر پوست')]:b+=txt(701,y,a,21)
save('coupe-peau','جایگاه سد پوستی',b,'نمای شماتیک؛ دیده‌شدن تغییر در سطح، نفوذ به درم را اثبات نمی‌کند.')
b=''
for i in range(18):
 a=2*pi*i/18;x,y=277+78*cos(a),159+78*sin(a);b+=path(f'M{x} {y} L{277+40*cos(a+.12)} {159+40*sin(a+.12)}',copper,6)+circ(x,y,8,ink)
b+=txt(650,142,'سر قطبی رو به آب',25)+txt(650,194,'دم آب‌گریز رو به هسته',24)
save('tensioactif-micelle','آرایش سورفکتانت در یک میسل آبی',b,'میسل یک تجمع مولکولی است؛ قطرهٔ روغنِ یک امولسیون نیست.')
b=''
for x,base,drop,label in [(80,oil,aqua,'آب در روغن'),(500,aqua,oil,'روغن در آب')]:
 b+=rect(x,86,340,139,base,8)
 for xx,yy,r in [(48,45,17),(100,92,22),(160,44,25),(233,90,16),(288,43,18)]:b+=circ(x+xx,86+yy,r,drop)
 b+=txt(x+170,257,label,22)
save('emulsions-types','فاز پیوسته تعیین‌کنندهٔ نام امولسیون است',b,'آبی: آب؛ طلایی: روغن. نسبت سطح‌ها اندازه‌گیری کسر حجمی نیست.')
flow('procede-emulsion','کنترل‌های ساخت یک امولسیون',[('آماده‌سازی','گرید و دو فاز'),('امولسیون‌سازی','دما و برش'),('سردکردن','ساختار و اختلاط'),('پایان','نمونه و ثبت')],'ترتیب و نقطهٔ پایان برای همان گرید و تجهیز اعتبارسنجی می‌شوند.')
save('spectre-uv','دو باند فرابنفش و دو پرسش دربارهٔ حفاظت',rect(62,108,248,70,'#cad3e1')+rect(310,108,548,70,'#abbccf')+txt(184,152,'UVB',27)+txt(589,152,'UVA',27)+txt(64,212,'۲۸۰')+txt(311,212,'۳۱۵')+txt(855,212,'۴۰۰')+txt(459,250,'طول موج (نانومتر)',21),'مرزبندی طیف، رتبهٔ حفاظت محصول نیست؛ SPF و UVA-PF جدا سنجیده می‌شوند.')
flow('flux-fabrication','زنجیرهٔ ردیابی در ساخت',[('ورود','بچ ماده و گرید'),('ساخت','جرم و انحراف'),('پرکردن','ظرف و شماره'),('آزادسازی','بازبینی و امضا')],'باید بتوان از هر واحد پرشده به مواد آن و از هر ماده به واحدها برگشت.')
save('bilan-matiere','جرم ورودی با جرم فعال یکی نیست',rect(100,115,720,60,aqua)+rect(100,115,360,60,oil)+txt(280,154,'۲۰ گرم پانتنول')+txt(640,154,'۲۰ گرم آب همراه')+txt(460,222,'۴۰ گرم محلول ۵۰٪ جرمی',25),'آب همراه بخشی از جرم همان محلول است؛ آن را دوباره توزین نکنید.')
flow('preuve-claim','از مادهٔ اولیه تا ادعای محصول',[('هویت','شکل شیمیایی'),('مقدار','عیار واقعی'),('پایداری','مقدار در بسته'),('ادعا','سنجهٔ مرتبط')],'آزمون روی مادهٔ خالص به تنهایی برای ادعای بالینی محصول کافی نیست.')
flow('analyse-sensorielle','مطالعهٔ جفتی: مقایسه درون هر ارزیاب',[('طراحی','دو نمونهٔ کددار'),('ترتیب','متعادل و کور'),('ثبت','دو امتیاز فرد'),('تحلیل','اختلاف و عدم قطعیت')],'میانگین دو گروه به تنهایی هم‌ارزی را نشان نمی‌دهد.')
