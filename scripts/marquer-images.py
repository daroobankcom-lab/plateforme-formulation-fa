#!/usr/bin/env python3
"""marquer-images.py — filigrane de marque + métadonnées SEO sur toutes les
images du site (tâches 2 et 3, novembre 2026).

Ce que fait ce script (idempotent — détecte les fichiers déjà marqués) :
  1. Appose le filigrane « زیبولوژی — فرمولاسیون آرایشی و بهداشتی »
     (badge sombre semi-transparent, logotype ivoire + tagline safran)
     dans le COIN INFÉRIEUR GAUCHE de chaque image de contenu, à une taille
     proportionnelle (26 % de la largeur, bornes 110–460 px).
  2. Injecte le même filigrane (PNG encodé base64) dans les SVG des
     diagrammes de blog + ajoute <title>/<desc> si absents.
  3. Écrit une description EXIF ImageDescription (UTF-8) par image,
     dérivée des données réelles du site (titres d'articles, alt des cours,
     titres de livres) + la mention « Zibology | zibology.ir ».

Exclusions volontaires (actifs de marque eux-mêmes) : favicons/icônes,
fichiers du logo, image OG (compose déjà le logotype en centré).

Usage : python3 scripts/marquer-images.py            (à la racine du dépôt)
"""

import base64
import glob
import io
import json
import os
import re
import sys

from PIL import Image, ImageDraw

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MARQUE = "/tmp/marque.png"  # filigrane maître (généré une fois, 2×)

# ---------------------------------------------------------------------------
# 1. Descriptions par image, dérivées des données du site
# ---------------------------------------------------------------------------

def construire_descriptions():
    desc = {}

    # --- articles de blog : champ image (couverture) + blocs img (alt) ---
    articles = json.load(open(os.path.join(RACINE, "data/articles.json"), encoding="utf-8"))
    for art in articles:
        titre = art.get("titre", "")
        if art.get("image"):
            desc["/" + art["image"].lstrip("/")] = (
                f"تصویر شاخص مقاله «{titre}» — Zibology | zibology.ir"
            ) if not art["image"].startswith("/") else (
                f"تصویر شاخص مقاله «{titre}» — Zibology | zibology.ir"
            )
            desc[art["image"]] = desc["/" + art["image"].lstrip("/")]
        for b in art.get("blocs", []):
            if b.get("t") == "img" and b.get("src"):
                alt = b.get("alt", "")
                d = (f"{alt} — مقاله «{titre}» زیبولوژی" if alt else f"تصویر مقاله «{titre}»")
                d += " | zibology.ir"
                desc[b["src"]] = d
                desc["/" + b["src"].lstrip("/")] = d

    # --- cours vidéo : alt persan détaillé de lib/cours-images.ts ---
    src_cours = open(os.path.join(RACINE, "lib/cours-images.ts"), encoding="utf-8").read()
    for m in re.finditer(r'src:\s*"(/images/courses/[^"]+)",\s*\n\s*alt:\s*"([^"]+)"', src_cours):
        chemin, alt = m.group(1), m.group(2)
        slug = chemin.rsplit("/", 1)[1].rsplit(".", 1)[0]
        for ext in (".webp", ".jpg"):
            desc[f"/images/courses/{slug}{ext}"] = f"{alt} — Zibology | zibology.ir"
            desc[f"public/images/courses/{slug}{ext}"] = f"{alt} — Zibology | zibology.ir"

    # --- couvertures de livres : titre depuis data/books.json ---
    livres = json.load(open(os.path.join(RACINE, "data/books.json"), encoding="utf-8"))
    titres = {}
    for l in livres:
        titres[l.get("slug")] = l.get("titre", "")
        titres[l.get("urlSlug")] = l.get("titre", "")
    for cov in glob.glob(os.path.join(RACINE, "content/livres/*/images/couverture/*")):
        slug = cov.split(os.sep)[-4]
        titre = titres.get(slug, slug.replace("-", " "))
        desc[cov] = f"جلد کتاب «{titre}» — Zibology | zibology.ir"

    # --- images fixes ---
    _r = RACINE + os.sep
    fixes = {
        _r + "public/images/hero-lab.jpg": "میز کار آزمایشگاه فرمولاسیون — پس‌زمینه و تصویر اشتراک‌گذاری صفحات کتاب‌ها — Zibology | zibology.ir",
        _r + "public/images/about-lab.jpg": "میز کار فرمولاسیون در آزمایشگاه زیبولوژی | zibology.ir",
        _r + "public/images/auteur/dr-aria-moradkhani.jpg": "دکتر آریا مرادخانی، داروساز و مدرس فرمولاسیون آرایشی و بهداشتی — Zibology | zibology.ir",
        _r + "public/images/auteur/dr-aria-moradkhani-og.jpg": "دکتر آریا مرادخانی — مدرس دوره‌های فرمولاسیون زیبولوژی | zibology.ir",
        _r + "public/images/trainer/dr-aria-moradkhani.jpg": "دکتر آریا مرادخانی، مدرس کارگاه‌های حضوری فرمولاسیون — Zibology | zibology.ir",
        _r + "public/images/trainer/dr-aria-moradkhani-og.jpg": "دکتر آریا مرادخانی — مدرس کارگاه‌های حضوری زیبولوژی | zibology.ir",
        _r + "public/images/formations-en-ligne/dr-aria-moradkhani.jpg": "دکتر آریا مرادخانی — مدرس دوره‌های آنلاین فرمولاسیون — Zibology | zibology.ir",
        _r + "public/images/formations-en-ligne/dr-aria-moradkhani-og.jpg": "دکتر آریا مرادخانی — دوره‌های آنلاین زیبولوژی | zibology.ir",
    }
    for k in list(fixes):
        fixes[k.replace(_r, "")] = fixes[k]  # clés relatives ET absolues
    desc.update(fixes)
    # photos du formateur dans le dossier courses (page des cours vidéo)
    for ext in (".jpg", ".webp"):
        c = _r + f"public/images/courses/trainer-dr-aria-moradkhani{ext}"
        desc[c] = "دکتر آریا مرادخانی — مدرس دوره‌های ویدیویی فرمولاسیون — Zibology | zibology.ir"
        desc[f"public/images/courses/trainer-dr-aria-moradkhani{ext}"] = desc[c]

    # --- images de la racine blog (banque de visuels, non référencées) ---
    sujets = {
        "lab-soap-bars": "قطعه‌های صابون دست‌ساز", "lab-active-powders": "پودر مواد مؤثرهٔ آزمایشگاهی",
        "lab-aha-bha-peeling": "اسیدهای لایه‌بر AHA و BHA", "lab-botanical-oils": "روغن‌های گیاهی",
        "lab-ceramide-barrier": "سرامید و سد پوستی", "lab-emulsion-beaker": "بشر حاوی امولسیون",
        "lab-homogenizer-shear": "هموژنایزر و نیروی برشی", "lab-ph-measurement": "اندازه‌گیری pH",
        "lab-retinoid-amber": "رتینوئید در ظرف کهربایی", "lab-serum-dropper": "قطره‌چکان سرم",
        "lab-shampoo-surfactant": "سورفکتانت‌های شامپو", "lab-stability-incubator": "انکوباتور آزمون پایداری",
        "gen-airless-packaging-qc": "بسته‌بندی ایرلس و کنترل کیفیت", "gen-brookfield-viscometer-cream": "ویسکومتر بروکفیلد و کرم",
        "gen-chemist-saffron-serum": "سرم زعفرانی در آزمایشگاه", "gen-clay-mask-kaolin-bowl": "ماسک رس کائولن",
        "gen-cold-process-soap-pouring": "ریختن صابون سردساز", "gen-corneometer-skin-hydration": "کورنئومتر و آبرسانی پوست",
        "gen-hair-tress-combing-lab": "آزمون شانه‌پذیری تار مو", "gen-lip-balm-wax-pouring": "ریختن موم بالاب",
        "gen-rose-damascena-hydrosol": "گلاب محمدی", "lab-cold-process": "فرایند سرد صابون",
    }
    for f in glob.glob(os.path.join(RACINE, "public/images/blog/*.*")):
        nom = os.path.splitext(os.path.basename(f))[0]
        sujet = sujets.get(nom, nom.replace("-", " "))
        ext = os.path.splitext(f)[1].lower()
        desc[f] = f"{sujet} — بانک تصاویر آزمایشگاهی Zibology | zibology.ir"

    return desc


# ---------------------------------------------------------------------------
# 2. Filigrane raster
# ---------------------------------------------------------------------------

def exif_avec_description(texte):
    """EXIF ImageDescription en octets UTF-8 (convention moderne ; certains
    lecteurs anciens décodent en latin-1 — les attributs ALT et le manifeste
    data/images-seo.json restent les vecteurs de référence)."""
    try:
        ex = Image.Exif()
        ex[270] = texte.encode("utf-8")  # 0x010E ImageDescription
        return ex.tobytes()
    except Exception:
        return None


MANIFESTE = "/tmp/marque-manifest.json"


def charger_manifeste():
    import json
    if os.path.exists(MANIFESTE):
        return set(json.load(open(MANIFESTE, encoding="utf-8")))
    return set()


def marquer_fichier(chemin, marque, description, deja_faits):
    if chemin in deja_faits:
        return "déjà marqué"
    im = Image.open(chemin)
    W, H = im.size
    cible_w = max(110, min(round(W * 0.26), 460))
    ratio = marque.size[1] / marque.size[0]
    cible_h = round(cible_w * ratio)
    marge = max(10, round(W * 0.025))
    petite = marque.resize((cible_w, cible_h), Image.LANCZOS)
    if im.mode != "RGBA":
        im = im.convert("RGBA")
    couche = Image.new("RGBA", im.size, (0, 0, 0, 0))
    couche.paste(petite, (marge, H - marge - cible_h), petite)
    final = Image.alpha_composite(im, couche)

    ext = os.path.splitext(chemin)[1].lower()
    kwargs = {}
    exif = exif_avec_description(description) if description else None
    if ext in (".jpg", ".jpeg"):
        final = final.convert("RGB")
        if exif:
            kwargs["exif"] = exif
        final.save(chemin, quality=90, optimize=True, **kwargs)
    elif ext == ".webp":
        final = final.convert("RGBA")
        if exif:
            kwargs["exif"] = exif
        final.save(chemin, format="WEBP", quality=92, method=4, **kwargs)
    elif ext == ".png":
        from PIL import PngImagePlugin
        info = PngImagePlugin.PngInfo()
        if description:
            info.add_text("Description", description)
            info.add_text("Software", "Zibology — zibology.ir")
        final.save(chemin, format="PNG", optimize=True, pnginfo=info)
    else:
        final.save(chemin)
    return "marqué"


# ---------------------------------------------------------------------------
# 3. Filigrane SVG (+ <title>/<desc>)
# ---------------------------------------------------------------------------

def marquer_svg(chemin, b64_marque, description):
    t = open(chemin, encoding="utf-8").read()
    if "zibology-marque" in t:
        return "déjà marqué"
    m = re.search(r'viewBox="([\d.eE+\-\s]+)"', t)
    if m:
        vb = [float(x) for x in m.group(1).split()]
        W, H = vb[2], vb[3]
    else:
        mw = re.search(r'width="([\d.]+)"', t)
        mh = re.search(r'height="([\d.]+)"', t)
        if not (mw and mh):
            return "ignoré (pas de dimensions)"
        W, H = float(mw.group(1)), float(mh.group(1))
    cible_w = max(90.0, min(W * 0.24, 420.0))
    ratio = 474 / 1090
    cible_h = cible_w * ratio
    marge = max(8.0, W * 0.02)
    x, y = marge, H - cible_h - marge
    image_svg = (
        f'<g id="zibology-marque"><image x="{x:.1f}" y="{y:.1f}" width="{cible_w:.1f}" '
        f'height="{cible_h:.1f}" opacity="0.92" '
        f'xlink:href="data:image/png;base64,{b64_marque}" '
        f'href="data:image/png;base64,{b64_marque}"/></g>'
    )
    # title/desc pour l'accessibilité et le SEO image
    titre_desc = ""
    if "<title" not in t and description:
        d = description.replace("&", "&amp;").replace("<", "&lt;")
        titre_desc = f"<title>{d}</title>"
    if "xmlns:xlink" not in t:
        t = t.replace("<svg ", '<svg xmlns:xlink="http://www.w3.org/1999/xlink" ', 1)
    t = t.replace("</svg>", image_svg + "</svg>")
    if titre_desc:
        t = re.sub(r"(<svg[^>]*>)", r"\1" + titre_desc, t, count=1)
    open(chemin, "w", encoding="utf-8").write(t)
    return "marqué"


# ---------------------------------------------------------------------------
# 4. Exécution
# ---------------------------------------------------------------------------

def main():
    if not os.path.exists(MARQUE):
        sys.exit("filigrane maître manquant : générer /tmp/marque.png d'abord")

    desc = construire_descriptions()
    marque = Image.open(MARQUE).convert("RGBA")

    cibles_raster = []
    for motif in (
        "public/images/blog/posts/*.*",
        "public/images/blog/*.jpg", "public/images/blog/*.webp",
        "public/images/courses/*.*",
        "public/images/formations-en-ligne/*.jpg",
        "public/images/trainer/*.jpg",
        "public/images/auteur/*.jpg",
        "public/images/hero-lab.jpg", "public/images/about-lab.jpg",
        "content/livres/*/images/couverture/*",
    ):
        cibles_raster += glob.glob(os.path.join(RACINE, motif))
    cibles_raster = [c for c in cibles_raster if os.path.splitext(c)[1].lower() in (".jpg", ".jpeg", ".webp", ".png")]

    deja_faits = charger_manifeste()
    stats = {"marqué": 0, "déjà marqué": 0, "sans description": 0}
    faits = []
    for c in sorted(cibles_raster):
        rel = os.path.relpath(c, RACINE).replace(os.sep, "/")
        d = desc.get(c) or desc.get("/" + rel) or desc.get("/" + rel.replace("public/", ""))
        if not d:
            stats["sans description"] += 1
            d = "Zibology — آموزش فرمولاسیون آرایشی و بهداشتی | zibology.ir"
        r = marquer_fichier(c, marque, d, deja_faits)
        stats[r] = stats.get(r, 0) + 1
        faits.append(c)
    json.dump(sorted(set(faits) | deja_faits), open(MANIFESTE, "w", encoding="utf-8"))

    # SVG : diagrammes de blog + illustration du programme
    petite_marque = marque.resize((640, round(640 * marque.size[1] / marque.size[0])), Image.LANCZOS)
    buf = io.BytesIO()
    petite_marque.save(buf, format="PNG", optimize=True)
    b64_marque = base64.b64encode(buf.getvalue()).decode("ascii")

    svg_stats = {"marqué": 0, "déjà marqué": 0, "ignoré (pas de dimensions)": 0}
    articles = json.load(open(os.path.join(RACINE, "data/articles.json"), encoding="utf-8"))
    alt_svg = {}
    for art in articles:
        for b in art.get("blocs", []):
            if b.get("t") == "img" and b.get("src", "").endswith(".svg"):
                alt_svg[b["src"].rsplit("/", 1)[1]] = b.get("alt", "")
    for c in sorted(glob.glob(os.path.join(RACINE, "public/images/blog/diagrams/*.svg"))) + [
        os.path.join(RACINE, "public/images/formations-en-ligne/programme-formulation-en-ligne.svg")
    ]:
        nom = os.path.basename(c)
        d = alt_svg.get(nom, "نمودار آموزشی فرمولاسیون — Zibology | zibology.ir")
        r = marquer_svg(c, b64_marque, d)
        svg_stats[r] = svg_stats.get(r, 0) + 1

    # Manifeste SEO complet (lisible par tout outil / moteur / IA) :
    # chemin → description, provenance, alt utilisée par les pages.
    manifeste = {}
    for c in sorted(cibles_raster):
        rel = os.path.relpath(c, RACINE).replace(os.sep, "/")
        d = desc.get(c) or desc.get("/" + rel) or desc.get("/" + rel.replace("public/", ""))
        manifeste["/" + rel.replace("public/", "", 1)] = {
            "description": d or "Zibology — آموزش فرمولاسیون آرایشی و بهداشتی",
            "marque": "Zibology | zibology.ir",
        }
    for c in sorted(glob.glob(os.path.join(RACINE, "public/images/blog/diagrams/*.svg"))):
        rel = os.path.relpath(c, RACINE).replace(os.sep, "/")
        manifeste["/" + rel.replace("public/", "", 1)] = {
            "description": alt_svg.get(os.path.basename(c), "نمودار آموزشی فرمولاسیون"),
            "marque": "Zibology | zibology.ir",
        }
    chemin_manifeste = os.path.join(RACINE, "data", "images-seo.json")
    json.dump(manifeste, open(chemin_manifeste, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("manifeste :", chemin_manifeste, f"({len(manifeste)} images)")

    print("RASTER :", stats)
    print("SVG    :", svg_stats)


if __name__ == "__main__":
    main()
