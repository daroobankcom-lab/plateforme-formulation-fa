#!/usr/bin/env python3
"""Curated source register and normalized chapter 16 bibliography.

Entries are deliberately explicit: edition/year for standards, document numbers for
opinions, and access dates for mutable web sources. No unverified Iranian numerical
AHA/BHA limit is inferred.
"""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "content/livres/piling-asidi-fa/production"
ACCESS = "2026-12-12"
FA_DIGITS = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")

SECTIONS = {
    "biology": "زیست‌شناسی سد پوست، pH سطحی و تحریک",
    "acids": "شیمی، سازوکار و شواهد اسیدها",
    "clinical": "شواهد بالینی آکنه، رنگدانه و نورمحافظت",
    "reg": "قانون، راهنمای اداری و نظرات علمی (با تفکیک جایگاه حقوقی)",
    "quality": "کیفیت، حفاظت میکروبی، اعتبارسنجی و ادعا",
    "books": "کتاب‌های مرجع",
    "safety": "آسیب شیمیایی، پایش پس از عرضه و الزامات اجرایی ایمنی",
}
# Numeric source IDs remain stable across editions. Contiguous subject runs get
# precise, unique headings so appended evidence never repeats a generic label.
RUN_TITLES = {
    1: SECTIONS["biology"],
    9: "AHA، BHA و PHA: شیمی، تعادل و شواهد پایه",
    41: SECTIONS["clinical"],
    66: "شواهد پایه‌های شست‌وشو و سازگاری سد پوست",
    67: SECTIONS["reg"],
    91: "GMP، میکروبیولوژی، پایداری و اعتبارسنجی روش",
    102: SECTIONS["books"],
    107: SECTIONS["safety"],
    114: "ظرفیت بافری، سنجش pH، جذب پوستی و روش‌های میکروبی",
    124: "کورنئودسموسوم، لایه‌برداری زیستی و ترمیم زخم",
    128: "اصول و تکنیک پیلینگ‌های سطحی تا عمقی",
    132: "فوتوتیپ و پاسخ رنگدانه‌ای پوست",
    133: "پیروویک و تری‌کلرواستیک اسید: شیمی و شواهد بالینی",
    140: "نفوذ، Q3، IVRT/IVPT و توسعهٔ کیفیت‌محور",
    148: "بارداری و ارزیابی مواجههٔ سیستمیک",
}
SOURCES = []

def add(section, citation, *, doi="", pmid="", isbn="", url="", kind="journal", note=""):
    if doi and not url:
        url = "https://doi.org/" + doi
    if pmid and not url:
        url = f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/"
    SOURCES.append({
        "id": len(SOURCES) + 1, "section": section, "kind": kind,
        "citation": citation, **({"doi": doi} if doi else {}),
        **({"pmid": pmid} if pmid else {}), **({"isbn": isbn} if isbn else {}), "url": url,
        "accessed": ACCESS if url else "", "note": note,
    })

# Biology and formulation-relevant skin science
add("biology", "Proksch E, Brandner JM, Jensen JM. The skin: an indispensable barrier. Exp Dermatol. 2008;17(12):1063–1072.", doi="10.1111/j.1600-0625.2008.00786.x", pmid="19043850")
add("biology", "Rawlings AV, Harding CR. Moisturization and skin barrier function. Dermatol Ther. 2004;17(Suppl 1):43–48.", doi="10.1111/j.1396-0296.2004.04s1005.x", pmid="14728698")
add("biology", "Lodén M. Role of topical emollients and moisturizers in the treatment of dry skin barrier disorders. Am J Clin Dermatol. 2003;4(11):771–788.", doi="10.2165/00128071-200304110-00005", pmid="14572299")
add("biology", "Lambers H, Piessens S, Bloem A, Pronk H, Finkel P. Natural skin surface pH is on average below 5, which is beneficial for its resident flora. Int J Cosmet Sci. 2006;28(5):359–370.", doi="10.1111/j.1467-2494.2006.00344.x", pmid="18489300")
add("biology", "Parra JL, Paye M; EEMCO Group. EEMCO guidance for the in vivo assessment of skin surface pH. Skin Pharmacol Appl Skin Physiol. 2003;16(3):188–202.", doi="10.1159/000069756", pmid="12677099")
add("biology", "Hachem JP, Roelandt T, Schürer N, et al. Acute acidification of stratum corneum membrane domains using polyhydroxyl acids improves lipid processing and inhibits degradation of corneodesmosomes. J Invest Dermatol. 2010;130(2):500–510.", doi="10.1038/jid.2009.249", pmid="19741713", note="مدل موش؛ نتیجهٔ مکانیستی، نه اثبات برتری بالینی هر PHA در انسان")
add("biology", "Fluhr JW, Darlenski R, Angelova-Fischer I, Tsankov N, Basketter D. Skin irritation and sensitization: mechanisms and new approaches for risk assessment. 1. Skin irritation. Skin Pharmacol Physiol. 2008;21(3):124–135.", doi="10.1159/000131077", pmid="18523410")
add("biology", "Nohynek GJ, Antignac E, Re T, Toutain H. Safety assessment of personal care products/cosmetics and their ingredients. Toxicol Appl Pharmacol. 2010;243(2):239–259.", doi="10.1016/j.taap.2009.12.001", pmid="20005888")
# Acids
add("acids", "Van Scott EJ, Yu RJ. Hyperkeratinization, corneocyte cohesion, and alpha hydroxy acids. J Am Acad Dermatol. 1984;11(5 Pt 1):867–879.", doi="10.1016/S0190-9622(84)80466-1", pmid="6096420")
add("acids", "Green BA, Yu RJ, Van Scott EJ. Clinical and cosmeceutical uses of hydroxyacids. Clin Dermatol. 2009;27(5):495–501.", doi="10.1016/j.clindermatol.2009.06.023", pmid="19695482")
add("acids", "Kornhauser A, Coelho SG, Hearing VJ. Applications of hydroxy acids: classification, mechanisms, and photoactivity. Clin Cosmet Investig Dermatol. 2010;3:135–142.", doi="10.2147/CCID.S9042", pmid="21437068")
add("acids", "Smith WP. Comparative effectiveness of alpha-hydroxy acids on skin properties. Int J Cosmet Sci. 1996;18(2):75–83.", doi="10.1111/j.1467-2494.1996.tb00137.x", pmid="19245467")
add("acids", "Berardesca E, Distante F, Vignoli GP, Oresajo C, Green B. Alpha hydroxyacids modulate stratum corneum barrier function. Br J Dermatol. 1997;137(6):934–938.", doi="10.1111/j.1365-2133.1997.tb01554.x", pmid="9470910", note="DOI در ممیزی زندهٔ PubMed/Europe PMC بازیابی و با عنوان و نویسندگان تطبیق داده شد")
add("acids", "Smith WP. Epidermal and dermal effects of topical lactic acid. J Am Acad Dermatol. 1996;35(3 Pt 1):388–391.", doi="10.1016/S0190-9622(96)90602-7", pmid="8784274")
add("acids", "Stiller MJ, Bartolone J, Stern R, et al. Topical 8% glycolic acid and 8% L-lactic acid creams for the treatment of photodamaged skin: a double-blind vehicle-controlled clinical trial. Arch Dermatol. 1996;132(6):631–636.", doi="10.1001/archderm.1996.03890300047009", pmid="8651713")
add("acids", "Ditre CM, Griffin TD, Murphy GF, et al. Effects of alpha-hydroxy acids on photoaged skin: a pilot clinical, histologic, and ultrastructural study. J Am Acad Dermatol. 1996;34(2 Pt 1):187–195.", doi="10.1016/S0190-9622(96)80110-1", pmid="8642081")
add("acids", "Brody HJ, Monheit GD, Resnik SS, Alt TH. A history of chemical peeling. Dermatol Surg. 2000;26(5):405–409.", doi="10.1046/j.1524-4725.2000.00505.x", pmid="10816224")
add("acids", "Landau M. Chemical peels. Clin Dermatol. 2008;26(2):200–208.", doi="10.1016/j.clindermatol.2007.09.012", pmid="18472061")
add("acids", "National Center for Biotechnology Information. PubChem Compound Summary for CID 757, Glycolic Acid.", url="https://pubchem.ncbi.nlm.nih.gov/compound/757", kind="database", note="MW 76.05 g/mol؛ داده‌های فیزیکی باید با دما و منبع آزمایشی خوانده شوند")
add("acids", "National Center for Biotechnology Information. PubChem Compound Summary for CID 612, Lactic Acid.", url="https://pubchem.ncbi.nlm.nih.gov/compound/612", kind="database", note="MW 90.08 g/mol؛ ایزومر و assay محلول تجاری مهم است")
add("acids", "National Center for Biotechnology Information. PubChem Compound Summary for CID 1292, Mandelic Acid.", url="https://pubchem.ncbi.nlm.nih.gov/compound/1292", kind="database", note="MW 152.15 g/mol؛ pKa و حلالیت به شرایط اندازه‌گیری وابسته‌اند")
add("acids", "Khouri SJ, Alsaad D, Altwaiq AM. Salicylic acid solubility and thermodynamic dissociation constant at various temperatures in water: variable ionic strength titrimetric analysis. J Solution Chem. 2024;53(7):1006–1016.", doi="10.1007/s10953-023-01351-7", note="pKa ترمودینامیکی 2.985 در 25 °C")
add("acids", "National Center for Biotechnology Information. PubChem Compound Summary for CID 338, Salicylic Acid.", url="https://pubchem.ncbi.nlm.nih.gov/compound/338", kind="database", note="MW 138.12 g/mol؛ اورتوهیدروکسی‌بنزوئیک اسید")
add("acids", "Akay S, Kayan B, Peña MÁ, Jouyban A, Martínez F. Solubility of salicylic acid in some (ethanol + water) mixtures at different temperatures: determination, correlation, thermodynamics and preferential solvation. Int J Thermophys. 2023;44:121.", doi="10.1007/s10765-023-03224-z", note="غربالگری حلالیت تعادلی؛ اثبات پایداری فرمول نهایی نیست")
add("acids", "Dabagh F, Khalili F, Zarghampour A, et al. Investigation of the solubility and thermodynamics of salicylic acid in 2-propanol and ethylene glycol/propylene glycol binary solvent mixtures at (293.15 to 313.15) K. BMC Chem. 2024;18(1):84.", doi="10.1186/s13065-024-01188-1", pmid="38724985")
add("acids", "Arif T. Salicylic acid as a peeling agent: a comprehensive review. Clin Cosmet Investig Dermatol. 2015;8:455–461.", doi="10.2147/CCID.S84765", pmid="26347269")
add("acids", "Sawyer DT, Bagger JB. The lactone–acid–salt equilibria for D-glucono-δ-lactone and the hydrolysis kinetics for this lactone. J Am Chem Soc. 1959;81(20):5302–5306.", doi="10.1021/ja01529a014", note="Kh=7.7 و Ka=1.99×10⁻⁴ در 25 °C؛ مبنای مدل کوپلهٔ GDL")
add("acids", "Huang K, Xu Y, Lu W, Yu S. A precise method for processing data to determine the dissociation constants of polyhydroxy carboxylic acids via potentiometric titration. Appl Biochem Biotechnol. 2017;183(4):1426–1438.", doi="10.1007/s12010-017-2509-1", pmid="28547121", note="pKa1 پتانسیومتری اسید گلوکونیک 3.74±0.06")
add("acids", "National Center for Biotechnology Information. PubChem Compound Summary for CID 7027, D-Glucono-1,5-lactone (Gluconolactone).", url="https://pubchem.ncbi.nlm.nih.gov/compound/7027", kind="database", note="MW 178.14 g/mol؛ هیدرولیز و تعادل لاکتون–اسید")
add("acids", "Jungbunzlauer. How to Use Glucono-delta-Lactone in Personal Care. Technical brochure, document version 2022-071 (hosted June 2025).", url="https://www.jungbunzlauer.com/wp-content/uploads/2025/06/JBL_FL_How_to_use_Glucono-delta-Lactone_in_Personal_Care_2022-071.pdf", kind="supplier", note="شواهد فنی تأمین‌کننده؛ جایگزین پایداری مستقل فرمول نیست")
add("acids", "Grimes PE, Green BA, Wildnauer RH, Edison BL. The use of polyhydroxy acids (PHAs) in photoaged skin. Cutis. 2004;73(2 Suppl):3–13.", pmid="15002656")
add("acids", "Edison BL, Green BA, Wildnauer RH, Sigler ML. A polyhydroxy acid skin care regimen provides antiaging effects comparable to an alpha-hydroxyacid regimen. Cutis. 2004;73(2 Suppl):14–17.", pmid="15002657")
add("acids", "Jarząbek-Perz S, Mucha P, Rotsztejn H. Corneometric evaluation of skin moisture after application of 10% and 30% gluconolactone. Skin Res Technol. 2021;27(5):925–930.", doi="10.1111/srt.13044", pmid="33769633")
add("acids", "Algiert-Zielińska B, Mucha P, Rotsztejn H. Lactic and lactobionic acids as typically moisturizing compounds. Int J Dermatol. 2019;58(3):374–379.", doi="10.1111/ijd.14202", pmid="30270529")
add("acids", "National Center for Biotechnology Information. PubChem Compound Summary for CID 7314, Lactobionic Acid.", url="https://pubchem.ncbi.nlm.nih.gov/compound/7314", kind="database", note="MW 358.30 g/mol؛ نسبت اسید/لاکتون در مادهٔ اولیه بررسی شود")
add("acids", "Cardoso T, Marques C, Dagostin JLA, Masson ML. Lactobionic acid as a potential food ingredient: recent studies and applications. J Food Sci. 2019;84(7):1672–1681.", doi="10.1111/1750-3841.14686", pmid="31237977", note="مرور شیمی و فرآیند؛ منبع کارایی پوستی نیست")
add("acids", "Gutiérrez LF, Hamoudi S, Belkacemi K. Lactobionic acid: a high value-added lactose derivative for food and pharmaceutical applications. Int Dairy J. 2012;26(2):103–111.", doi="10.1016/j.idairyj.2012.05.003", note="مرور تولید و خواص؛ برای ادعای بالینی آرایشی کافی نیست")
add("acids", "Yu RJ, Van Scott EJ. Alpha-hydroxyacids and carboxylic acids. J Cosmet Dermatol. 2004;3(2):76–87.", doi="10.1111/j.1473-2130.2004.00059.x", pmid="17147560")
add("acids", "National Center for Biotechnology Information. PubChem Compound Summary for CID 2266, Azelaic Acid.", url="https://pubchem.ncbi.nlm.nih.gov/compound/2266", kind="database", note="MW 188.22 g/mol؛ دی‌کربوکسیلیک اسید با حلالیت کم در آب")
add("acids", "Schulte BC, Wu W, Rosen T. Azelaic acid: evidence-based update on mechanism of action and clinical application. J Drugs Dermatol. 2015;14(9):964–968.", pmid="26355614")
# Clinical evidence
add("clinical", "Reynolds RV, Yeung H, Cheng CE, et al. Guidelines of care for the management of acne vulgaris. J Am Acad Dermatol. 2024;90(5):1006.e1–1006.e30.", doi="10.1016/j.jaad.2023.12.017", pmid="38300170", kind="guideline", note="با اصلاحیهٔ ۲۰۲۶ خوانده شود؛ کمبود شواهد، توصیه علیه پیلینگ نیست")
add("clinical", "Correction to Reynolds RV et al., Guidelines of care for the management of acne vulgaris. J Am Acad Dermatol. 2026;95(1):347.", doi="10.1016/j.jaad.2026.04.009", pmid="41999378", kind="erratum", url="https://www.sciencedirect.com/science/article/pii/S0190962226005463", note="تصحیح غلظت آداپالن به 0.1% در محلول ترکیبی؛ نتیجهٔ اسیدها/پیلینگ را تغییر نمی‌دهد")
add("clinical", "Liu H, Yu H, Xia J, et al. Topical azelaic acid, salicylic acid, nicotinamide, sulphur, zinc, and fruit acid (alpha-hydroxy acid) for acne. Cochrane Database Syst Rev. 2020;5(5):CD011368.", doi="10.1002/14651858.CD011368.pub2", pmid="32356369", kind="systematic-review", note="49 کارآزمایی، 3880 شرکت‌کننده؛ قطعیت غالباً پایین/بسیار پایین")
add("clinical", "Williams HC, Dellavalle RP, Garner S. Acne vulgaris. Lancet. 2012;379(9813):361–372.", doi="10.1016/S0140-6736(11)60321-8", pmid="21880356")
add("clinical", "Mar K, Khalid B, Maazi M, Ahmed R, Wang OJE, Khosravi-Hafshejani T. Treatment of post-inflammatory hyperpigmentation in skin of colour: a systematic review. J Cutan Med Surg. 2024;28(5):473–480.", doi="10.1177/12034754241265716", pmid="39075672", kind="systematic-review", note="1356 شرکت‌کننده؛ ناهمگونی بالا و امکان PIH ناشی از پیلینگ")
add("clinical", "Kaufman BP, Aman T, Alexis AF. Postinflammatory hyperpigmentation: epidemiology, clinical presentation, pathogenesis and treatment. Am J Clin Dermatol. 2018;19(4):489–503.", doi="10.1007/s40257-017-0333-6", pmid="29222629")
add("clinical", "Kashetsky N, Feschuk A, Pratt ME. Post-inflammatory hyperpigmentation: a systematic review of treatment outcomes. J Eur Acad Dermatol Venereol. 2024;38(3):470–479.", doi="10.1111/jdv.19566", pmid="37843491", kind="systematic-review")
add("clinical", "Anvery N, Christensen RE, Dirr MA. Management of post-inflammatory hyperpigmentation in skin of color: a short review. J Cosmet Dermatol. 2022;21(5):1837–1840.", doi="10.1111/jocd.14916", pmid="35289059")
add("clinical", "Maghfour J, Olayinka J, Hamzavi IH, Mohammad TF. A focused review on the pathophysiology of post-inflammatory hyperpigmentation. Pigment Cell Melanoma Res. 2022;35(3):320–327.", doi="10.1111/pcmr.13038")
add("clinical", "Li Y, Xiang W. Advances in the application of chemical peels in the treatment of pigmentary skin disorders. J Cosmet Dermatol. 2026;25(7):e71048.", doi="10.1111/jocd.71048", pmid="43047009")
add("clinical", "Sarkar R, Lakhani R. Chemical peels for melasma: a systematic review. Dermatol Surg. 2024;50(7):656–661.", doi="10.1097/DSS.0000000000004167", pmid="38530985", kind="systematic-review", note="24 مطالعه/1075 نفر؛ ناهمگونی مانع فراتحلیل شد")
add("clinical", "Dorgham NA, Hegazy RA, Sharobim AK, Dorgham DA. Efficacy and tolerability of chemical peeling as a single agent for melasma in dark-skinned patients: a systematic review and meta-analysis of comparative trials. J Cosmet Dermatol. 2020;19(11):2812–2819.", doi="10.1111/jocd.13725", pmid="32947652")
add("clinical", "Kodali S, Guevara IL, Carrigan CR, et al. A prospective, randomized, split-face, controlled trial of salicylic acid peels in the treatment of melasma in Latin American women. J Am Acad Dermatol. 2010;63(6):1030–1035.", doi="10.1016/j.jaad.2009.12.027", pmid="20889235")
add("clinical", "Joshi SS, Boone SL, Alam M, et al. Effectiveness, safety, and effect on quality of life of topical salicylic acid peels for treatment of postinflammatory hyperpigmentation in dark skin. Dermatol Surg. 2009;35(4):638–644.", doi="10.1111/j.1524-4725.2009.01103.x", pmid="19400885")
add("clinical", "Sarkar R, Garg V, Bansal S, Sethi S, Gupta C. Comparative evaluation of efficacy and tolerability of glycolic acid, salicylic mandelic acid, and phytic acid combination peels in melasma. Dermatol Surg. 2016;42(3):384–391.", doi="10.1097/DSS.0000000000000642", pmid="26859648")
add("clinical", "Sheth VM, Pandya AG. Melasma: a comprehensive update: part I. J Am Acad Dermatol. 2011;65(4):689–697.", doi="10.1016/j.jaad.2010.12.046", pmid="21920241")
add("clinical", "Mahmoud BH, Ruvolo E, Hexsel CL, et al. Impact of long-wavelength UVA and visible light on melanocompetent skin. J Invest Dermatol. 2010;130(8):2092–2097.", doi="10.1038/jid.2010.95", pmid="20410914")
add("clinical", "Castanedo-Cazares JP, Hernandez-Blanco D, Carlos-Ortega B, Fuentes-Ahumada C, Torres-Álvarez B. Near-visible light and UV photoprotection in the treatment of melasma: a double-blind randomized trial. Photodermatol Photoimmunol Photomed. 2014;30(1):35–42.", doi="10.1111/phpp.12086", pmid="24313385", note="آزمون به‌همراه هیدروکینون؛ اثبات اثر مستقل کرم رنگی برای هر بیمار نیست")
add("clinical", "Kohli I, Chaowattanapanit S, Mohammad TF, et al. Synergistic effects of long-wavelength ultraviolet A1 and visible light on pigmentation and erythema. Br J Dermatol. 2018;178(5):1173–1180.", doi="10.1111/bjd.15940", pmid="28877342")
add("clinical", "Searle T, Al-Niaimi F, Ali FR. Visible light and hyperpigmentation: the invisible culprit. Clin Exp Dermatol. 2021;46(5):995–997.", doi="10.1111/ced.14437", pmid="33340156")
add("clinical", "Searle T, Al-Niaimi F, Ali FR. The top 10 cosmeceuticals for facial hyperpigmentation. Dermatol Ther. 2020;33(6):e14095.", doi="10.1111/dth.14095", pmid="32720446")
add("clinical", "Petersen B, Wulf HC. Application of sunscreen—theory and reality. Photodermatol Photoimmunol Photomed. 2014;30(2–3):96–101.", doi="10.1111/phpp.12099", pmid="24313722")
add("clinical", "World Health Organization, UNEP, WMO, ICNIRP. Global Solar UV Index: A Practical Guide. WHO/SDE/OEH/02.2. Geneva: WHO; 2002.", url="https://www.who.int/publications/i/item/9241590076", kind="guideline")
add("clinical", "Krutmann J, Bouloc A, Sore G, Bernard BA, Passeron T. The skin aging exposome. J Dermatol Sci. 2017;85(3):152–161.", doi="10.1016/j.jdermsci.2016.09.015", pmid="27720464")
add("clinical", "Mancebo SE, Wang SQ. Recognizing the impact of ambient air pollution on skin health. J Eur Acad Dermatol Venereol. 2015;29(12):2326–2332.", doi="10.1111/jdv.13250", pmid="26289769")
add("quality", "Draelos ZD. The science behind skin care: cleansers. J Cosmet Dermatol. 2018;17(1):8–14.", doi="10.1111/jocd.12469", pmid="29231284")
# Regulatory / guidance: status explicit
add("reg", "U.S. Food and Drug Administration. Alpha Hydroxy Acids (includes 2005 Guidance for Industry: Labeling for Cosmetics Containing Alpha Hydroxy Acids).", url="https://www.fda.gov/cosmetics/cosmetic-ingredients/alpha-hydroxy-acids", kind="guidance", note="راهنمای غیرالزام‌آور؛ Sunburn Alert حین مصرف و یک هفته پس از آن")
add("reg", "U.S. Food and Drug Administration. Beta Hydroxy Acids.", url="https://www.fda.gov/cosmetics/cosmetic-ingredients/beta-hydroxy-acids", kind="guidance", note="سالیسیلیک اسید از نظر شیمی BHA واقعی نیست")
add("reg", "U.S. Food and Drug Administration. FDA Warns Against Purchasing or Using Chemical Peel Skin Products Without Professional Supervision. Safety communication, 30 July 2024.", url="https://www.fda.gov/drugs/drug-alerts-and-statements/fda-warns-against-purchasing-or-using-chemical-peel-skin-products-without-professional-supervision", kind="safety-alert")
add("reg", "Electronic Code of Federal Regulations. Title 21, Part 333, Subpart D—Topical Acne Drug Products for Over-the-Counter Human Use (including §333.310).", url="https://www.ecfr.gov/current/title-21/chapter-I/subchapter-D/part-333/subpart-D", kind="drug-law", note="چارچوب داروی OTC آمریکا، نه سقف عمومی محصول آرایشی")
add("reg", "Andersen FA (ed). Final report on the safety assessment of glycolic acid, ammonium, calcium, potassium, and sodium glycolates, methyl, ethyl, propyl, and butyl glycolates, and lactic acid and listed lactates. Int J Toxicol. 1998;17(1 Suppl):1–241.", doi="10.1177/109158189801700101", kind="expert-opinion", note="نتیجه‌گیری مشروط CIR، نه قانون")
add("reg", "Fiume MM. Alpha Hydroxy Acids. Int J Toxicol. 2017;36(5 Suppl 2):15S–21S.", doi="10.1177/1091581817716656", kind="expert-opinion", note="تأیید مجدد نتیجهٔ مشروط CIR؛ به‌روزرسانی ۲۰۱۳/۲۰۱۷، نه قانون فدرال")
add("reg", "SCCNFP. Position Paper Concerning the Safety of Alpha-Hydroxy Acids. SCCNFP/0370/00, adopted 28 June 2000.", url="https://ec.europa.eu/health/ph_risk/committees/sccp/documents/out121_en.pdf", kind="scientific-opinion", note="پیشنهاد احتیاطی غیرالزام‌آور گلیکولیک ≤4%/pH≥3.8 و لاکتیک ≤2.5%/pH≥5.0")
add("reg", "SCCNFP. Updated Position Paper Concerning Consumer Safety of Alpha-Hydroxy Acids. SCCNFP/0799/04, adopted 25 May 2004.", url="https://ec.europa.eu/health/ph_risk/committees/sccp/documents/out284_en.pdf", kind="scientific-opinion", note="عدم تعیین NOEL و لزوم احتیاط UV/چشم؛ ضمیمهٔ قانونی اتحادیه نیست")
add("reg", "Scientific Committee on Consumer Safety. Opinion on Salicylic Acid (CAS 69-72-7, EC 200-712-3). SCCS/1646/22, preliminary 14 December 2022; final adopted 6–7 June 2023. DOI: 10.2875/45340.", url="https://health.ec.europa.eu/system/files/2023-06/sccs_o_268.pdf", kind="scientific-opinion", note="دامنهٔ علمی نظریه از جمله برخی دسته‌ها وسیع‌تر از متن قانون است؛ برای انطباق، سطر قانون ملاک است")
add("reg", "Scientific Committee on Consumer Safety. Opinion on Salicylic Acid (CAS 69-72-7, EC 200-712-3)—Children’s Exposure (3–10 years). SCCS/1675/25, preliminary 10 January 2025; final adopted 30 April 2025. DOI: 10.2875/7046149.", url="https://health.ec.europa.eu/document/download/fa18e8c3-9bf2-40b8-b198-a064f259b19b_en?filename=sccs_o_297.pdf", kind="scientific-opinion", note="مصرف تجمیعی در غلظت‌های جاری برای کودکان ایمن ارزیابی نشد؛ نظر علمی، نه تغییر خودکار قانون")
add("reg", "Scientific Committee on Consumer Safety. Notes of Guidance for the Testing of Cosmetic Ingredients and Their Safety Evaluation, 12th revision. SCCS/1647/22, Corrigendum 2, 2023.", url="https://health.ec.europa.eu/publications/sccs-notes-guidance-testing-cosmetic-ingredients-and-their-safety-evaluation-12th-revision_en", kind="guideline")
add("reg", "European Parliament and Council. Regulation (EC) No 1223/2009 on cosmetic products; consolidated text current to 18 May 2026, Annex III entry 98 and Annex V entry 3.", url="https://eur-lex.europa.eu/eli/reg/2009/1223/2026-05-18/eng", kind="law")
add("reg", "European Commission. Commission Regulation (EU) 2019/1966 of 27 November 2019 amending and correcting Annexes II, III and V to Regulation (EC) No 1223/2009. OJ L 307, 28.11.2019, p. 15–62.", url="https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32019R1966", kind="law")
add("reg", "European Commission. Commission Regulation (EU) 2021/850 of 27 May 2021 amending and correcting Annexes II, III and VI to Regulation (EC) No 1223/2009, with corrigendum. OJ L 214, 17.6.2021, p. 68–84.", url="https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=uriserv:OJ.L_.2021.214.01.0068.01.ENG", kind="law")
add("reg", "European Commission. Commission Regulation (EU) No 655/2013 of 10 July 2013 laying down common criteria for the justification of claims used in relation to cosmetic products. OJ L 190, 11.7.2013, p. 31–34.", url="https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32013R0655", kind="law")
add("reg", "European Commission. Technical document on cosmetic claims, common criteria under Regulation (EU) No 655/2013, version of 3 July 2017.", url="https://single-market-economy.ec.europa.eu/sectors/cosmetics/legislation_en", kind="guidance")
add("reg", "United Kingdom. Retained Regulation (EC) No 1223/2009 as amended for Great Britain; revised legislation incorporating known effects through 15 August 2026 (editorial status checked through 8 August 2026); Annex III/98 and Annex V/3.", url="https://www.legislation.gov.uk/eur/2009/1223/annex/III", kind="law", note="ایرلند شمالی از مسیر قانونی مربوط به EU پیروی می‌کند؛ متیل و هگزیل سالیسیلات مواد جداگانه‌اند")
add("reg", "United Kingdom. The Cosmetic Products (Restriction of Chemical Substances) Regulations 2022. SI 2022/659; regulations 1(3) and 3(6), inserting Annex III entry 98(c) from 15 December 2022.", url="https://www.legislation.gov.uk/uksi/2022/659/made", kind="law", note="Great Britain؛ برای Northern Ireland مسیر EU بررسی شود")
add("reg", "UK Scientific Advisory Group on Chemical Safety of Non-Food and Non-Medicinal Consumer Products (SAG-CS). Opinion 05: Salicylic Acid in Cosmetics, 2022.", url="https://assets.publishing.service.gov.uk/media/622f209bd3bf7f5a82e5e21d/sag-cs-opinion-05-salicylic-acid-in-cosmetics.pdf", kind="scientific-opinion", note="مشاورهٔ علمی، نه متن قانون")
add("reg", "Health Canada. Cosmetic Ingredient Hotlist, entries for alpha-hydroxy acids (including PHAs/bionic acids and salts), salicylic acid, and azelaic acid and its salts; version checked 2026.", url="https://www.canada.ca/en/health-canada/services/consumer-product-safety/cosmetics/cosmetic-ingredient-hotlist-prohibited-restricted-ingredients/hotlist.html", kind="administrative-guidance", note="ابزار اداری مبتنی بر Food and Drugs Act و Cosmetic Regulations؛ هشدارهای دوزبانه و شواهد شرایطی")
add("reg", "Health Canada. Changes to the Cosmetic Ingredient Hotlist: August 2025 AHA amendment (consumer range increased from 10% to 18% mono-AHA equivalents; PHAs/bionic acids explicitly included) and azelaic acid entry.", url="https://www.canada.ca/en/health-canada/services/consumer-product-safety/cosmetics/cosmetic-ingredient-hotlist-prohibited-restricted-ingredients/changes.html", kind="change-record")
add("reg", "Health Sciences Authority Singapore / ASEAN. ASEAN Cosmetic Directive and Annexes, Version 2026-1, 22 June 2026.", url="https://file.go.gov.sg/annexes-of-the-asean-cosmetic-directive.pdf", kind="regional-framework", note="اجرای ملی هر کشور عضو کنترل شود")
add("reg", "European Commission. CosIng—Cosmetic Ingredients Database, including legal-status disclaimer.", url="https://single-market-economy.ec.europa.eu/sectors/cosmetics/cosmetic-ingredient-database_en", kind="database", note="حضور INCI یا یک صفحهٔ CosIng مجوز بازاریابی یا سقف مجاز سراسری نیست")
add("reg", "سازمان غذا و داروی ایران (IFDA) و سامانهٔ IRC؛ درگاه رسمی اطلاع‌رسانی و استعلام فرآورده‌های آرایشی و بهداشتی.", url="https://irc.fda.gov.ir/", kind="national-portal", note="بررسی ۱۲ دسامبر ۲۰۲۶ سند عمومی معتبری با سقف عددی مستقل AHA/BHA نیافت؛ برای هر SKU استعلام رسمی جاری لازم است")
# Quality
add("quality", "International Organization for Standardization. ISO 22716:2007, Cosmetics—Good Manufacturing Practices (GMP)—Guidelines on Good Manufacturing Practices. Edition 1, 2007.", url="https://www.iso.org/standard/36437.html", kind="standard")
add("quality", "International Organization for Standardization. ISO 11930:2019, Cosmetics—Microbiology—Evaluation of the antimicrobial protection of a cosmetic product. Edition 2, 2019; with ISO 11930:2019/Amd 1:2022.", url="https://www.iso.org/standard/75058.html", kind="standard")
add("quality", "International Organization for Standardization. ISO 17516:2014, Cosmetics—Microbiology—Microbiological limits. Edition 1, 2014.", url="https://www.iso.org/standard/59938.html", kind="standard")
add("quality", "International Organization for Standardization. ISO 29621:2017, Cosmetics—Microbiology—Guidelines for the risk assessment and identification of microbiologically low-risk products. Edition 1, 2017.", url="https://www.iso.org/standard/68310.html", kind="standard")
add("quality", "International Organization for Standardization. ISO 24444:2019, Cosmetics—Sun protection test methods—In vivo determination of the sun protection factor (SPF). Edition 2, 2019 (confirmed 2026); with Amd 1:2022.", url="https://www.iso.org/standard/72250.html", kind="standard")
add("quality", "International Organization for Standardization. ISO 24443:2021, Cosmetics—Determination of sunscreen UVA photoprotection in vitro. Edition 2, corrected version 2022-02; with ISO 24443:2021/Amd 1:2026.", url="https://www.iso.org/standard/75059.html", kind="standard")
add("quality", "International Organization for Standardization. ISO 16128-1:2016 and ISO 16128-2:2017, Cosmetics—Guidelines on technical definitions and criteria for natural and organic cosmetic ingredients and products.", url="https://www.iso.org/standard/65197.html", kind="standard", note="تعاریف فنی؛ تأییدیهٔ ایمنی یا گواهی ارگانیک نیست")
add("quality", "U.S. Food and Drug Administration. Draft Guidance for Industry: Cosmetic Good Manufacturing Practices. May 2023 (Docket FDA-2023-D-1422).", url="https://www.fda.gov/regulatory-information/search-fda-guidance-documents/cosmetic-good-manufacturing-practices", kind="draft-guidance", note="پیش‌نویس، نه الزام نهایی‌شده")
add("quality", "International Council for Harmonisation. ICH Q1A(R2), Stability Testing of New Drug Substances and Products. 2003.", url="https://database.ich.org/sites/default/files/Q1A%28R2%29%20Guideline.pdf", kind="method-reference", note="الگوی روش‌شناختی؛ جایگزین برنامهٔ پایداری محصول آرایشی و قانون بازار نیست")
add("quality", "International Council for Harmonisation. ICH Q2(R2), Validation of Analytical Procedures. Adopted 1 November 2023.", url="https://database.ich.org/sites/default/files/ICH_Q2%28R2%29_Guideline_2023_1130.pdf", kind="method-reference", note="الگوی اعتبارسنجی روش تحلیلی؛ تطبیق ماتریس آرایشی لازم است")
add("quality", "International Organization for Standardization / International Electrotechnical Commission. ISO/IEC 17025:2017, General requirements for the competence of testing and calibration laboratories. Edition 3, 2017.", url="https://www.iso.org/standard/66912.html", kind="standard")
# Books
add("books", "Barel AO, Paye M, Maibach HI (eds). Handbook of Cosmetic Science and Technology. 4th ed. Boca Raton: CRC Press; 2014.", doi="10.1201/b16716", isbn="9781842145647", kind="book", note="مرجع عمومی فیزیک پوست، پایه، تحویل و روش‌های سنجش؛ اثبات اختصاصی فرمول نهایی نیست")
add("books", "Draelos ZD (ed). Cosmetic Dermatology: Products and Procedures. 3rd ed. Hoboken: Wiley-Blackwell; 2022.", doi="10.1002/9781119676881", isbn="9781119676836", kind="book", note="ویرایش سوم ۲۰۲۲؛ نسخهٔ پیشین به‌اشتباه سال ۲۰۱۶ را با ویرایش سوم ترکیب کرده بود")
add("books", "Baran R, Maibach HI (eds). Textbook of Cosmetic Dermatology. 5th ed. Boca Raton: CRC Press; 2017.", doi="10.1201/9781315160504", isbn="9781482257342", kind="book", note="مرجع مروری پوست، اسیدهای آلی، پیلینگ و ارزیابی؛ شواهد هر فصل با مطالعات اصلی تطبیق داده شود")
add("books", "Lodén M, Maibach HI (eds). Dry Skin and Moisturizers: Chemistry and Function. 2nd ed. Boca Raton: CRC Press; 2006 (first published 2005).", doi="10.1201/b14251", isbn="9780849321344", kind="book", note="حقوق نشر چاپ ۲۰۰۶ و انتشار نخست ۲۰۰۵ در رکورد ناشر؛ مرجع سد، هومکتانت و امولیانت")
add("books", "Aust LB (ed). Cosmetic Claims Substantiation. Cosmetic Science and Technology, vol. 18. New York: Marcel Dekker; 1998 (first published 1997).", doi="10.1201/9781482234145", isbn="9780824798550", kind="book", note="ویراستار درست Louise B. Aust است؛ سالِ حقوق نشر ۱۹۹۸ و انتشار نخست ۱۹۹۷ صریحاً تفکیک شده‌اند")
# Emergency and post-market safety (appended so existing citation numbers remain stable)
add("safety", "Royal College of Ophthalmologists. Chemical Injuries of the Ocular Surface. College Focus, April 2018 (PDF hosted 2021).", url="https://www.rcophth.ac.uk/wp-content/uploads/2021/01/College-News-FOCUS_April2018.pdf", kind="clinical-guidance", note="شست‌وشوی فوری و فراوان با آب/سالین و دسترسی به اورژانس؛ ارزیابی شدت چشمی آسان نیست")
add("safety", "MedlinePlus / U.S. National Library of Medicine. Chemical burn or reaction. Review date 14 October 2025.", url="https://medlineplus.gov/ency/article/000059.htm", kind="patient-safety-guidance", note="خروج لباس/جواهر آلوده و شست‌وشوی جاری؛ عدم خنثی‌سازی خانگی یا دست‌زدن به تاول")
add("safety", "Shazly TA. Ocular acid burn due to 20% concentrated salicylic acid. Cutan Ocul Toxicol. 2011;30(1):84–86.", doi="10.3109/15569527.2010.521536", note="گزارش مورد؛ اشتباه‌شدن ظرف با قطرهٔ چشم و آسیب قرنیه/ملتحمه، نه برآورد فراوانی")
add("safety", "Galvis V, Tello A, Carreño NI, et al. Severe corneal burn due to the accidental application of salicylic acid packed in a plastic dropper bottle. Biomedica. 2020;40(3):456–463.", doi="10.7705/biomedica.5284", pmid="33030823", note="گزارش مورد؛ طراحی ظروف قطره‌ریز مشابه قطرهٔ چشم خطای جدی مصرف است")
add("safety", "Lardieri A, Reyes M, Konkel KE, Diak IL, McCulley L. Skin Injuries Following Layperson Application of Chemical Peel Products. J Clin Aesthet Dermatol. 2025;18(11):41–43.", pmid="41446714", url="https://pmc.ncbi.nlm.nih.gov/articles/PMC12724979/", kind="case-series", note="۱۸ آسیب از منابع گزارش عارضه، ادبیات و بازبینی‌های مصرف‌کننده؛ نمی‌توان از آن فراوانی جمعیتی محاسبه کرد")
add("safety", "U.S. Food and Drug Administration. Modernization of Cosmetics Regulation Act of 2022 (MoCRA): requirements and implementation page, updated 29 October 2026.", url="https://www.fda.gov/cosmetics/cosmetics-laws-regulations/modernization-cosmetics-regulation-act-2022-mocra", kind="law-implementation", note="ثبت تأسیسات/فهرست محصول، اثبات ایمنی، گزارش رویداد جدی طی ۱۵ روز کاری و به‌روزرسانی تا یک سال؛ صفحهٔ زنده در تاریخ عرضه بازبینی شود")
add("safety", "UK Office for Product Safety and Standards (OPSS). Regulation 1223/2009 and the Cosmetic Products Enforcement Regulations 2013: Great Britain. Statutory guidance updated 29 June 2026.", url="https://www.gov.uk/government/publications/cosmetic-products-enforcement-regulations-2013/regulation-20091223-and-the-cosmetic-products-enforcement-regulations-2013-great-britain", kind="statutory-guidance", note="UK Responsible Person، PIF انگلیسی و ده‌سال نگهداری، ارزیابی ایمنی و SCPN پیش از عرضه")
# Quantitative methods and microbiological examination (appended to preserve IDs 1–113)
add("quality", "Van Slyke DD. On the measurement of buffer values and on the relationship of buffer value to the dissociation constant of the buffer and the concentration and reaction of the buffer solution. J Biol Chem. 1922;52(2):525–570.", doi="10.1016/S0021-9258(18)85845-8", kind="method-primary", note="تعریف دیفرانسیلی ظرفیت بافری؛ مدل ایده‌آل، جای تیتراسیون فرمول واقعی را نمی‌گیرد")
add("quality", "Buck RP, Rondinini S, Covington AK, et al. Measurement of pH. Definition, standards, and procedures (IUPAC Recommendations 2002). Pure Appl Chem. 2002;74(11):2169–2200.", doi="10.1351/pac200274112169", kind="metrological-guideline", note="pH بر مبنای فعالیت و قرارداد اندازه‌گیری؛ دامنهٔ اصلی محلول‌های آبی رقیق، نه هر ژل یا حلال آمیخته")
add("quality", "Lucy CA. Is Your Henderson–Hasselbalch Calculation of Buffer pH Correct? J Chem Educ. 2023;100(6):2418–2422.", doi="10.1021/acs.jchemed.2c01203", kind="method-journal", note="مرز استفاده از غلظت صوری در بافرهای اسیدی؛ DOI و صفحات از رکورد ناشر کنترل شده‌اند")
add("quality", "OECD. Test No. 428: Skin Absorption: In Vitro Method. OECD Guidelines for the Testing of Chemicals, Section 4. Paris: OECD Publishing; 2004.", doi="10.1787/9789264071087-en", kind="test-guideline", note="چارچوب سل نفوذ، دوز واقع‌گرایانه و بیلان جرمی؛ نتیجه به شرط کیفیت غشا و روش معتبر است")
add("quality", "OECD. Guidance Notes on Dermal Absorption Studies. Series on Testing and Assessment No. 156, Second Edition. ENV/JM/MONO(2011)36/REV1. Paris: OECD; 2022.", url="https://one.oecd.org/document/ENV/JM/MONO(2011)36/REV1/en/pdf", kind="method-guidance", note="مبنای اصلی آفت‌کش/بیوساید؛ برای آرایشی فقط در کنار Notes of Guidance سازمان SCCS و دامنهٔ روش خوانده شود")
add("quality", "OECD. Test No. 439: In Vitro Skin Irritation: Reconstructed Human Epidermis Test Method. OECD Guidelines for the Testing of Chemicals, Section 4. Paris: OECD Publishing; adopted 25 June 2025.", doi="10.1787/9789264242845-en", kind="test-guideline", note="طبقه‌بندی خطر تحریک GHS با RhE؛ جایگزین ارزیابی کامل تحمل مصرف مکرر محصول آرایشی نیست")
add("quality", "International Organization for Standardization. ISO 21148:2017, Cosmetics—Microbiology—General instructions for microbiological examination. Edition 2, 2017 (confirmed 2022).", url="https://www.iso.org/standard/72239.html", kind="standard", note="دستورالعمل عمومی بررسی میکروبی و انطباق روش با ماتریس")
add("quality", "International Organization for Standardization. ISO 21149:2017, Cosmetics—Microbiology—Enumeration and detection of aerobic mesophilic bacteria. Edition 2, 2017 (confirmed 2022); with Amd 1:2022.", url="https://www.iso.org/standard/72240.html", kind="standard", note="شمارش/آشکارسازی باکتری‌های هوازی مزوفیل؛ خنثی‌سازی و صلاحیت روش باید اثبات شود")
add("quality", "International Organization for Standardization. ISO 16212:2017, Cosmetics—Microbiology—Enumeration of yeast and mould. Edition 2, 2017 (confirmed 2022); with Amd 1:2022.", url="https://www.iso.org/standard/72241.html", kind="standard", note="شمارش مخمر و کپک در فرمول‌های اسیدی که ممکن است باکتری‌ها را محدود ولی قارچ‌ها را حذف نکنند")
add("quality", "International Organization for Standardization. ISO 18415:2017, Cosmetics—Microbiology—Detection of specified and non-specified microorganisms. Edition 2, 2017 (confirmed 2022); with Amd 1:2022.", url="https://www.iso.org/standard/72238.html", kind="standard", note="آشکارسازی میکروارگانیسم‌های مشخص/نامشخص؛ فهرست قانونی میکروب‌های ممنوع را خودبه‌خود تعیین نمی‌کند")
# Scientific expansion: barrier/corneodesmosis, professional depth, pyruvic acid/TCA,
# QbD–Q3–IVRT/IVPT and pregnancy context (appended to preserve IDs 1–123).
add("biology", "Madison KC. Barrier function of the skin: ‘la raison d’être’ of the epidermis. J Invest Dermatol. 2003;121(2):231–241.", doi="10.1046/j.1523-1747.2003.12359.x", pmid="12880413", kind="review", note="چارچوب سد لایهٔ شاخی و سازمان لایه‌های لیپیدی؛ نه منبع دوز یا غلظت پیل")
add("biology", "Caubet C, Jonca N, Brattsand M, et al. Degradation of corneodesmosome proteins by two serine proteases of the kallikrein family, SCTE/KLK5/hK5 and SCCE/KLK7/hK7. J Invest Dermatol. 2004;122(5):1235–1244.", doi="10.1111/j.0022-202X.2004.22512.x", pmid="15140227", kind="mechanistic-primary", note="شواهد زیست‌شیمیایی کورنئودزموز و پروتئازها؛ مدل کامل یک فرمول تجاری روی انسان نیست")
add("biology", "Pondeljak N, Lugović-Mihić L, Tomić L, Parać E, Pedić L, Lazić-Mosler E. Key factors in the complex and coordinated network of skin keratinization: their significance and involvement in common skin conditions. Int J Mol Sci. 2024;25(1):236 (published online 23 December 2023).", doi="10.3390/ijms25010236", pmid="38203406", url="https://pmc.ncbi.nlm.nih.gov/articles/PMC10779394/", kind="review", note="سال شمارهٔ مجله ۲۰۲۴ و نخستین انتشار آنلاین ۲۰۲۳؛ شبکهٔ کراتینیزاسیون و تفکیک آن از عدد ثابت «۲۸ روز»")
add("biology", "Gurtner GC, Werner S, Barrandon Y, Longaker MT. Wound repair and regeneration. Nature. 2008;453(7193):314–321.", doi="10.1038/nature07039", pmid="18480812", kind="review", note="فازهای همپوشان ترمیم زخم؛ پیل آرایشیِ سطحی را نباید بدون واسطه با زخم جراحی هم‌سان دانست")
add("acids", "Lee KC, Wambier CG, Soon SL, et al.; International Peeling Society. Basic chemical peeling: superficial and medium-depth peels. J Am Acad Dermatol. 2019;81(2):313–324.", doi="10.1016/j.jaad.2018.10.079", pmid="30550830", kind="professional-review", note="مرجع حرفه‌ای عمق آسیب، تهیهٔ پوست و تکنیک؛ دستور اجرای خانگی یا مجوز فرمول‌سازی مصرفی نیست")
add("acids", "O’Connor AA, Lowe PM, Shumack S, Lim AC. Chemical peels: a review of current practice. Australas J Dermatol. 2018;59(3):171–181.", doi="10.1111/ajd.12715", pmid="29064096", kind="professional-review", note="مرور بالینی انتخاب ماده و عارضه؛ طبقه‌بندی عمق باید با بافت هدف و روش خوانده شود")
add("acids", "Soleymani T, Lanoue J, Rahman Z. A practical approach to chemical peels: a review of fundamentals and step-by-step algorithmic protocol for treatment. J Clin Aesthet Dermatol. 2018;11(8):21–28.", pmid="30214663", url="https://pmc.ncbi.nlm.nih.gov/articles/PMC6122508/", kind="professional-review", note="فقط برای تفکیک مفاهیم حرفه‌ای frosting/pseudofrost و پایش نقطهٔ پایان؛ پروتکل خانگی نیست")
add("acids", "Wambier CG, Lee KC, Soon SL, et al.; International Peeling Society. Advanced chemical peels: phenol-croton oil peel. J Am Acad Dermatol. 2019;81(2):327–336.", doi="10.1016/j.jaad.2018.11.060", pmid="30550827", kind="professional-review", note="زمینهٔ پیل عمقیِ صرفاً پزشکی، پایش سیستمیک و ریسک بالا؛ خارج از محدودهٔ فرمول آرایشی و مصرف خانگی")
add("clinical", "Fitzpatrick TB. The validity and practicality of sun-reactive skin types I through VI. Arch Dermatol. 1988;124(6):869–871.", doi="10.1001/archderm.124.6.869", pmid="3377516", kind="historical-primary", note="پیشینهٔ فوتوتیپ واکنش به آفتاب؛ معیار مستقیم پیش‌بینی PIH یا کارایی پیل نیست و جای ارزیابی فردی را نمی‌گیرد")
add("acids", "National Center for Biotechnology Information. PubChem Compound Summary for CID 1060, Pyruvic Acid.", url="https://pubchem.ncbi.nlm.nih.gov/compound/1060", kind="database", note="CAS 127-17-3، C3H4O3، MW 88.06 g/mol، pKa 2.45 در 25 °C؛ مادهٔ خورنده است و خلوص و شرایط نگهداری مادهٔ اولیه باید از CoA و دادهٔ پایداری کنترل شود")
add("acids", "National Center for Biotechnology Information. PubChem Compound Summary for CID 6421, Trichloroacetic Acid.", url="https://pubchem.ncbi.nlm.nih.gov/compound/6421", kind="database", note="CAS 76-03-9، C2HCl3O2، MW 163.38 g/mol؛ جاذب رطوبت، انحلال گرما‌زا و خورنده؛ منبع دستور تهیهٔ محلول بالینی نیست")
add("acids", "Ghersetich I, Brazzini B, Peris K, Cotellessa C, Manunta T, Lotti T. Pyruvic acid peels for the treatment of photoaging. Dermatol Surg. 2004;30(1):32–36; discussion 36.", doi="10.1111/j.1524-4725.2004.30002.x", pmid="14692923", kind="clinical-study", note="مطالعهٔ کوچک ۲۰ نفرهٔ فوتوایجینگ؛ تعمیم به تمام فوتوتیپ‌ها یا فرمول‌های تجاری مجاز نیست")
add("acids", "Cotellessa C, Manunta T, Ghersetich I, Brazzini B, Peris K. The use of pyruvic acid in the treatment of acne. J Eur Acad Dermatol Venereol. 2004;18(3):275–278.", doi="10.1111/j.1468-3083.2004.00759.x", pmid="15096135", kind="clinical-study", note="مطالعهٔ باز ۴۰ بیمار آکنه؛ فقدان گروه کنترل تصادفی قدرت نسبت علیت را محدود می‌کند")
add("acids", "Berardesca E, Cameli N, Primavera G, Carrera M. Clinical and instrumental evaluation of skin improvement after treatment with a new 50% pyruvic acid peel. Dermatol Surg. 2006;32(4):526–531.", doi="10.1111/j.1524-4725.2006.32106.x", pmid="16681660", kind="clinical-study", note="مطالعهٔ ۲۰ نفرهٔ فرمول ۵۰٪ حرفه‌ای؛ نتیجه به محصول دیگر یا استفادهٔ خانگی قابل انتقال نیست")
add("acids", "Chilicka K, Rogowska AM, Szyguła R, Dzieńdziora-Urbińska I, Taradaj J. A comparison of the effectiveness of azelaic and pyruvic acid peels in the treatment of female adult acne: a randomized controlled trial. Sci Rep. 2020;10(1):12612.", doi="10.1038/s41598-020-69530-w", pmid="32724156", url="https://pmc.ncbi.nlm.nih.gov/articles/PMC7387545/", kind="randomized-trial", note="۱۲۰ زن در دو گروه؛ جمعیت و رژیم اختصاصی مطالعه را هنگام تعمیم لحاظ کنید")
add("acids", "Zdrada J, Odrzywołek W, Deda A, Wilczyński S. A split-face comparative study to evaluate the efficacy of 50% pyruvic acid against a mixture of glycolic and salicylic acids in the treatment of acne vulgaris. J Cosmet Dermatol. 2020;19(9):2352–2358.", doi="10.1111/jocd.13288", pmid="31922347", kind="comparative-clinical-study", note="مطالعهٔ split-face کوچک (۱۴ شرکت‌کننده)؛ تفاوت آماری/بالینی و افت‌کننده‌ها باید همراه نتیجه خوانده شود")
add("quality", "Potts RO, Guy RH. Predicting skin permeability. Pharm Res. 1992;9(5):663–669.", doi="10.1023/A:1015810312465", pmid="1608900", kind="mechanistic-model", note="مدل تجربی MW/logKoct برای غربالگری اولیه؛ برای اسیدهای یونیزه، وسیلهٔ پیچیده و سد آسیب‌دیده پیش‌بینی قطعی نیست")
add("quality", "U.S. Food and Drug Administration. Physicochemical and Structural (Q3) Characterization of Topical Drug Products Submitted in ANDAs. Final Guidance for Industry. March 2026; Docket FDA-2022-D-1864.", url="https://www.fda.gov/regulatory-information/search-fda-guidance-documents/physicochemical-and-structural-q3-characterization-topical-drug-products-submitted-andas", kind="drug-guidance-final", note="راهنمای نهایی مارس ۲۰۲۶ برای فرم‌های دارویی موضعی ANDA؛ پیش‌نویس اکتبر ۲۰۲۲ را نهایی کرده و الزام آرایشی عمومی نیست")
add("quality", "U.S. Food and Drug Administration. In Vitro Release Test Studies for Topical Drug Products Submitted in ANDAs. Draft Guidance for Industry. October 2022; Docket FDA-2022-D-1859.", url="https://www.fda.gov/regulatory-information/search-fda-guidance-documents/in-vitro-release-test-studies-topical-drug-products-submitted-andas", kind="drug-guidance-draft", note="پیش‌نویس اکتبر ۲۰۲۲، غیرالزام‌آور و not for implementation؛ IVRT رهایش از وسیله را می‌سنجد نه نفوذ یا اثر بالینی را")
add("quality", "U.S. Food and Drug Administration. In Vitro Permeation Test Studies for Topical Drug Products Submitted in ANDAs. Draft Guidance for Industry. October 2022; Docket FDA-2022-D-1862.", url="https://www.fda.gov/regulatory-information/search-fda-guidance-documents/in-vitro-permeation-test-studies-topical-drug-products-submitted-andas", kind="drug-guidance-draft", note="پیش‌نویس اکتبر ۲۰۲۲؛ IVPT نفوذ به/از پوست را ارزیابی می‌کند و به‌تنهایی اثبات ایمنی یا کارایی محصول آرایشی نیست")
add("quality", "International Council for Harmonisation. ICH Q8(R2), Pharmaceutical Development. Current Step 4 version, August 2009.", url="https://database.ich.org/sites/default/files/Q8_R2_Guideline.pdf", kind="drug-guidance", note="QTPP، CQA و فضای طراحی در چارچوب توسعهٔ دارو؛ به‌عنوان الگوی مهندسی برای آرایشی تطبیق داده شود")
add("quality", "International Council for Harmonisation. ICH Q9(R1), Quality Risk Management. Final Step 4 version adopted 18 January 2023; typographical correction 26 January 2023.", url="https://database.ich.org/sites/default/files/ICH_Q9(R1)_Guideline_Step4_2023_0126.pdf", kind="drug-guidance", note="اصول مدیریت ریسک کیفیت، رسمیت متناسب و کنترل سوگیری/عدم قطعیت؛ نه فرمول ثابت RPN برای هر محصول")
add("quality", "International Council for Harmonisation. ICH Q10, Pharmaceutical Quality System. Current Step 4 version, 4 June 2008.", url="https://database.ich.org/sites/default/files/Q10%20Guideline.pdf", kind="drug-guidance", note="مدل چرخهٔ عمر، مدیریت دانش، CAPA و مدیریت تغییر؛ مکمل GMP منطقه‌ای و الزام تازهٔ فراقانونی نیست")
add("quality", "International Council for Harmonisation. ICH Q8/Q9/Q10 Questions & Answers (R5), Annex 1 to Q9(R1). Current version dated 30 October 2024.", url="https://database.ich.org/sites/default/files/ICH_Q9(R1)_Annex_1_Q8Q9Q10_QAs(R5)_1030.pdf", kind="drug-guidance-qa", note="روشن‌سازی رابطهٔ توسعه، فضای طراحی، کنترل و مدیریت ریسک؛ Q&A تفسیری برای چارچوب دارویی است")
add("safety", "Bozzo P, Chua-Gocheco A, Einarson A. Safety of skin care products during pregnancy. Can Fam Physician. 2011;57(6):665–667.", pmid="21673209", url="https://pmc.ncbi.nlm.nih.gov/articles/PMC3114665/", kind="clinical-review", note="زمینهٔ بارداری و داده‌های محدود جذب سیستمیک؛ کمبود شواهد پیل‌های قوی به‌معنای اثبات ایمنی نیست و ارزیابی پزشکی لازم است")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    assert [s["id"] for s in SOURCES] == list(range(1, len(SOURCES) + 1))
    assert all(s["citation"] and s["section"] in SECTIONS for s in SOURCES)
    assert len({s["citation"] for s in SOURCES}) == len(SOURCES)
    payload = {"accessed_utc": ACCESS, "count": len(SOURCES), "sections": SECTIONS, "sources": SOURCES}
    (OUT / "sources.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    lines = [
        "# منابع و سندیت شواهد", "",
        "کتاب‌نامه بر پایهٔ رکورد ناشر، PubMed/Crossref یا متن رسمی سند در تاریخ ۱۲ دسامبر ۲۰۲۶ "
        "یکسان‌سازی شده است. عدد داخل کروشه در متن به شمارهٔ همین فهرست اشاره دارد. پیوند وب‌سایت‌های "
        "متغیر، نسخهٔ سند یا تاریخ تلفیقی را همراه تاریخ دسترسی نشان می‌دهد؛ «آخرین نسخه» جایگزین تاریخ نشده است.", "",
        "> **جایگاه سند مهم است.** Regulation و Statutory Instrument متن قانون‌اند؛ Hotlist ابزار اداری "
        "کانادا، نظرات SCCNFP/SCCS/SAG-CS و نتیجه‌گیری‌های CIR ارزیابی یا توصیهٔ علمی‌اند، و راهنمای "
        "FDA یا ICH الزام قانونی عمومی برای هر بازار نیست. استاندارد ISO نیز تا وقتی قانون، قرارداد یا "
        "پروندهٔ فنی به آن ارجاع ندهد، جای ارزیابی ایمنی محصول را نمی‌گیرد. هیچ سقف عددی عمومی AHA/BHA "
        "برای ایران بدون سند رسمی قابل استعلام به متن منتقل نشده است.", "",
    ]
    last = None
    run_starts = [s["id"] for index, s in enumerate(SOURCES)
                  if index == 0 or s["section"] != SOURCES[index - 1]["section"]]
    assert run_starts == list(RUN_TITLES)
    assert len(set(RUN_TITLES.values())) == len(RUN_TITLES)
    for s in SOURCES:
        if s["section"] != last:
            last = s["section"]
            lines += [f"## {RUN_TITLES[s['id']]}", ""]
        num = str(s["id"]).translate(FA_DIGITS)
        lines.append(f"{num}. <span dir=\"ltr\">{s['citation']}</span>")
        if s.get("doi"):
            lines.append(f"   DOI: `{s['doi']}`" + (f"؛ PMID: `{s['pmid']}`" if s.get("pmid") else "") + ".")
        elif s.get("pmid"):
            lines.append(f"   PMID: `{s['pmid']}`.")
        if s.get("isbn"):
            lines.append(f"   ISBN چاپ: `{s['isbn']}`.")
        if s["url"]:
            lines.append(f"   پیوند: <{s['url']}> (تاریخ دسترسی: {ACCESS}).")
        if s["note"]:
            lines.append(f"   *دامنهٔ استناد:* {s['note']}.")
        lines.append("")
    (OUT / "chapitres/16-manabe.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {len(SOURCES)} verified/normalized sources and chapter 16")


if __name__ == "__main__":
    main()
