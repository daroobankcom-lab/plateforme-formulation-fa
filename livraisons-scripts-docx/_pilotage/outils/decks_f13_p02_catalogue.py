#!/usr/bin/env python3
"""Decks FR et FA de la Formation 13, partie 02 (version catalogue : Famille des rétinoïdes : noms et différences).

Cadre : formulation cosmétique ; aucun diagnostic ; aucun conseil individuel ; données fictives.
"""
import json, os, re

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sources', 'Formation-13')
FOOT_FR = "Formation 13 · Partie 02 · Famille des rétinoïdes"
FOOT_FA = "فرمول‌بندی ۱۳ · بخش ۰۲ · خانوادهٔ رتینوئیدها"

FR = {
  "rtl": False,
  "formation": "Formation 13 — Rétinoïdes, bakuchiol et anti-âge",
  "footer": FOOT_FR,
  "slides": [
    {"type": "cover", "title": "Famille des rétinoïdes : noms et différences",
     "subtitle": "Nommer précisément, lire le grade, séparer bakuchiol et rétinoïdes",
     "meta": "Partie 02 de 10 · 1 h 24 · cadre cosmétique ; aucun conseil individuel ; données fictives",
     "notes": "Rappeler le cadre : formulation cosmétique. Les rétinoïdes médicamenteux ne sont pas traités."},
    {"type": "bullets", "title": "Ce que cette partie doit vous donner",
     "bullets": ["Situer les composés de la famille et leur chaîne de transformation",
                 "Expliquer pourquoi un précurseur commun ne donne ni même puissance, ni même résultat",
                 "Lire le grade d'une matière, notamment un prémélange",
                 "Distinguer le bakuchiol d'un rétinoïde"]},
    {"type": "section", "num": "01", "title": "Les rétinoïdes ne forment pas une échelle", "subtitle": "01:24–01:45"},
    {"type": "bullets", "title": "Une famille, pas une échelle",
     "bullets": ["Esters de rétinyle, rétinol, rétinal : composés distincts",
                 "Acide rétinoïque et rétinoïdes prescrits : cadre médical, hors sujet ici",
                 "Un précurseur commun ne garantit ni la même puissance, ni la même tolérance"],
     "notes": "Ne pas convertir un pourcentage d'un composé en pourcentage d'un autre sans base justifiée."},
    {"type": "table", "title": "Les composés cités et leur statut", "head": ["Composé", "Place", "Statut ici"],
     "rows": [["Rétinol", "Deux étapes avant l'acide", "Matière cosmétique"],
              ["Rétinal", "Une étape avant l'acide", "Données à confirmer"],
              ["HPR", "Ester, grade à identifier", "Prémélange possible"],
              ["Bakuchiol", "Composé végétal distinct", "Preuves propres"],
              ["Ubiquinone (Q10)", "Composé distinct", "Allégations propres"]],
     "size": 13, "note": "Le statut indique le cadre de cette formation, non un usage autorisé partout."},
    {"type": "section", "num": "02", "title": "Le cas de l'HPR", "subtitle": "01:45–02:06"},
    {"type": "bullets", "title": "Identifier le grade",
     "bullets": ["Identité exacte de la matière (INCI, chimique)",
                 "Teneur en matière active, composition du véhicule",
                 "Stabilité, méthode analytique, domaine d'emploi"]},
    {"type": "bullets", "title": "Le piège du prémélange",
     "bullets": ["Une formule à 1 % de prémélange à 10 % de HPR contient 0,1 % de HPR",
                 "Le véhicule peut modifier la stabilité",
                 "Écrire la teneur en matière active, et joindre la fiche qui la vérifie"],
     "notes": "Exemple fictif. Ne pas reprendre ce calcul comme une recommandation de dose."},
    {"type": "section", "num": "03", "title": "Le bakuchiol n'est pas un rétinoïde", "subtitle": "02:06–02:27"},
    {"type": "bullets", "title": "Ce que le bakuchiol n'est pas",
     "bullets": ["Pas une forme de vitamine A", "Pas un équivalent du rétinol",
                 "Une matière cosmétique distincte, à évaluer pour chaque grade"]},
    {"type": "bullets", "title": "Ce que dit l'étude comparative (2019)",
     "bullets": ["Protocole défini, produits et doses précis, durée limitée",
                 "Une hypothèse, pas une équivalence générale",
                 "Lecture détaillée en partie 03 : pagination, critères, limites"],
     "notes": "Référence à vérifier : DOI à confirmer avant diffusion."},
    {"type": "section", "num": "04", "title": "Autres molécules et règle de lecture", "subtitle": "02:27–02:48"},
    {"type": "bullets", "title": "La règle de lecture commune",
     "bullets": ["Quelle matière exacte, quel grade ?", "Quelle dose active ?",
                 "Quel véhicule, quel produit final ?", "Quel critère, quelle durée ?",
                 "Quelle preuve, quelle limite ?"],
     "size": 16},
    {"type": "bullets", "title": "Les adjectifs qui ne se défendent pas seuls",
     "bullets": ["« Puissant » : quelle mesure d'intensité ?",
                 "« Doux » : quelle tolérance, dans quelle population ?",
                 "« Nouvelle génération » : quelle rupture démontrée ?"]},
    {"type": "bullets", "title": "Atelier modulable (hors des 84 min)",
     "bullets": ["Classer les cartes par identité et statut, non par puissance",
                 "Une phrase interdite et une phrase acceptable pour chaque carte",
                 "Calculer la teneur réelle d'un prémélange"],
     "notes": "12 à 18 min si retenue ; remplaçable par une discussion."},
    {"type": "quote", "title": "Règle de travail",
     "text": "Une famille de noms n'est pas une échelle de résultats. Chaque nom a sa preuve.",
     "author": "Formation 13 · Partie 02"},
    {"type": "table", "title": "Calcul : teneur réelle en matière active (fictif)",
     "head": ["Prémélange dans la formule", "Matière active 5 %", "Matière active 10 %"],
     "rows": [["1 %", "0,05 %", "0,1 %"], ["2 %", "0,1 %", "0,2 %"], ["3 %", "0,15 %", "0,3 %"]],
     "size": 14, "note": "Exemples fictifs : seule la fiche du fournisseur donne la teneur réelle."},
    {"type": "end", "title": "Merci", "subtitle": "Partie 02 : prochaine étape, bakuchiol et lecture des preuves (partie 03)",
     "notes": "Demander : pour votre ingrédient, quelle phrase est établie, et quelle phrase reste à confirmer ?"}
  ]
}

FA = {
  "rtl": True,
  "formation": "فرمول‌بندی ۱۳ — رتینوئیدها، باکوچیول و ضدپیری",
  "footer": FOOT_FA,
  "slides": [
    {"type": "cover", "title": "خانوادهٔ رتینوئیدها: نام‌ها و تفاوت‌ها",
     "subtitle": "نام دقیق، خواندن درجه، جدا کردن باکوچیول از رتینوئیدها",
     "meta": "بخش ۰۲ از ۱۰ · ۱ ساعت و ۲۴ دقیقه · چارچوب آرایشی؛ بدون توصیهٔ فردی؛ داده‌های فرضی",
     "notes": "چارچوب را یادآوری کنید: فرمول‌بندی آرایشی. رتینوئیدهای دارویی بررسی نمی‌شوند."},
    {"type": "bullets", "title": "این بخش به شما چه می‌دهد",
     "bullets": ["شناسایی ترکیب‌های خانواده و زنجیرهٔ تبدیل آن‌ها",
                 "توضیح اینکه پیش‌ساز مشترک، قدرت یکسان نیست",
                 "خواندن درجهٔ ماده، به‌ویژه پیش‌آمیخته",
                 "تمایز باکوچیول از رتینوئیدها"]},
    {"type": "section", "num": "۰۱", "title": "رتینوئیدها مقیاس جهانی ندارند", "subtitle": "۰۱:۲۴ تا ۰۱:۴۵"},
    {"type": "bullets", "title": "یک خانواده، نه یک نردبان",
     "bullets": ["استرهای رتینیل، رتینول، رتینال: ترکیب‌های متمایز",
                 "اسید رتینوئیک و رتینوئیدهای تجویزی: چارچوب پزشکی، خارج از موضوع",
                 "پیش‌ساز مشترک، قدرت یا تحمل‌پذیری یکسان را تضمین نمی‌کند"],
     "notes": "درصد یک ترکیب را بدون مبنا به درصد ترکیب دیگر تبدیل نکنید."},
    {"type": "table", "title": "ترکیب‌های ذکرشده و وضعیت آن‌ها", "head": ["ترکیب", "جایگاه", "وضعیت در این دوره"],
     "rows": [["رتینول", "دو مرحله قبل از اسید", "ماده‌ی آرایشی"],
              ["رتینال", "یک مرحله قبل از اسید", "داده‌ها نیازمند تأیید"],
              ["HPR", "استر، درجه قابل شناسایی", "احتمال پیش‌آمیخته"],
              ["باکوچیول", "ترکیب گیاهی متمایز", "شواهد ویژه"],
              ["ubiquinone (Q10)", "ترکیب متمایز", "ادعاهای ویژه"]],
     "size": 13, "note": "وضعیت، چارچوب این دوره را نشان می‌دهد، نه اجازهٔ مصرف در همه‌جا را."},
    {"type": "section", "num": "۰۲", "title": "مورد HPR", "subtitle": "۰۱:۴۵ تا ۰۲:۰۶"},
    {"type": "bullets", "title": "شناسایی درجه",
     "bullets": ["هویت دقیق ماده (INCI، شیمیایی)",
                 "محتوای ماده‌ی فعال و ترکیب وسیله",
                 "پایداری، روش تحلیلی، حوزهٔ کاربرد"]},
    {"type": "bullets", "title": "دام پیش‌آمیخته",
     "bullets": ["پیش‌آمیخته‌ی ۱ ٪ با ۱۰ ٪ HPR، فقط ۰٫۱ ٪ HPR دارد",
                 "وسیله می‌تواند پایداری را تغییر دهد",
                 "محتوای ماده‌ی فعال را بنویسید و برگهٔ آن را پیوست کنید"],
     "notes": "مثال فرضی. این محاسبه توصیهٔ دوز نیست."},
    {"type": "section", "num": "۰۳", "title": "باکوچیول رتینوئید نیست", "subtitle": "۰۲:۰۶ تا ۰۲:۲۷"},
    {"type": "bullets", "title": "باکوچیول چه نیست",
     "bullets": ["شکلی از ویتامین A نیست", "معادل رتینول نیست",
                 "ماده‌ی آرایشی متمایزی است که برای هر درجه باید ارزیابی شود"]},
    {"type": "bullets", "title": "آنچه مطالعهٔ ۲۰۱۹ می‌گوید",
     "bullets": ["پروتکل مشخص، فرآورده‌ها و دوزهای دقیق، مدت محدود",
                 "یک فرضیه است، نه هم‌ارزی کلی",
                 "خواندن دقیق در بخش ۰۳: صفحه‌بندی، معیارها، محدودیت‌ها"],
     "notes": "مرجع و DOI باید پیش از انتشار تأیید شوند."},
    {"type": "section", "num": "۰۴", "title": "سایر مولکول‌ها و قاعدهٔ خواندن", "subtitle": "۰۲:۲۷ تا ۰۲:۴۸"},
    {"type": "bullets", "title": "قاعدهٔ خواندن مشترک",
     "bullets": ["کدام ماده‌ی دقیق، کدام درجه؟", "کدام دوز فعال؟",
                 "کدام وسیله، کدام فرآورده‌ی نهایی؟", "کدام معیار، کدام مدت؟",
                 "کدام شواهد، کدام محدودیت؟"],
     "size": 16},
    {"type": "bullets", "title": "صفت‌هایی که به‌تنهایی دفاع نمی‌شوند",
     "bullets": ["«قدرتمند»: کدام اندازه‌گیری شدت؟",
                 "«ملایم»: کدام تحمل‌پذیری، در کدام جمعیت؟",
                 "«نسل جدید»: کدام گسست فنی مستند؟"]},
    {"type": "bullets", "title": "کارگاه قابل‌تنظیم (خارج از ۸۴ دقیقه)",
     "bullets": ["کارت‌ها را بر پایهٔ هویت و وضعیت دسته‌بندی کنید، نه قدرت",
                 "برای هر کارت یک جملهٔ ممنوع و یک جملهٔ قابل‌قبول بنویسید",
                 "محتوای ماده‌ی فعال یک پیش‌آمیخته را حساب کنید"],
     "notes": "۱۲ تا ۱۸ دقیقه در صورت انتخاب."},
    {"type": "quote", "title": "قاعدهٔ کار",
     "text": "خانوادهٔ یک نام، مقیاس نتیجه نیست. هر نام، شاهد خودش را دارد.",
     "author": "فرمول‌بندی ۱۳ · بخش ۰۲"},
    {"type": "table", "title": "محاسبه: محتوای واقعی ماده‌ی فعال (فرضی)",
     "head": ["پیش‌آمیخته در فرمول", "ماده‌ی فعال ۵ ٪", "ماده‌ی فعال ۱۰ ٪"],
     "rows": [["۱ ٪", "۰٫۰۵ ٪", "۰٫۱ ٪"], ["۲ ٪", "۰٫۱ ٪", "۰٫۲ ٪"], ["۳ ٪", "۰٫۱۵ ٪", "۰٫۳ ٪"]],
     "size": 14, "note": "مثال‌های فرضی؛ فقط برگهٔ تأمین‌کننده محتوای واقعی را می‌دهد."},
    {"type": "end", "title": "سپاس", "subtitle": "بخش ۰۲: بعدی، باکوچیول و خواندن شواهد (بخش ۰۳)",
     "notes": "بپرسید: برای ماده‌ی خودتان، کدام عبارت ثابت است و کدام هنوز باید تأیید شود؟"}
  ]
}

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
    with open(os.path.join(BASE, 'F13-Partie-02-Famille-Retinoides-Noms-Differences-deck-FR.json'), 'w', encoding='utf-8') as f:
        json.dump(FR, f, ensure_ascii=False, indent=1)
    with open(os.path.join(BASE, 'F13-Partie-02-Famille-Retinoides-Noms-Differences-deck-FA.json'), 'w', encoding='utf-8') as f:
        json.dump(persan_digits(FA), f, ensure_ascii=False, indent=1)
    print('FR', len(FR['slides']), 'FA', len(FA['slides']))
