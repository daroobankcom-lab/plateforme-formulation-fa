#!/usr/bin/env python3
"""Génère les decks FR et FA de la Formation 07, partie 06 (masque capillaire protéiné)."""
import json, os
BASE = "/home/user/plateforme-formulation-fa/livraisons-scripts-docx/_pilotage/sources/Formation-07"
ASSETS = "/home/user/plateforme-formulation-fa/livraisons-scripts-docx/presentations/assets/figures"
PHOTOS = "/home/user/plateforme-formulation-fa/livraisons-scripts-docx/presentations/assets/photos"

def deck(lang):
    fr = lang == "FR"
    if fr:
        formation = "Formation 07 — Protéines, peptides, hydrolysats et soin de la peau et du cheveu"
        footer = "Formation 07 · Partie 06 · Masque capillaire protéiné : tests et mèches"
    else:
        formation = "آموزش ۰۷ — پروتئین‌ها، پپتیدها، هیدرولیزات‌ها و مراقبت از پوست و مو"
        footer = "آموزش ۰۷ · بخش ۰۶ · ماسک مو پروتئینی: آزمون‌ها و تار مو"
    S = []
    def add(**k): S.append(k)
    if fr:
        add(type="cover", title="Un masque se juge au peigne, pas à l'étiquette",
            subtitle="Émulsion cationique, protéine, mèches, dépôt et tenue",
            meta="Partie 06 / 08 · 1 h 22,5 · Un témoin, deux variantes, dix cycles de lavage",
            notes="Annoncer la promesse : à la fin, chacun sait monter un plan d'essai sur mèches avec témoin.")
        add(type="photo", image="f02-texture-serum.jpg", title="Une texture se mesure, elle ne se décrit pas",
            caption="Le toucher, la brillance et le démêlage ont chacun leur protocole.",
            notes="Demander ce que le groupe entend par « doux » et comment il le mesurerait.")
        add(type="section", num="01", title="Un masque, trois fonctions",
            subtitle="Démêler, sensibiliser, déposer : trois objets de mesure", notes="")
        add(type="figure", title="Trois fonctions, trois familles de mesures",
            caption="Chaque colonne a son témoin : sans lui, l'effet de la protéine se confond avec celui de la base.",
            image="f07p6-trois-fonctions.png", notes="")
        add(type="bullets", title="Le profil cible en six critères",
            bullets=["Force de peigne mouillée réduite d'au moins 60 %",
                     "Toucher sec à 7 sur 10 ou plus, jury entraîné",
                     "Brillance en hausse de 10 % ou plus, sans effet gras",
                     "Dépôt d'au moins 5 µg de protéine par mèche",
                     "Aucun résidu gras au rinçage de 30 s à 38 °C",
                     "Émulsion stable douze semaines à 40 °C"],
            size=16, note="Valeurs de travail : elles structurent le plan d'essai, elles ne sont pas une norme.")
        add(type="section", num="02", title="Architecture de l'émulsion",
            subtitle="Une crème qui porte un agent cationique, un film gras et une protéine", notes="")
        add(type="figure", title="Une recette pédagogique à 100 g",
            caption="Eau ajustée à 80,40 % ; béhentrimonium à 4 % de produit, soit 2 % de matière active.",
            image="f07p6-composition.png", notes="Faire recalculer le béhentrimonium : 4 × 0,50 = 2 %.")
        add(type="table", title="Quatre pièges d'architecture",
            headers=["Piège", "Symptôme", "Cause", "Correction"],
            rows=[["Choc thermique", "grains", "alcool gras cristallisé", "phases A et B à la même température"],
                  ["Protéine chauffée", "perte d'effet", "dénaturation", "ajout en phase C à 40 °C"],
                  ["Acide trop tôt", "séparation", "coalescence", "pH réglé après émulsion"],
                  ["Trop de corps gras", "masque lourd", "film épais", "réduire B, vérifier au toucher"]],
            size=12, notes="")
        add(type="figure", title="Chauffer, émulsionner, refroidir, puis protéger",
            caption="La protéine n'entre jamais dans la phase chaude : elle attend 40 °C.",
            image="f07p6-profil-procede.png", notes="")
        add(type="section", num="03", title="Agent cationique et protéine",
            subtitle="Chaîne, contre-ion, point isoélectrique", notes="")
        add(type="table", title="Agents cationiques : chaîne et contre-ion",
            headers=["Agent", "Chaîne", "Rang de réduction de force de peigne", "Point d'attention"],
            rows=[["BTMC (C22)", "longue", "1 (la plus forte)", "chlorure de béhentrimonium"],
                  ["BTMS (C22)", "longue", "2", "méthosulfate"],
                  ["CTAC (C16)", "courte", "3", "chaîne plus courte"],
                  ["STAC (C18)", "moyenne", "4 (la plus faible)", "stéaryl, chaîne moyenne"]],
            size=12, notes="Source : Tham et al. 2026, DOI 10.1111/ics.70038, sur mèches.")
        add(type="bullets", title="Le piège : hydrolysat anionique et quaternaire",
            bullets=["Au-dessus de son point isoélectrique, l'hydrolysat est anionique",
                     "Il forme alors un complexe électrostatique avec le quaternaire",
                     "Le complexe peut précipiter ou ne plus se fixer sur la fibre",
                     "Le point isoélectrique de la kératine capillaire est voisin de 3,7",
                     "Un pH de 4,0 limite le risque ; un pH de 5,6 le rend réel"],
            size=16, note="Le pH n'est pas un détail : il décide de la charge de la protéine.")
        add(type="table", title="Trois types de protéine dans le masque",
            headers=["Type", "Exemple", "Taille typique", "Risque"],
            rows=[["Hydrolysat", "blé, soie, soja", "centaines à milliers de daltons", "allergène potentiel (blé)"],
                  ["Peptide défini", "séquence de synthèse", "3 à 20 acides aminés", "coût de la matière"],
                  ["Acide aminé", "proline, sérine", "faible", "peu de dépôt"]],
            size=12, notes="Les acides aminés libres se rincent : ils humectent, ils ne déposent pas.")
        add(type="section", num="04", title="Calculs et formules",
            subtitle="Matière active, trois formules, un seul changement", notes="")
        add(type="table", title="Conversion de dose : de la cible à la balance",
            headers=["Matière", "Titre", "Dose visée", "Masse à peser"],
            rows=[["Béhentrimonium", "50 %", "2,00 %", "4,00 %"],
                  ["Béhentrimonium", "45 %", "2,00 %", "4,44 %"],
                  ["Hydrolysat de blé", "25 % MS", "1,00 % MS", "4,00 %"],
                  ["Panthénol", "100 %", "0,50 %", "0,50 %"]],
            size=12, notes="Formule : masse à peser = dose visée ÷ titre.")
        add(type="table", title="Trois formules, une seule variable",
            headers=["Ingrédient", "P0 témoin", "P1 blé 1 %", "P2 kératine 1 %"],
            rows=[["Béhentrimonium (50 %)", "40 g", "40 g", "40 g"],
                  ["Hydrolysat de blé (25 % MS)", "—", "40 g", "—"],
                  ["Hydrolysat de kératine (25 % MS)", "—", "—", "40 g"],
                  ["Eau déminéralisée", "844 g", "804 g", "804 g"],
                  ["pH cible", "4,0 ± 0,2", "4,0 ± 0,2", "4,0 ± 0,2"]],
            size=12, notes="Lot de 1 000 g. Tout le reste est identique : la protéine est la seule variable.")
        add(type="bullets", title="Dose d'usage : le ratio sur la mèche",
            bullets=["Mèche de 2 g : 1 g de produit donne un ratio de 50 %",
                     "Un masque réel de 20 g sur 60 g de cheveux donne 1 pour 3",
                     "Pour approcher l'usage : 0,3 g par mèche, soit 15 %",
                     "Le protocole retient 1 g pour un signal lisible",
                     "Le ratio d'application est écrit dans chaque compte rendu"],
            size=16, note="Un signal plus fort n'est pas une meilleure conduite d'essai.")
        add(type="figure", title="Un gramme sur 2 g de mèche : 50 %",
            caption="Protéine appliquée pour P1 à 1 % : 10 mg par gramme de produit.",
            image="f07p6-dose-tresse.png", notes="")
        add(type="section", num="05", title="Mèches et protocole de peignage",
            subtitle="Standardiser le cheveu, puis mesurer la force avant et après", notes="")
        add(type="bullets", title="Trois types de mèches, un conditionnement",
            bullets=["Vierge brun foncé : reproductible, sensibilité faible",
                     "Décolorée : sensible à l'effet conditionneur",
                     "Endommagée et répétée : proche de l'usage, plus lente à préparer",
                     "Lavage au shampooing de référence, séchage, puis 24 h à 20–23 °C et 50 % HR",
                     "Une mèche ne sert pas à deux produits sans lavage complet"],
            size=15, note="La mémoire de la mèche fausse le résultat suivant.")
        add(type="figure", title="R = (F0 − F1) ÷ F0 × 100, mèche par mèche",
            caption="Valeurs de démonstration : le témoin réduit d'environ 23 %, la protéine d'environ 59 %.",
            image="f07p6-peignage.png", notes="Exemple pédagogique, non une mesure.")
        add(type="bullets", title="Ce que le peignage ne dit pas",
            bullets=["Il mesure le démêlage immédiat, sur mèches mouillées",
                     "Il ne mesure ni le démêlage à sec, ni le toucher",
                     "Il ne valide pas la tenue après plusieurs lavages",
                     "Il classe des formules et décide de l'étape suivante",
                     "Un peigne usé ou un essorage variable fausse la force"],
            size=16, note="Une allégation de démêlage à sec exige un autre protocole.")
        add(type="section", num="06", title="Dépôt, toucher, tenue",
            subtitle="Trois méthodes de dosage, un jury, dix cycles", notes="")
        add(type="table", title="Trois méthodes pour le dépôt de protéine",
            headers=["Méthode", "Principe", "Sensibilité", "Limite"],
            rows=[["Bradford ou BCA", "colorant lié aux protéines", "bonne", "dépend de la composition"],
                  ["Azote (Kjeldahl, combustion)", "azote × 6,25", "moyenne", "compte l'azote non protéique"],
                  ["Acides aminés", "hydrolyse puis analyse", "très bonne", "coût et délai"]],
            size=12, notes="Toujours soustraire le bruit de fond : une mèche non traitée libère elle aussi de la matière.")
        add(type="figure", title="Tenue sur dix lavages (données pédagogiques)",
            caption="Rétention = valeur au cycle 10 ÷ valeur au cycle 1 : 30 ÷ 59 ≈ 51 %.",
            image="f07p6-tenue.png", notes="Ne pas parler de durabilité sans fréquence d'usage ni shampooing fixé.")
        add(type="figure", title="Lecture comparée au témoin (données pédagogiques)",
            caption="Trois panneaux séparés : réduction, brillance et toucher, chacun avec son témoin P0.",
            image="f07p6-resultats.png", notes="Rappeler qu'un tableau sans témoin, sans unité et sans shampooing ne se lit pas.")
        add(type="bullets", title="Significativité, taille d'effet, pertinence",
            bullets=["Plan apparié : chaque mèche sert de témoin pour elle-même",
                     "Huit mèches par formule : un écart de 15 points est en général détectable",
                     "Rapporter la taille d'effet et son intervalle de confiance à 95 %",
                     "Un écart de 2 points, p < 0,05 sur vingt mèches, reste sans importance",
                     "Comparer toujours au témoin et au produit de référence"],
            size=15, note="Calcul de puissance à confirmer avec la variabilité du laboratoire.")
        add(type="bullets", title="Trois cas d'école",
            bullets=["Cas 1 : pH 5,4, nouveau complexe, dépôt à 3 µg/g : corriger le pH, retester",
                     "Cas 2 : 65 % au premier lavage, 25 % au dixième : film trop superficiel",
                     "Cas 3 : 8 % d'alcool gras, jury à 3 sur 10 pour la lourdeur : réduire la phase grasse"],
            size=16, note="Chaque cas se termine par une correction chiffrée à refaire.")
        add(type="bullets", title="Le lot de 1 kg, pesé une fois, vérifié deux fois",
            bullets=["Glycérine 30 g, béhentrimonium à 50 % 40 g, cétylstéarylique 40 g",
                     "Jojoba 10 g, monostéarate de glycéryle 10 g, panthénol 5 g",
                     "Hydrolysat de blé à 25 % 40 g, conservateur 9 g, parfum 2 g",
                     "Acide citrique 10 % 10 g, eau déminéralisée 804 g : total 1 000 g",
                     "À 5 kg : chaque masse est multipliée par cinq, l'eau par cinq aussi"],
            size=16, note="Vérification : la somme doit égaler la masse visée à 0,1 g près.")
        add(type="end", title="Trois phrases pour le compte rendu",
            bullets=["« Voici le témoin, la dose en matière active et le ratio sur mèche. »",
                     "« Voici la réduction de force de peigne, avec son intervalle et sa taille d'effet. »",
                     "« Voici ce que cet essai ne permet pas d'affirmer. »"])
    else:
        add(type="cover", title="ماسک را با شانه می‌سنجند، نه با برچسب",
            subtitle="امولسیون کاتیونی، پروتئین، تار مو، نشست و ماندگاری",
            meta="بخش ۰۶ از ۰۸ · ۱ ساعت و ۲۲٫۵ دقیقه · یک شاهد، دو نوع پروتئینی، ده چرخهٔ شست‌وشو",
            notes="وعده را اعلام کنید: در پایان، هر شرکت‌کننده می‌تواند یک طرح آزمون روی تار با شاهد بسازد.")
        add(type="photo", image="f02-texture-serum.jpg", title="بافت را باید اندازه گرفت، فقط توصیف نکرد",
            caption="لمس، درخشندگی و شانه‌خوری هرکدام پروتکل مخصوص خود را دارند.",
            notes="بپرسید گروه از «نرم» چه می‌فهمد و چگونه آن را اندازه می‌گیرد.")
        add(type="section", num="۰۱", title="یک ماسک، سه کارکرد",
            subtitle="شانه‌خوری، حس، نشست: سه موضوع اندازه‌گیری", notes="")
        add(type="figure", title="سه کارکرد، سه خانوادهٔ سنجش",
            caption="هر ستون شاهد خودش را دارد؛ بدون شاهد، اثر پایه و اثر پروتئین با هم خلط می‌شوند.",
            image="f07p6-trois-fonctions.png", notes="")
        add(type="bullets", title="نمایهٔ هدف در شش معیار",
            bullets=["کاهش نیروی شانه‌خوری موی خیس دست‌کم ۶۰ درصد",
                     "امتیاز لمس خشک ۷ از ۱۰ یا بیشتر، با هیئت داوران آموزش‌دیده",
                     "افزایش درخشندگی ۱۰ درصد یا بیشتر، بدون اثر چرب",
                     "نشست دست‌کم ۵ میکروگرم پروتئین در هر تار",
                     "نبود بقایای چرب پس از آبکشی ۳۰ ثانیه‌ای در ۳۸ درجه",
                     "امولسیون دوازده هفته در ۴۰ درجه پایدار"],
            size=16, note="مقادیر کاری‌اند تا طرح آزمون را بسازند؛ استاندارد نیستند.")
        add(type="section", num="۰۲", title="معماری امولسیون",
            subtitle="کرمی که عامل کاتیونی، لایهٔ چرب و یک پروتئین را حمل می‌کند", notes="")
        add(type="figure", title="یک دستور آموزشی برای ۱۰۰ گرم",
            caption="آب ۸۰٫۴۰ درصد؛ بِهِنترایمونیوم ۴ درصد محصول، یعنی ۲ درصد مادهٔ مؤثر.",
            image="f07p6-composition.png", notes="از شرکت‌کنندگان بخواهید ۴ × ۰٫۵۰ را حساب کنند.")
        add(type="table", title="چهار دام معماری",
            headers=["دام", "نشانه", "علت", "اصلاح"],
            rows=[["شوک حرارتی", "دانه", "الکل چرب متبلور", "دمای برابر فازهای A و B"],
                  ["پروتئین گرم‌شده", "کاهش اثر", "واسرشتگی", "افزودن در فاز C، ۴۰ درجه"],
                  ["اسید زودهنگام", "جدایی", "ادغام قطره‌ها", "تنظیم pH پس از امولسیون"],
                  ["چربی زیاد", "ماسک سنگین", "فیلم ضخیم", "کاهش فاز B و آزمون لمس"]],
            size=12, notes="")
        add(type="figure", title="گرم‌کردن، امولسیون، خنک‌کردن، سپس پروتئین",
            caption="پروتئین هرگز وارد فاز گرم نمی‌شود؛ منتظر ۴۰ درجه می‌ماند.",
            image="f07p6-profil-procede.png", notes="")
        add(type="section", num="۰۳", title="عامل کاتیونی و پروتئین",
            subtitle="طول زنجیره، یون مخالف و نقطهٔ ایزوالکتریک", notes="")
        add(type="table", title="عامل‌های کاتیونی: زنجیره و یون مخالف",
            headers=["عامل", "زنجیره", "رتبهٔ کاهش نیروی شانه", "نکتهٔ توجه"],
            rows=[["BTMC (C22)", "بلند", "۱ (بیشترین)", "کلرید بِهِنترایمونیوم"],
                  ["BTMS (C22)", "بلند", "۲", "متوسولفات"],
                  ["CTAC (C16)", "کوتاه", "۳", "زنجیرهٔ کوتاه‌تر"],
                  ["STAC (C18)", "متوسط", "۴ (کمترین)", "زنجیرهٔ استئاریل"]],
            size=12, notes="منبع: Tham و همکاران، ۲۰۲۶، DOI 10.1111/ics.70038، روی تار.")
        add(type="bullets", title="دام: هیدرولیزات آنیونی و کواترنری",
            bullets=["بالاتر از نقطهٔ ایزوالکتریک، هیدرولیزات آنیونی است",
                     "در این حالت با کواترنری کاتیونی کمپلکس می‌سازد",
                     "کمپلکس ممکن است رسوب کند یا نشستن را از دست بدهد",
                     "نقطهٔ ایزوالکتریک کراتین مو حدود ۳٫۷ است",
                     "در pH ۴٫۰ خطر کم است؛ در pH ۵٫۶ واقعی می‌شود"],
            size=16, note="pH متغیر ساخت است، نه جزئیات فرمول.")
        add(type="table", title="سه نوع پروتئین در ماسک",
            headers=["نوع", "نمونه", "اندازهٔ معمول", "خطر"],
            rows=[["هیدرولیزات", "گندم، ابریشم، سویا", "صدها تا هزاران دالتون", "آلرژن احتمالی (گندم)"],
                  ["پپتید معین", "توالی سنتزی", "۳ تا ۲۰ آمینواسید", "هزینهٔ ماده‌اولیه"],
                  ["آمینواسید", "پرولین، سرین", "کم", "نشست کم"]],
            size=12, notes="آمینواسیدهای آزاد می‌شویند؛ مرطوب‌کننده‌اند، فیلم نمی‌سازند.")
        add(type="section", num="۰۴", title="محاسبه‌ها و فرمول‌ها",
            subtitle="ماده مؤثر، سه فرمول، یک متغیر", notes="")
        add(type="table", title="تبدیل دوز: از هدف تا ترازو",
            headers=["ماده", "عیار", "دوز هدف", "جرم وزن‌شده"],
            rows=[["بِهِنترایمونیوم", "۵۰ درصد", "۲٫۰۰ درصد", "۴٫۰۰ درصد"],
                  ["بِهِنترایمونیوم", "۴۵ درصد", "۲٫۰۰ درصد", "۴٫۴۴ درصد"],
                  ["هیدرولیزات گندم", "۲۵ درصد ماده خشک", "۱٫۰۰ درصد ماده خشک", "۴٫۰۰ درصد"],
                  ["پانتنول", "۱۰۰ درصد", "۰٫۵۰ درصد", "۰٫۵۰ درصد"]],
            size=12, notes="فرمول: جرم وزن‌شده = دوز هدف ÷ عیار.")
        add(type="table", title="سه فرمول، یک متغیر",
            headers=["ماده", "P0 شاهد", "P1 گندم ۱٪", "P2 کراتین ۱٪"],
            rows=[["بِهِنترایمونیوم (۵۰ درصد)", "۴۰ گرم", "۴۰ گرم", "۴۰ گرم"],
                  ["هیدرولیزات گندم", "—", "۴۰ گرم", "—"],
                  ["هیدرولیزات کراتین", "—", "—", "۴۰ گرم"],
                  ["آب بدون یون", "۸۴۴ گرم", "۸۰۴ گرم", "۸۰۴ گرم"],
                  ["pH هدف", "۴٫۰ ± ۰٫۲", "۴٫۰ ± ۰٫۲", "۴٫۰ ± ۰٫۲"]],
            size=12, notes="دستهٔ ۱٬۰۰۰ گرمی. فقط پروتئین تغییر می‌کند.")
        add(type="bullets", title="دوز مصرف: نسبت روی تار",
            bullets=["تار ۲ گرمی با ۱ گرم محصول، نسبت ۵۰ درصد می‌دهد",
                     "ماسک ۲۰ گرمی روی ۶۰ گرم مو، نسبت ۱ به ۳",
                     "برای نزدیک‌شدن به مصرف: ۰٫۳ گرم، یعنی ۱۵ درصد",
                     "پروتکل ۱ گرم را برای سیگنال خوانا نگه می‌دارد",
                     "نسبت اعمال در هر گزارش ثبت می‌شود"],
            size=16, note="سیگنال بیشتر، الزاماً آزمون بهتر نیست.")
        add(type="figure", title="یک گرم روی تار ۲ گرمی: ۵۰ درصد",
            caption="پروتئین اعمال‌شده برای P1 با ۱ درصد: ۱۰ میلی‌گرم به ازای هر گرم محصول.",
            image="f07p6-dose-tresse.png", notes="")
        add(type="section", num="۰۵", title="تار مو و پروتکل شانه‌خوری",
            subtitle="استاندارد کردن مو، سپس اندازه‌گیری نیرو پیش و پس از تیمار", notes="")
        add(type="bullets", title="سه نوع تار، یک آماده‌سازی",
            bullets=["باکرهٔ قهوه‌ای تیره: تکرارپذیر، حساسیت کم",
                     "رنگ‌زدایی‌شده: حساس به اثر کاندیشنر",
                     "آسیب‌دیدهٔ تکرارشونده: نزدیک به مصرف، آماده‌سازی کند",
                     "شست‌وشو با شامپوی مرجع، سپس ۲۴ ساعت در ۲۰ تا ۲۳ درجه و ۵۰ درصد رطوبت",
                     "هر تار فقط برای یک محصول، مگر پس از شست‌وشوی کامل"],
            size=15, note="تار حافظه‌دار نتیجهٔ بعدی را تحریف می‌کند.")
        add(type="figure", title="R = (F0 − F1) ÷ F0 × ۱۰۰، تار به تار",
            caption="مقادیر نمایشی: شاهد حدود ۲۳ درصد، پروتئین حدود ۵۹ درصد.",
            image="f07p6-peignage.png", notes="مثال آموزشی، نه اندازه‌گیری.")
        add(type="bullets", title="آنچه شانه‌خوری نمی‌گوید",
            bullets=["فقط شانه‌خوری فوری پس از آبکشی روی موی خیس را می‌سنجد",
                     "شانه‌خوری روی موی خشک و حس لمس را نمی‌سنجد",
                     "ماندگاری پس از چند شست‌وشو را تأیید نمی‌کند",
                     "فرمول‌ها را رتبه‌بندی می‌کند و مرحلهٔ بعد را تعیین می‌کند",
                     "شانهٔ فرسوده یا آبکشی متغیر نیرو را بی‌کنترل تغییر می‌دهد"],
            size=16, note="ادعای «شانه‌خوری آسان هنگام خشک‌شدن» به این آزمون بسنده نیست.")
        add(type="section", num="۰۶", title="نشست، لمس، ماندگاری",
            subtitle="سه روش سنجش، یک هیئت داوران، ده چرخه", notes="")
        add(type="table", title="سه روش سنجش نشست",
            headers=["روش", "اصل", "حساسیت", "محدودیت"],
            rows=[["برادفورد یا BCA", "رنگ متصل به پروتئین", "خوب", "وابسته به ترکیب"],
                  ["نیتروژن (کجلدال، احتراق)", "نیتروژن × ۶٫۲۵", "متوسط", "نیتروژن غیرپروتئینی"],
                  ["آمینواسیدها", "هیدرولیز و تحلیل", "بسیار خوب", "هزینه و زمان"]],
            size=12, notes="همیشه پس‌زمینهٔ مو را کم کنید.")
        add(type="figure", title="ماندگاری در ده شست‌وشو (داده‌های آموزشی)",
            caption="نسبت ماندگاری = مقدار چرخهٔ ده ÷ مقدار چرخهٔ یک: ۳۰ ÷ ۵۹ ≈ ۵۱ درصد.",
            image="f07p6-tenue.png", notes="ماندگاری را همیشه با تعداد دفعات مصرف بخوانید.")
        add(type="figure", title="خواندن نتایج نسبت به شاهد (داده‌های آموزشی)",
            caption="سه پنل جدا: کاهش نیرو، درخشندگی و لمس؛ هرکدام با شاهد P0.",
            image="f07p6-resultats.png", notes="جدول بدون شاهد، بدون واحد و بدون شامپوی ثابت خوانده نمی‌شود.")
        add(type="bullets", title="معنادار، اندازهٔ اثر، اهمیت",
            bullets=["طرح جفت‌شده: هر تار شاهد خودش است",
                     "هشت تار برای هر فرمول: اختلاف ۱۵ واحدی معمولاً تشخیص داده می‌شود",
                     "اندازهٔ اثر و بازهٔ اطمینان ۹۵ درصد گزارش شوند",
                     "اختلاف ۲ درصدی با p کمتر از ۰٫۰۵ روی بیست تار، بی‌اهمیت است",
                     "همیشه با شاهد و محصول مرجع مقایسه کنید"],
            size=15, note="محاسبهٔ توان آماری را با تغییرپذیری آزمایشگاه تأیید کنید.")
        add(type="bullets", title="سه مورد آموزشی",
            bullets=["مورد ۱: pH ۵٫۴، کمپلکس، نشست ۳ µg/g: pH را به ۴٫۰ برسانید و دوباره بسنجید",
                     "مورد ۲: ۶۵ درصد در لاوی اول، ۲۵ درصد در لاوی دهم: فیلم سطحی است",
                     "مورد ۳: ۸ درصد الکل چرب و لمس ۳ از ۱۰: فاز چرب را کم کنید"],
            size=16, note="هر مورد با یک اصلاح عددی که باید دوباره اجرا شود، پایان می‌یابد.")
        add(type="bullets", title="دستهٔ ۱ کیلوگرمی: وزن‌کشی یک‌بار، بررسی دوبار",
            bullets=["گلیسرین ۳۰ گرم، بِهِنترایمونیوم ۵۰ درصد ۴۰ گرم، الکل سِتیل‌استئاریل ۴۰ گرم",
                     "روغن جوجوبا ۱۰ گرم، مونواستئارات گلیسریل ۱۰ گرم، پانتنول ۵ گرم",
                     "هیدرولیزات گندم ۲۵ درصد ۴۰ گرم، نگه‌دارنده ۹ گرم، عطر ۲ گرم",
                     "اسید سیتریک ۱۰ درصد ۱۰ گرم، آب بدون یون ۸۰۴ گرم: جمع ۱٬۰۰۰ گرم",
                     "در ۵ کیلوگرم: هر جرم در ۵ ضرب می‌شود، آب هم"],
            size=16, note="بررسی: جمع باید با جرم هدف، با تلرانس ۰٫۱ گرم، برابر باشد.")
        add(type="end", title="سه جمله برای گزارش آزمون",
            bullets=["«این است شاهد، دوز بر مبنای ماده مؤثر و نسبت روی تار.»",
                     "«این است کاهش نیرو با بازهٔ اطمینان و اندازهٔ اثر.»",
                     "«این است آنچه این آزمون اجازه نمی‌دهد ادعا کنیم.»"])
    for s in S:
        if "notes" not in s: s["notes"] = ""
    d = {"formation": formation, "footer": footer,
         "assets": ASSETS, "assets_photos": PHOTOS, "slides": S}
    if not fr: d["rtl"] = True
    return d

if __name__ == "__main__":
    for lang, name in [("FR", "F07-Partie-06-deck.json"), ("FA", "F07-Partie-06-deck-FA.json")]:
        d = deck(lang)
        with open(os.path.join(BASE, name), "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=1)
        print(name, len(d["slides"]), "diapos")
