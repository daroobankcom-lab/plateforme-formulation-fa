#!/usr/bin/env python3
"""Decks FR et FA de la Formation 13, partie 01 (version catalogue : Vieillissement cutané et objectifs cosmétiques).

Cadre : formulation cosmétique ; aucun diagnostic ; aucun conseil individuel ; données fictives.
"""
import json, os, re

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sources', 'Formation-13')
FOOT_FR = "Formation 13 · Partie 01 · Vieillissement cutané et objectifs cosmétiques"
FOOT_FA = "فرمول‌بندی ۱۳ · بخش ۰۱ · پیری پوست و هدف‌های آرایشی"

FR = {
  "rtl": False,
  "formation": "Formation 13 — Rétinoïdes, bakuchiol et anti-âge",
  "footer": FOOT_FR,
  "slides": [
    {"type": "cover", "title": "Vieillissement cutané et objectifs cosmétiques",
     "subtitle": "Des trajectoires multiples, un brief testable",
     "meta": "Partie 01 de 10 · 1 h 24 · cadre cosmétique ; aucun conseil individuel ; données fictives",
     "notes": "Rappeler le cadre : formulation cosmétique, sans diagnostic ni traitement. Les chiffres de calcul sont fictifs."},
    {"type": "bullets", "title": "Ce que cette partie doit vous donner",
     "bullets": ["Distinguer les trajectoires du vieillissement cutané",
                 "Séparer biologie, produit fini et usage réel",
                 "Définir l'usage et la population",
                 "Écrire un brief précis, avec une méthode et une limite"],
     "notes": "Cette partie ne traite pas encore les molécules : elle pose la question avant la réponse."},
    {"type": "section", "num": "01", "title": "Vieillissement cutané : plusieurs trajectoires", "subtitle": "00:00–00:20"},
    {"type": "bullets", "title": "Deux grandes sources de changement",
     "bullets": ["Vieillissement intrinsèque : temps et patrimoine génétique",
                 "Vieillissement extrinsèque : expositions cumulées, dont les ultraviolets",
                 "Les deux agissent sur la structure et la fonction de la peau, par des voies différentes"],
     "notes": "Ne pas hiérarchiser les causes sans source. Références : [À DOCUMENTER]."},
    {"type": "table", "title": "Manifestations, méthodes, limites (illustration)",
     "head": ["Manifestation", "Méthode plausible", "Limite principale"],
     "rows": [["Rugosité de surface", "Mesure instrumentale", "Non directement perceptible"],
              ["Hydratation de la couche cornée", "Capacitance", "Sensible à l'humidité"],
              ["Apparence des ridules", "Photo standardisée, évaluation en aveugle", "Sensible à l'éclairage"],
              ["Confort perçu", "Questionnaire", "Biais d'attente"]],
     "size": 13, "note": "Exemple pédagogique : la méthode doit toujours être choisie en fonction de la manifestation ciblée."},
    {"type": "section", "num": "02", "title": "De la biologie à une question formulatoire", "subtitle": "00:20–00:40"},
    {"type": "bullets", "title": "Quatre niveaux à ne pas confondre",
     "bullets": ["Mécanisme (cultures cellulaires, modèles)",
                 "Matière première (identité, grade, teneur)",
                 "Produit fini (formule, stabilité, véhicule)",
                 "Usage réel (population, fréquence, durée)"],
     "notes": "Une donnée d'un niveau ne valide pas automatiquement le niveau suivant."},
    {"type": "bullets", "title": "Relier une hypothèse à un brief",
     "bullets": ["« Ce produit améliore la peau » : non testable",
                 "« Le produit réduit la rugosité mesurée à 8 semaines, face à un témoin » : testable",
                 "L'hypothèse doit pouvoir être rejetée par les données"]},
    {"type": "section", "num": "03", "title": "Définir l'usage et la population", "subtitle": "00:40–01:00"},
    {"type": "bullets", "title": "Décrire l'usage avant la formule",
     "bullets": ["Zone d'application et format",
                 "Fréquence, moment, quantité approximative",
                 "Usage réel, pas seulement usage prévu"],
     "notes": "Le même usage doit apparaître dans le brief et dans le protocole."},
    {"type": "bullets", "title": "Définir la population sans l'exclure arbitrairement",
     "bullets": ["Critères de ventilation justifiés et écrits à l'avance",
                 "Critères de sortie : hypersensibilité connue, grossesse, traitements particuliers",
                 "Usages particuliers : question ouverte, à évaluer ou à exclure"]},
    {"type": "section", "num": "04", "title": "Formuler un brief précis", "subtitle": "01:00–01:24"},
    {"type": "bullets", "title": "Les éléments d'un brief",
     "bullets": ["Usage (zone, format, fréquence)", "Population (critères justifiés)",
                 "Bénéfice cosmétique (manifestation)", "Indicateur et méthode",
                 "Délai et durée, témoin, facteurs de confusion",
                 "Limites et mention prévue, avec condition"],
     "size": 16},
    {"type": "bullets", "title": "Cinq questions avant d'accepter une mesure",
     "bullets": ["Que mesure-t-on exactement ?", "Dans quelles conditions ?",
                 "Par qui ?", "Quel témoin ?", "Quelle répétabilité ?"],
     "note": "Si une réponse manque, le protocole n'est pas prêt."},
    {"type": "bullets", "title": "Atelier modulable (hors des 84 min)",
     "bullets": ["Transformer « peau plus ferme » en brief testable",
                 "Choisir une méthode, une durée, un témoin",
                 "Réécrire la mention la plus prudente possible"],
     "notes": "Durée 12 à 18 min si retenue ; remplaçable par une discussion."},
    {"type": "quote", "title": "Règle de travail",
     "text": "Un mot sans méthode n'est pas un critère. Un chiffre sans définition ne se contrôle pas.",
     "author": "Formation 13 · Partie 01"},
    {"type": "bullets", "title": "Dix erreurs fréquentes (extrait)",
     "bullets": ["Utiliser « anti-âge » comme critère de mesure",
                 "Oublier le témoin",
                 "Choisir la méthode après avoir vu les résultats",
                 "Présenter une auto-évaluation comme une mesure instrumentale",
                 "Reprendre une promesse médicale dans un brief cosmétique"]},
    {"type": "end", "title": "Merci", "subtitle": "Partie 01 : prochaine étape, la famille des rétinoïdes (partie 02)",
     "notes": "Demander : quel mot de votre brief vous ne pouvez pas encore mesurer ?"}
  ]
}

FA = {
  "rtl": True,
  "formation": "فرمول‌بندی ۱۳ — رتینوئیدها، باکوچیول و ضدپیری",
  "footer": FOOT_FA,
  "slides": [
    {"type": "cover", "title": "پیری پوست و هدف‌های آرایشی",
     "subtitle": "مسیرهای متعدد، یک بریف قابل آزمون",
     "meta": "بخش ۰۱ از ۱۰ · ۱ ساعت و ۲۴ دقیقه · چارچوب آرایشی؛ بدون توصیهٔ فردی؛ داده‌های فرضی",
     "notes": "چارچوب را یادآوری کنید: فرمول‌بندی آرایشی، بدون تشخیص و درمان. همهٔ محاسبات فرضی‌اند."},
    {"type": "bullets", "title": "این بخش به شما چه می‌دهد",
     "bullets": ["تمایز میان مسیرهای پیری پوست",
                 "جدا کردن زیست‌شناسی، محصول نهایی و مصرف واقعی",
                 "تعریف کاربرد و جامعه",
                 "نوشتن بریفی دقیق با روش، مدت و محدودیت"],
     "notes": "این بخش هنوز به مولکول‌ها نمی‌پردازد؛ پیش از پاسخ، پرسش را روشن می‌کند."},
    {"type": "section", "num": "۰۱", "title": "پیری پوست: مسیرهای متعدد", "subtitle": "۰۰:۰۰ تا ۰۰:۲۰"},
    {"type": "bullets", "title": "دو منبع بزرگ تغییر",
     "bullets": ["پیری ذاتی: زمان و میراث ژنتیکی",
                 "پیری بیرونی: مواجهه‌های انباشته، از جمله فرابنفش",
                 "هر دو بر ساختار و کارکرد پوست اثر می‌گذارند، با مسیرهای متفاوت"],
     "notes": "علت‌ها را بدون منبع رتبه‌بندی نکنید. مراجع: [باید مستند شود]."},
    {"type": "table", "title": "مظاهر، روش‌ها و محدودیت‌ها (نمونه)",
     "head": ["مظهر", "روش محتمل", "محدودیت اصلی"],
     "rows": [["زبری سطح", "اندازه‌گیری دستگاهی", "مستقیماً قابل‌ادراک نیست"],
              ["آب‌رسانی لایهٔ شاخی", "ظرفیت خازنی", "حساس به رطوبت محیط"],
              ["ظاهر خط‌های ریز", "عکس استاندارد، ارزیابی کور", "حساس به نور"],
              ["راحتی ادراک‌شده", "پرسشنامه", "سوگیری انتظار"]],
     "size": 13, "note": "نمونهٔ آموزشی: روش همیشه باید با مظهر هدف انتخاب شود."},
    {"type": "section", "num": "۰۲", "title": "از زیست‌شناسی تا یک پرسش فرمول‌بندی", "subtitle": "۰۰:۲۰ تا ۰۰:۴۰"},
    {"type": "bullets", "title": "چهار سطح که نباید خلط شوند",
     "bullets": ["مکانیسم (کشت سلولی، مدل‌ها)",
                 "ماده‌ی اولیه (هویت، درجه، غلظت)",
                 "فرآورده‌ی نهایی (فرمول، پایداری، وسیله)",
                 "مصرف واقعی (جامعه، بسامد، مدت)"],
     "notes": "داده‌ی یک سطح، سطح بعدی را خودبه‌خود تأیید نمی‌کند."},
    {"type": "bullets", "title": "پیوند فرضیه با بریف",
     "bullets": ["«این محصول پوست را بهتر می‌کند»: قابل آزمون نیست",
                 "«زبری را در هفته ۸ نسبت به شاهد کاهش می‌دهد»: قابل آزمون است",
                 "فرضیه باید با داده‌ها رد شدنی باشد"]},
    {"type": "section", "num": "۰۳", "title": "تعریف کاربرد و جامعه", "subtitle": "۰۰:۴۰ تا ۰۱:۰۰"},
    {"type": "bullets", "title": "کاربرد را پیش از فرمول توصیف کنید",
     "bullets": ["ناحیه و قالب فرآورده", "بسامد، زمان و مقدار تقریبی", "مصرف واقعی، نه فقط مصرف پیش‌بینی‌شده"],
     "notes": "همان کاربرد باید در بریف و در پروتکل دیده شود."},
    {"type": "bullets", "title": "جامعه را بدون طرد دلخواه تعریف کنید",
     "bullets": ["معیارهای ورود و خروج، توجیه‌شده و مکتوب",
                 "معیارهای خروج: حساسیت شناخته‌شده، بارداری، درمان‌های خاص",
                 "کاربردهای خاص: سؤال باز؛ یا ارزیابی یا حذف از ادعا"]},
    {"type": "section", "num": "۰۴", "title": "نوشتن بریف دقیق", "subtitle": "۰۱:۰۰ تا ۰۱:۲۴"},
    {"type": "bullets", "title": "عناصر یک بریف",
     "bullets": ["کاربرد (ناحیه، قالب)", "جامعه (معیارهای توجیه‌شده)",
                 "مظهر، روش و زمان‌بندی", "شاهد، عوامل مخدوش‌کننده، محدودیت‌ها",
                 "جملهٔ مجاز و شرط آن"],
     "size": 16},
    {"type": "bullets", "title": "پنج پرسش پیش از پذیرفتن یک اندازه‌گیری",
     "bullets": ["دقیقاً چه چیزی سنجیده می‌شود؟", "در چه شرایطی؟", "توسط چه کسی؟",
                 "چه شاهدی؟", "چه تکرارپذیری‌ای؟"],
     "notes": "اگر یک پاسخ نباشد، پروتکل آماده نیست."},
    {"type": "bullets", "title": "کارگاه قابل‌تنظیم (خارج از ۸۴ دقیقه)",
     "bullets": ["«پوست محکم‌تر» را به بریفی قابل آزمون تبدیل کنید",
                 "یک روش، یک مدت، یک شاهد انتخاب کنید",
                 "محتاطانه‌ترین جملهٔ مجاز را بنویسید"],
     "notes": "۱۲ تا ۱۸ دقیقه در صورت انتخاب؛ می‌تواند با بحث جایگزین شود."},
    {"type": "quote", "title": "قاعدهٔ کار",
     "text": "واژه‌ای بدون روش، معیار نیست. عددی بدون تعریف، قابل کنترل نیست.",
     "author": "فرمول‌بندی ۱۳ · بخش ۰۱"},
    {"type": "bullets", "title": "ده خطای رایج (گزیده)",
     "bullets": ["استفاده از «ضدپیری» به‌عنوان معیار",
                 "فراموش کردن شاهد",
                 "انتخاب روش پس از دیدن نتایج",
                 "ارائهٔ خودارزیابی به‌عنوان اندازه‌گیری دستگاهی",
                 "بازآوری یک وعدهٔ پزشکی در بریف آرایشی"]},
    {"type": "end", "title": "سپاس", "subtitle": "بخش ۰۱: بعدی، خانوادهٔ رتینوئیدها (بخش ۰۲)",
     "notes": "بپرسید: کدام واژهٔ بریف شما هنوز قابل اندازه‌گیری نیست؟"}
  ]
}

_LATIN = '0123456789'
_PERSIAN = '۰۱۲۳۴۵۶۷۸۹'

def persan_digits(obj):
    if isinstance(obj, str):
        obj = re.sub(r'(?<=\d)\.(?=\d)', '٫', obj)
        return re.sub(r'\d', lambda m: _PERSIAN[int(m.group(0))], obj)
    if isinstance(obj, list):
        return [persan_digits(x) for x in obj]
    if isinstance(obj, dict):
        return {k: persan_digits(v) for k, v in obj.items()}
    return obj

if __name__ == "__main__":
    os.makedirs(BASE, exist_ok=True)
    with open(os.path.join(BASE, 'F13-Partie-01-Vieillissement-Objectifs-Cosmetiques-deck-FR.json'), 'w', encoding='utf-8') as f:
        json.dump(FR, f, ensure_ascii=False, indent=1)
    with open(os.path.join(BASE, 'F13-Partie-01-Vieillissement-Objectifs-Cosmetiques-deck-FA.json'), 'w', encoding='utf-8') as f:
        json.dump(persan_digits(FA), f, ensure_ascii=False, indent=1)
    print('FR', len(FR['slides']), 'FA', len(FA['slides']))
