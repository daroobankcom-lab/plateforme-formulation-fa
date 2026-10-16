#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Reconstruit /home/user/book-preview a partir des meta.json de content/livres.

- <DST>/<slug>/index.html  = copie de livre.html
- <DST>/<slug>/images      = lien symbolique vers les images du livre
- <DST>/index.html         = page d'accueil de la collection (cartes RTL)
"""
import glob
import json
import os
import shutil

SRC = "/home/user/plateforme-formulation-fa/content/livres"
DST = "/home/user/book-preview"

NUM = {
    "niacinamide-fa": 1, "vitamine-c-fa": 2, "zad-aftab-spf-fa": 3, "retinol-fa": 4,
    "pust-charb-akne-fa": 5, "pust-hassas-fa": 6, "hyaluronic-fa": 7,
    "pust-mokhtalet-fa": 8, "antioxidant-fa": 9, "garmaye-jonoob-fa": 10,
    "piling-asidi-fa": 11, "lak-va-pigmentasion-fa": 12, "zed-cherook-peptide-fa": 13,
    "krem-dor-cheshm-fa": 14, "mask-soorat-fa": 15, "piling-molayem-fa": 16,
    "krem-shab-fa": 17, "posht-az-darman-fa": 18, "dast-pa-nakhon-fa": 19,
    "grooming-mardane-fa": 20, "rizesh-mo-fa": 21, "shampoo-zed-shure-fa": 22,
    "mask-mo-rang-shode-fa": 23, "roghanhaye-giahi-mo-fa": 24,
    "serm-mo-aminoasid-fa": 25, "shampoo-bedoone-sls-sles-fa": 26,
    "mo-farfari-mojad-fa": 27, "asib-shimiai-mo-bazsazi-fa": 28,
    "kerm-powder-pooshesh-fa": 29, "rimel-mozheh-imani-fa": 30,
    "rojleb-bedoon-khoshki-fa": 31, "poodr-kansiler-mandegari-fa": 32,
    "arayesh-zedab-mandegar-fa": 33, "atr-odkolon-fa": 34,
    "arayesh-havaye-garm-rotubat-fa": 35,
    "giyahan-darouei-mahsoolat-arayeshi-fa": 36,
    "golab-gol-mohammadi-fa": 37,
    "roghan-zeytoon-argan-joojoba-fa": 38,
    "saboon-sard-sonati-fa": 39,
    "aloe-vera-fa": 40,
    "krem-giahi-khaneghi-fa": 41,
    "emulsionha-paedari-fa": 42,
    "negahdarandeha-fa": 43,
    "ph-mahsoolat-moraghebati-fa": 44,
    "arzyabi-hessi-paedari-fa": 45,
    "khandan-fehrest-inci-fa": 46,
    "tolid-koochak-meghyas-fa": 47,
    "sabt-mahsool-arayeshi-fa": 48,
    "brandsazi-foroosh-online-fa": 49,
    "imeni-mahsoolat-koodakan-fa": 50,
}
REF_SLUGS = {"formulation-cosmetique-fa", "formulation-cosmetique"}
FA_DIGITS = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")


def fa(n):
    try:
        n = int(n)
    except (TypeError, ValueError):
        return str(n)
    return f"{n:,}".translate(FA_DIGITS).replace(",", "٬")


def build():
    os.makedirs(DST, exist_ok=True)
    livres = []
    for mp in sorted(glob.glob(os.path.join(SRC, "*", "meta.json"))):
        base = os.path.dirname(mp)
        slug = os.path.basename(base)
        try:
            m = json.load(open(mp, encoding="utf-8"))
        except Exception as exc:  # meta invalide : on signale et on continue
            print("META-INVALIDE", slug, exc)
            continue
        livres.append((slug, base, m))

    cards = []
    for i, (slug, base, m) in enumerate(livres, 1):
        d = os.path.join(DST, slug)
        os.makedirs(d, exist_ok=True)
        html = os.path.join(base, "livre.html")
        if os.path.exists(html):
            shutil.copyfile(html, os.path.join(d, "index.html"))
        else:
            print("LIVRE-HTML-ABSENT", slug)
        link = os.path.join(d, "images")
        target = os.path.join(base, "images")
        if os.path.islink(link):
            os.unlink(link)
        elif os.path.isdir(link):
            shutil.rmtree(link)
        if os.path.isdir(target):
            os.symlink(target, link)

        st = m.get("stats", {})
        pages = st.get("pagesEstimees", "?")
        words = st.get("mots", 0)
        num = NUM.get(slug, i)
        cover = (m.get("couverture") or "").strip()
        if cover and os.path.exists(os.path.join(base, cover)):
            top = f'<img class="cover" src="{slug}/{cover}" alt="جلد {m.get("titre","")}">'
        else:
            top = ('<div class="cover placeholder"><span class="ph-num">'
                   f'کتاب {fa(num)}</span></div>')
        if slug in REF_SLUGS or not m.get("slug"):
            badge = "اثر مرجع"
        else:
            badge = f"کتاب {fa(num)}"
        cards.append(f"""    <a class="card" href="{slug}/">
      <div class="thumb">{top}</div>
      <div class="meta">
        <span class="badge">{badge}</span>
        <h2>{m.get('titre','')}</h2>
        <p class="sub">{m.get('sousTitre','')}</p>
        <p class="stats">{fa(pages)} صفحه · {fa(words)} کلمه</p>
      </div>
    </a>""")

    idx = f"""<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>مجموعهٔ فرمولاسیون و بهداشت — پیش‌نمایش</title>
<link rel="preconnect" href="https://cdn.jsdelivr.net">
<link href="https://cdn.jsdelivr.net/gh/rastikerdar/vazirmatn@v33.003/Vazirmatn-font-face.css" rel="stylesheet">
<style>
  :root {{
    --pine: #285c49;
    --brass: #b88d51;
    --paper: #faf7f2;
    --ink: #22302b;
    --muted: #5b6b64;
  }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0; background: var(--paper); color: var(--ink);
    font-family: Vazirmatn, Tahoma, sans-serif;
  }}
  header {{
    padding: 2.2rem 1.5rem 1.2rem; text-align: center;
    border-block-end: 1px solid #e6e0d6;
  }}
  header h1 {{ margin: 0 0 .4rem; font-size: 1.6rem; color: var(--pine); }}
  header p {{ margin: 0; color: var(--muted); font-size: .95rem; }}
  .wrap {{ max-width: 1100px; margin-inline: auto; padding: 1.5rem; }}
  .count {{ color: var(--muted); font-size: .9rem; margin-block-end: 1rem; }}
  .grid {{
    display: grid; gap: 1.2rem;
    grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
  }}
  .card {{
    display: flex; flex-direction: column; background: #fff; border-radius: 14px;
    border: 1px solid #e6e0d6; text-decoration: none; color: inherit;
    overflow: hidden; transition: transform .15s ease, box-shadow .15s ease;
  }}
  .card:hover {{ transform: translateY(-3px); box-shadow: 0 10px 24px rgba(40,92,73,.12); }}
  .thumb {{ aspect-ratio: 3 / 4; background: #f2ece2; display: flex; align-items: center; justify-content: center; }}
  .cover {{ width: 100%; height: 100%; object-fit: cover; display: block; }}
  .placeholder {{
    display: flex; align-items: center; justify-content: center;
    background: linear-gradient(160deg, #285c49, #1f4a3a); color: #f6efe3;
  }}
  .ph-num {{ font-size: .95rem; letter-spacing: .02em; border: 1px solid var(--brass);
             border-radius: 999px; padding: .3rem .8rem; }}
  .meta {{ padding: .8rem .9rem 1rem; display: flex; flex-direction: column; gap: .35rem; }}
  .badge {{
    align-self: flex-start; font-size: .72rem; color: var(--pine);
    background: #eef4ef; border: 1px solid #cfe0d4; border-radius: 999px;
    padding: .15rem .6rem;
  }}
  .meta h2 {{ margin: 0; font-size: 1rem; line-height: 1.5; }}
  .sub {{ margin: 0; color: var(--muted); font-size: .82rem; line-height: 1.7; }}
  .stats {{ margin: .2rem 0 0; font-size: .78rem; color: var(--brass); }}
  footer {{ text-align: center; color: var(--muted); font-size: .85rem; padding: 1.2rem 1rem 2.4rem; }}
</style>
</head>
<body>
<header>
  <h1>مجموعهٔ فرمولاسیون و بهداشت</h1>
  <p>پیش‌نمایش کتاب‌ها — دکتر آریا مرادخانی</p>
</header>
<main class="wrap">
  <p class="count">تعداد جلدها: {fa(len(livres))}</p>
  <div class="grid">
{chr(10).join(cards)}
  </div>
</main>
<footer>دکتر آریا مرادخانی — مجموعهٔ فرمولاسیون و بهداشت</footer>
</body>
</html>
"""
    with open(os.path.join(DST, "index.html"), "w", encoding="utf-8") as f:
        f.write(idx)
    print("bibliothèque reconstruite :", len(livres), "cartes")
    for slug, base, m in livres:
        st = m.get("stats", {})
        print("  -", slug, "|", st.get("pagesEstimees", "?"), "p.")


if __name__ == "__main__":
    build()
