import os,math,random
from pathlib import Path
q=Path(os.getenv('Q')); parts=[]; a=parts.append
random.seed(512)
a('''<!doctype html><html lang="fa" dir="rtl"><meta charset="UTF-8"><style>
@font-face{font-family:v;src:url(../../../../public/fonts/vazirmatn-800.woff2);font-weight:800}
@font-face{font-family:v;src:url(../../../../public/fonts/vazirmatn-400.woff2);font-weight:400}
body{background:radial-gradient(ellipse 98% 41% at 53% 53%,#155551 0%,#0c393c 50%,transparent 84%),linear-gradient(144deg,#073035,#062729 54%,#061e22);color:#fdf8eb;font-family:v; margin:0; width:1240px;height:1754px;position:relative;overflow:hidden}
svg{position:absolute;inset:0}
header{margin:0 96px;position:absolute;top:92px;left:0;right:0;font-size:32px;display:flex;justify-content:space-between;color:#f4cc90;align-items:center}
header:before{content:'';position:absolute;width:100%;height:1px;background:#78b9ae90;bottom:-30px}
header .vol{color:#8fcec0;font-size:31px}
section{position:absolute;right:96px;top:246px;text-align:right}
section div{font-size:136px;line-height:1.28;font-weight:800}
section div + div{font-size:99px;line-height:1.42}
p{color:#bee2d9;font-size:36px;line-height:1.65;margin:32px 0 0}
footer{position:absolute;bottom:96px;left:96px;right:96px;border-top:1px solid #89beb5a0;padding-top:49px}
footer b{font-size:54px;font-weight:800}footer small{font-size:30px;color:#eabe84;display:block;margin-top:5px}
footer img{width:238px;position:absolute;bottom:26px;left:0}
</style><body>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1240 1754">
<defs>
  <radialGradient id="aura"><stop offset="0" stop-color="#76ffe3" stop-opacity=".55"/><stop offset="1" stop-color="#45e6c8" stop-opacity="0"/></radialGradient>
  <radialGradient id="shadow"><stop offset="0" stop-color="#031a25" stop-opacity=".92"/><stop offset="1" stop-color="#031a25" stop-opacity="0"/></radialGradient>
  <radialGradient id="glass" cx=".44" cy=".5" r=".52">
   <stop offset="0" stop-color="#02333c" stop-opacity=".56"/>
   <stop offset=".46" stop-color="#0e555e" stop-opacity=".75"/>
   <stop offset=".7" stop-color="#247473" stop-opacity=".86"/>
   <stop offset=".85" stop-color="#45b29e" stop-opacity=".8"/>
   <stop offset=".92" stop-color="#64d5be" stop-opacity=".75"/>
   <stop offset="1" stop-color="#97edd6" stop-opacity=".85"/>
  </radialGradient>
  <linearGradient id="edge" x1="0" y1=".14" x2=".23" y2=".95">
   <stop stop-color="#e8ffec"/><stop offset=".17" stop-color="#97e2cf"/><stop offset=".56" stop-color="#54aca7"/><stop offset=".81" stop-color="#259999"/><stop offset="1" stop-color="#f7d9a4"/>
  </linearGradient>
  <linearGradient id="layer" gradientTransform="rotate(90)">
   <stop stop-color="#0e474d"/><stop offset="1" stop-color="#041a1f"/>
  </linearGradient>
  <linearGradient id="base" x2="0" y2="1">
   <stop stop-color="#052a31" stop-opacity="0"/><stop offset=".68" stop-color="#051e23" stop-opacity=".86"/><stop offset=".94" stop-color="#092a36"/><stop offset="1" stop-color="#63c2ad"/>
  </linearGradient>
  <linearGradient id="shine" x1="0" y1="0" x2=".9" y2="1">
   <stop stop-color="#e1ffed"/><stop offset="1" stop-color="#f2fff7" stop-opacity="0"/>
  </linearGradient>
  <radialGradient id="light"><stop stop-color="#fff3d1"/><stop offset=".38" stop-color="#ffdc9c" stop-opacity=".43"/><stop offset="1" stop-color="#ffc377" stop-opacity="0"/></radialGradient>
  <filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="11"/></filter>
  <filter id="fog" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="26"/></filter>
  <path id="drop" d="M615 727Q620 704 625 727C651 815 752 877 752 961A132 124 0 1 1 488 961C488 877 589 815 615 727Z"/>
</defs>
<ellipse cx="595" cy="1015" rx="541" ry="372" fill="url(#aura)" opacity=".36"/>
<circle cx="620" cy="997" r="328" fill="none" stroke="#89dbc8" opacity=".6" stroke-width="1.6" stroke-dasharray="1.5 9.5"/>
<circle cx="620" cy="997" r="312" fill="none" stroke="#f4c77c" opacity=".56" stroke-width="1.25"/>
''')
for i in range(-77,78):
 t=i*math.pi/180; x,y=math.sin(t),-math.cos(t); n=7 if i%10 else 17
 if i%10==0:a(f'<path d="M{620+x*311} {997+y*311} l{x*n} {y*n}" stroke="#debc82" stroke-width="1.5" opacity=".8"/>')
# liquid interface
for k in range(18):
 n=k/18
 a(f'<path d="M-40 {950+247*n} C 186 {900+190*n} 360 {1190+70*n} 653 {1120+50*n} S 1010 {764+280*n} 1280 {830+249*n}" stroke="#86dcca" stroke-width="1.5" opacity="{.21-.009*k}" fill="none"/>')

def curve(x): return -42*math.cos((x-87)/195) - (x-620)*.014
for j in range(28):
 d=f'M -80 {1248+j*5} '
 for x in range(-40,1350,11):d+=f'L{x} {round(1234+curve(x)*(1+.01*j)+j*5.9,2)} '
 a(f'<path d="{d}" stroke="#7cd6bc" stroke-width="1.4" opacity="{.42-j*.014}" fill="none"/>')
# cell sheets
for layer in range(2,-1,-1):
 sy=916+layer*81
 nrows=5
 for i in range(nrows):
  points={};S=98+i*9; R=S/1.732
  for j in range(-9,10):
   x=620+(j+(i%2)*.5+.6*layer)*S; y=sy+curve(x)*.78 + sum(49+k*4.5 for k in range(i));ps=[]
   for k in range(6):
    t=k*math.pi/3;u=round(R*math.sin(t)*.96,2);v=round(R*math.cos(t)*.55*.94 + (curve(x+u)-curve(x))*.78,2);ps.append((u,v))
   def path(points):return 'M'+' L'.join(f'{x} {y}'for x,y in points)+'Z'
   shadow=[ps[t]for t in [4,5,0,1,2]]+[(ps[t][0],ps[t][1]+25)for t in [2,1,0,5,4]]
   dl=max(0,1-abs(x-596)/780); br=.23+dl*.5+random.random()*.21; br=br*(1-.22*layer)*(1-.05*(4-i))
   a(f'<g transform="translate({x:.1f} {y:.1f})">')
   if i==nrows-1:
    a(f'<path d="{path(shadow)}" stroke-width="1.5" stroke="#599b95" fill="url(#layer)" opacity="{br}"/>')
   color=f'rgb({int(br*90)},{int(br*168+10)},{int(br*145+20)})'
   a(f'<path d="{path(ps)}" fill="{color}" stroke="{("#e0ba7c" if layer==0 else "#9cd1be")}" stroke-width="{1.8 if layer==0 else 1.35}" opacity="{br}"/>')
   if layer==0:a(f'<path d="{path(ps)}" transform="scale(.88)" stroke="#ffe2a6" stroke-width="1" stroke-opacity="{br*.45}" fill="none"/>')
   a('</g>')
a('''<ellipse cx="623" cy="1108" rx="212" ry="53" fill="url(#shadow)"/>
<ellipse cx="621" cy="1095" rx="232" ry="61" fill="none" stroke="#b7efde" opacity=".5" stroke-width="1.5"/>
<ellipse cx="621" cy="1095" rx="178" ry="46" fill="none" stroke="#edcb91" opacity=".84" stroke-width="2.5"/>
<ellipse cx="621" cy="1095" rx="98" ry="26" fill="url(#light)"/>
<use href="#drop" fill="url(#glass)" stroke="#08413d" stroke-width="10"/>
<use href="#drop" fill="url(#base)" stroke="url(#edge)" stroke-width="4"/>
<path d="M622 742 C633 801 736 887 734 961 Q729 1045 651 1060 Q720 1028 714 948 C715 878 644 837 622 742Z" fill="url(#shine)" opacity=".86"/>
<path d="M636 797 Q657 879 698 933 Q658 831 636 797Z" fill="#93f4df" filter="url(#blur)" opacity=".57"/>
<path d="M556 880 Q603 813 617 762 Q582 820 533 887 Q502 933 518 967 Q520 929 556 880Z" fill="#d8ffe9" opacity=".6" filter="url(#blur)"/>
<path d="M570 833 Q490 923 511 980 Q515 926 558 874 Q572 850 570 833Z" fill="url(#shine)" opacity=".9"/>
<path d="M497 968 Q508 1076 634 1077 Q728 1064 744 979 Q708 1063 626 1063 Q535 1060 497 968Z" fill="#86ead1" opacity=".65"/>
<ellipse cx="576" cy="1051" rx="46" ry="12" fill="url(#light)" transform="rotate(24 576 1051)" opacity=".96"/>
<ellipse cx="686" cy="889" rx="13" ry="36" fill="url(#shine)" transform="rotate(-33 686 889)" opacity=".95"/>
<circle cx="712" cy="933" r="6" fill="#f8fcec" opacity=".7"/>
</svg>
<header><span>مجموعهٔ فرمولاسیون و بهداشت</span><span class="vol">کتاب هجدهم</span></header>
<section><div>مراقبت پوستی</div><div>پس از درمان‌های زیبایی</div><p>شناخت سد پوستی، نشانه‌های هشدار و بازگشت مرحله‌ای به مراقبت روزانه</p></section>
<footer><b>دکتر آریا مرادخانی</b><small>ویرایش دوم</small><img src="../../../../public/images/brand/zibology-logo-header.png"></footer>
</body></html>''')
(Path(__file__).parent/'cover.html').write_text(''.join(parts))
