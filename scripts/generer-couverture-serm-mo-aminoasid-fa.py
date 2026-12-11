#!/usr/bin/env python3
"""Generate a bespoke, print-resolution cover for the Persian hair-serum title.

Requires Pillow, arabic-reshaper and python-bidi. DejaVu Sans is used for Latin
letterforms; Vazirmatn from the repository is used for the Persian typography.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import arabic_reshaper
from bidi.algorithm import get_display

def rtl(text):
    return get_display(arabic_reshaper.reshape(text))
import math

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'content/livres/serm-mo-aminoasid-fa/images/couverture/couverture-serm-mo-aminoasid-fa.jpg'
FONT = ROOT / 'public/fonts/vazirmatn-400.ttf'
BOLD = ROOT / 'public/fonts/vazirmatn-800.ttf'
LATIN = Path('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')
LATIN_BOLD = Path('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf')
W, H = 2480, 3508
im = Image.new('RGB', (W, H), '#0d2630')
p = im.load()
# restrained deep petrol gradient
for y in range(H):
    t = y / H
    c0 = (12, 34, 43); c1 = (17, 52, 59)
    c = tuple(round(a*(1-t)+b*t) for a,b in zip(c0,c1))
    for x in range(W): p[x,y] = c
D = ImageDraw.Draw(im, 'RGB')
cream = '#f2eee3'; muted = '#b9c8c2'; gold = '#c9a766'; teal = '#68aaa7'; faint = '#294852'
margin = 190
D.rounded_rectangle((margin, margin, W-margin, H-margin), radius=16, outline='#8d805d', width=3)
# typographic hierarchy
D.text((W//2, 300), 'ZEOLOGY  /  SCIENTIFIC PUBLISHING', font=ImageFont.truetype(LATIN_BOLD, 36), fill=muted, anchor='mm', spacing=12)
D.line((margin+50, 390, W-margin-50, 390), fill='#52666a', width=2)
fa = ImageFont.truetype(BOLD, 125)
D.text((W//2, 655), rtl('سرم مو و آمینواسیدها'), font=fa, fill=cream, anchor='mm', stroke_width=1, stroke_fill=cream)
D.line((W//2-125, 790, W//2+125, 790), fill=gold, width=5)
sub = ImageFont.truetype(FONT, 52)
for i,line in enumerate(['شیمی پروتئین، ساختار کراتین، مواد عملکردی', 'و فرمولاسیون تخصصی محصولات مراقبت از مو']):
    D.text((W//2, 900+i*78), rtl(line), font=sub, fill=muted, anchor='mm')
# central scientific illustration: a cuticle shaft, smooth continuous fiber, and amino-acid node.
# soft concentric fine lines create a clean scientific plate feel
cx, cy = W//2, 2045
for r in (650, 720, 790):
    D.ellipse((cx-r,cy-r,cx+r,cy+r), outline=faint, width=2)
# Hair filament ribbon, dynamically drawn as paired curves
pts=[]
for i in range(240):
    x=260+i*8.2
    y=cy+245*math.sin(i/239*math.pi*2.0-1.05)+0.00038*(x-cx)**2-110
    pts.append((int(x),int(y)))
D.line(pts, fill=gold, width=30, joint='curve')
inner=[(x,y+42) for x,y in pts]
D.line(inner, fill=teal, width=7, joint='curve')
# Cuticle scales around fiber
for i in range(11,225,17):
    x,y=pts[i]
    D.arc((x-68,y-72,x+88,y+87), 190, 335, fill=cream, width=5)
# molecular motif at right-upper of illustration
nodes=[(1600,1690),(1740,1600),(1880,1690),(2020,1600),(2160,1690)]
for a,b in zip(nodes,nodes[1:]): D.line((a[0],a[1],b[0],b[1]),fill=teal,width=7)
for j,(x,y) in enumerate(nodes):
    r=36 if j in (0,4) else 43
    D.ellipse((x-r,y-r,x+r,y+r),fill='#173b45',outline=gold,width=6)
# label
small=ImageFont.truetype(FONT,34)
D.text((1880,1810),rtl('پپتید / گروه آمینی / زنجیرهٔ جانبی'),font=small,fill=muted,anchor='mm')
# fine annotation line and amino-acid schematic
D.line((1570,1870,2170,1870), fill='#607a7b', width=2)
D.text((W//2, 2785), rtl('مو • پروتئین • فرمولاسیون'), font=ImageFont.truetype(BOLD,48), fill=teal, anchor='mm')
D.line((W//2-250, 2860, W//2+250, 2860), fill='#52666a', width=2)
D.text((W//2, 3070), 'Dr. Aria Moradkhani', font=ImageFont.truetype(LATIN_BOLD,55), fill=cream, anchor='mm')
D.text((W//2, 3160), 'PharmD  |  Cosmetic & Personal-Care Formulation Specialist', font=ImageFont.truetype(LATIN,30), fill=muted, anchor='mm')
# lower small publication label
D.text((W//2, H-245), 'ZELOGY SCIENTIFIC PUBLISHING', font=ImageFont.truetype(BOLD,32), fill=gold, anchor='mm')
OUT.parent.mkdir(parents=True, exist_ok=True)
im.save(OUT, 'JPEG', quality=94, subsampling=0, dpi=(300,300), optimize=True)
print(f'{OUT} {W}x{H} px, 300 dpi')
