#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""کتابشناسی تأییدشدهٔ کتاب «روغن زیتون، آرگان و جوجوبا».

قاعدهٔ تدوین: DOI تنها برای مقالاتی درج شده که مشخصات آن‌ها از طریق جستجوی
کتابشناختی (بازبینی ۱۱ دسامبر ۲۰۲۶) تأیید شده است. برای کتابها، استانداردها و
اسناد رسمی، بهجای DOI ساختگی، نام کامل مرجع و ناشر/مرجع صادرکننده ذکر میشود.
"""

# (شناسه، دسته، متن کتابشناختی، DOI یا None، یادداشت کاربرد)
_ENTRIES = [
    # ── کتابهای مرجع ──────────────────────────────────────────────
    ("R001", "کتاب مرجع", "Sakamoto K, Lochhead RY, Maibach HI, Yamashita Y (eds). Cosmetic Science and Technology: Theoretical Principles and Applications. Amsterdam: Elsevier; 2017.", None, "چارچوب کلی علم آرایشی و عملکرد مواد اولیه"),
    ("R002", "کتاب مرجع", "Barel AO, Paye M, Maibach HI (eds). Handbook of Cosmetic Science and Technology. 4th ed. Boca Raton: CRC Press; 2014.", None, "امولینتها، ارزیابی پوست و ایمنی"),
    ("R003", "کتاب مرجع", "Tadros TF. Emulsions: Formation, Stability, Industrial Applications. Berlin: De Gruyter; 2016.", None, "ترمودینامیک و پایداری امولسیونها"),
    ("R004", "کتاب مرجع", "McClements DJ. Food Emulsions: Principles, Practices, and Techniques. 3rd ed. Boca Raton: CRC Press; 2015.", None, "مکانیزمهای جدایش و نقش قطرات"),
    ("R005", "کتاب مرجع", "Schramm LL. Emulsions, Foams, and Suspensions: Fundamentals and Applications. Weinheim: Wiley-VCH; 2005.", None, "رئولوژی سامانههای پراکنده"),
    ("R006", "کتاب مرجع", "Frankel EN. Lipid Oxidation. 2nd ed. Cambridge: Woodhead Publishing; 2012.", None, "سازوکار اکسیداسیون و آنتیاکسیدانها"),
    ("R007", "کتاب مرجع", "Gunstone FD (ed). Vegetable Oils in Food Technology: Composition, Properties and Uses. 2nd ed. Oxford: Wiley-Blackwell; 2011.", None, "ترکیب اسید چرب روغنهای گیاهی"),
    ("R008", "کتاب مرجع", "Gunstone FD, Harwood JL, Dijkstra AJ (eds). The Lipid Handbook. 3rd ed. Boca Raton: CRC Press; 2007.", None, "شیمی لیپیدها و جدولهای خواص"),
    ("R009", "کتاب مرجع", "Shahidi F (ed). Bailey's Industrial Oil and Fat Products. 6th ed. Hoboken: Wiley; 2005.", None, "استخراج، تصفیه و کنترل کیفیت صنعتی"),
    ("R010", "کتاب مرجع", "Draelos ZD. Cosmetics and Dermatologic Problems and Solutions. 3rd ed. Boca Raton: CRC Press; 2011.", None, "مرز ادعای آرایشی و بالینی"),
    ("R011", "کتاب مرجع", "Lodén M, Maibach HI (eds). Dry Skin and Moisturizers: Chemistry and Function. Boca Raton: CRC Press.", None, "نرمکننده، مرطوبکننده و پوشانندگی"),
    ("R012", "کتاب مرجع", "Rosen MR (ed). Delivery System Handbook for Personal Care and Cosmetic Products. Norwich: William Andrew; 2005.", None, "سامانههای حمل و سازگاری مواد"),
    ("R013", "کتاب مرجع", "Schueller R, Romanowski P (eds). Multifunctional Cosmetics. New York: Marcel Dekker; 2002.", None, "طراحی چندمنظورهٔ فاز روغنی"),
    ("R014", "کتاب مرجع", "Wiechers JW (ed). Science and Applications of Skin Delivery Systems. Carol Stream: Allured Publishing; 2008.", None, "اثر فاز روغنی بر توزیع مواد روی پوست"),
    ("R015", "کتاب مرجع", "Rowe RC, Sheskey PJ, Quinn ME (eds). Handbook of Pharmaceutical Excipients. 6th ed. London: Pharmaceutical Press; 2009.", None, "مشخصات کمکفرمولها و ناسازگاریها"),
    ("R016", "کتاب مرجع", "American Oil Chemists' Society. Official Methods and Recommended Practices of the AOCS. 7th ed. Urbana: AOCS; 2017.", None, "روشهای مرجع اندازهگیری شاخصهای روغن"),
    ("R017", "کتاب مرجع", "United States Pharmacopeial Convention. USP General Chapter <401> Fats and Fixed Oils. USP–NF.", None, "شاخصهای فارماکوپهای چربیها"),
    ("R018", "کتاب مرجع", "Council of Europe. European Pharmacopoeia, general chapters 2.5.1 (acid value), 2.5.4 (iodine value), 2.5.6 (saponification value). Strasbourg: EDQM.", None, "روشهای تیتریمتری فارماکوپه"),

    # ── مقالات داوری‌شده با DOI تأییدشده ──────────────────────────
    ("R019", "مقالهٔ داوری‌شده", "Rabbaa S, et al. Argan Oil: Chemical Composition, Extraction Process, and Quality Control. Frontiers in Nutrition. 2021;8:804587.", "10.3389/fnut.2021.804587", "پروفایل اسید چرب، توکوفرولها و استرولهای آرگان"),
    ("R020", "مقالهٔ داوری‌شده", "Taribak C, et al. Quality of Cosmetic Argan Oil Extracted by Supercritical Fluid Extraction from Argania spinosa L. Journal of Chemistry. 2013;2013:408194.", "10.1155/2013/408194", "عدد اسیدی، پراکسید و یدی روغن آرگان آرایشی"),
    ("R021", "مقالهٔ داوری‌شده", "Gunning Y, Jackson AJ, Colmer J, et al. High-throughput screening of argan oil composition and authenticity using benchtop 1H NMR. Magnetic Resonance in Chemistry.", "10.1002/mrc.5023", "غربالگری اصالت با NMR رومیزی"),
    ("R022", "مقالهٔ داوری‌شده", "Hilali M, et al. Detection of Argan Oil Adulteration Using Quantitative Campesterol GC-Analysis. Journal of the American Oil Chemists' Society. 2007;84:761–764.", "10.1007/s11746-007-1084-y", "کمپسترول بهعنوان نشانگر اختلاط"),
    ("R023", "مقالهٔ داوری‌شده", "Authentication of Argan (Argania spinosa L.) Oil Using Novel DNA-Based Approaches: Detection of Olive and Soybean Oils as Potential Adulterants. Foods. 2022;11(16):2498.", "10.3390/foods11162498", "ردیابی DNA روغن زیتون و سویا در آرگان"),
    ("R024", "مقالهٔ داوری‌شده", "Gad HA, Roberts A, Hamzi SH, et al. Jojoba Oil: An Updated Comprehensive Review on Chemistry, Pharmaceutical Uses, and Toxicity. Polymers. 2021;13(11):1711.", "10.3390/polym13111711", "مرجع جامع شیمی موم مایع جوجوبا"),
    ("R025", "مقالهٔ داوری‌شده", "Oxidative Stability and Antioxidant Activity of Crude Jojoba Oil. BPB Reports. 2022;5(6):121–124.", "10.1248/bpbreports.5.6_121", "دورهٔ القا و پایداری جوجوبا در برابر ۲۳ روغن دیگر"),
    ("R026", "مقالهٔ داوری‌شده", "Oxidative Stability and Kinetics of Oxidation of Rosehip, Sunflower, Olive and Jojoba Oils. Antioxidants. 2026;15(5):646.", "10.3390/antiox15050646", "سینتیک اکسیداسیون و همبستگی با PUFA"),
    ("R027", "مقالهٔ داوری‌شده", "Perillo MA, Maestri DM. Surface behavior of jojoba oil alone or in mixtures with soybean oil. Colloids and Surfaces A. 2005;256:199–205.", "10.1016/j.colsurfa.2004.12.050", "رفتار تکلایه و ترشوندگی جوجوبا"),
    ("R028", "مقالهٔ داوری‌شده", "Frankel EN. Review. Recent advances in lipid oxidation. Journal of the Science of Food and Agriculture. 1991;54:495–511.", "10.1002/jsfa.2740540402", "مرجع کلاسیک سازوکار رادیکالی"),
    ("R029", "مقالهٔ داوری‌شده", "Terao J, Matsushita S. The peroxidizing effect of α-tocopherol on autoxidation of methyl linoleate in bulk phase. Lipids. 1986;21:255–260.", "10.1007/BF02536407", "هشدار دربارهٔ غلظت بالای آلفاتوکوفرول"),
    ("R030", "مقالهٔ داوری‌شده", "Peers KE, Coxon DT, Chan HWS. Autoxidation of methyl linolenate and methyl linoleate: the effect of α-tocopherol. Journal of the Science of Food and Agriculture. 1981;32:898–904.", "10.1002/jsfa.2740320908", "نسبت سرعت اکسیداسیون اسیدهای چرب"),
    ("R031", "مقالهٔ داوری‌شده", "Frankel EN, Gardner HW. Effect of α-tocopherol on the volatile thermal decomposition products of methyl linoleate hydroperoxides. Lipids. 1989;24:603–608.", "10.1007/BF02535076", "محصولات ثانویهٔ اکسیداسیون"),
    ("R032", "مقالهٔ داوری‌شده", "Smyk B. Singlet oxygen autoxidation of vegetable oils: evidences for lack of synergy between β-carotene and tocopherols. Food Chemistry. 2015;182:209–216.", "10.1016/j.foodchem.2015.02.127", "فتواکسیداسیون و اثر کاروتنوئیدها"),
    ("R033", "مقالهٔ داوری‌شده", "Verdier-Sévrain S, Bonté F. Skin hydration: a review on its molecular mechanisms. Journal of Cosmetic Dermatology. 2007;6:75–82.", "10.1111/j.1473-2165.2007.00300.x", "NMF، لیپیدهای لاملار و TEWL"),
    ("R034", "مقالهٔ داوری‌شده", "Danby SG, Andrew PV, Kay LJ, et al. Enhancement of stratum corneum lipid structure improves skin barrier function and protects against irritation in adults with dry, eczema-prone skin. British Journal of Dermatology. 2022;186:875–886.", "10.1111/bjd.20955", "شواهد انسانی دربارهٔ لیپیدهای سد پوستی"),
    ("R035", "مقالهٔ داوری‌شده", "Effect of compositions in nanostructured lipid carriers (NLC) on skin hydration and occlusion. International Journal of Nanomedicine. 2013;8:13–22.", "10.2147/IJN.S35648", "اندازهگیری پوشانندگی و هیدراتاسیون"),
    ("R036", "مقالهٔ داوری‌شده", "Spada F, Barnes TM, Greive KA. Skin hydration is significantly increased by a cream formulated to mimic natural skin lipids. Clinical, Cosmetic and Investigational Dermatology.", "10.2147/CCID.S177697", "تمایز پوشاننده، مرطوبکننده و نرمکننده"),
    ("R037", "مقالهٔ داوری‌شده", "Lodén M. The increase in skin hydration after application of emollients with different amounts of lipids. Acta Dermato-Venereologica. 1992;72:327–330.", "10.2340/0001555572327330", "نسبت کاهش تبخیر به مقدار لیپید"),
    ("R038", "مقالهٔ داوری‌شده", "Jiménez-Sánchez A, et al. Therapeutic Properties and Use of Extra Virgin Olive Oil in Clinical Nutrition: A Narrative Review and Literature Update. Nutrients. 2022;14(7):1440.", "10.3390/nu14071440", "بخش غیرصابونیشونده و توکوفرولهای زیتون"),
    ("R039", "مقالهٔ داوری‌شده", "Olive oil minor lipophilic constituents: unsaponifiable fraction, squalene, tocopherols and pigments. Nutrients. 2026;18(21):3466.", "10.3390/nu18213466", "بازهٔ اسکوالن و ترکیبات جزئی زیتون"),
    ("R040", "مقالهٔ داوری‌شده", "Keis K, Persaud D, Kamath YK, Rele AS. Investigation of penetration abilities of various oils into human hair fibers. International Journal of Cosmetic Science. 2006;28:78.", "10.1111/j.1467-2494.2006.00304_4.x", "چسبندگی مویین و نازکشدن فیلم روغن"),
    ("R041", "مقالهٔ داوری‌شده", "Hornby SB, Appa Y, Ruetsch S, Kamath Y. Mapping penetration of cosmetic compounds into hair fibers using time-of-flight secondary ion mass spectrometry. International Journal of Cosmetic Science. 2005;27:299.", "10.1111/j.0142-5463.2005.00278_3.x", "تفاوت نفوذ روغنهای تکغیراشباع و چندغیراشباع"),
    ("R042", "مقالهٔ داوری‌شده", "Kaushik V, Kumar A, Gosvami NN, et al. Benefit of coconut-based hair oil via hair porosity quantification. International Journal of Cosmetic Science. 2022;44:289–298.", "10.1111/ics.12774", "روششناسی اندازهگیری تخلخل ساقهٔ مو"),
    ("R043", "مقالهٔ داوری‌شده", "Investigation Utilizing the HLB Concept for the Development of Moisturizing Cream and Lotion: In-Vitro Characterization and Stability Evaluation. Cosmetics. 2020;7(2):43.", "10.3390/cosmetics7020043", "محدودیت عملی rHLB"),
    ("R044", "مقالهٔ داوری‌شده", "Pasquali RC, Bregni C, Taurozzi MP. New values of the required hydrophilic-lipophilic balance for oil in water emulsions of solid fatty acids and alcohols obtained from solubility parameter and dielectric constant values. Journal of Dispersion Science and Technology. 2009;30:328.", "10.1080/01932690802540517", "بازبینی مقادیر rHLB"),
    ("R045", "مقالهٔ داوری‌شده", "Huynh A, Garcia AG, Young LK, et al. Measurements meet perceptions: rheology–texture–sensory relations when using green, bio-derived emollients in cosmetic emulsions. International Journal of Cosmetic Science.", "10.1111/ics.12661", "رابطهٔ ویسکوزیته و حس مصرف"),
    ("R046", "مقالهٔ داوری‌شده", "Bekker M, Webber GV, Louw NR. Relating rheological measurements to primary and secondary skin feeling when mineral-based and Fischer-Tropsch wax-based cosmetic emulsions and jellies are applied to the skin. International Journal of Cosmetic Science. 2013;35:354–361.", "10.1111/ics.12050", "حس اولیه و ثانویهٔ پوست"),
    ("R047", "مقالهٔ داوری‌شده", "Emollients for cosmetic formulations: towards relationships between physico-chemical properties and sensory perceptions. Colloids and Surfaces A: Physicochemical and Engineering Aspects. 2017.", None, "کشش سطحی، گرانروی و پخش خودبهخودی"),
    ("R048", "مقالهٔ داوری‌شده", "Parente ME, et al. Study of sensory properties of emollients used in cosmetics and their correlation with physicochemical properties. International Journal of Cosmetic Science. 2005;27:354.", "10.1111/j.1467-2494.2005.00289_3.x", "دستهبندی حسی امولینتها"),

    # ── استانداردها ───────────────────────────────────────────────
    ("R049", "استاندارد رسمی", "Codex Alimentarius Commission. CXS 33-1981: Standard for Olive Oils and Olive Pomace Oils. Rome: FAO/WHO.", None, "بازهٔ رسمی پروفایل اسید چرب زیتون"),
    ("R050", "استاندارد رسمی", "International Olive Council. Trade Standard Applying to Olive Oils and Olive-Pomace Oils (COI/T.15/NC). Madrid: IOC.", None, "تعریف درجههای بکر و تصفیهشده"),
    ("R051", "استاندارد رسمی", "International Olive Council. COI/T.20/Doc. No 33: Determination of biophenols in olive oils by HPLC. Madrid: IOC.", None, "اندازهگیری ترکیبات فنولی"),
    ("R052", "استاندارد رسمی", "ISO 660:2020. Animal and vegetable fats and oils — Determination of acid value and acidity. Geneva: ISO.", None, "عدد اسیدی"),
    ("R053", "استاندارد رسمی", "ISO 3960. Animal and vegetable fats and oils — Determination of peroxide value — iodometric (visual) endpoint determination. Geneva: ISO.", None, "عدد پراکسید"),
    ("R054", "استاندارد رسمی", "ISO 3961. Animal and vegetable fats and oils — Determination of iodine value. Geneva: ISO.", None, "عدد یدی"),
    ("R055", "استاندارد رسمی", "ISO 3657. Animal and vegetable fats and oils — Determination of saponification value. Geneva: ISO.", None, "عدد صابونی"),
    ("R056", "استاندارد رسمی", "ISO 6885. Animal and vegetable fats and oils — Determination of anisidine value. Geneva: ISO.", None, "عدد آنیسیدین و TOTOX"),
    ("R057", "استاندارد رسمی", "ISO 6886. Animal and vegetable fats and oils — Determination of oxidative stability (accelerated oxidation test). Geneva: ISO.", None, "آزمون رنسیمات / OSI"),
    ("R058", "استاندارد رسمی", "ISO 12966-1, -2, -4. Animal and vegetable fats and oils — Gas chromatography of fatty acid methyl esters. Geneva: ISO.", None, "پروفایل اسید چرب با GC-FID"),
    ("R059", "استاندارد رسمی", "ISO 3596. Animal and vegetable fats and oils — Determination of unsaponifiable matter. Geneva: ISO.", None, "اندازهگیری بخش غیرصابونیشونده"),
    ("R060", "استاندارد رسمی", "ISO 12228-1. Animal and vegetable fats and oils — Determination of individual and total sterols contents — Gas chromatographic method. Geneva: ISO.", None, "پروفایل استرولی و اصالتسنجی"),
    ("R061", "استاندارد رسمی", "ISO 9936. Animal and vegetable fats and oils — Determination of tocopherol and tocotrienol contents by high-performance liquid chromatography. Geneva: ISO.", None, "پروفایل توکوفرولها"),
    ("R062", "استاندارد رسمی", "ISO 22716:2007. Cosmetics — Good Manufacturing Practices (GMP) — Guidelines on Good Manufacturing Practices. Geneva: ISO.", None, "الزامات تولید و مستندسازی"),
    ("R063", "استاندارد رسمی", "ISO 11930. Cosmetics — Microbiology — Evaluation of the antimicrobial protection of a cosmetic product. Geneva: ISO.", None, "آزمون چالش میکروبی"),
    ("R064", "استاندارد رسمی", "ISO/TR 18811:2011. Cosmetics — Guidelines on the stability testing of cosmetic products. Geneva: ISO.", None, "طراحی پروتکل پایداری"),
    ("R065", "استاندارد رسمی", "ISO 17516:2014. Cosmetics — Microbiology — Microbiological limits. Geneva: ISO.", None, "حدود میکروبی محصول نهایی"),
    ("R066", "استاندارد رسمی", "ISO 21149, ISO 16212, ISO 22718, ISO 22717, ISO 18416, ISO 21150. Cosmetics — Microbiology (شمارش و شناسایی ارگانیسمهای شاخص). Geneva: ISO.", None, "روشهای میکروبیولوژی"),
    ("R067", "استاندارد رسمی", "ISO 29621:2017. Cosmetics — Microbiology — Guidelines for the risk assessment and identification of microbiologically low-risk products. Geneva: ISO.", None, "توجیه حذف آزمون چالش در محصولات بیآب"),
    ("R068", "استاندارد رسمی", "ISO 16128-1:2016 و ISO 16128-2:2017. Cosmetics — Guidelines on technical definitions and criteria for natural and organic cosmetic ingredients and products. Geneva: ISO.", None, "تعریف فنی «طبیعی» و «ارگانیک»"),
    ("R069", "استاندارد رسمی", "ISO 5492, ISO 8586, ISO 11136. Sensory analysis — vocabulary, selection and training of assessors, general guidance for hedonic tests. Geneva: ISO.", None, "اصول ارزیابی حسی"),
    ("R070", "استاندارد رسمی", "COSMOS-standard AISBL. COSMOS-standard: Cosmetics Organic and Natural Standard (متن جاری). Brussels: COSMOS-standard AISBL.", None, "گواهی خصوصی طبیعی/ارگانیک"),

    # ── مقررات و اسناد رسمی ───────────────────────────────────────
    ("R071", "سند رسمی", "European Parliament and Council. Regulation (EC) No 1223/2009 on cosmetic products. Official Journal of the European Union, L 342, 22.12.2009.", None, "چارچوب اتحادیهٔ اروپا: PIF، برچسب، PAO"),
    ("R072", "سند رسمی", "European Commission. Commission Regulation (EU) No 655/2013 laying down common criteria for the justification of claims used in relation to cosmetic products. OJ L 190, 11.7.2013.", None, "شش معیار ادعا: انطباق قانونی، صداقت، پشتیبانی علمی و ..."),
    ("R073", "سند رسمی", "European Commission. Commission Regulation (EU) 2023/1545 amending Regulation (EC) No 1223/2009 as regards labelling of fragrance allergens. OJ L 188, 27.7.2023.", None, "افزودن مواد حساسیتزای عطری؛ آستانههای ۰٫۰۰۱٪ و ۰٫۰۱٪"),
    ("R074", "سند رسمی", "European Commission. Technical Document on the scope and application of Regulation (EU) No 655/2013 (منتشرشده در پایگاه رسمی کمیسیون).", None, "راهنمای اجرای ادعاها"),
    ("R075", "سند رسمی", "European Parliament and Council. Regulation (EC) No 1272/2008 on classification, labelling and packaging of substances and mixtures (CLP). OJ L 353, 31.12.2008.", None, "طبقهبندی مواد اولیه و برگهٔ ایمنی"),
    ("R076", "سند رسمی", "United States Congress. Modernization of Cosmetics Regulation Act of 2022 (MoCRA), enacted within the Consolidated Appropriations Act, 2023; FDA guidance documents.", None, "ثبت تأسیسات، فهرست محصول و گزارش رویدادهای جدی"),
    ("R077", "سند رسمی", "US Food and Drug Administration. 21 CFR Parts 700, 701 and 740 (cosmetic labelling and prohibited ingredients).", None, "برچسبگذاری آمریکا"),
    ("R078", "سند رسمی", "سازمان غذا و داروی جمهوری اسلامی ایران، ادارهٔ کل فرآوردههای آرایشی و بهداشتی: ضوابط و دستورالعملهای ثبت، برچسبگذاری و کنترل فرآوردههای آرایشی و بهداشتی (متون جاری منتشرشده تا تاریخ بازبینی).", None, "بازار ایران؛ لزوم بررسی متن جاری مرجع ملی"),
    ("R079", "سند رسمی", "GCC Standardization Organization (GSO). GSO standards for cosmetic products and labelling (مجموعهٔ استانداردهای جاری بازار خلیج فارس).", None, "بازارهای شورای همکاری خلیج فارس"),
    ("R080", "سند رسمی", "National Medical Products Administration (NMPA), China. Regulations on Supervision and Administration of Cosmetics and Measures for Administration of Cosmetic Registration and Notification.", None, "ثبت و اعلام محصول در چین"),

    # ── ارزیابی ایمنی و منابع سازمانی ─────────────────────────────
    ("R081", "ارزیابی ایمنی", "Cosmetic Ingredient Review Expert Panel. Final Report: Safety Assessment of Simmondsia Chinensis (Jojoba) Seed Oil, Jojoba Seed Wax, Hydrogenated Jojoba Oil and related ingredients. Washington: CIR; 2008.", None, "ایمنی جوجوبا تا ۱۰۰٪ در کرم دست و بدن"),
    ("R082", "ارزیابی ایمنی", "Cosmetic Ingredient Review Expert Panel. Safety Assessment of Olea europaea (Olive)-Derived Ingredients as Used in Cosmetics: Final Report. Washington: CIR; 2023.", None, "ایمنی ۱۶ مادهٔ مشتقشده از زیتون"),
    ("R083", "ارزیابی ایمنی", "Cosmetic Ingredient Review. Safety assessments of plant-derived fatty acid oils as used in cosmetics (مجموعهٔ گزارشهای جاری). Washington: CIR.", None, "چارچوب ارزیابی روغنهای گیاهی"),
    ("R084", "ارزیابی ایمنی", "Scientific Committee on Consumer Safety (SCCS). Notes of Guidance for the Testing of Cosmetic Ingredients and their Safety Evaluation, 12th revision. Luxembourg: European Commission; 2023.", None, "مستندسازی ایمنی و آزمونهای جایگزین"),
    ("R085", "ارزیابی ایمنی", "Scientific Committee on Consumer Safety. Opinion on fragrance allergens in cosmetic products. European Commission.", None, "پایهٔ علمی آییننامهٔ ۲۰۲۳/۱۵۴۵"),
    ("R086", "ارزیابی ایمنی", "International Fragrance Association (IFRA). IFRA Standards (متن جاری) و Code of Practice. Geneva: IFRA.", None, "سقف مواد عطری"),
    ("R087", "منبع سازمانی", "International Olive Council. World Olive Oil Figures و برگههای فنی استخراج و نگهداری. Madrid: IOC.", None, "زمینهٔ تولید و زنجیرهٔ تأمین زیتون"),
    ("R088", "منبع سازمانی", "Food and Agriculture Organization of the United Nations. Codex Alimentarius: Fats, oils and related products (بخش استانداردهای روغن). Rome: FAO.", None, "مرجع بینالمللی استانداردهای چربی"),
    ("R089", "منبع سازمانی", "European Commission. CosIng — European Commission database for information on cosmetic substances and ingredients.", None, "نامگذاری INCI و وضعیت مقرراتی"),
    ("R090", "منبع سازمانی", "Personal Care Products Council. International Cosmetic Ingredient Dictionary and Handbook (wINCI). Washington: PCPC.", None, "نام INCI روغنها"),
    ("R091", "منبع سازمانی", "World Health Organization. Good Manufacturing Practices for pharmaceuticals (اصول مشترک مستندسازی بچ). Geneva: WHO.", None, "الگوی کارت بچ و قابلیت ردیابی"),
    ("R092", "منبع سازمانی", "International Organization for Standardization. ISO 9001:2015 Quality management systems — Requirements. Geneva: ISO.", None, "کنترل اسناد و انحرافات"),
    ("R093", "منبع سازمانی", "United Nations. Globally Harmonized System of Classification and Labelling of Chemicals (GHS), متن جاری. Geneva: UNECE.", None, "برگهٔ اطلاعات ایمنی مواد"),
    ("R094", "منبع سازمانی", "AOCS Lipid Library (منبع آموزشی رسمی انجمن شیمیدانان روغن آمریکا). Urbana: AOCS.", None, "تعاریف شاخصها و روشها"),
    ("R095", "منبع سازمانی", "European Committee for Standardization. EN ISO 22716 و مستندات همراه GMP آرایشی. Brussels: CEN.", None, "همسوسازی GMP اروپا"),

    # ── منابع تکمیلی بدون DOI (کتاب/گزارش فنی) ────────────────────
    ("R096", "منبع تکمیلی", "Hamilton RJ (ed). Developments in Oils and Fats. London: Blackie Academic & Professional; 1995.", None, "تصفیه و بوگیری"),
    ("R097", "منبع تکمیلی", "O'Brien RD. Fats and Oils: Formulating and Processing for Applications. 3rd ed. Boca Raton: CRC Press; 2009.", None, "فرایندهای صنعتی روغن"),
    ("R098", "منبع تکمیلی", "Akoh CC, Min DB (eds). Food Lipids: Chemistry, Nutrition, and Biotechnology. 3rd ed. Boca Raton: CRC Press; 2008.", None, "شیمی تریگلیسرید و آنتیاکسیدان"),
    ("R099", "منبع تکمیلی", "Wertz PW. Lipids and barrier function of the skin. Acta Dermato-Venereologica (مقالهٔ مروری مجموعهای).", None, "لیپیدهای لایهٔ شاخی"),
    ("R100", "منبع تکمیلی", "Idson B. Emollients and cosmetic creams. Drug and Cosmetic Industry (مقالهٔ مروری کلاسیک).", None, "طبقهبندی تاریخی نرمکنندهها"),
    ("R101", "منبع تکمیلی", "Griffin WC. Classification of surface-active agents by HLB. Journal of the Society of Cosmetic Chemists. 1949.", None, "خاستگاه مفهوم HLB"),
    ("R102", "منبع تکمیلی", "Davies JT. A quantitative kinetic theory of emulsion type. Proceedings of the International Congress of Surface Activity. 1957.", None, "مبنای نظری HLB"),
    ("R103", "منبع تکمیلی", "Robbins CR. Chemical and Physical Behavior of Human Hair. 5th ed. Berlin: Springer; 2012.", None, "ساختار ساقهٔ مو و آسیب"),
    ("R104", "منبع تکمیلی", "Bhushan B (ed). Biophysics of Human Hair: Structural, Nanomechanical and Nanotribological Studies. Berlin: Springer; 2010.", None, "اصطکاک و براقیت مو"),
    ("R105", "منبع تکمیلی", "Lasic DD. Liposomes: From Physics to Applications. Amsterdam: Elsevier; 1993.", None, "سامانههای لیپیدی"),
    ("R106", "منبع تکمیلی", "Tadros TF (ed). Encyclopedia of Colloid and Interface Science. Berlin: Springer; 2013.", None, "واژهنامهٔ کلوئیدی"),
    ("R107", "منبع تکمیلی", "Morrison RT, Boyd RN. Organic Chemistry (مرجع آموزشی ساختار استرها و الکلهای چرب).", None, "شیمی آلی پایه"),
    ("R108", "منبع تکمیلی", "European Commission. Commission Recommendation 2006/647/EC on the efficacy of sunscreen products and the claims made relating thereto (الگوی روششناسی ادعا).", None, "الگوی مستندسازی ادعا"),
    ("R109", "منبع تکمیلی", "International Olive Council. COI/T.20/Doc. No 19: Spectrophotometric investigation in the ultraviolet (K232, K270). Madrid: IOC.", None, "شاخصهای اکسیداسیون زیتون"),
    ("R110", "منبع تکمیلی", "European Pharmacopoeia, general chapter 2.5.5 (peroxide value) و 2.5.6 (saponification value). Strasbourg: EDQM.", None, "روشهای آزمون چربی"),
]

BIB = {e[0]: {"id": e[0], "cat": e[1], "texte": e[2], "doi": e[3], "note": e[4]} for e in _ENTRIES}
ORDER = [e[0] for e in _ENTRIES]
CATEGORIES = [
    ("کتابها و مراجع بنیادی", ["کتاب مرجع", "منبع تکمیلی"]),
    ("مقالات داوری‌شده", ["مقالهٔ داوری‌شده"]),
    ("استانداردهای رسمی", ["استاندارد رسمی"]),
    ("مقررات و اسناد رسمی", ["سند رسمی"]),
    ("ارزیابی ایمنی و منابع سازمانی", ["ارزیابی ایمنی", "منبع سازمانی"]),
]


def entree(rid: str) -> dict:
    return BIB[rid]


def ligne_courte(rid: str) -> str:
    e = BIB[rid]
    doi = f" DOI: {e['doi']}." if e["doi"] else ""
    return f"[{rid}] {e['texte']}{doi} — {e['note']}."


if __name__ == "__main__":
    print(len(BIB), "منبع؛", sum(1 for e in BIB.values() if e["doi"]), "DOI تأییدشده")
