#!/usr/bin/env python3
"""Couverture « piling-molayem-fa » : design scientifique minimal.

Palette imposée par le brief : blanc, bleu marine (navy), bleu clair et gris
graphite. Typographie persane (Vazirmatn), titre + sous-titre + auteur, filet
et grille fine de laboratoire. Aucune photo, aucun visage : le brief demande
une couverture minimaliste et scientifique.

Usage :
    python3 scripts/couverture/minimal-piling.py [--out chemin.jpg]
"""
from __future__ import annotations

import argparse
from pathlib import Path

import pymupdf

REPO = Path(__file__).resolve().parents[2]
FONTS = REPO / "public/fonts"

W, H = 1240, 1754  # 150 dpi, format livre 21 x 29,7 cm

# ---- palette ---------------------------------------------------------------
BLANC = "#ffffff"
PAPIER = "#fbfbfa"
NAVY = "#12233d"
NAVY_SOMBRE = "#0b1728"
BLEU_CLAIR = "#7fa8cf"
BLEU_PALE = "#e8eff7"
GRIS = "#4a545e"
GRIS_CLAIR = "#c9d1d9"


def _rgb(h: str) -> tuple[float, float, float]:
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


CSS = """
@font-face{font-family:V;src:url(vazirmatn-400.ttf);font-weight:400}
@font-face{font-family:V;src:url(vazirmatn-800.ttf);font-weight:800}
*{font-family:V;margin:0;padding:0}
"""

TITRE = "لایه‌برداری ملایم در خانه"
SOUS = "شناخت اسیدها و مواد فعال، انتخاب محصولات و اصول مراقبت ایمن از پوست"
AUTEUR = "دکتر آریا مرادخانی"
AUTEUR_SUB = "PharmD، دانشگاه علوم پزشکی تهران — متخصص فرمولاسیون"


def draw(out: Path) -> Path:
    doc = pymupdf.open()
    page = doc.new_page(width=W, height=H)
    archive = pymupdf.Archive(str(FONTS))

    # ---- fond papier -------------------------------------------------
    page.draw_rect(page.rect, color=None, fill=_rgb(PAPIER))

    # ---- bandeau navy supérieur (titre) ------------------------------
    page.draw_rect(pymupdf.Rect(0, 0, W, 660), color=None, fill=_rgb(NAVY))

    # grille fine (papier millimétré de laboratoire), très discrète
    shape = page.new_shape()
    for x in range(0, W + 1, 40):
        shape.draw_line(pymupdf.Point(x, 0), pymupdf.Point(x, 660))
    for y in range(0, 661, 40):
        shape.draw_line(pymupdf.Point(0, y), pymupdf.Point(W, y))
    shape.finish(color=_rgb("#1c3252"), width=0.35)
    shape.commit()

    # filet bleu clair de séparation
    page.draw_rect(pymupdf.Rect(0, 656, W, 660), color=None, fill=_rgb(BLEU_CLAIR))

    # pastille de collection
    page.draw_rect(pymupdf.Rect(92, 96, 470, 140), color=None, fill=_rgb("#1b3355"))
    page.insert_htmlbox(
        pymupdf.Rect(100, 100, 460, 136),
        '<div style="font-size:19px;color:#9dc0e4;direction:rtl;text-align:right;'
        'letter-spacing:0.5px">مجموعهٔ فرمولاسیون و بهداشت</div>',
        css=CSS, archive=archive, scale_low=0.6,
    )

    # ---- titre -------------------------------------------------------
    page.insert_htmlbox(
        pymupdf.Rect(92, 185, W - 92, 445),
        f'<div style="font-size:92px;font-weight:800;line-height:1.22;'
        f'color:{BLANC};direction:rtl;text-align:right">{TITRE}</div>',
        css=CSS, archive=archive, scale_low=0.55,
    )

    # filet fin sous le titre
    page.draw_rect(pymupdf.Rect(W - 300, 468, W - 92, 470), color=None, fill=_rgb(BLEU_CLAIR))

    # ---- sous-titre ---------------------------------------------------
    page.insert_htmlbox(
        pymupdf.Rect(92, 492, W - 92, 620),
        f'<div style="font-size:29px;line-height:1.85;color:#cfdcec;'
        f'direction:rtl;text-align:right">{SOUS}</div>',
        css=CSS, archive=archive, scale_low=0.6,
    )

    # ---- schéma : trois strates de peau (motif scientifique) ----------
    base_y = 760
    strates = [
        ("لایهٔ شاخی", "#dbe7f3", "#12233d", 30),
        ("اپیدرم زنده", BLEU_CLAIR, "#12233d", 38),
        ("درم", "#2f5680", "#ffffff", 44),
    ]
    y = base_y
    for label, couleur, encre, hauteur in strates:
        page.draw_rect(pymupdf.Rect(92, y, W - 92, y + hauteur),
                       color=_rgb("#8fa6bd"), fill=_rgb(couleur), width=0.5)
        # cellules « cornéocytes » : fines, régulières, discrètes
        step = 58
        for cx in range(112, W - 110, step):
            page.draw_rect(pymupdf.Rect(cx, y + 5, cx + 36, y + hauteur - 5),
                           color=_rgb("#8fa6bd"), width=0.35)
        page.insert_htmlbox(
            pymupdf.Rect(100, y, W - 100, y + hauteur),
            f'<div style="font-size:16px;color:{encre};'
            f'direction:rtl;text-align:right;padding-top:5px">{label}</div>',
            css=CSS, archive=archive, scale_low=0.6,
        )
        y += hauteur

    # repère vertical : le niveau atteint par un produit domestique
    page.draw_rect(pymupdf.Rect(72, base_y - 34, 73.4, base_y + 20),
                   color=None, fill=_rgb(GRIS))
    page.draw_rect(pymupdf.Rect(66, base_y + 18, 79, base_y + 20.4),
                   color=None, fill=_rgb(GRIS))
    page.insert_htmlbox(
        pymupdf.Rect(88, y + 14, 520, y + 46),
        f'<div style="font-size:14px;color:{GRIS};direction:rtl">'
        'مرز اثر لایه‌برداری خانگی — تنها بیرونی‌ترین لایه هدف است</div>',
        css=CSS, archive=archive, scale_low=0.6,
    )

    # ---- cartouche de données (grille scientifique) -------------------
    y0 = 946
    page.draw_rect(pymupdf.Rect(92, y0, W - 92, y0 + 1.4), color=None, fill=_rgb(GRIS_CLAIR))
    data = [
        ("۱۲", "فرمول کامل با کنترل ۱۰۰٪"),
        ("۱۷", "فصل علمی و کاربردی"),
        ("۴۳", "پیوست مرجع"),
    ]
    colw = (W - 184) / 3
    for i, (num, label) in enumerate(data):
        x0 = 92 + i * colw
        page.insert_htmlbox(
            pymupdf.Rect(x0, y0 + 26, x0 + colw - 16, y0 + 108),
            f'<div style="font-size:52px;font-weight:800;color:{NAVY};direction:rtl;'
            f'text-align:right">{num}</div>',
            css=CSS, archive=archive, scale_low=0.6,
        )
        page.insert_htmlbox(
            pymupdf.Rect(x0, y0 + 108, x0 + colw - 16, y0 + 160),
            f'<div style="font-size:16px;line-height:1.6;color:{GRIS};direction:rtl;'
            f'text-align:right">{label}</div>',
            css=CSS, archive=archive, scale_low=0.6,
        )
        if i < 2:
            page.draw_rect(pymupdf.Rect(x0 + colw - 8, y0 + 24, x0 + colw - 7.4, y0 + 160),
                           color=None, fill=_rgb(GRIS_CLAIR))

    page.draw_rect(pymupdf.Rect(92, y0 + 172, W - 92, y0 + 173.4), color=None, fill=_rgb(GRIS_CLAIR))

    # ---- auteur ------------------------------------------------------
    page.insert_htmlbox(
        pymupdf.Rect(92, y0 + 400, W - 92, y0 + 474),
        f'<div style="font-size:38px;font-weight:800;color:{NAVY};direction:rtl;'
        f'text-align:right">{AUTEUR}</div>',
        css=CSS, archive=archive, scale_low=0.6,
    )
    page.insert_htmlbox(
        pymupdf.Rect(92, y0 + 476, W - 92, y0 + 534),
        f'<div style="font-size:20px;color:{GRIS};direction:rtl;text-align:right">{AUTEUR_SUB}</div>',
        css=CSS, archive=archive, scale_low=0.6,
    )

    # ---- aperçu du contenu (deux colonnes) ---------------------------
    yt = y0 + 214
    sujets = [
        ("مبانی و مرز اثر", "فصل ۱–۳"),
        ("شیمی اسیدها و دوز واقعی", "فصل ۴–۶"),
        ("انتخاب، روتین، ترکیب و عوارض", "فصل ۷–۱۰"),
        ("فرمولاسیون، کارگاه و کنترل کیفیت", "فصل ۱۱–۱۳"),
        ("اقلیم، لک، بدن و برچسب", "فصل ۱۴–۱۷"),
        ("پیوست‌های مرجع و واژه‌نامه", "بخش پایانی"),
    ]
    for i, (sujet, ref) in enumerate(sujets):
        col = i % 2
        row = i // 2
        x0 = 92 + col * ((W - 184) / 2)
        yy = yt + row * 46
        page.draw_rect(pymupdf.Rect(x0, yy + 6, x0 + 4, yy + 26), color=None, fill=_rgb(BLEU_CLAIR))
        page.insert_htmlbox(
            pymupdf.Rect(x0 + 14, yy, x0 + (W - 184) / 2 - 24, yy + 34),
            f'<div style="font-size:17px;color:{GRIS};direction:rtl;text-align:right">'
            f'{sujet} <span style="color:#93a2b0">· {ref}</span></div>',
            css=CSS, archive=archive, scale_low=0.6,
        )
    page.insert_htmlbox(
        pymupdf.Rect(92, yt - 44, W - 92, yt - 12),
        f'<div style="font-size:16px;font-weight:800;color:{NAVY};direction:rtl;text-align:right">'
        'در این کتاب</div>',
        css=CSS, archive=archive, scale_low=0.6,
    )

    # filet de clôture (équilibre la zone basse)
    page.draw_rect(pymupdf.Rect(92, H - 176, W - 92, H - 175.2), color=None, fill=_rgb(GRIS_CLAIR))
    page.insert_htmlbox(
        pymupdf.Rect(92, H - 162, W - 92, H - 116),
        f'<div style="font-size:15px;color:{GRIS};direction:rtl;line-height:1.7">'
        'برای مصرف‌کننده، فرمولاتور و مشاور پوست — با جدول شواهد، چک‌لیست تصمیم و مرزهای ایمنی</div>',
        css=CSS, archive=archive, scale_low=0.6,
    )

    # ---- pied de page ------------------------------------------------
    page.draw_rect(pymupdf.Rect(0, H - 96, W, H - 92), color=None, fill=_rgb(BLEU_CLAIR))
    page.insert_htmlbox(
        pymupdf.Rect(92, H - 78, 700, H - 30),
        f'<div style="font-size:15px;color:{GRIS};direction:rtl">'
        'راهنمای آموزشی؛ فرمول‌ها نمونهٔ مطالعه‌اند و پیش از عرضه به آزمون نیاز دارند.</div>',
        css=CSS, archive=archive, scale_low=0.6,
    )
    page.insert_htmlbox(
        pymupdf.Rect(W - 420, H - 78, W - 92, H - 30),
        f'<div style="font-size:17px;font-weight:800;color:{NAVY};direction:rtl;text-align:left">'
        'فرمولاسیون و بهداشت · ۲۰۲۶</div>',
        css=CSS, archive=archive, scale_low=0.6,
    )

    out.parent.mkdir(parents=True, exist_ok=True)
    pix = page.get_pixmap(dpi=150)
    if out.suffix.lower() in (".jpg", ".jpeg"):
        pix.save(str(out), jpg_quality=94)
    else:
        pix.save(str(out))
    doc.close()
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, default=None)
    args = ap.parse_args()
    out = args.out or (REPO / "content/livres/piling-molayem-fa/images/couverture/"
                       "couverture-piling-molayem-fa.jpg")
    print(draw(out))


if __name__ == "__main__":
    main()
