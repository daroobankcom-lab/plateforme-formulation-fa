#!/usr/bin/env python3
"""Decks FR et FA de la Formation 13, partie 04 (catalogue : Dossier matière — Bakuchiol, HPR, Ubiquinone).

Cadre : formulation cosmétique ; aucun diagnostic ; aucun conseil individuel ; données fictives.
"""
import json, os, re

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sources', 'Formation-13')
FOOT_FR = "Formation 13 · Partie 04 · Dossier matière"
FOOT_FA = "فرمول‌بندی ۱۳ · بخش ۰۴ · پروندهٔ ماده"

FR = {
  "rtl": False,
  "formation": "Formation 13 — Rétinoïdes, bakuchiol et anti-âge",
  "footer": FOOT_FR,
  "slides": [
    {"type": "cover", "title": "Dossier matière : bakuchiol, HPR et ubiquinone",
     "subtitle": "Vérifier le lot, lire un prémélange, décider par portes",
     "meta": "Partie 04 de 10 · 1 h 24 · cadre cosmétique ; aucun conseil individuel ; données fictives",
     "notes": "Rappeler : les prototypes ne sont ni validés pour la vente ni destinés à l'usage humain. Aucun test cutané."},
    {"type": "bullets", "title": "Ce que cette partie doit vous donner",
     "bullets": ["Vérifier l'identité d'un lot, sans confondre certificat et brochure",
                 "Lire un prémélange sans supposer que 1 % = 1 % d'actif",
                 "Rédiger une fiche de compatibilité",
                 "Décider, par portes, si l'information est suffisante"]},
    {"type": "section", "num": "01", "title": "Vérifier l'identité du lot", "subtitle": "04:12–04:33"},
    {"type": "bullets", "title": "Les pièces à réunir",
     "bullets": ["Nom INCI, nom commercial, fabricant, distributeur",
                 "Numéro de lot, certificat d'analyse, spécification, méthode",
                 "Date, conditions de stockage, statut réglementaire"],
     "notes": "Une matière sans numéro de lot ne peut pas être rattachée à un certificat."},
    {"type": "table", "title": "Certificat ou brochure ?",
     "head": ["Document", "Ce qu'il décrit", "Usage"],
     "rows": [["Certificat d'analyse", "Un lot ou un contrôle défini", "Donnée de lot"],
              ["Brochure", "Résultats choisis pour un grade", "Présentation, pas preuve de lot"],
              ["Spécification", "Limites et méthodes", "Critère d'acceptation"]],
     "size": 14, "note": "Garder les deux pièces séparées. Ne jamais citer une valeur de brochure comme valeur de lot."},
    {"type": "bullets", "title": "Identité en trois niveaux",
     "bullets": ["Le nom : INCI, nom chimique, nom commercial",
                 "La forme : pure, solution, prémélange, poudre, huile",
                 "Le grade : teneur, pureté, stabilisants"]},
    {"type": "section", "num": "02", "title": "Lire un prémélange avec prudence", "subtitle": "04:33–04:54"},
    {"type": "bullets", "title": "Le pourcentage désigne quoi ?",
     "bullets": ["Le produit commercial entier ?", "Le composé actif ?", "Une solution ?",
                 "Sans réponse vérifiable : « teneur non vérifiée »"],
     "notes": "Ne jamais supposer que 1 % de prémélange = 1 % d'actif."},
    {"type": "bullets", "title": "Le véhicule compte",
     "bullets": ["Il influence texture, conservation et stabilité",
                 "Il peut modifier la compatibilité avec d'autres ingrédients",
                 "Le documenter comme un ingrédient à part entière"]},
    {"type": "section", "num": "03", "title": "Faire une fiche de compatibilité", "subtitle": "04:54–05:15"},
    {"type": "table", "title": "Rubriques minimales",
     "head": ["Rubrique", "Question"],
     "rows": [["Solubilité", "Mesurée, dans quel solvant, à quelle température ?"],
              ["Phase d'ajout", "Recommandée par le fournisseur ?"],
              ["pH", "Plage documentée pour ce grade ?"],
              ["Sensibilités", "Lumière, oxygène, chaleur"],
              ["Méthode de dosage", "Référence, validation, domaine"]],
     "size": 14},
    {"type": "bullets", "title": "Trois règles de matière",
     "bullets": ["Ubiquinone : la faible affinité pour l'eau appelle une architecture adaptée",
                 "Bakuchiol et HPR : aucune règle généralisée à partir d'une autre matière",
                 "Chaque grade a sa propre fiche"],
     "notes": "Ces règles orientent l'essai ; elles ne fixent ni solvant ni niveau d'emploi."},
    {"type": "section", "num": "04", "title": "Décider si l'information suffit", "subtitle": "05:15–05:36"},
    {"type": "bullets", "title": "Classer chaque donnée par source",
     "bullets": ["Source officielle ou norme", "Littérature publiée",
                 "Résultat fournisseur sur son propre grade", "Observation de notre laboratoire", "Hypothèse"]},
    {"type": "table", "title": "Les quatre portes de décision",
     "head": ["Porte", "Question"],
     "rows": [["1. Identité, lot, documents", "Concordants et datés ?"],
              ["2. Spécification, impuretés", "Adaptées à l'usage ?"],
              ["3. Solubilité, stabilité, procédé", "Suffisantes pour un essai à petite échelle ?"],
              ["4. Méthode, réglementation", "Méthode validée, statut clarifié ?"]],
     "size": 14, "note": "Un « non » signifie une incertitude non maîtrisée pour l'usage proposé, pas une matière mauvaise."},
    {"type": "quote", "title": "Règle de travail",
     "text": "Une belle texture ne prouve ni la teneur, ni la stabilité, ni la conformité.",
     "author": "Formation 13 · Partie 04"},
    {"type": "bullets", "title": "Atelier modulable (hors des 84 min)",
     "bullets": ["Auditer un dossier fournisseur simulé",
                 "Séparer : confirmé, revendiqué, manquant",
                 "Rédiger cinq questions écrites, précises et vérifiables"],
     "notes": "12 à 18 min si retenue ; remplaçable par une discussion."},
    {"type": "table", "title": "Calcul fictif : teneur en matière active",
     "head": ["Prémélange dans la formule", "Concentré à 8 % d'actif", "Concentré à 5 % d'actif"],
     "rows": [["2 %", "0,16 %", "0,10 %"], ["3 %", "0,24 %", "0,15 %"], ["5 %", "0,40 %", "0,25 %"]],
     "size": 14, "note": "Exemples fictifs : seule la fiche du lot donne la teneur réelle."},
    {"type": "table", "title": "Déroulé indicatif de 84 minutes",
     "head": ["Plage", "Contenu"],
     "rows": [["00:00–00:05", "Ouverture et rappel de la partie 03"],
              ["00:05–00:17", "Section 1 : identité du lot"],
              ["00:17–00:29", "Section 2 : prémélange"],
              ["00:29–00:41", "Section 3 : fiche de compatibilité"],
              ["00:41–00:53", "Section 4 : décision par portes"],
              ["00:53–01:13", "Analyse : cas intégré ou portes"],
              ["01:13–01:24", "Retour, questions, synthèse"]],
     "size": 13, "note": "Total 84 min. L'audit (atelier) se place hors de ces 84 minutes."},
    {"type": "end", "title": "Merci", "subtitle": "Partie 04 : prochaine étape, la partie 05 (stabilité et compatibilités)",
     "notes": "Demander : pour votre matière, quelle porte est franchie, et quelle pièce ouvrirait la suivante ?"}
  ]
}

FA = {
  "rtl": True,
  "formation": "فرمول‌بندی ۱۳ — رتینوئیدها، باکوچیول و ضدپیری",
  "footer": FOOT_FA,
  "slides": [
    {"type": "cover", "title": "پروندهٔ ماده: باکوچیول، HPR و ubiquinone",
     "subtitle": "تأیید لات، خواندن پیش‌آمیخته، تصمیم با دروازه‌ها",
     "meta": "بخش ۰۴ از ۱۰ · ۱ ساعت و ۲۴ دقیقه · چارچوب آرایشی؛ بدون توصیهٔ فردی؛ داده‌های فرضی",
     "notes": "یادآوری: نمونه‌های اولیه برای فروش یا استفادهٔ انسانی تأیید نشده‌اند. هیچ آزمون پوستی نیست."},
    {"type": "bullets", "title": "این بخش به شما چه می‌دهد",
     "bullets": ["تأیید هویت لات، بدون اشتباه گرفتن گواهی و بروشور",
                 "خواندن پیش‌آمیخته بدون فرض «۱ ٪ = ۱ ٪ فعال»",
                 "نوشتن برگهٔ سازگاری",
                 "تصمیم‌گیری با دروازه‌ها: آیا اطلاعات کافی است؟"]},
    {"type": "section", "num": "۰۱", "title": "تأیید هویت لات", "subtitle": "۰۴:۱۲ تا ۰۴:۳۳"},
    {"type": "bullets", "title": "مدارکی که باید گرد آید",
     "bullets": ["نام INCI، نام تجاری، سازنده، توزیع‌کننده",
                 "شمارهٔ لات، گواهی تحلیل، مشخصات، روش",
                 "تاریخ، شرایط نگهداری، وضعیت مقرراتی"],
     "notes": "ماده‌ای بدون شمارهٔ لات را نمی‌توان به گواهی وصل کرد."},
    {"type": "table", "title": "گواهی یا بروشور؟",
     "head": ["مدرک", "آنچه توصیف می‌کند", "کاربرد"],
     "rows": [["گواهی تحلیل", "یک لات یا کنترل مشخص", "داده‌ی لات"],
              ["بروشور", "نتایج گزیده برای یک درجه", "معرفی، نه شاهد لات"],
              ["مشخصات", "حدها و روش‌ها", "معیار پذیرش"]],
     "size": 14, "note": "دو مدرک را جدا نگه دارید. مقدار بروشور را هرگز مقدار لات ننامید."},
    {"type": "bullets", "title": "هویت در سه سطح",
     "bullets": ["نام: INCI، نام شیمیایی، نام تجاری",
                 "شکل: خالص، محلول، پیش‌آمیخته، پودر، روغن",
                 "درجه: محتوا، خلوص، پایدارکننده‌ها"]},
    {"type": "section", "num": "۰۲", "title": "خواندن پیش‌آمیخته با احتیاط", "subtitle": "۰۴:۳۳ تا ۰۴:۵۴"},
    {"type": "bullets", "title": "درصد اعلام‌شده به چه چیزی اشاره دارد؟",
     "bullets": ["کل محصول تجاری؟", "ماده‌ی فعال؟", "یک محلول؟",
                 "بدون پاسخ قابل راستی‌آزمایی: «محتوا راستی‌آزمایی نشده»"],
     "notes": "هرگز فرض نکنید ۱ ٪ پیش‌آمیخته = ۱ ٪ فعال."},
    {"type": "bullets", "title": "پایه هم مهم است",
     "bullets": ["بافت، نگهداری و پایداری را تغییر می‌دهد",
                 "می‌تواند سازگاری با ترکیب‌های دیگر را تغییر دهد",
                 "آن را مانند یک ماده‌ی مستقل مستند کنید"]},
    {"type": "section", "num": "۰۳", "title": "ساختن برگهٔ سازگاری", "subtitle": "۰۴:۵۴ تا ۰۵:۱۵"},
    {"type": "table", "title": "بندهای حداقلی",
     "head": ["بند", "پرسش"],
     "rows": [["حلالیت", "اندازه‌گیری شده؟ در چه حلالی، چه دمایی؟"],
              ["مرحلهٔ افزودن", "توصیهٔ تأمین‌کننده؟"],
              ["محدودهٔ pH", "برای همین درجه مستند است؟"],
              ["حساسیت‌ها", "نور، اکسیژن، گرما"],
              ["روش دوزاژ", "مرجع، اعتبارسنجی، دامنه"]],
     "size": 14},
    {"type": "bullets", "title": "سه قاعدهٔ مادهٔ کلیدی",
     "bullets": ["ubiquinone: میل کم به آب، معماری مناسب می‌خواهد",
                 "باکوچیول و HPR: قاعدهٔ کلی از ماده‌ی دیگر ممنوع",
                 "هر درجه برگهٔ خودش را دارد"],
     "notes": "این قواعد آزمون را هدایت می‌کنند؛ حلال یا سطح مصرف را تعیین نمی‌کنند."},
    {"type": "section", "num": "۰۴", "title": "تصمیم: آیا اطلاعات کافی است؟", "subtitle": "۰۵:۱۵ تا ۰۵:۳۶"},
    {"type": "bullets", "title": "هر داده را بر پایهٔ منبعش طبقه‌بندی کنید",
     "bullets": ["منبع رسمی یا استاندارد", "ادبیات منتشرشده",
                 "نتیجهٔ تأمین‌کننده روی درجهٔ خودش", "مشاهدهٔ آزمایشگاه ما", "فرضیه"]},
    {"type": "table", "title": "چهار دروازهٔ تصمیم",
     "head": ["دروازه", "پرسش"],
     "rows": [["۱. هویت، لات، مدارک", "هم‌خوان و تاریخ‌دار؟"],
              ["۲. مشخصات، ناخالصی", "مناسب کاربرد؟"],
              ["۳. حلالیت، پایداری، فرآیند", "کافی برای آزمون مقیاس کوچک؟"],
              ["۴. روش، مقررات", "روش معتبر، وضعیت مقرراتی روشن؟"]],
     "size": 14, "note": "«نه» یعنی عدم قطعیت کنترل‌نشده برای این کاربرد، نه بد بودن ماده."},
    {"type": "quote", "title": "قاعدهٔ کار",
     "text": "بافت خوب، نه محتوا را ثابت می‌کند، نه پایداری را، نه انطباق را.",
     "author": "فرمول‌بندی ۱۳ · بخش ۰۴"},
    {"type": "bullets", "title": "کارگاه قابل‌تنظیم (خارج از ۸۴ دقیقه)",
     "bullets": ["ممیزی یک پروندهٔ تأمین‌کنندهٔ شبیه‌سازی‌شده",
                 "جداسازی: تأییدشده، ادعاشده، مفقود",
                 "پنج پرسش کتبی، دقیق و قابل راستی‌آزمایی"],
     "notes": "۱۲ تا ۱۸ دقیقه در صورت انتخاب؛ قابل جایگزینی با بحث."},
    {"type": "table", "title": "محاسبهٔ فرضی: محتوای ماده‌ی فعال",
     "head": ["پیش‌آمیخته در فرمول", "کنسنتره با ۸ ٪ فعال", "کنسنتره با ۵ ٪ فعال"],
     "rows": [["۲ ٪", "۰٫۱۶ ٪", "۰٫۱ ٪"], ["۳ ٪", "۰٫۲۴ ٪", "۰٫۱۵ ٪"], ["۵ ٪", "۰٫۴ ٪", "۰٫۲۵ ٪"]],
     "size": 14, "note": "مثال‌های فرضی؛ فقط گواهی لات محتوای واقعی را می‌دهد."},
    {"type": "table", "title": "برنامهٔ راهنمای ۸۴ دقیقه‌ای",
     "head": ["بازه", "محتوا"],
     "rows": [["۰۰:۰۰–۰۰:۰۵", "آغاز و یادآوری بخش ۰۳"],
              ["۰۰:۰۵–۰۰:۱۷", "بخش ۰۱: هویت لات"],
              ["۰۰:۱۷–۰۰:۲۹", "بخش ۰۲: پیش‌آمیخته"],
              ["۰۰:۲۹–۰۰:۴۱", "بخش ۰۳: برگهٔ سازگاری"],
              ["۰۰:۴۱–۰۰:۵۳", "بخش ۰۴: تصمیم با دروازه‌ها"],
              ["۰۰:۵۳–۰۱:۱۳", "تحلیل: مورد یکپارچه یا دروازه‌ها"],
              ["۰۱:۱۳–۰۱:۲۴", "بازخورد، پرسش‌ها، جمع‌بندی"]],
     "size": 13, "note": "جمع ۸۴ دقیقه. کارگاه ممیزی خارج از این ۸۴ دقیقه است."},
    {"type": "end", "title": "سپاس", "subtitle": "بخش ۰۴: بعدی، بخش ۰۵ (پایداری و سازگاری)",
     "notes": "بپرسید: برای ماده‌ی خودتان، کدام دروازه باز است و کدام مدرک آن را می‌بندد؟"}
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
    with open(os.path.join(BASE, 'F13-Partie-04-Dossier-Matiere-Bakuchiol-HPR-Ubiquinone-deck-FR.json'), 'w', encoding='utf-8') as f:
        json.dump(FR, f, ensure_ascii=False, indent=1)
    with open(os.path.join(BASE, 'F13-Partie-04-Dossier-Matiere-Bakuchiol-HPR-Ubiquinone-deck-FA.json'), 'w', encoding='utf-8') as f:
        json.dump(persan_digits(FA), f, ensure_ascii=False, indent=1)
    print('FR', len(FR['slides']), 'FA', len(FA['slides']))
