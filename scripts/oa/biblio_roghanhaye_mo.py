#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""کتاب‌شناسی مرجع کتاب «روغن‌های گیاهی مو» (slug: roghanhaye-giahi-mo-fa).

قاعدهٔ تدوین
-----------
* DOI تنها برای مقاله‌هایی درج شده که فرادادهٔ آن‌ها با Crossref
  (api.crossref.org/works/<doi>) تطبیق داده شده است. رشته‌های `pubmed:` و
  `jcr:` شناسهٔ کتاب‌شناختی‌اند و DOI نیستند؛ در فصل منابع به‌صورت «PMID» و
  «J Cosmet Sci» ذکر می‌شوند، نه به‌شکل doi.
* کتاب‌ها، استانداردهای ISO/Codex و اسناد مقرراتی DOI ندارند و نباید داشته باشند.
* هر ارجاع [Rnnn] در متن باید کلید متناظر در این فایل داشته باشد؛
  `scripts/verifier-roghanhaye-giahi-mo-fa.py` این را می‌سنجد.

این فایل فقط داده است؛ فصل منابع از روی آن ساخته می‌شود
(`--render-biblio`) تا شماره‌ها و متن هرگز از هم جدا نشوند.
"""
from __future__ import annotations

# (شناسه، دسته، متن کتاب‌شناختی، DOI یا شناسهٔ دیگر، یادداشت کاربرد)
ENTRIES: list[tuple[str, str, str, str | None, str]] = [
    # ── کتاب‌های مرجع ────────────────────────────────────────────────
    ("R001", "کتاب مرجع", "Robbins CR. Chemical and Physical Behavior of Human Hair. 5th ed. Berlin: Springer; 2012.", None, "ساختار کوتیکول و کورتکس، آب‌گریزی سطحی و رفتار مکانیکی الیاف"),
    ("R002", "کتاب مرجع", "Bouillon C, Wilkinson J (eds). The Science of Hair Care. 2nd ed. Boca Raton: CRC Press; 2005.", None, "فیزیولوژی مو، فرمولاسیون شامپو و محصولات مراقبتی"),
    ("R003", "کتاب مرجع", "Bhushan B (ed). Biophysics of Human Hair: Structural, Nanomechanical and Nanotribological Studies. Berlin: Springer; 2010.", None, "نانوسختی، اصطکاک و آزمون‌های مکانیکی ساقه"),
    ("R004", "کتاب مرجع", "Frankel EN. Lipid Oxidation. 2nd ed. Cambridge: Woodhead Publishing; 2012.", None, "سازوکار اکسیداسیون لیپید، هیدروپراکسید و عملکرد آنتی‌اکسیدان"),
    ("R005", "کتاب مرجع", "Gunstone FD (ed). Vegetable Oils in Food Technology: Composition, Properties and Uses. 2nd ed. Oxford: Wiley-Blackwell; 2011.", None, "ترکیب اسید چرب و پایداری روغن‌های گیاهی"),
    ("R006", "کتاب مرجع", "Gunstone FD, Harwood JL, Dijkstra AJ (eds). The Lipid Handbook. 3rd ed. Boca Raton: CRC Press; 2007.", None, "شیمی لیپیدها و جدول‌های خواص فیزیکی"),
    ("R007", "کتاب مرجع", "Shahidi F (ed). Bailey's Industrial Oil and Fat Products. 6th ed. Hoboken: Wiley; 2005.", None, "استخراج، تصفیه، بوگیری و کنترل کیفیت صنعتی"),
    ("R008", "کتاب مرجع", "Sakamoto K, Lochhead RY, Maibach HI, Yamashita Y (eds). Cosmetic Science and Technology: Theoretical Principles and Applications. Amsterdam: Elsevier; 2017.", None, "چارچوب علم آرایشی و عملکرد مواد اولیه"),
    ("R009", "کتاب مرجع", "Barel AO, Paye M, Maibach HI (eds). Handbook of Cosmetic Science and Technology. 4th ed. Boca Raton: CRC Press; 2014.", None, "امولینت‌ها، ارزیابی کارایی و ایمنی"),
    ("R010", "کتاب مرجع", "Draelos ZD. Cosmetics and Dermatologic Problems and Solutions. 3rd ed. Boca Raton: CRC Press; 2011.", None, "مرز ادعای آرایشی و بالینی در پوست سر"),
    ("R011", "کتاب مرجع", "Tadros TF. Emulsions: Formation, Stability, Industrial Applications. Berlin: De Gruyter; 2016.", None, "پایداری امولسیون و نقش فاز روغنی"),
    ("R012", "کتاب مرجع", "Wiechers JW (ed). Science and Applications of Skin Delivery Systems. Carol Stream: Allured Publishing; 2008.", None, "نفوذ مواد از فاز روغنی به پوست"),
    ("R013", "کتاب مرجع", "Rowe RC, Sheskey PJ, Quinn ME (eds). Handbook of Pharmaceutical Excipients. 6th ed. London: Pharmaceutical Press; 2009.", None, "مشخصات کمک‌فرمول‌ها و ناسازگاری‌ها"),
    ("R014", "کتاب مرجع", "Rosen MR (ed). Delivery System Handbook for Personal Care and Cosmetic Products. Norwich: William Andrew; 2005.", None, "سامانه‌های حمل و سازگاری مواد"),
    ("R015", "کتاب مرجع", "Akoh CC, Min DB (eds). Food Lipids: Chemistry, Nutrition, and Biotechnology. 3rd ed. Boca Raton: CRC Press; 2008.", None, "اکسیداسیون، آنتی‌اکسیدان و رفتار حرارتی لیپیدها"),
    ("R016", "کتاب مرجع", "O'Brien RD. Fats and Oils: Formulating and Processing for Applications. 3rd ed. Boca Raton: CRC Press; 2009.", None, "فرآوری صنعتی روغن و اثر آن بر کیفیت"),
    ("R017", "کتاب مرجع", "Lodén M, Maibach HI (eds). Dry Skin and Moisturizers: Chemistry and Function. Boca Raton: CRC Press; 2000.", None, "نرم‌کنندگی، پوشانندگی و اندازه‌گیری آب‌گیری پوست"),
    ("R018", "کتاب مرجع", "Wertz PW. Lipids and barrier function of the skin. Acta Dermato-Venereologica (مروری).", None, "لیپیدهای سد پوستی و نقش آن‌ها"),
    ("R019", "کتاب مرجع", "United States Pharmacopeial Convention. USP General Chapter <401> Fats and Fixed Oils; European Pharmacopoeia 2.5.1, 2.5.4, 2.5.6. Strasbourg: EDQM.", None, "شاخص‌های فارماکوپه‌ای چربی‌ها"),
    ("R020", "کتاب مرجع", "American Oil Chemists' Society. Official Methods and Recommended Practices of the AOCS. 7th ed. Urbana: AOCS; 2017.", None, "روش‌های مرجع اندازه‌گیری شاخص‌های روغن"),

    # ── مقاله‌های داوری‌شده: ساقهٔ مو و نفوذ ────────────────────────
    ("R021", "مقالهٔ داوری‌شده", "Rele AS, Mohile RB. Effect of mineral oil, sunflower oil, and coconut oil on prevention of hair damage. Journal of Cosmetic Science. 2003;54(2):175–192.", "pubmed:12715094", "کاهش افت پروتئین ساقه با روغن نارگیل در مقایسه با آفتابگردان و روغن معدنی"),
    ("R022", "مقالهٔ داوری‌شده", "Rele AS, Mohile RB. Effect of coconut oil on prevention of hair damage. Part I. Journal of Cosmetic Science. 1999;50:327–339.", None, "نخستین گزارش کاهش آسیب ساقه با روغن نارگیل"),
    ("R023", "مقالهٔ داوری‌شده", "Ruetsch SB, Kamath YK, Rele AS, Mohile RB. Secondary ion mass spectrometric investigation of penetration of coconut and mineral oils into human hair fibers: relevance to hair damage. Journal of Cosmetic Science. 2001;52(3):169–184.", "pubmed:11413497", "ردیابی نفوذ روغن نارگیل و روغن معدنی در الیاف با SIMS"),
    ("R024", "مقالهٔ داوری‌شده", "Keis K, Persaud D, Kamath YK, Rele AS. Investigation of penetration abilities of various oils into human hair fibers. International Journal of Cosmetic Science. 2005;27:349.", "doi:10.1111/j.1467-2494.2006.00304_4.x", "مقایسهٔ توان نفوذ چند روغن در الیاف مو"),
    ("R025", "مقالهٔ داوری‌شده", "Hornby SB, Appa Y, Ruetsch S, Kamath Y. Mapping penetration of cosmetic compounds into hair fibers using time-of-flight secondary ion mass spectrometry (TOF-SIMS). International Journal of Cosmetic Science. 2005;27:319–320.", "doi:10.1111/j.0142-5463.2005.00278_3.x", "نقشه‌برداری TOF-SIMS از توزیع مواد در فیبر"),
    ("R026", "مقالهٔ داوری‌شده", "Kaushik V, Kumar A, Gosvami NN, et al. Benefit of coconut-based hair oil via hair porosity quantification. International Journal of Cosmetic Science. 2021;43(6):680–690.", "doi:10.1111/ics.12774", "کاهش تخلخل سطحی الیاف پس از مصرف روغن نارگیل"),
    ("R027", "مقالهٔ داوری‌شده", "Sharifi N, Hamedeyazdan S, Shokri J, Monajjemzadeh F. Argan oil as a pretreatment of human hair before exposure to oxidative damage: attenuated total reflectance and protein loss studies. Journal of Cosmetic Dermatology. 2022;21(10):5010–5017.", "doi:10.1111/jocd.14885", "کاهش افت پروتئین و تغییر طیف ATR در موی پیش‌تیمارشده با آرگان"),
    ("R028", "مقالهٔ داوری‌شده", "Phong C, Lee V, Yale K, Sung C, Mesinkovska N. Coconut, castor, and argan oil for hair in skin of color patients: a systematic review. Journal of Drugs in Dermatology. 2022;21(7):751–757.", "doi:10.36849/JDD.6972", "مرور نظام‌مند شواهد نارگیل، کرچک و آرگان در مو"),
    ("R029", "مقالهٔ داوری‌شده", "Panahi Y, Taghizadeh M, Marzony ET, Sahebkar A. Rosemary oil vs minoxidil 2% for the treatment of androgenetic alopecia: a randomized comparative trial. SKINmed. 2015;13(1):15–21.", "pubmed:25842469", "کارآزمایی مقایسه‌ای رزماری و مینوکسیدیل ۲٪ بدون گروه پلاسبو"),
    ("R030", "مقالهٔ داوری‌شده", "Hay IC, Jamieson M, Ormerod AD. Randomized trial of aromatherapy: successful treatment for alopecia areata. Archives of Dermatology. 1998;134(11):1349–1352.", "pubmed:9828867", "کارآزمایی اسانس‌تراپی در آلوپسی آره‌آتا با گروه شاهد"),
    ("R031", "مقالهٔ داوری‌شده", "Oh JY, Park MA, Kim YC. Peppermint oil promotes hair growth without toxic signs. Toxicological Research. 2014;30(4):297–304.", "doi:10.5487/TR.2014.30.4.297", "مطالعهٔ حیوانی (موش) روغن نعناع؛ غیرقابل تعمیم مستقیم به انسان"),
    ("R032", "مقالهٔ داوری‌شده", "Satchell AC, Saurajen A, Bell C, Barnetson RS. Treatment of dandruff with 5% tea tree oil shampoo. Journal of the American Academy of Dermatology. 2002;47(6):852–855.", "pubmed:12451368", "کارآزمایی شامپوی اسانس چای درخت ۵٪ در شورهٔ خفیف"),
    ("R033", "مقالهٔ داوری‌شده", "Henley DV, Lipson N, Korach KS, Bloch CA. Prepubertal gynecomastia linked to lavender and tea tree oils. New England Journal of Medicine. 2007;356(5):479–485.", "doi:10.1056/NEJMoa064725", "مورد‌سری‌های ژنیکوماستی و اسانس اسطوخودوس/چای درخت"),
    ("R034", "مقالهٔ داوری‌شده", "Koyama T, Kobayashi K, Hama T, Murakami K, Ogawa R. Standardized scalp massage results in increased hair thickness by inducing stretching forces to dermal papilla cells in the subcutaneous tissue. Eplasty. 2016;16:e8.", "pubmed:26865944", "ماساژ استاندارد پوست سر و ضخامت مو (نه اثر رشد ناشی از روغن)"),
    ("R035", "مقالهٔ داوری‌شده", "Cho YH, Lee SY, Jeong DW, et al. Effect of pumpkin seed oil on hair growth in men with androgenetic alopecia: a randomized, double-blind, placebo-controlled trial. Evidence-Based Complementary and Alternative Medicine. 2014;2014:549721.", "doi:10.1155/2014/549721", "روغن تخم‌کدو با مصرف خوراکی، کارآزمایی دوسوکور"),
    ("R036", "مقالهٔ داوری‌شده", "Sharquie KE, Al-Obaidi HK. Onion juice (Allium cepa L.), a new topical treatment for alopecia areata. Journal of Dermatology. 2002;29(6):343–346.", "pubmed:12126069", "آب پیاز موضعی در آلوپسی آره‌آتا (نه روغن)"),
    ("R037", "مقالهٔ داوری‌شده", "Ahmed A, Alali AM, Abdullah E, Alharbi MN, Alayoubi HM. Herbal remedies for hair loss: a review of efficacy and safety. Skin Appendage Disorders. 2025.", "doi:10.1159/000542876", "مرور درمان‌های گیاهی ریزش مو و کیفیت شواهد"),

    # ── مقاله‌های داوری‌شده: آرگان، جوجوبا، زیتون ─────────────────
    ("R038", "مقالهٔ داوری‌شده", "Rabbaa S, et al. Argan oil: chemical composition, extraction process, and quality control. Frontiers in Nutrition. 2021;8:804587.", "doi:10.3389/fnut.2021.804587", "پروفایل اسید چرب، توکوفرول و استرول آرگان"),
    ("R039", "مقالهٔ داوری‌شده", "Taribak C, et al. Quality of cosmetic argan oil extracted by supercritical fluid extraction from Argania spinosa L. Journal of Chemistry. 2013;2013:408194.", "doi:10.1155/2013/408194", "عدد اسیدی، پراکسید و یدی روغن آرگان آرایشی"),
    ("R040", "مقالهٔ داوری‌شده", "Hilali M, et al. Detection of argan oil adulteration using quantitative campesterol GC-analysis. Journal of the American Oil Chemists' Society. 2007;84:761–764.", "doi:10.1007/s11746-007-1084-y", "کمپسترول به‌عنوان نشانگر اختلاط آرگان"),
    ("R041", "مقالهٔ داوری‌شده", "Authentication of argan (Argania spinosa L.) oil using novel DNA-based approaches: detection of olive and soybean oils as potential adulterants. Foods. 2022;11(16):2498.", "doi:10.3390/foods11162498", "ردیابی DNA اختلاط در آرگان"),
    ("R042", "مقالهٔ داوری‌شده", "Gad HA, Roberts A, Hamzi SH, et al. Jojoba oil: an updated comprehensive review on chemistry, pharmaceutical uses, and toxicity. Polymers. 2021;13(11):1711.", "doi:10.3390/polym13111711", "شیمی موم مایع جوجوبا و سم‌شناسی"),
    ("R043", "مقالهٔ داوری‌شده", "Oxidative stability and antioxidant activity of crude jojoba oil. BPB Reports. 2022;5(6):121–124.", "doi:10.1248/bpbreports.5.6_121", "پایداری اکسیداتیو جوجوبا در مقایسه با روغن‌های دیگر"),
    ("R044", "مقالهٔ داوری‌شده", "Oxidative stability and kinetics of oxidation of rosehip, sunflower, olive and jojoba oils. Antioxidants. 2026;15(5):646.", "doi:10.3390/antiox15050646", "سینتیک اکسیداسیون و همبستگی با PUFA"),
    ("R045", "مقالهٔ داوری‌شده", "Perillo MA, Maestri DM. Surface behavior of jojoba oil alone or in mixtures with soybean oil. Colloids and Surfaces A. 2005;256:199–205.", "doi:10.1016/j.colsurfa.2004.12.050", "رفتار سطحی و پخش‌شوندگی جوجوبا"),
    ("R046", "مقالهٔ داوری‌شده", "Jiménez-Sánchez A, et al. Therapeutic properties and use of extra virgin olive oil in clinical nutrition: a narrative review and literature update. Nutrients. 2022;14(7):1440.", "doi:10.3390/nu14071440", "اجزای فرعی زیتون و شواهد بالینی (عمدتاً تغذیه‌ای)"),
    ("R047", "مقالهٔ داوری‌شده", "Olive oil minor lipophilic constituents: unsaponifiable fraction, squalene, tocopherols and pigments. Nutrients. 2026;18(21):3466.", "doi:10.3390/nu18213466", "اسکوالن، توکوفرول و رنگدانه‌های زیتون"),

    # ── مقاله‌های داوری‌شده: پوست، سد پوستی و ارزیابی حسی ─────────
    ("R048", "مقالهٔ داوری‌شده", "Danby SG, Andrew PV, Kay LJ, et al. Enhancement of stratum corneum lipid structure improves skin barrier function and protects against irritation in adults with dry, eczema-prone skin. British Journal of Dermatology. 2022;186(5):813–825.", "doi:10.1111/bjd.20955", "نقش ترکیب لیپیدی در سد پوستی و تحریک‌پذیری"),
    ("R049", "مقالهٔ داوری‌شده", "Spada F, Barnes TM, Greive KA. Skin hydration is significantly increased by a cream formulated to mimic natural skin lipids. Clinical, Cosmetic and Investigational Dermatology. 2018;11:497–505.", "doi:10.2147/CCID.S177697", "اندازه‌گیری آب‌گیری پوست با کورنئومتری"),
    ("R050", "مقالهٔ داوری‌شده", "Lodén M. The increase in skin hydration after application of emollients with different amounts of lipids. Acta Dermato-Venereologica. 1992;72:327–330.", "doi:10.2340/0001555572327330", "رابطهٔ مقدار لیپید و آب‌گیری پوست"),
    ("R051", "مقالهٔ داوری‌شده", "Verdier-Sévrain S, Bonté F. Skin hydration: a review on its molecular mechanisms. Journal of Cosmetic Dermatology. 2007;6:75–82.", "doi:10.1111/j.1473-2165.2007.00300.x", "سازوکار مولکولی آب‌گیری و پوشانندگی"),
    ("R052", "مقالهٔ داوری‌شده", "Huynh A, Garcia AG, Young LK, et al. Measurements meet perceptions: rheology–texture–sensory relations when using green, bio-derived emollients in cosmetic emulsions. International Journal of Cosmetic Science. 2021;43(1):1–11.", "doi:10.1111/ics.12661", "رابطهٔ رئولوژی، بافت و حس مصرفی امولینت‌ها"),
    ("R053", "مقالهٔ داوری‌شده", "Parente ME, et al. Study of sensory properties of emollients used in cosmetics and their correlation with physicochemical properties. International Journal of Cosmetic Science. 2005;27:354.", "doi:10.1111/j.1467-2494.2005.00289_3.x", "دسته‌بندی حسی امولینت‌ها"),
    ("R054", "مقالهٔ داوری‌شده", "Bekker M, Webber GV, Louw NR. Relating rheological measurements to primary and secondary skin feeling when mineral-based and Fischer-Tropsch wax-based cosmetic emulsions and jellies are applied to the skin. International Journal of Cosmetic Science. 2013;35:354–361.", "doi:10.1111/ics.12050", "حس اولیه و ثانویهٔ محصول"),
    ("R055", "مقالهٔ داوری‌شده", "Effect of compositions in nanostructured lipid carriers (NLC) on skin hydration and occlusion. International Journal of Nanomedicine. 2013;8:13–22.", "doi:10.2147/IJN.S35648", "پوشانندگی و آب‌گیری سامانه‌های لیپیدی"),

    # ── مقاله‌های داوری‌شده: اکسیداسیون و آنتی‌اکسیدان ─────────────
    ("R056", "مقالهٔ داوری‌شده", "Terao J, Matsushita S. The peroxidizing effect of α-tocopherol on autoxidation of methyl linoleate in bulk phase. Lipids. 1986;21:255–260.", "doi:10.1007/BF02536407", "اثر پرواکسیدان آلفا-توکوفرول در غلظت بالا"),
    ("R057", "مقالهٔ داوری‌شده", "Peers KE, Coxon DT, Chan HWS. Autoxidation of methyl linolenate and methyl linoleate: the effect of α-tocopherol. Journal of the Science of Food and Agriculture. 1981;32:908–916.", "doi:10.1002/jsfa.2740320908", "وابستگی اثر توکوفرول به غلظت و بستر"),
    ("R058", "مقالهٔ داوری‌شده", "Frankel EN, Gardner HW. Effect of α-tocopherol on the volatile thermal decomposition products of methyl linoleate hydroperoxides. Lipids. 1989;24:603–608.", "doi:10.1007/BF02535076", "محصولات تجزیهٔ هیدروپراکسید و بوی تند"),
    ("R059", "مقالهٔ داوری‌شده", "Frankel EN. Review. Recent advances in lipid oxidation. Journal of the Science of Food and Agriculture. 1991;54:495–511.", "doi:10.1002/jsfa.2740540402", "مرور سازوکار اکسیداسیون و اثر آنتی‌اکسیدان‌ها"),
    ("R060", "مقالهٔ داوری‌شده", "Smyk B. Singlet oxygen autoxidation of vegetable oils: evidences for lack of synergy between β-carotene and tocopherols. Food Chemistry. 2015;182:209–216.", "doi:10.1016/j.foodchem.2015.02.127", "اکسیداسیون نوری و نقش کاروتنوئید"),
    ("R061", "مقالهٔ داوری‌شده", "Pasquali RC, Bregni C, Taurozzi MP. New values of the required hydrophilic-lipophilic balance for oil in water emulsions of solid fatty acids and alcohols. Journal of Dispersion Science and Technology. 2008.", "doi:10.1080/01932690802540517", "مقادیر HLB مورد نیاز برای امولسیون‌سازی"),
    ("R062", "مقالهٔ داوری‌شده", "Investigation utilizing the HLB concept for the development of moisturizing cream and lotion: in-vitro characterization and stability evaluation. Cosmetics. 2020;7(2):43.", "doi:10.3390/cosmetics7020043", "کاربرد عملی HLB در توسعهٔ کرم"),

    # ── استانداردهای رسمی ──────────────────────────────────────────
    ("R063", "استاندارد رسمی", "ISO 660:2020. Animal and vegetable fats and oils — Determination of acid value and acidity. Geneva: ISO.", None, "عدد اسیدی"),
    ("R064", "استاندارد رسمی", "ISO 3960:2017. Animal and vegetable fats and oils — Determination of peroxide value — iodometric (visual) endpoint determination. Geneva: ISO.", None, "عدد پراکسید"),
    ("R065", "استاندارد رسمی", "ISO 3961:2018. Animal and vegetable fats and oils — Determination of iodine value. Geneva: ISO.", None, "عدد یدی"),
    ("R066", "استاندارد رسمی", "ISO 3657:2023. Animal and vegetable fats and oils — Determination of saponification value. Geneva: ISO.", None, "عدد صابونی"),
    ("R067", "استاندارد رسمی", "ISO 6885:2016. Animal and vegetable fats and oils — Determination of anisidine value. Geneva: ISO.", None, "عدد آنیسیدین و محاسبهٔ TOTOX"),
    ("R068", "استاندارد رسمی", "ISO 6886:2016. Animal and vegetable fats and oils — Determination of oxidative stability (accelerated oxidation test). Geneva: ISO.", None, "آزمون اکسیداسیون تسریع‌شده (OSI)"),
    ("R069", "استاندارد رسمی", "ISO 12966-1/-2/-4. Animal and vegetable fats and oils — Gas chromatography of fatty acid methyl esters. Geneva: ISO.", None, "پروفایل اسید چرب با گاز کروماتوگرافی"),
    ("R070", "استاندارد رسمی", "ISO 3596:2000. Animal and vegetable fats and oils — Determination of unsaponifiable matter. Geneva: ISO.", None, "بخش غیرصابونی‌شونده"),
    ("R071", "استاندارد رسمی", "ISO 12228-1:2014. Animal and vegetable fats and oils — Determination of individual and total sterols contents — Gas chromatographic method. Geneva: ISO.", None, "پروفایل استرولی و اصالت‌سنجی"),
    ("R072", "استاندارد رسمی", "ISO 9936:2016. Animal and vegetable fats and oils — Determination of tocopherol and tocotrienol contents by HPLC. Geneva: ISO.", None, "اندازه‌گیری توکوفرول‌ها"),
    ("R073", "استاندارد رسمی", "ISO 662:2016 و ISO 934:1980. Animal and vegetable fats and oils — Determination of moisture and volatile matter; determination of water content. Geneva: ISO.", None, "رطوبت و مواد فرار"),
    ("R074", "استاندارد رسمی", "ISO 661:2006. Animal and vegetable fats and oils — Preparation of test sample. Geneva: ISO.", None, "آماده‌سازی نمونهٔ آزمون"),
    ("R075", "استاندارد رسمی", "Codex Alimentarius Commission. CXS 33-1981 (Rev.): Standard for Olive Oils and Olive Pomace Oils. Rome: FAO/WHO.", None, "بازهٔ رسمی پروفایل اسید چرب و شاخص‌های زیتون"),
    ("R076", "استاندارد رسمی", "International Olive Council. Trade standard applying to olive oils and olive-pomace oils (COI/T.15/NC). Madrid: IOC.", None, "تعریف درجه‌های بکر و تصفیه‌شدهٔ زیتون"),
    ("R077", "استاندارد رسمی", "Codex Alimentarius Commission. CXS 210-1999: Standard for Named Vegetable Oils. Rome: FAO/WHO.", None, "بازه‌های مرجع چند روغن گیاهی نام‌دار"),
    ("R078", "استاندارد رسمی", "ISO 22716:2007. Cosmetics — Good Manufacturing Practices (GMP) — Guidelines on Good Manufacturing Practices. Geneva: ISO.", None, "الزامات تولید و مستندسازی بچ"),
    ("R079", "استاندارد رسمی", "ISO/TR 18811:2018. Cosmetics — Guidelines on the stability testing of cosmetic products. Geneva: ISO.", None, "طراحی پروتکل پایداری"),
    ("R080", "استاندارد رسمی", "ISO 11930:2019. Cosmetics — Microbiology — Evaluation of the antimicrobial protection of a cosmetic product. Geneva: ISO.", None, "آزمون چالش میکروبی"),
    ("R081", "استاندارد رسمی", "ISO 29621:2017. Cosmetics — Microbiology — Guidelines for the risk assessment and identification of microbiologically low-risk products. Geneva: ISO.", None, "توجیه ریسک میکروبی پایین در محصول بی‌آب"),
    ("R082", "استاندارد رسمی", "ISO 16128-1:2016 و ISO 16128-2:2017. Cosmetics — Guidelines on technical definitions and criteria for natural and organic cosmetic ingredients and products. Geneva: ISO.", None, "تعریف فنی «طبیعی» و سهم طبیعی"),
    ("R083", "استاندارد رسمی", "ISO 5492:2008, ISO 8586:2012, ISO 11136:2014, ISO 13299:2016. Sensory analysis — Vocabulary, assessor selection and training, hedonic tests, sensory profile. Geneva: ISO.", None, "اصول ارزیابی حسی و پروفایل توصیفی"),
    ("R084", "استاندارد رسمی", "ISO 17516:2014. Cosmetics — Microbiology — Microbiological limits. Geneva: ISO.", None, "حدود میکروبی محصول نهایی"),

    # ── مقررات و اسناد رسمی ────────────────────────────────────────
    ("R085", "سند رسمی", "European Parliament and Council. Regulation (EC) No 1223/2009 on cosmetic products. Official Journal of the European Union, L 342, 22.12.2009.", None, "پروندهٔ اطلاعات محصول، برچسب، PAO"),
    ("R086", "سند رسمی", "European Commission. Commission Regulation (EU) No 655/2013 laying down common criteria for the justification of claims used in relation to cosmetic products. OJ L 190, 11.7.2013.", None, "شش معیار مشترک توجیه ادعا"),
    ("R087", "سند رسمی", "European Commission. Technical document on the scope and application of Regulation (EU) No 655/2013.", None, "راهنمای اجرای ادعاها"),
    ("R088", "سند رسمی", "European Commission. Commission Regulation (EU) 2023/1545 amending Regulation (EC) No 1223/2009 as regards labelling of fragrance allergens. OJ L 188, 27.7.2023.", None, "فهرست مواد حساسیت‌زای عطری و آستانهٔ برچسب"),
    ("R089", "سند رسمی", "European Parliament and Council. Regulation (EC) No 1272/2008 on classification, labelling and packaging of substances and mixtures (CLP). OJ L 353, 31.12.2008.", None, "طبقه‌بندی و برگهٔ ایمنی مواد اولیه"),
    ("R090", "سند رسمی", "United States Congress. Modernization of Cosmetics Regulation Act of 2022 (MoCRA). Consolidated Appropriations Act, 2023.", None, "ثبت تأسیسات، فهرست مواد و گزارش رویداد جدی"),
    ("R091", "سند رسمی", "US Food and Drug Administration. 21 CFR Parts 700, 701, 740 (cosmetic labelling; prohibited ingredients).", None, "برچسب‌گذاری و مواد ممنوع در آمریکا"),
    ("R092", "سند رسمی", "سازمان غذا و دارو، ادارهٔ کل فرآورده‌های آرایشی و بهداشتی: ضوابط ثبت، برچسب‌گذاری و کنترل فرآورده‌های آرایشی و بهداشتی (متن جاری).", None, "بازار ایران؛ الزام بازبینی نسخهٔ جاری"),
    ("R093", "سند رسمی", "GCC Standardization Organization. GSO cosmetic product standards and labelling requirements (مجموعهٔ جاری).", None, "بازارهای شورای همکاری خلیج فارس"),
    ("R094", "سند رسمی", "National Medical Products Administration (NMPA), China. Regulations on supervision and administration of cosmetics; measures for registration and notification.", None, "ثبت و اعلام محصول در چین"),
    ("R095", "سند رسمی", "ASEAN Cosmetic Committee. ASEAN Cosmetic Directive and annexes (متن جاری).", None, "هماهنگ‌سازی مقررات جنوب شرق آسیا"),

    # ── ارزیابی ایمنی و منابع سازمانی ──────────────────────────────
    ("R096", "ارزیابی ایمنی", "Cosmetic Ingredient Review Expert Panel. Final report: safety assessment of Simmondsia Chinensis (Jojoba) Seed Oil, Jojoba Seed Wax, hydrogenated jojoba oil and related ingredients. Washington: CIR; 2008.", None, "ایمنی جوجوبا تا ۱۰۰٪ در محصولات پوستی"),
    ("R097", "ارزیابی ایمنی", "Cosmetic Ingredient Review Expert Panel. Safety assessment of Olea europaea (Olive)-derived ingredients as used in cosmetics: final report. Washington: CIR.", None, "ایمنی مواد مشتق از زیتون"),
    ("R098", "ارزیابی ایمنی", "Cosmetic Ingredient Review. Safety assessments of plant-derived fatty acid oils as used in cosmetics (مجموعهٔ جاری). Washington: CIR.", None, "چارچوب ارزیابی ایمنی روغن‌های گیاهی"),
    ("R099", "ارزیابی ایمنی", "Scientific Committee on Consumer Safety. Notes of guidance for the testing of cosmetic ingredients and their safety evaluation, 12th revision. Luxembourg: European Commission; 2023.", None, "مستندسازی ایمنی و روش‌های جایگزین حیوانی"),
    ("R100", "ارزیابی ایمنی", "Scientific Committee on Consumer Safety. Opinion on fragrance allergens in cosmetic products. European Commission.", None, "پایهٔ علمی فهرست آلرژن‌های عطری"),
    ("R101", "ارزیابی ایمنی", "International Fragrance Association. IFRA Standards (متن جاری) and Code of Practice. Geneva: IFRA.", None, "سقف مصرف مواد عطری"),
    ("R102", "منبع سازمانی", "European Commission. CosIng — database for information on cosmetic substances and ingredients.", None, "نام‌گذاری INCI و وضعیت مقرراتی"),
    ("R103", "منبع سازمانی", "Personal Care Products Council. International Cosmetic Ingredient Dictionary and Handbook (wINCI). Washington: PCPC.", None, "نام‌گذاری رسمی INCI"),
    ("R104", "منبع سازمانی", "AOCS Lipid Library. Urbana: American Oil Chemists' Society.", None, "منبع آموزشی رسمی شیمی چربی‌ها"),
    ("R105", "منبع سازمانی", "World Health Organization. WHO good manufacturing practices for pharmaceutical products: main principles. Geneva: WHO.", None, "اصول مشترک مستندسازی و کیفیت"),
]

BIB = {e[0]: {"id": e[0], "cat": e[1], "texte": e[2], "doi": e[3], "note": e[4]} for e in ENTRIES}

CATEGORIES: list[tuple[str, list[str]]] = [
    ("كتاب‌های مرجع", ["کتاب مرجع"]),
    ("مقاله‌های داوری‌شده", ["مقالهٔ داوری‌شده"]),
    ("استانداردهای رسمی", ["استاندارد رسمی"]),
    ("مقررات و اسناد رسمی", ["سند رسمی"]),
    ("ارزیابی ایمنی و منابع سازمانی", ["ارزیابی ایمنی", "منبع سازمانی"]),
]


def doi_or_id(entry: dict) -> str:
    """رشتهٔ شناسه را برای نمایش آماده می‌کند؛ pubmed/jcr هرگز «DOI» نامیده نمی‌شوند."""
    v = entry["doi"]
    if not v:
        return ""
    if v.startswith("doi:"):
        return f"DOI: {v[4:]}"
    if v.startswith("pubmed:"):
        return f"PMID: {v[7:]}"
    return v


def ligne(entry: dict) -> str:
    ident = doi_or_id(entry)
    tail = f" {ident}." if ident else ""
    return f"[{entry['id']}] {entry['texte']}{tail}"


if __name__ == "__main__":
    print(len(BIB), "منبع؛", sum(1 for e in BIB.values() if (e["doi"] or "").startswith("doi:")), "DOI")
