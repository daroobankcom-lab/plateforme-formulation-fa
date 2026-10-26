#!/usr/bin/env python3
"""Génère les decks FR et FA de la Formation 07, partie 07 (atelier BPL)."""
import json, os
BASE = "/home/user/plateforme-formulation-fa/livraisons-scripts-docx/_pilotage/sources/Formation-07"
ASSETS = "/home/user/plateforme-formulation-fa/livraisons-scripts-docx/presentations/assets/figures"
PHOTOS = "/home/user/plateforme-formulation-fa/livraisons-scripts-docx/presentations/assets/photos"


def deck(lang):
    fr = lang == "FR"
    S = []
    add = S.append
    if fr:
        formation = "Formation 07 — Protéines, peptides, hydrolysats et soin de la peau et du cheveu"
        footer = "Formation 07 · Partie 07 · Atelier BPL : fabrication, échantillonnage, données"
        add(dict(type="cover", title="Un chiffre sans lot ne se défend pas",
                 subtitle="Fabrication, échantillonnage, données : l'atelier BPL",
                 meta="Partie 07 / 08 · 1 h 22,5 · Un lot, huit étapes, une preuve à chaque étape",
                 notes="Annoncer la promesse : à la fin, chacun peut monter une fiche de lot et repérer les trois erreurs qui rendent une donnée inutilisable."))
        add(dict(type="photo", image="f01-balance-precision.jpg", title="Une pesée se fait avant la formule",
                 caption="Une balance non contrôlée ruine un lot avant même le premier mélange.",
                 notes="Demander : quel est le dernier contrôle de la balance que vous avez utilisée ?"))
        add(dict(type="section", num="01", title="Pourquoi un atelier BPL",
                 subtitle="Trois cadres, trois usages", notes=""))
        add(dict(type="table", title="Trois cadres, trois usages",
                 headers=["Cadre", "Objet", "Exigence centrale", "Exemple"],
                 rows=[["BPL (OCDE, 2004/10/CE)", "études de sécurité", "système qualité complet", "dossier réglementaire"],
                       ["ISO 22716 (BPF)", "produits finis", "maîtrise des lots", "série de production"],
                       ["BPL internes", "développement", "méthodes, traçabilité, étalonnage", "P0 contre P1 sur mèches"]],
                 size=12, notes="Un essai de développement n'est pas une étude de sécurité, mais il doit être traçable."))
        add(dict(type="bullets", title="Les principes OCDE : un système, pas une recette",
                 bullets=["ENV/MC/CHEM(98)17, révisés en 1997 : organisation et conditions des études",
                          "Ils couvrent les études de sécurité exigées pour les produits cosmétiques",
                          "La Directive 2004/10/CE reprend ces principes dans son annexe I",
                          "Qui décide, qui vérifie, qui conserve, comment on le prouve"],
                 size=16, note="Source : OCDE, ENV/MC/CHEM(98)17 ; Directive 2004/10/CE."))
        add(dict(type="section", num="02", title="Organisation et appareils",
                 subtitle="Qui décide, qui vérifie, quel instrument", notes=""))
        add(dict(type="bullets", title="Trois rôles qui ne se confondent pas",
                 bullets=["Direction du site : désigne, fournit les moyens, signe les procédures",
                          "Directeur d'étude : une personne unique, responsable du plan et du rapport",
                          "Assurance qualité : indépendante, inspecte, vérifie le rapport",
                          "Personnel habilité, formé, tracé dans un tableau de formation"],
                 size=16, note="Dans une petite équipe, un rôle peut être tenu par une même personne, mais jamais la vérification de son propre travail."))
        add(dict(type="table", title="Contrôles d'appareils pour l'atelier",
                 headers=["Appareil", "Contrôle", "Fréquence", "Critère (exemple)"],
                 rows=[["Balance au centigramme", "masse de référence", "chaque jour", "rétention de la balance"],
                       ["Balance au dixième de mg", "masse de référence", "chaque jour", "rétention de la balance"],
                       ["pH-mètre", "tampons 4,00 et 7,00", "chaque jour", "pente et écart fixés"],
                       ["Enceinte climatique", "sonde de référence", "chaque semaine", "température et HR fixées"],
                       ["Thermomètre", "comparaison à référence", "chaque année", "écart du certificat"]],
                 size=12, notes="Fréquences et critères = exemples pédagogiques ; le laboratoire fixe les siens."))
        add(dict(type="section", num="03", title="Traçabilité et fiche de lot",
                 subtitle="Identifier avant de peser", notes=""))
        add(dict(type="figure", title="Un lot, huit étapes, une même traçabilité",
                 caption="Chaque étape laisse une preuve ; sans preuve, l'étape n'a pas eu lieu.",
                 image="f07p7-flux-lot.png", notes=""))
        add(dict(type="table", title="Fiche de lot P1 : masses théoriques (1 kg)",
                 headers=["Matière", "Titre", "Masse théorique (g)", "Masse réelle"],
                 rows=[["eau déminéralisée", "—", "804,0", "à mesurer"],
                       ["béhentrimonium", "50 %", "40,0", "à mesurer"],
                       ["alcool cétylstéarylique", "100 %", "40,0", "à mesurer"],
                       ["hydrolysat de blé", "25 % MS", "40,0", "à mesurer"],
                       ["glycérine", "100 %", "30,0", "à mesurer"],
                       ["conservateur", "100 %", "9,0", "à mesurer"],
                       ["total", "—", "1 000,0", "à mesurer"]],
                 size=12, notes="Les colonnes « réelle » et « écart » se remplissent en fabrication ; le tableau est un modèle."))
        add(dict(type="bullets", title="Corriger sans effacer",
                 bullets=["Une correction est une nouvelle entrée : valeur initiale, valeur corrigée",
                          "Chaque correction porte un motif, des initiales et une date",
                          "Un flacon ouvert porte sa date d'ouverture et les initiales",
                          "Une matière sans titre n'est pas pesable : on ne sait pas ce qu'on pèse"],
                 size=16, note="Exemple : glycérine notée 30,4 g au lieu de 30,0 g, page 14 du cahier."))
        add(dict(type="photo", image="f03-penetrometrie.jpg", title="Mesurer, c'est aussi consigner",
                 caption="Chaque mesure a un lot, un appareil, un opérateur et une heure.",
                 notes="Relier à la règle : le chiffre sans lot ne se défend pas."))
        add(dict(type="section", num="04", title="Données, écarts, changements",
                 subtitle="Intégrité, rapport, comparabilité", notes=""))
        add(dict(type="table", title="Huit questions appliquées à un pH",
                 headers=["Question", "Mauvaise réponse", "Bonne réponse"],
                 rows=[["Attribuable", "« le labo »", "initiales et identifiant du pH-mètre"],
                       ["Contemporaine", "notée le soir", "heure visible au moment du geste"],
                       ["Originale", "recopie d'un brouillon", "valeur de l'écran ou export"],
                       ["Complète", "« pH 4 »", "pH 4,02 à 25 °C, lot, tampon contrôlé"],
                       ["Durable", "fichier sur le bureau", "serveur sauvegardé, format d'archive"]],
                 size=12, notes="Intégrité : attribuable, lisible, contemporaine, originale, exacte, complète, cohérente, durable."))
        add(dict(type="figure", title="Quatre contrôles dans la tolérance, dérive visible",
                 caption="Chaque point est dans la tolérance de ±0,05 ; la série monte. Données pédagogiques.",
                 image="f07p7-derive-ph.png", notes="La tolérance ponctuelle ne suffit pas à voir une tendance."))
        add(dict(type="table", title="Trois niveaux de gravité d'un écart",
                 headers=["Niveau", "Définition", "Décision type"],
                 rows=[["Mineur", "sans effet sur résultat ni traçabilité", "noter, aucune reprise"],
                       ["Majeur", "peut affecter le résultat", "évaluer, refaire la pesée ou le lot"],
                       ["Critique", "rend le lot ou la donnée inutilisable", "enquête, information du responsable"]],
                 size=12, notes="Un écart n'est pas une faute ; un atelier sans écart noté n'est pas un atelier parfait."))
        add(dict(type="bullets", title="Modifier une procédure sans perdre la comparabilité",
                 bullets=["1. Décrire le changement, son motif, les documents touchés",
                          "2. Évaluer l'impact sur les données passées et en cours",
                          "3. Approuver : responsable, et qualité si l'essai est réglementaire",
                          "4. Former et mettre à jour les fiches",
                          "5. Vérifier par un essai de comparaison avant application"],
                 size=16, note="Exemple : titre d'hydrolysat 22 % au lieu de 25 %, masse 40 × 25 ÷ 22 ≈ 45,5 g."))
        add(dict(type="section", num="05", title="Échantillons, nettoyage, audit",
                 subtitle="Ce qu'on prélève, ce qu'on nettoie, ce qu'on contrôle", notes=""))
        add(dict(type="figure", title="Une pesée de conservateur : la rétention décide",
                 caption="Exemple pédagogique : la rétention est fixée par la procédure du laboratoire.",
                 image="f07p7-tolerance-pesee.png", notes=""))
        add(dict(type="table", title="Registre d'échantillons : huit champs",
                 headers=["Champ", "Exemple", "Pourquoi"],
                 rows=[["Identifiant", "F07-P06-L001-P1-A02", "retrouver l'échantillon"],
                       ["Lot d'origine", "F07-P06-L001-P1", "remonter au lot"],
                       ["Prélèvement", "haut du bac, 60 min après", "reproduire ou critiquer"],
                       ["Conservation", "25 °C, à l'abri de la lumière", "comparer dans les mêmes conditions"],
                       ["Statut", "en cours, analysé, éliminé", "savoir ce qui reste"]],
                 size=12, notes="Le témoin de conservation sépare la dégradation du produit de la variation du protocole."))
        add(dict(type="bullets", title="Nettoyer en quatre temps",
                 bullets=["Retirer la matière : vider, racler, jeter le jetable",
                          "Laver avec un détergent adapté au résidu",
                          "Rincer à l'eau déminéralisée jusqu'à retirer le détergent",
                          "Sécher, fermer, identifier « propre » avec date et initiales"],
                 size=16, note="Le critère de contrôle de l'eau de rinçage est fixé à l'avance par le laboratoire."))
        add(dict(type="bullets", title="Un audit regarde la preuve, pas la personne",
                 bullets=["Vérifier qu'une balance utilisée a un contrôle daté du jour",
                          "Prendre une fiche au hasard, retrouver chaque pesée dans le cahier",
                          "Prendre un échantillon du registre, retrouver le flacon",
                          "Ouvrir un fichier de données, remonter jusqu'au chiffre du rapport"],
                 size=16, note="Un constat d'audit se traite comme un écart : action, responsable, date."))
        add(dict(type="section", num="06", title="Cas, erreurs, résultat",
                 subtitle="Ce qu'on fait quand la donnée ne tient pas", notes=""))
        add(dict(type="bullets", title="Trois cas d'école",
                 bullets=["Cas 1 : pH 5,4 au cahier, 4,4 au fichier : demander le certificat, ouvrir un écart",
                          "Cas 2 : témoin jeté au nettoyage du frigo : ne pas comparer à un témoin de même âge",
                          "Cas 3 : balance hors contrôle « pesée quand même » : retirer l'appareil, tracer"],
                 size=16, note="Chaque cas se termine par une décision tracée."))
        add(dict(type="bullets", title="Un résultat qui ne se reproduit pas",
                 bullets=["Première question : la donnée d'origine est-elle juste ?",
                          "Deuxième question : les conditions ont-elles changé ? (matière, mèches, opérateur)",
                          "Troisième question : le phénomène est-il variable ? Mesurer la dispersion",
                          "Écrire trois résultats : première mesure, reproduction, témoin"],
                 size=16, note="Exemple : 59 % puis 41 % ; la reproduction avec les anciennes mèches donne 57 %."))
        add(dict(type="quote", text="Un résultat sans lot, sans appareil et sans opérateur ne se défend pas.",
                 author="Règle de l'atelier", notes=""))
        add(dict(type="bullets", title="Cinq erreurs qui reviennent",
                 bullets=["Le cahier du souvenir : des valeurs notées ailleurs puis recopiées",
                          "Le contrôle fait pour la forme : des heures toutes identiques",
                          "La correction sans trace : une valeur « évidemment fausse » changée",
                          "Le témoin oublié : sans étiquette, sans température enregistrée",
                          "Le changement de matière non noté : même nom, autre titre"],
                 size=15, note="Diagnostic rapide : chaque erreur a une première action."))
        add(dict(type="bullets", title="Le dossier d'un lot P1 sans faute",
                 bullets=["Fiche de lot signée, avec titres relevés et masses réelles",
                          "Cahier où chaque pesée a son heure et ses initiales",
                          "Procès-verbal avec températures et durées réelles",
                          "Fichier de données horodaté, verrouillé, avec sa version",
                          "Rapport relié aux données par identifiant, statut signé"],
                 size=16, note="Le dossier prouve que le lot a été fait comme prévu ; l'efficacité se prouve ailleurs (témoin, dispersion)."))
        add(dict(type="end", title="Trois phrases pour le compte rendu",
                 bullets=["« Voici le lot, les appareils et l'opérateur de chaque mesure. »",
                          "« Voici les écarts constatés, leur évaluation et leur décision. »",
                          "« Voici ce que ces données ne permettent pas d'affirmer. »"]))
    else:
        formation = "آموزش ۰۷ — پروتئین‌ها، پپتیدها، هیدرولیزات‌ها و مراقبت از پوست و مو"
        footer = "آموزش ۰۷ · بخش ۰۷ · کارگاه GLP: ساخت، نمونه‌برداری، داده‌ها"
        add(dict(type="cover", title="داده‌ای بدون لات قابل دفاع نیست",
                 subtitle="ساخت، نمونه‌برداری، داده‌ها: کارگاه GLP",
                 meta="بخش ۰۷ از ۰۸ · ۱ ساعت و ۲۲٫۵ دقیقه · هر لات، هشت مرحله، یک شاهد در هر مرحله",
                 notes="وعده را اعلام کنید: در پایان، هر شرکت‌کننده می‌تواند یک برگهٔ ساخت بسازد و سه خطایی را که داده را بی‌اعتبار می‌کند تشخیص دهد."))
        add(dict(type="photo", image="f01-balance-precision.jpg", title="توزین پیش از فرمول انجام می‌شود",
                 caption="ترازوی کنترل‌نشده، پیش از اولین اختلاط، یک لات را خراب می‌کند.",
                 notes="بپرسید: آخرین کنترل ترازویی که استفاده کرده‌اید کی بوده است؟"))
        add(dict(type="section", num="۰۱", title="چرا کارگاه GLP",
                 subtitle="سه چارچوب، سه کاربرد", notes=""))
        add(dict(type="table", title="سه چارچوب، سه کاربرد",
                 headers=["چارچوب", "هدف", "الزام اصلی", "نمونه"],
                 rows=[["GLP (OECD، ۲۰۰۴/۱۰/EC)", "مطالعات ایمنی", "سیستم کیفیت کامل", "پروندهٔ مقرراتی"],
                       ["ISO 22716 (GMP)", "محصولات نهایی", "کنترل سری‌ها", "سری تولیدی"],
                       ["GLP داخلی", "توسعه", "روش، ردیابی، کالیبراسیون", "مقایسهٔ P0 و P1 روی تار"]],
                 size=12, notes="آزمون توسعه مطالعهٔ ایمنی نیست، اما باید ردیابی‌پذیر باشد."))
        add(dict(type="bullets", title="اصول OECD: یک سیستم، نه یک دستور پخت",
                 bullets=["ENV/MC/CHEM(98)17، بازنگری‌شده در ۱۹۹۷: سازمان و شرایط مطالعه",
                          "شامل مطالعات ایمنی الزامی برای محصولات آرایشی",
                          "دستورالعمل ۲۰۰۴/۱۰/EC این اصول را در پیوست اول دارد",
                          "چه کسی تصمیم می‌گیرد، چه کسی بررسی می‌کند، چه کسی نگه می‌دارد"],
                 size=16, note="منبع: OCDE، ENV/MC/CHEM(98)17؛ دستورالعمل ۲۰۰۴/۱۰/EC."))
        add(dict(type="section", num="۰۲", title="سازمان و دستگاه‌ها",
                 subtitle="چه کسی تصمیم می‌گیرد، چه کسی بررسی می‌کند", notes=""))
        add(dict(type="bullets", title="سه نقش که با هم یکی نمی‌شوند",
                 bullets=["مدیریت محل: تعیین کارکنان، تأمین امکانات، امضای رویه‌ها",
                          "مدیر مطالعه: یک فرد یکتا مسئول طرح و گزارش",
                          "تضمین کیفیت: مستقل، بازرسی و بررسی گزارش",
                          "کارکنان مجاز، آموزش‌دیده، ثبت‌شده در جدول آموزش"],
                 size=16, note="در تیم کوچک یک نفر ممکن است چند نقش داشته باشد، اما هرگز بررسی کار خودش را."))
        add(dict(type="table", title="کنترل دستگاه‌ها برای کارگاه",
                 headers=["دستگاه", "کنترل", "بسامد", "معیار (نمونه)"],
                 rows=[["ترازوی یک‌صدم گرم", "جرم مرجع", "هر روز", "رواداری ترازو"],
                       ["ترازوی یک‌دهم میلی‌گرم", "جرم مرجع", "هر روز", "رواداری ترازو"],
                       ["pH‌متر", "بافرهای ۴٫۰۰ و ۷٫۰۰", "هر روز", "شیب و انحراف"],
                       ["محفظهٔ آب‌وهوایی", "سنسور مرجع", "هر هفته", "دما و رطوبت"],
                       ["دماسنج", "مقایسه با مرجع", "هر سال", "انحراف گواهی"]],
                 size=12, notes="بسامد و معیارها نمونه‌اند؛ هر آزمایشگاه روش خودش را تعیین می‌کند."))
        add(dict(type="section", num="۰۳", title="ردیابی‌پذیری و برگهٔ ساخت",
                 subtitle="پیش از توزین، شناسایی کنید", notes=""))
        add(dict(type="figure", title="یک لات، هشت مرحله، یک ردیابی‌پذیری",
                 caption="هر مرحله یک شاهد دارد؛ بدون شاهد، مرحله انجام نشده است.",
                 image="f07p7-flux-lot.png", notes=""))
        add(dict(type="table", title="برگهٔ ساخت P1: جرم‌های نظری (۱ کیلوگرم)",
                 headers=["ماده", "عیار", "جرم نظری (گرم)", "جرم واقعی"],
                 rows=[["آب بدون یون", "—", "۸۰۴٫۰", "باید اندازه گرفته شود"],
                       ["بِهِنترایمونیوم", "۵۰ درصد", "۴۰٫۰", "باید اندازه گرفته شود"],
                       ["الکل سِتیل‌استئاریل", "۱۰۰ درصد", "۴۰٫۰", "باید اندازه گرفته شود"],
                       ["هیدرولیزات گندم", "۲۵ درصد ماده خشک", "۴۰٫۰", "باید اندازه گرفته شود"],
                       ["گلیسرین", "۱۰۰ درصد", "۳۰٫۰", "باید اندازه گرفته شود"],
                       ["نگه‌دارنده", "۱۰۰ درصد", "۹٫۰", "باید اندازه گرفته شود"],
                       ["جمع", "—", "۱٬۰۰۰٫۰", "باید اندازه گرفته شود"]],
                 size=12, notes="ستون‌های «واقعی» و «انحراف» در حین ساخت پر می‌شوند؛ جدول نمونهٔ برگه است."))
        add(dict(type="bullets", title="اصلاح کردن، نه پاک کردن",
                 bullets=["اصلاح یک ورودی تازه است: مقدار اولیه، مقدار اصلاح‌شده",
                          "هر اصلاح دلیل، حروف اول و تاریخ دارد",
                          "فلاسک باز، تاریخ و حروف اول باز شدن دارد",
                          "ماده بدون عیار قابل توزین نیست: معلوم نیست چه چیزی را می‌سنجیم"],
                 size=16, note="مثال: گلیسرین ۳۰٫۴ گرم ثبت شده به‌جای ۳۰٫۰ گرم، صفحهٔ ۱۴ دفترچه."))
        add(dict(type="photo", image="f03-penetrometrie.jpg", title="سنجیدن یعنی ثبت کردن",
                 caption="هر اندازه‌گیری لات، دستگاه، اپراتور و ساعت دارد.",
                 notes="به قاعدهٔ اصلی وصل کنید: عدد بدون لات قابل دفاع نیست."))
        add(dict(type="section", num="۰۴", title="داده، انحراف، تغییر",
                 subtitle="یکپارچگی، گزارش، قابلیت مقایسه", notes=""))
        add(dict(type="table", title="هشت پرسش برای یک اندازه‌گیری pH",
                 headers=["پرسش", "پاسخ بد", "پاسخ خوب"],
                 rows=[["قابل انتساب", "«آزمایشگاه»", "حروف اول و شناسهٔ pH‌متر"],
                       ["همزمان", "شب نوشته شده", "ساعت قابل دیدن در لحظهٔ حرکت"],
                       ["اصیل", "رونویسی از پیش‌نویس", "مقدار صفحهٔ دستگاه یا خروجی"],
                       ["کامل", "«pH ۴»", "pH ۴٫۰۲ در ۲۵ درجه، لات، بافر کنترل‌شده"],
                       ["بادوام", "فایل روی دسکتاپ", "سرور پشتیبان‌گیری‌شده"]],
                 size=12, notes="یکپارچگی: قابل انتساب، خوانا، همزمان، اصیل، دقیق، کامل، منسجم، بادوام."))
        add(dict(type="figure", title="چهار کنترل در رواداری؛ دریفت روی سری دیده می‌شود",
                 caption="هر نقطه در رواداری ±۰٫۰۵ است؛ سری بالا می‌رود. داده‌های آموزشی.",
                 image="f07p7-derive-ph.png", notes="رواداری نقطه‌ای برای دیدن روند کافی نیست."))
        add(dict(type="table", title="سه سطح شدت یک انحراف",
                 headers=["سطح", "تعریف", "تصمیم معمول"],
                 rows=[["جزئی", "بی‌اثر بر نتیجه و ردیابی", "ثبت، بدون بازساخت"],
                       ["عمده", "ممکن است نتیجه را تغییر دهد", "ارزیابی، توزین مجدد یا بازساخت"],
                       ["بحرانی", "لات یا داده را بی‌اعتبار می‌کند", "تحقیق، اطلاع به مسئول"]],
                 size=12, notes="انحراف تقصیر نیست؛ کارگاهی که هیچ انحرافی ثبت نکند، کارگاه کامل نیست."))
        add(dict(type="bullets", title="تغییر رویه بدون از دست دادن قابلیت مقایسه",
                 bullets=["۱. توصیف تغییر، دلیل و اسناد تحت تأثیر",
                          "۲. ارزیابی اثر بر داده‌های گذشته و در جریان",
                          "۳. تأیید: مسئول، و کیفیت اگر آزمون مقرراتی است",
                          "۴. آموزش و به‌روزرسانی برگه‌ها",
                          "۵. آزمون مقایسه‌ای پیش از اعمال"],
                 size=16, note="مثال: عیار ۲۲ درصد به‌جای ۲۵ درصد؛ جرم ۴۰ × ۲۵ ÷ ۲۲ ≈ ۴۵٫۵ گرم."))
        add(dict(type="section", num="۰۵", title="نمونه، پاک‌سازی، ممیزی",
                 subtitle="چه برداشته می‌شود، چه پاک می‌شود، چه بررسی می‌شود", notes=""))
        add(dict(type="figure", title="یک توزین نگه‌دارنده: رواداری تصمیم می‌گیرد",
                 caption="مثال آموزشی: رواداری را روش آزمایشگاه تعیین می‌کند.",
                 image="f07p7-tolerance-pesee.png", notes=""))
        add(dict(type="table", title="سجل نمونه‌ها: هشت فیلد",
                 headers=["فیلد", "نمونه", "چرا"],
                 rows=[["شناسه", "F07-P06-L001-P1-A02", "یافتن نمونه"],
                       ["لات مبدأ", "F07-P06-L001-P1", "رسیدن به لات"],
                       ["برداشت", "بالای ظرف، ۶۰ دقیقه بعد", "بازتولید یا نقد"],
                       ["نگهداری", "۲۵ درجه، دور از نور", "مقایسهٔ یکسان"],
                       ["وضعیت", "در جریان، تحلیل‌شده، معدوم", "دانستن آنچه مانده"]],
                 size=12, notes="شاهد نگهداری تخریب محصول را از تغییر پروتکل جدا می‌کند."))
        add(dict(type="bullets", title="چهار مرحلهٔ پاک‌سازی",
                 bullets=["برداشتن ماده: خالی کردن، تراشیدن، حذف یک‌بارمصرف‌ها",
                          "شستن با شوینده متناسب با باقی‌مانده",
                          "آب‌کشی با آب بدون یون تا حذف شوینده",
                          "خشک کردن، بستن، برچسب «تمیز» با تاریخ و حروف اول"],
                 size=16, note="معیار کنترل آب‌کشی را آزمایشگاه از پیش تعیین می‌کند."))
        add(dict(type="bullets", title="ممیزی، شاهد را می‌خواهد نه شخص را",
                 bullets=["ترازوی هفتهٔ گذشته: کنترل با تاریخ همان روز؟",
                          "یک برگهٔ ساخت تصادفی: هر توزین در دفترچه است؟",
                          "یک نمونه از سجل: فلاسک پیدا می‌شود؟",
                          "یک فایل داده: تا عدد گزارش بازمی‌گردد؟"],
                 size=16, note="یافتهٔ ممیزی مانند انحراف پیگیری می‌شود: اقدام، مسئول، تاریخ."))
        add(dict(type="section", num="۰۶", title="موارد، خطاها، نتیجه",
                 subtitle="وقتی داده تاب نمی‌آورد", notes=""))
        add(dict(type="bullets", title="سه مورد آموزشی",
                 bullets=["مورد ۱: pH ۵٫۴ در دفترچه، ۴٫۴ در فایل: گواهی بخواهید، انحراف باز کنید",
                          "مورد ۲: شاهد در نظافت یخچال دور ریخته شد: با شاهد هم‌سن مقایسه نکنید",
                          "مورد ۳: ترازوی خارج از کنترل «با احتیاط»: دستگاه برداشته و ثبت شود"],
                 size=16, note="هر مورد با یک تصمیم ثبت‌شده پایان می‌یابد."))
        add(dict(type="bullets", title="نتیجه‌ای که تکرار نمی‌شود",
                 bullets=["پرسش اول: آیا داده‌ی اصلی درست است؟",
                          "پرسش دوم: آیا شرایط تغییر کرده است؟ (ماده، تار، اپراتور)",
                          "پرسش سوم: آیا پدیده متغیر است؟ پراکندگی را بسنجید",
                          "سه عدد بنویسید: اندازه‌گیری اول، بازتولید، شاهد"],
                 size=16, note="مثال: ۵۹ درصد سپس ۴۱ درصد؛ بازتولید با تارهای قدیمی ۵۷ درصد."))
        add(dict(type="quote", text="عددی بدون لات، بدون دستگاه و بدون اپراتور قابل دفاع نیست.",
                 author="قاعدهٔ کارگاه", notes=""))
        add(dict(type="bullets", title="پنج خطای تکراری",
                 bullets=["دفترچهٔ حافظه: مقادیر جای دیگری نوشته و بعد رونویسی شده",
                          "کنترل برای ظاهر: ساعت‌های یکسان در همهٔ سطرها",
                          "اصلاح بدون ردپا: مقداری «آشکارا غلط» بی‌دلیل تغییر کرده",
                          "شاهد فراموش‌شده: بی‌برچسب، بی‌دمای ثبت‌شده",
                          "تغییر ماده ثبت‌نشده: همان نام، عیار دیگر"],
                 size=15, note="تشخیص سریع: هر خطا یک اقدام اولیه دارد."))
        add(dict(type="bullets", title="پروندهٔ یک لات P1 بی‌خطا",
                 bullets=["برگهٔ ساخت امضاشده، با عیارها و جرم‌های واقعی",
                          "دفترچه‌ای که هر توزین آن ساعت و حروف اول دارد",
                          "گزارش فرایند با دماها و زمان‌های واقعی",
                          "فایل داده مهردار، قفل‌شده، با نسخه",
                          "گزارش پیوندشده با شناسه، با وضعیت امضاشده"],
                 size=16, note="پرونده ثابت می‌کند لات طبق طرح ساخته شد؛ اثربخشی با شاهد و پراکندگی ثابت می‌شود."))
        add(dict(type="end", title="سه جمله برای گزارش",
                 bullets=["«این لات، این دستگاه‌ها و این اپراتور هستند.»",
                          "«این انحرافات، ارزیابی و تصمیم‌هایشان است.»",
                          "«این داده‌ها این ادعا را اجازه نمی‌دهند.»"]))
    for s in S:
        s.setdefault("notes", "")
    d = {"formation": formation, "footer": footer, "assets": ASSETS,
         "assets_photos": PHOTOS, "slides": S}
    if not fr:
        d["rtl"] = True
    return d


if __name__ == "__main__":
    for lang, name in [("FR", "F07-Partie-07-deck.json"), ("FA", "F07-Partie-07-deck-FA.json")]:
        d = deck(lang)
        with open(os.path.join(BASE, name), "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=1)
        print(name, len(d["slides"]), "diapos")
