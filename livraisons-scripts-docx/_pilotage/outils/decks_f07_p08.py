#!/usr/bin/env python3
"""Génère les decks FR et FA de la Formation 07, partie 08 (sécurité et allégations)."""
import json, os
BASE = "/home/user/plateforme-formulation-fa/livraisons-scripts-docx/_pilotage/sources/Formation-07"
ASSETS = "/home/user/plateforme-formulation-fa/livraisons-scripts-docx/presentations/assets/figures"
PHOTOS = "/home/user/plateforme-formulation-fa/livraisons-scripts-docx/presentations/assets/photos"


def deck_fr():
    S = []
    a = S.append
    a(dict(type="cover", title="Dire vrai, prouver, protéger",
           subtitle="Sécurité et allégations : ce qu'on peut affirmer, et sur quelles preuves",
           meta="Partie 08 / 08 · 1 h 22,5 · Une allégation engage autant que la formule",
           notes="Annoncer la promesse : à la fin, chacun peut dire pourquoi une phrase est défendable, ou pourquoi elle ne l'est pas."))
    a(dict(type="photo", image="f02-mesure-corneometrie.jpg", title="Une mesure ne prouve que ce qu'elle mesure",
           caption="Une hausse à une heure ne prouve pas une hydratation durable.",
           notes="Demander : que démontre exactement cette mesure, et que ne démontre-t-elle pas ?"))
    a(dict(type="section", num="01", title="Le principe de sécurité", subtitle="Produit fini, conditions réelles d'usage", notes=""))
    a(dict(type="table", title="Qui fait quoi dans la conformité",
           headers=["Acteur", "Responsabilité", "Document"],
           rows=[["Responsable", "conformité et dossier", "dossier d'information, notification"],
                 ["Évaluateur de sécurité", "évaluation des risques", "rapport CPSR"],
                 ["Fabricant", "production conforme, lots tracés", "fiches de lot, contrôles"],
                 ["Équipe R&D", "formule, essais", "fiches de formule, rapports"],
                 ["Équipe marketing", "allégations et visuels", "dossier de preuves"]],
           size=14, notes="Chaque ligne correspond à un document. Une étape manquante rend le produit non conforme pour l'autorité."))
    a(dict(type="bullets", title="Un produit doit être sûr dans ses conditions d'usage",
           bullets=["Règlement (CE) n° 1223/2009 : sûr dans les conditions normales ou raisonnablement prévisibles",
                    "L'exigence porte sur le produit fini, pas seulement sur ses ingrédients",
                    "Une formule sûre à faible dose peut poser problème à forte dose ou sur peau lésée",
                    "L'évaluation couvre formule, conditionnement, mode d'emploi, populations visées"],
           size=17, note="Source : Règlement (CE) n° 1223/2009, article 3."))
    a(dict(type="bullets", title="Le dossier d'information et la règle de cohérence",
           bullets=["Dossier disponible à tout moment pour les autorités (article 11)",
                    "Il contient formule, spécifications, fabrication, sécurité, preuves, stabilité",
                    "Le dossier et l'étiquette doivent dire la même chose",
                    "Une incohérence se corrige et se trace, même si elle n'est pas une fraude"],
           size=17, notes="Demander à un participant : où se trouve la preuve de la phrase la plus visible de votre dernier produit ?"))
    a(dict(type="section", num="02", title="L'évaluation de sécurité", subtitle="Le rapport CPSR et la marge", notes=""))
    a(dict(type="table", title="Les parties A et B du rapport CPSR",
           headers=["Partie", "Contenu principal", "Question"],
           rows=[["A : informations", "composition, stabilité, microbiologie, emballage, usage", "que contient le produit, et comment est-il utilisé ?"],
                 ["B : évaluation", "dangers, exposition, marges, conclusion, qualification", "le produit est-il sûr dans ces conditions ?"]],
           size=14, notes="La partie B est réalisée par une personne titulaire d'un diplôme en pharmacie, toxicologie, médecine ou discipline similaire (article 10)."))
    a(dict(type="bullets", title="La marge de sécurité : une formule et un raisonnement",
           bullets=["MoS = NOAEL ÷ SED",
                    "NOAEL : dose sans effet observé dans l'étude de référence",
                    "SED : exposition systémique estimée par jour, dans la même unité",
                    "Exemple fictif : 100 ÷ 0,5 = 200 (valeur pédagogique, non publiée)"],
           size=17, note="Les valeurs réelles sont établies par l'évaluateur ; l'exemple illustre le raisonnement."))
    a(dict(type="table", title="Avant de calculer une marge",
           headers=["Élément", "Question", "Source"],
           rows=[["NOAEL", "quelle dose sans effet ?", "étude toxicologique"],
                 ["pénétration", "quelle fraction atteint la circulation ?", "in vitro ou estimation"],
                 ["quantité", "combien de grammes par jour ?", "usage du fabricant"],
                 ["surface, fréquence", "sur quelle surface, combien de fois ?", "mode d'emploi"],
                 ["effets locaux", "irritation, sensibilisation ?", "tolérance, littérature"]],
           size=14, notes="Une marge élevée ne dispense pas de réfléchir : un effet local n'est pas un effet systémique."))
    a(dict(type="table", title="Méthodes sans animaux : ce qu'elles mesurent",
           headers=["Effet", "Méthode (exemple)", "Mesure", "Limite"],
           rows=[["irritation", "épiderme reconstruit, OCDE TG 439", "viabilité cellulaire", "pas tous les mécanismes"],
                 ["sensibilisation", "réactivité peptidique, OCDE TG 442C", "réaction avec les protéines", "une seule étape"],
                 ["sensibilisation", "essais sur cellules", "réponse cellulaire", "modèle simplifié"],
                 ["ensemble", "stratégie intégrée", "convergence des résultats", "exige une expertise"]],
           size=13, notes="Aucune méthode ne suffit seule. Le DPRA n'évalue qu'une étape de la voie de sensibilisation."))
    a(dict(type="photo", image="f04-mesure-tewl.jpg", title="La barrière cutanée se mesure, elle ne se suppose pas",
           caption="Un produit bien toléré sur peau saine n'est pas automatiquement bien toléré sur peau lésée.",
           notes="Relier à la section sur les populations sensibles : enfants, peau lésée, grossesse."))
    a(dict(type="bullets", title="Hydrolysats et peptides : une évaluation spécifique",
           bullets=["Un hydrolysat peut contenir des fragments de protéines allergènes",
                    "Exemple connu : le blé, qui peut sensibiliser certaines personnes",
                    "À vérifier : origine, procédé d'hydrolyse, profil de peptides, antécédents",
                    "La présence d'un hydrolysat n'implique pas un danger, mais impose une évaluation"],
           size=17, notes="Rappeler la Partie 02 : un peptide défini et un hydrolysat ne se traitent pas de la même façon."))
    a(dict(type="bullets", title="Microbiologie : une épreuve sur le produit fini",
           bullets=["L'épreuve de contamination (challenge test) suit la survie des micro-organismes inoculés",
                    "Norme de référence : ISO 11930:2019",
                    "Elle se fait sur le produit dans son emballage, pas sur un échantillon de base",
                    "Un test réussi n'est pas transférable à une autre formule ou à un autre emballage"],
           size=17, note="Le conditionnement agit aussi : un pot ouvert n'a pas le risque d'un flacon pompe."))
    a(dict(type="section", num="03", title="Les allégations", subtitle="Ce qu'un consommateur moyen comprend", notes=""))
    a(dict(type="bullets", title="Une allégation est un message, pas un slogan",
           bullets=["Tout message, explicite ou implicite, qui attribue une propriété ou un effet",
                    "« Hydratant », « sans parfum », « testé » sont des allégations",
                    "Un pictogramme de feuille ou une image de cheveux brillants aussi",
                    "La question : ce que comprend le consommateur moyen, pas ce que voulait dire l'équipe"],
           size=17, note="Règlement (UE) n° 655/2013 : consommateur moyen, raisonnablement bien informé, attentif et circonspect."))
    a(dict(type="table", title="Les six critères communs (655/2013)",
           headers=["Critère", "Question", "Exemple fragile"],
           rows=[["conformité légale", "suggère-t-on une approbation ?", "« conforme au règlement » comme atout"],
                 ["véracité", "l'ingrédient est-il réellement présent ?", "« enrichi en peptides » sans dosage"],
                 ["preuve", "quel élément vérifiable soutient le message ?", "« réduit la casse » sans mesure"],
                 ["honnêteté", "la performance dépasse-t-elle la preuve ?", "« résultat garanti »"],
                 ["loyauté", "le message crée-t-il une confusion ?", "nom proche d'un produit médical"],
                 ["décision éclairée", "sait-on dans quelles conditions l'effet apparaît ?", "« effet en une nuit » sans conditions"]],
           size=12, notes="Les six critères ont une valeur égale. Une seule faille suffit à rendre l'allégation contestable."))
    a(dict(type="bullets", title="Le niveau de preuve suit la force de l'allégation",
           bullets=["« Parfum léger » demande moins qu'« élimine les pellicules »",
                    "Une allégation de protection exige une preuve plus solide qu'un test de perception",
                    "Une hyperbole évidente (« un cheveu de rêve ») n'exige pas de preuve",
                    "« Réduit la casse de moitié » n'est pas une hyperbole : elle se mesure"],
           size=17, notes="Demander au groupe de classer quatre phrases du marché selon le niveau de preuve exigé."))
    a(dict(type="table", title="Preuves selon l'allégation",
           headers=["Allégation", "Preuve adaptée", "Preuve insuffisante"],
           rows=[["« hydratant »", "corneométrie sur panel, plusieurs temps", "un seul échantillon à t = 0"],
                 ["« démêle »", "force de peigne sur mèches, répétitions", "sensation d'une personne"],
                 ["« brillance »", "mesure et jury entraîné", "photo retouchée"],
                 ["« sans parfum »", "fiche de formule, vérification des matières", "absence d'odeur perçue"],
                 ["« testé sous contrôle dermatologique »", "étude sur panel sous contrôle", "test informel sur un collègue"]],
           size=13, notes="Une photo avant-après exige les mêmes conditions que la mesure : éclairage, cadrage, coiffure, délai."))
    a(dict(type="table", title="Les mots qui exigent un dossier",
           headers=["Mot", "Ce qu'il promet", "Preuve attendue"],
           rows=[["hypoallergénique", "risque allergique réduit", "évaluation justifiant le terme"],
                 ["naturel, bio", "origine et teneur", "fiche d'origine, pourcentages"],
                 ["sans X", "absence de la substance X", "analyse, traçabilité"],
                 ["testé", "un test réel a été fait", "protocole, résultat, responsable"],
                 ["cliniquement prouvé", "étude clinique", "protocole, volontaires, statistiques"],
                 ["garanti", "résultat certain", "généralement impossible : à éviter"]],
           size=13, notes="« Sans sulfate » doit préciser lequel : le terme recouvre plusieurs familles."))
    a(dict(type="table", title="Cas du masque P1 : décomposer une allégation",
           headers=["Promesse", "Preuve nécessaire", "Statut"],
           rows=[["démêlage", "force de peigne sur mèches, avec témoin", "démontré (Partie 06)"],
                 ["réduction de la casse", "mesure répétée, produit fini", "à produire"],
                 ["restauration de la fibre", "modification mesurée et durable", "à produire, allégation forte"]],
           size=14, notes="Une mesure de démêlage ne dit rien de la restauration."))
    a(dict(type="quote", title="Version défendable",
           text="« Facilite le démêlage du cheveu mouillé (réduction de la force de peigne mesurée sur mèches, par rapport à un témoin sans protéine). »",
           notes="Retirer la casse et la restauration tant que les preuves ne sont pas produites. Plus courte, moins spectaculaire, défendable."))
    a(dict(type="bullets", title="Temps et usage : l'allégation doit suivre la mesure",
           bullets=["« En 3 minutes » : effet mesuré après 3 minutes de pose, produit rincé",
                    "« Effet durable » : effet mesuré après N lavages",
                    "« En une nuit » : effet mesuré après une application nocturne",
                    "Effet cumulatif : mesure à chaque cycle, sur les mêmes mèches, avec tendance"],
           size=16, note="Partie 06 : tenue de 51 % après dix cycles, sur données pédagogiques."))
    a(dict(type="section", num="04", title="Vigilance, étiquette, dossier", subtitle="Quand le produit parle, quand il s'affiche", notes=""))
    a(dict(type="table", title="Quatre étapes d'un signalement",
           headers=["Étape", "Action", "Preuve"],
           rows=[["réception", "noter produit, lot, date, symptômes", "fiche de signalement"],
                 ["qualification", "effet indésirable, grave, ou insatisfaction", "fiche qualifiée, signée"],
                 ["analyse", "vérifier le lot, conserver les échantillons", "rapport, témoins"],
                 ["décision", "mise à jour, retrait, déclaration", "compte rendu, notification"]],
           size=14, notes="Sans numéro de lot, un signalement ne peut pas être analysé. Article 23 : à confirmer dans la version consolidée."))
    a(dict(type="bullets", title="Ce qu'un signalement utile contient",
           bullets=["Produit exact, version, numéro de lot lu sur l'emballage",
                    "Date d'ouverture, durée d'utilisation, zone, fréquence",
                    "Symptôme, durée, évolution après arrêt",
                    "Antécédents donnés volontairement ; photo si le respect de la vie privée le permet"],
           size=16, note="Une information absente est signalée comme inconnue, pas comme négative."))
    a(dict(type="table", title="Contrôle de l'étiquette avant impression",
           headers=["Élément", "Source de vérité", "Vérification"],
           rows=[["liste INCI", "formule et spécifications", "comparaison ligne à ligne"],
                 ["concentrations", "formule quantitative", "cohérence avec le dossier"],
                 ["numéro de lot", "fiche de lot", "format et emplacement"],
                 ["durée après ouverture", "étude de stabilité", "correspondance avec l'étude"],
                 ["allégations", "dossier d'allégation", "une ligne par allégation"]],
           size=14, notes="Règle simple : toute phrase sur l'emballage doit avoir une ligne dans le dossier."))
    a(dict(type="table", title="Le dossier d'allégation : une fiche par phrase",
           headers=["Champ", "Exemple"],
           rows=[["phrase exacte", "« Facilite le démêlage du cheveu mouillé »"],
                 ["produit et version", "masque P1, version 2"],
                 ["conditions", "pose 3 minutes à 38 °C, rinçage 30 secondes"],
                 ["preuve", "force de peigne sur mèches, témoin P0"],
                 ["limites", "non démontré à sec ni après lavages répétés"],
                 ["validé par", "responsable affaires réglementaires"]],
           size=14, notes="Une personne qui n'a pas écrit la phrase doit la relire : la preuve correspond-elle, les limites sont-elles visibles ?"))
    a(dict(type="bullets", title="Cinq erreurs fréquentes",
           bullets=["1. L'allégation précède la preuve",
                    "2. La preuve d'un ingrédient sert d'allégation au produit fini",
                    "3. Le « sans » n'est pas vérifié dans les matières",
                    "4. L'étiquette ne suit pas la formule modifiée",
                    "5. Une réclamation arrive sans numéro de lot"],
           size=17, note="Chaque erreur a un diagnostic rapide dans le texte de la partie 08."))
    a(dict(type="end", title="Trois phrases à retenir",
           bullets=["« Ce que nous disons doit être vrai, compris et démontré. »",
                    "« Une mesure ne prouve que ce qu'elle mesure, dans ses conditions. »",
                    "« Une phrase sans ligne dans le dossier n'est pas publiable. »"]))
    return S


def deck_fa():
    S = []
    a = S.append
    a(dict(type="cover", title="راست گفتن، اثبات کردن، محافظت کردن",
           subtitle="امنیت و ادعاها: چه چیزی را می‌توان گفت و بر چه شواهدی",
           meta="بخش ۰۸ از ۰۸ · ۱ ساعت و ۲۲٫۵ دقیقه · یک ادعا به اندازهٔ فرمول تعهد می‌آورد",
           notes="وعده را اعلام کنید: در پایان، هر کس بتواند بگوید چرا یک جمله قابل دفاع است یا نیست."))
    a(dict(type="photo", image="f02-mesure-corneometrie.jpg", title="یک اندازه‌گیری فقط همان را ثابت می‌کند که می‌سنجد",
           caption="افزایش در یک ساعت، آبرسانی پایدار را ثابت نمی‌کند.",
           notes="بپرسید: این اندازه‌گیری دقیقاً چه چیزی را ثابت می‌کند و چه چیزی را نه؟"))
    a(dict(type="section", num="۰۱", title="اصل ایمنی", subtitle="محصول نهایی، در شرایط واقعی استفاده", notes=""))
    a(dict(type="table", title="چه کسی در انطباق چه کاری می‌کند",
           headers=["کنشگر", "مسئولیت", "سند"],
           rows=[["مسئول", "انطباق و پرونده", "پروندهٔ اطلاعات، اعلام"],
                 ["ارزیاب ایمنی", "ارزیابی ریسک", "گزارش CPSR"],
                 ["تولیدکننده", "تولید مطابق، لات‌های ردیابی‌شده", "برگه‌های لات، کنترل‌ها"],
                 ["تیم R&D", "فرمول، آزمون‌ها", "برگه‌های فرمول، گزارش‌ها"],
                 ["تیم بازاریابی", "ادعاها و تصاویر", "پروندهٔ شواهد ادعاها"]],
           size=14, notes="هر ردیف به یک سند مربوط است. یک مرحلهٔ جاافتاده، محصول را برای مرجع نظارتی نامنطبق می‌کند."))
    a(dict(type="bullets", title="محصول باید در شرایط عادی یا قابل پیش‌بینی ایمن باشد",
           bullets=["مقررات (EC) شمارهٔ ۱۲۲۳/۲۰۰۹: ایمن در شرایط عادی یا منطقاً قابل پیش‌بینی",
                    "الزام به محصول نهایی مربوط است، نه فقط به مواد اولیه",
                    "فرمولی که در دوز کم بی‌خطر است، ممکن است در دوز بالا یا روی پوست آسیب‌دیده مشکل داشته باشد",
                    "ارزیابی فرمول، بسته‌بندی، دستور استفاده و جمعیت هدف را در بر می‌گیرد"],
           size=17, note="منبع: مقررات (EC) شمارهٔ ۱۲۲۳/۲۰۰۹، ماده ۳."))
    a(dict(type="bullets", title="پروندهٔ اطلاعات و قاعدهٔ انسجام",
           bullets=["پرونده در هر زمان برای مراجع نظارتی در دسترس است (ماده ۱۱)",
                    "شامل فرمول، مشخصات، ساخت، ایمنی، شواهد، پایداری",
                    "پرونده و برچسب باید یک چیز بگویند",
                    "ناسازگاری اصلاح و ثبت می‌شود، حتی اگر جعل نباشد"],
           size=17, notes="از یک شرکت‌کننده بپرسید: شاهد جملهٔ پررنگ‌ترین محصول اخیرتان کجاست؟"))
    a(dict(type="section", num="۰۲", title="ارزیابی ایمنی", subtitle="گزارش CPSR و حاشیه", notes=""))
    a(dict(type="table", title="بخش‌های A و B گزارش CPSR",
           headers=["بخش", "محتوای اصلی", "پرسش"],
           rows=[["A: اطلاعات", "ترکیب، پایداری، میکروبیولوژی، بسته‌بندی، کاربرد", "محصول چه دارد و چگونه استفاده می‌شود؟"],
                 ["B: ارزیابی", "خطرها، مواجهه، حاشیه‌ها، نتیجه، صلاحیت", "محصول در این شرایط ایمن است؟"]],
           size=14, notes="بخش B باید توسط فردی با مدرک داروسازی، سم‌شناسی، پزشکی یا رشتهٔ مشابه تهیه شود (ماده ۱۰)."))
    a(dict(type="bullets", title="حاشیهٔ ایمنی: یک فرمول و یک استدلال",
           bullets=["MoS = NOAEL ÷ SED",
                    "NOAEL: دوز بدون اثر مشاهده‌شده در مطالعهٔ مرجع",
                    "SED: مواجههٔ سیستمیک برآوردشده در روز، در همان واحد",
                    "مثال فرضی: ۱۰۰ ÷ ۰٫۵ = ۲۰۰ (مقدار آموزشی، منتشرنشده)"],
           size=17, note="مقادیر واقعی را ارزیاب تعیین می‌کند؛ مثال فقط استدلال را نشان می‌دهد."))
    a(dict(type="table", title="پیش از محاسبهٔ حاشیه",
           headers=["عنصر", "پرسش", "منبع"],
           rows=[["NOAEL", "کدام دوز بدون اثر؟", "مطالعهٔ سم‌شناختی"],
                 ["نفوذ پوستی", "چه کسری به گردش خون می‌رسد؟", "برون‌تنی یا برآورد مستند"],
                 ["مقدار مصرف", "روزانه چند گرم؟", "دستور تولیدکننده"],
                 ["سطح و تکرار", "روی چه سطحی، چند بار؟", "دستور استفاده"],
                 ["اثرات موضعی", "تحریک، حساسیت‌زایی؟", "آزمون‌های تحمل، منابع"]],
           size=14, notes="حاشیهٔ بالا جایی برای فکر نکردن نمی‌گذارد: اثر موضعی همان اثر سیستمیک نیست."))
    a(dict(type="table", title="روش‌های بدون حیوان: آنچه می‌سنجند",
           headers=["اثر", "روش (نمونه)", "اندازه‌گیری", "محدودیت"],
           rows=[["تحریک", "اپیدرم بازسازی‌شده، OECD TG 439", "زنده‌مانی سلولی", "همهٔ سازوکارها نیست"],
                 ["حساسیت‌زایی", "واکنش‌پذیری پپتیدی، OECD TG 442C", "واکنش با پروتئین‌ها", "فقط یک مرحله"],
                 ["حساسیت‌زایی", "آزمون‌های سلولی", "پاسخ سلول‌ها", "مدل ساده‌شده"],
                 ["مجموع", "راهبرد یکپارچه", "همگرایی نتایج", "نیازمند تخصص"]],
           size=13, notes="هیچ روشی به‌تنهایی کافی نیست. DPRA فقط یک مرحلهٔ مسیر حساسیت‌زایی را می‌سنجد."))
    a(dict(type="photo", image="f04-mesure-tewl.jpg", title="سد پوستی اندازه‌گیری می‌شود، فرض نمی‌شود",
           caption="تحمل خوب روی پوست سالم، تضمینی برای پوست آسیب‌دیده نیست.",
           notes="به بخش جمعیت‌های حساس وصل کنید: کودکان، پوست آسیب‌دیده، بارداری."))
    a(dict(type="bullets", title="هیدرولیزات و پپتیدها: ارزیابی ویژه",
           bullets=["یک هیدرولیزات ممکن است قطعات پروتئینی آلرژی‌زا داشته باشد",
                    "مثال شناخته‌شده: گندم، که در برخی افراد حساسیت ایجاد می‌کند",
                    "بررسی: منشأ، فرایند هیدرولیز، نمایهٔ پپتیدها، سابقهٔ آلرژی",
                    "وجود هیدرولیزات به معنی خطر نیست، اما ارزیابی می‌خواهد"],
           size=17, notes="یادآوری بخش ۰۲: یک پپتید تعریف‌شده و یک هیدرولیزات یک‌جور اداره نمی‌شوند."))
    a(dict(type="bullets", title="میکروبیولوژی: آزمون روی محصول نهایی",
           bullets=["آزمون آلودگی (challenge test) بقای میکروارگانیسم‌های تلقیح‌شده را پایش می‌کند",
                    "استاندارد مرجع: ISO 11930:2019",
                    "روی محصول در بسته‌بندی خودش انجام می‌شود، نه روی نمونهٔ پایه",
                    "نتیجهٔ موفق به فرمول یا بسته‌بندی دیگر قابل انتقال نیست"],
           size=17, note="بسته‌بندی هم مؤثر است: ظرف باز خطری دارد که پمپ ندارد."))
    a(dict(type="section", num="۰۳", title="ادعاها", subtitle="آنچه مصرف‌کنندهٔ متوسط می‌فهمد", notes=""))
    a(dict(type="bullets", title="ادعا یک پیام است، نه یک شعار",
           bullets=["هر پیام آشکار یا ضمنی که ویژگی یا اثری را به محصول نسبت دهد",
                    "«آبرسان»، «بدون عطر»، «آزموده» ادعا هستند",
                    "تصویر موی درخشان یا نشان برگ هم ادعا هستند",
                    "پرسش: مصرف‌کنندهٔ متوسط چه می‌فهمد، نه تیم چه می‌خواسته بگوید"],
           size=17, note="مقررات (EU) ۶۵۵/۲۰۱۳: مصرف‌کنندهٔ متوسط، نسبتاً آگاه و محتاط."))
    a(dict(type="table", title="شش معیار مشترک (۶۵۵/۲۰۱۳)",
           headers=["معیار", "پرسش", "نمونهٔ شکننده"],
           rows=[["انطباق قانونی", "تأیید یا مزیت حداقلی القا می‌شود؟", "«مطابق با مقررات» به‌عنوان امتیاز"],
                 ["درستی", "ماده واقعاً هست؟ با چه دوزی؟", "«غنی از پپتید» بدون دوز"],
                 ["شاهد", "چه عنصر قابل بررسی؟", "«کاهش شکستگی» بدون اندازه‌گیری"],
                 ["صداقت", "عملکرد از شاهد فراتر است؟", "«نتیجهٔ تضمین‌شده»"],
                 ["انصاف", "سردرگمی ایجاد می‌شود؟", "نامی نزدیک به محصول دارویی"],
                 ["تصمیم آگاهانه", "شرایط اثر روشن است؟", "«اثر در یک شب» بدون شرط"]],
           size=12, notes="شش معیار وزن برابر دارند. یک شکاف کافی است تا ادعا قابل اعتراض شود."))
    a(dict(type="bullets", title="سطح شاهد با قدرت ادعا متناسب است",
           bullets=["«بوی ملایم» شاهد کمتری نسبت به «پوست را در مدت کوتاه روشن می‌کند» می‌خواهد",
                    "ادعای محافظت، شاهد محکم‌تری از آزمون ادراکی لازم دارد",
                    "هیپربول آشکار («موی رؤیایی») نیاز به شاهد ندارد",
                    "«کاهش شکستگی به نصف» هیپربول نیست: اندازه‌گیری می‌شود"],
           size=17, notes="از گروه بخواهید چهار جملهٔ بازار را بر اساس سطح شاهد لازم مرتب کنند."))
    a(dict(type="table", title="شواهد بر حسب ادعا",
           headers=["ادعا", "شاهد مناسب", "شاهد ناکافی"],
           rows=[["«آبرسان»", "کورنومتری روی پانل، چند زمان", "یک نمونه در t = 0"],
                 ["«باز کردن گره»", "نیروی شانه روی تارها، تکرار", "احساس یک نفر"],
                 ["«درخشندگی»", "اندازه‌گیری و داوران آموزش‌دیده", "عکس دستکاری‌شده"],
                 ["«بدون عطر»", "برگهٔ فرمول، بررسی مواد", "نبود بوی درک‌شده"],
                 ["«آزمون‌شده زیر کنترل پوستی»", "مطالعهٔ پانل زیر کنترل", "آزمون غیررسمی روی همکار"]],
           size=13, notes="عکس قبل و بعد همان شرایط اندازه‌گیری را لازم دارد: نور، قاب، مدل مو، زمان، فرد."))
    a(dict(type="table", title="واژه‌های پرخطر و شاهد مورد انتظار",
           headers=["واژه", "وعده", "شاهد"],
           rows=[["هیپوآلرژنیک", "کاهش خطر آلرژی", "ارزیابی ایمنی، توجیه واژه"],
                 ["طبیعی، ارگانیک", "منشأ و غلظت", "برگهٔ منشأ، درصدها"],
                 ["بدون X", "نبود ماده X", "تحلیل، ردیابی، فهرست مواد"],
                 ["آزمون‌شده", "یک آزمون واقعی", "پروتکل، نتیجه، مسئول"],
                 ["ثابت‌شده بالینی", "مطالعهٔ بالینی", "پروتکل، داوطلبان، آمار"],
                 ["تضمین‌شده", "نتیجهٔ قطعی", "معمولاً ممکن نیست: پرهیز"]],
           size=13, notes="«بدون سولفات» باید مشخص کند کدام سولفات."))
    a(dict(type="table", title="مورد ماسک P1: تجزیهٔ یک ادعا",
           headers=["وعده", "شاهد لازم", "وضعیت"],
           rows=[["باز شدن گره", "نیروی شانه روی تارها، با شاهد", "اثبات‌شده (بخش ۰۶)"],
                 ["کاهش شکستگی", "اندازه‌گیری تکراری، محصول نهایی", "باید تولید شود"],
                 ["ترمیم الیاف", "تغییر اندازه‌گیری‌شده و پایدار", "باید تولید شود، ادعای قوی"]],
           size=14, notes="یک اندازه‌گیری باز شدن گره دربارهٔ ترمیم چیزی نمی‌گوید."))
    a(dict(type="quote", title="نسخهٔ قابل دفاع",
           text="«باز کردن گرهٔ مو را در حالت خیس تسهیل می‌کند (کاهش نیروی شانه روی تارها، در برابر شاهد بدون پروتئین).»",
           notes="کاهش شکستگی و ترمیم تا تولید شاهد حذف می‌شوند. نسخه کوتاه‌تر و قابل دفاع است."))
    a(dict(type="bullets", title="زمان و کاربرد: ادعا باید از اندازه‌گیری پیروی کند",
           bullets=["«در ۳ دقیقه»: اثر پس از ۳ دقیقه ماندن، محصول شسته‌شده",
                    "«اثر پایدار»: اثر پس از N بار شستن",
                    "«در یک شب»: اثر پس از کاربرد شبانه",
                    "اثر تجمعی: اندازه‌گیری در هر چرخه، روی همان تارها، با تحلیل روند"],
           size=16, note="بخش ۰۶: ماندگاری ۵۱٪ پس از ده چرخه، روی داده‌های آموزشی."))
    a(dict(type="section", num="۰۴", title="پایش، برچسب، پرونده", subtitle="وقتی محصول حرف می‌زند، وقتی روی بسته می‌نشیند", notes=""))
    a(dict(type="table", title="چهار مرحلهٔ یک گزارش",
           headers=["مرحله", "اقدام", "شاهد"],
           rows=[["دریافت", "ثبت محصول، لات، تاریخ، علائم", "برگهٔ گزارش"],
                 ["تشخیص صلاحیت", "اثر ناخواسته، جدی یا نارضایتی", "برگهٔ تأییدشده"],
                 ["تحلیل", "بررسی لات، نگهداری نمونه‌ها", "گزارش تحلیل، شاهدها"],
                 ["تصمیم", "به‌روزرسانی، بازخوانی، اعلام", "صورت‌جلسه، اعلان"]],
           size=14, notes="بدون شمارهٔ لات، گزارش قابل تحلیل نیست. ماده ۲۳: در نسخهٔ تلفیقی تأیید شود."))
    a(dict(type="bullets", title="یک گزارش مفید بدون تماس دوباره خوانده می‌شود",
           bullets=["محصول دقیق، نسخه، شمارهٔ لات روی بسته",
                    "تاریخ باز کردن، مدت استفاده، ناحیه و تکرار",
                    "شرح علامت، مدت آن، روند پس از قطع استفاده",
                    "سابقهٔ داوطلبانه؛ عکس فقط با رعایت حریم خصوصی"],
           size=16, note="اطلاعات ناموجود به معنی نتیجهٔ منفی نیست: به‌عنوان ناشناخته ثبت شود."))
    a(dict(type="table", title="برچسب: کنترل پیش از چاپ",
           headers=["عنصر", "منبع حقیقت", "بررسی"],
           rows=[["فهرست INCI", "فرمول و مشخصات", "مقایسهٔ سطر به سطر"],
                 ["غلظت‌ها", "فرمول کمی", "سازگاری با پرونده"],
                 ["شمارهٔ لات", "برگهٔ لات", "قالب و محل"],
                 ["مدت پس از باز کردن", "مطالعهٔ پایداری", "مطابقت با مطالعه"],
                 ["ادعاها", "پروندهٔ ادعا", "یک سطر برای هر ادعا"]],
           size=14, notes="قاعدهٔ ساده: هر جمله روی بسته‌بندی باید یک سطر در پرونده داشته باشد."))
    a(dict(type="table", title="پروندهٔ ادعا: یک برگه برای هر جمله",
           headers=["فیلد", "نمونه"],
           rows=[["جملهٔ دقیق", "«باز کردن گرهٔ مو را در حالت خیس تسهیل می‌کند»"],
                 ["محصول و نسخه", "ماسک P1، نسخهٔ ۲"],
                 ["شرایط", "ماندن ۳ دقیقه در ۳۸ °C، شستن ۳۰ ثانیه"],
                 ["شاهد", "نیروی شانه روی تارها، شاهد P0"],
                 ["محدودیت‌ها", "برای موی خشک و شستن‌های مکرر اثبات نشده"],
                 ["تأییدکننده", "مسئول امور قانونی"]],
           size=14, notes="متن را فردی بازبینی کند که آن را ننوشته است."))
    a(dict(type="bullets", title="پنج خطای رایج",
           bullets=["۱. ادعا پیش از شاهد می‌آید",
                    "۲. شاهد یک ماده، ادعای محصول نهایی",
                    "۳. «بدون» بررسی نشده",
                    "۴. برچسب با فرمول تغییرکرده همخوان نیست",
                    "۵. شکایت بدون شمارهٔ لات"],
           size=17, note="هر خطا تشخیص سریع دارد که در متن بخش ۰۸ آمده است."))
    a(dict(type="end", title="سه جمله برای یادداشت",
           bullets=["«آنچه می‌گوییم باید درست، قابل فهم و اثبات‌شده باشد.»",
                    "«یک اندازه‌گیری فقط همان را ثابت می‌کند که می‌سنجد، در شرایط خودش.»",
                    "«جملهٔ بدون سطر در پرونده، قابل انتشار نیست.»"]))
    return S


def build(lang, formation, footer, slides, rtl):
    d = {"formation": formation, "footer": footer, "assets": ASSETS,
         "assets_photos": PHOTOS, "slides": slides}
    for s in d["slides"]:
        s.setdefault("notes", "")
    if rtl:
        d["rtl"] = True
    return d


if __name__ == "__main__":
    fr = build("FR", "Formation 07 — Protéines, peptides, hydrolysats et soin de la peau et du cheveu",
               "Formation 07 · Partie 08 · Sécurité et allégations", deck_fr(), False)
    fa = build("FA", "آموزش ۰۷ — پروتئین‌ها، پپتیدها، هیدرولیزات‌ها و مراقبت از پوست و مو",
               "آموزش ۰۷ · بخش ۰۸ · امنیت و ادعاها", deck_fa(), True)
    for name, d in [("F07-Partie-08-deck.json", fr), ("F07-Partie-08-deck-FA.json", fa)]:
        with open(os.path.join(BASE, name), "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=1)
        print(name, len(d["slides"]), "diapos")
