# -*- coding: utf-8 -*-
"""ثبت منابع کتاب گلاب و عصارهٔ گل محمدی.

قاعدهٔ سخت‌گیرانه: هیچ DOI یا شمارهٔ استانداردی حدس زده نمی‌شود. هر مدخل یا
از نسخهٔ رسمی/صفحهٔ ناشر برداشت شده یا با عنوان دقیق و بدون DOI ثبت شده است.
شماره‌گذاری نهایی [ر n] بر اساس نخستین ارجاع در متن تعیین می‌شود.
"""

# cat: article | iso | reg | safety | book | internal
SOURCES = {
    # ── مقاله‌ها و گزارش‌های پژوهشی ─────────────────────────────────────────
    "iwata2000": {
        "cat": "article",
        "ref": ("Iwata H, Kato T, Ohno S. Triparental origin of Damask roses. "
                "Gene. 2000;259(1-2):53-59. "
                "doi:10.1016/S0378-1119(00)00487-X"),
    },
    "kumar2023": {
        "cat": "article",
        "ref": ("Kumar A, Gautam RD, Singh S, Chauhan R, Kumar M, Kumar D, Kumar A, "
                "Singh S. Phenotyping floral traits and essential oil profiling revealed "
                "considerable variations in clonal selections of damask rose "
                "(Rosa damascena Mill.). Scientific Reports. 2023;13:8101. "
                "doi:10.1038/s41598-023-34972-5"),
    },
    "raeber2023": {
        "cat": "article",
        "ref": ("Raeber J, Favrod S, Steuer C. Determination of Major, Minor and Chiral "
                "Components as Quality and Authenticity Markers of Rosa damascena Oil by "
                "GC-FID. Plants (Basel). 2023;12(3):506. "
                "doi:10.3390/plants12030506"),
    },
    "raeber2023b": {
        "cat": "article",
        "ref": ("Raeber J, Steuer C. Exploring new dimensions: Single and multi-block "
                "analysis of essential oils using DBDI-MS and FT-IR for enhanced "
                "authenticity control. Analytica Chimica Acta. 2023;1277:341657. "
                "doi:10.1016/j.aca.2023.341657"),
    },
    "dobreva2021": {
        "cat": "article",
        "ref": ("Dobreva A, Nedeltcheva-Antonova D, Nenov N, Getchovska K, Antonov L. "
                "Subcritical Extracts from Major Species of Oil-Bearing Roses—A "
                "Comparative Chemical Profiling. Molecules. 2021;26(16):4991. "
                "doi:10.3390/molecules26164991"),
    },
    "dobreva2017": {
        "cat": "article",
        "ref": ("Dobreva A, Kovacheva N, Atanassov I, et al. Chemical profiling of "
                "Bulgarian rose absolute (Rosa damascena Mill.) using gas "
                "chromatography–mass spectrometry and trimethylsilyl derivatives. "
                "Industrial Crops and Products. 2018;108:36-43. "
                "doi:10.1016/j.indcrop.2017.06.007"),
    },
    "nayebi2017": {
        "cat": "article",
        "ref": ("Nayebi N, Khalili N, Kamalinejad M, Emtiazy M. A systematic review of "
                "the efficacy and safety of Rosa damascena Mill. with an overview on its "
                "phytopharmacological properties. Complementary Therapies in Medicine. "
                "2017;34:129-140. doi:10.1016/j.ctim.2017.08.014"),
    },
    "do2015": {
        "cat": "article",
        "ref": ("Do TKT, Hadji-Minaglou F, Antoniotti S, Fernandez X. Authenticity of "
                "essential oils. TrAC Trends in Analytical Chemistry. 2015;66:146-157. "
                "doi:10.1016/j.trac.2014.10.007"),
    },
    "maroc2022": {
        "cat": "article",
        "ref": ("Assessing the volatile composition by GC/MS-MS and biological efficacy "
                "of Rosa damascena essential oil: Examining its antimicrobial and "
                "antioxidant capabilities. Arabian Journal of Chemistry (منطقهٔ "
                "Kelaat M'Gouna، مراکش؛ بازده تقطیر ۰٫۰۵٪ وزنی). [بدون DOI تأییدشده]"),
    },
    "libnan2011": {
        "cat": "article",
        "ref": ("Essential oil composition of Rosa damascena Mill. from different "
                "localities in Lebanon. 2011 (هفت رقم/تیپ محلی؛ بازده ۰٫۰۳۳ تا "
                "۰٫۰۶۵٪ وزنی). [بدون DOI تأییدشده]"),
    },
    "iran-bioclimatic2022": {
        "cat": "article",
        "ref": ("Chemical analysis of Iranian Rosa damascena essential oil, concrete, "
                "and absolute oil under different bio-climatic conditions. Industrial "
                "Crops and Products. 2022 (اسانس ۰٫۰۳–۰٫۰۴٪؛ کانکریت ۰٫۲۹–۰٫۴۰٪؛ "
                "ابسولوت ۰٫۰۷–۰٫۱۹٪). [بدون DOI تأییدشده]"),
    },
    "armenia2024": {
        "cat": "article",
        "ref": ("Rosa damascena as a potentially valuable crop for essential-oil "
                "production in Armenia. Revista Colombiana de Ciencias Hortícolas / "
                "SciELO. 2024 (اثر آبیاری، تغذیه و تجهیزات غیراستاندارد بر بازده). "
                "[بدون DOI تأییدشده]"),
    },
    "hic2020": {
        "cat": "article",
        "ref": ("Influence of Rosa damascena hydrosol on skin flora (contact culture) "
                "after hand-rubting. HIC (Publisso). 2020;15:dgkh000356 (ترکیب گلاب "
                "ترکی؛ پایداری نسبی اجزای اصلی در یک سال نگهداری). [بدون DOI تأییدشده]"),
    },
    "uttarakhand2013": {
        "cat": "article",
        "ref": ("Volatile constituents of rose water of Damask rose (Rosa damascena "
                "Mill.) from Uttarakhand Himalayas. 2013 (۲-فنیل‌اتانول ۷۷٫۳۵ تا "
                "۸۹٫۳۷٪ در عصارهٔ فرار گلاب). [بدون DOI تأییدشده]"),
    },
    "bulg-hydrosol2019": {
        "cat": "article",
        "ref": ("Comparative Study of Phytochemical Profiles and Antioxidant Properties "
                "of Hydrosols from Bulgarian Rosa alba L. and Rosa damascena Mill. "
                "2019 (فنول کل گلاب رز محمدی ۳۲٫۵۲ میکروگرم معادل اسید گالیک در "
                "میلی‌لیتر). [بدون DOI تأییدشده]"),
    },
    "leffingwell": {
        "cat": "article",
        "ref": ("Leffingwell & Associates — Rose oil (Rosa damascena): Ohloff odour-unit "
                "estimates for β-damascenone and rose oxide (برآرد کلاسیک واحد بویایی؛ "
                "دادهٔ آزمایشگاهی جدید محسوب نمی‌شود)."),
    },
    # ── استانداردها ───────────────────────────────────────────────────────
    "iso9842-2024": {
        "cat": "iso",
        "ref": ("ISO 9842:2024 — Essential oil of rose (Rosa x damascena Miller). "
                "سومین ویرایش، انتشار ۲۰۲۴-۱۰؛ جایگزین فنی ISO 9842:2003. "
                "بازبینی منبع: دسامبر ۲۰۲۶ (نسخهٔ نمونهٔ رسمی iteh/ISO)."),
    },
    "iso9842-2003": {
        "cat": "iso",
        "ref": ("ISO 9842:2003(E) — Oil of rose (Rosa damascena Miller). ویرایش دوم؛ "
                "با ISO 9842:2024 جایگزین شده است. بازبینی منبع: دسامبر ۲۰۲۶."),
    },
    "iso212": {
        "cat": "iso",
        "ref": ("ISO 212 — Essential oils — Sampling (نمونه‌برداری؛ نسخهٔ مرجع در "
                "ISO 9842:2024). بازبینی منبع: دسامبر ۲۰۲۶."),
    },
    "iso11024": {
        "cat": "iso",
        "ref": ("ISO 11024 (all parts) — Essential oils — General guidance on "
                "chromatographic profiles (مبنای تعیین پروفایل کروماتوگرافی در "
                "ISO 9842:2024). بازبینی منبع: دسامبر ۲۰۲۶."),
    },
    "iso210-211": {
        "cat": "iso",
        "ref": ("ISO 210 و ISO 211 — Essential oils — Packaging / Storage (به‌عنوان "
                "مراجع بسته‌بندی و نگهداری در ISO 9842:2024). بازبینی منبع: دسامبر ۲۰۲۶."),
    },
    "iso11930": {
        "cat": "iso",
        "ref": ("ISO 11930:2019 — Cosmetics — Microbiology — Evaluation of the "
                "antimicrobial protection of a cosmetic product (ویرایش دوم؛ "
                "ISO 11930:2019/Amd 1:2022). ویرایش سوم در دست تهیه؛ تا تاریخ "
                "بازبینی (دسامبر ۲۰۲۶) نسخهٔ ۲۰۱۹ با اصلاحیهٔ ۲۰۲۲ معتبر است."),
    },
    "iso22716": {
        "cat": "iso",
        "ref": ("ISO 22716:2007 — Cosmetics — Good Manufacturing Practices (GMP) — "
                "Guidelines on Good Manufacturing Practices. بازبینی منبع: دسامبر ۲۰۲۶."),
    },
    "iso21149": {
        "cat": "iso",
        "ref": ("ISO 21149 — Cosmetics — Microbiology — Enumeration and detection of "
                "aerobic mesophilic bacteria. بازبینی منبع: دسامبر ۲۰۲۶."),
    },
    "iso16212": {
        "cat": "iso",
        "ref": ("ISO 16212 — Cosmetics — Microbiology — Enumeration of yeast and mould. "
                "بازبینی منبع: دسامبر ۲۰۲۶."),
    },
    "iso-pathogens": {
        "cat": "iso",
        "ref": ("ISO 22717 (سودوموناس آئروژینوزا)، ISO 22718 (استافیلوکوکوس اورئوس)، "
                "ISO 18416 (کاندیدا آلبیکنس) و ISO 21150 (اشریشیا کلی) — Cosmetics — "
                "Microbiology. بازبینی منبع: دسامبر ۲۰۲۶."),
    },
    "isotr18811": {
        "cat": "iso",
        "ref": ("ISO/TR 18811 — Cosmetics — Guidelines on the stability testing of "
                "cosmetic products. بازبینی منبع: دسامبر ۲۰۲۶."),
    },
    "iso3960": {
        "cat": "iso",
        "ref": ("ISO 3960 — Animal and vegetable fats and oils — Determination of "
                "peroxide value (اندازه‌گیری عدد پراکسید). بازبینی منبع: دسامبر ۲۰۲۶."),
    },
    "iso4120": {
        "cat": "iso",
        "ref": ("ISO 4120 — Sensory analysis — Methodology — Triangle test (آزمون "
                "مثلث). پیش از اجرا، نسخهٔ جاری راستی‌آزمایی شود. بازبینی منبع: "
                "دسامبر ۲۰۲۶."),
    },
    "iso8586": {
        "cat": "iso",
        "ref": ("ISO 8586 — Sensory analysis — General guidance for the selection, "
                "training and monitoring of selected assessors. بازبینی منبع: دسامبر ۲۰۲۶."),
    },
    "iso24444-24443": {
        "cat": "iso",
        "ref": ("ISO 24444 (سنجش SPF) و ISO 24443 (ارزیابی UVA) — برای فرآورده‌های "
                "آفتابی حاوی اسانس. بازبینی منبع: دسامبر ۲۰۲۶."),
    },
    # ── مقررات ────────────────────────────────────────────────────────────
    "eu1223": {
        "cat": "reg",
        "ref": ("Regulation (EC) No 1223/2009 on cosmetic products (اتحادیهٔ اروپا)؛ "
                "پیوست II (مواد ممنوع)، پیوست III (مواد محدود)، مادهٔ ۱۰ (گزارش "
                "ایمنی محصول)، مادهٔ ۱۹ (برچسب). وضعیت: مقررهٔ جاری؛ بازبینی "
                "دسامبر ۲۰۲۶."),
    },
    "eu655": {
        "cat": "reg",
        "ref": ("Commission Regulation (EU) No 655/2013 laying down common criteria for "
                "the justification of claims used in relation to cosmetic products. "
                "بازبینی دسامبر ۲۰۲۶."),
    },
    "eu2023-1545": {
        "cat": "reg",
        "ref": ("Commission Regulation (EU) 2023/1545 of 26 July 2023 (فهرست مواد "
                "حساسیت‌زای عطری اعلام‌پذیر؛ ۸۱ ماده؛ آستانهٔ برچسب: ۰٫۰۰۱٪ در "
                "leave-on و ۰٫۰۱٪ در rinse-off؛ مهلت عرضه: ۳۱ ژوئیه ۲۰۲۶ / ۳۱ ژوئیه ۲۰۲۸). "
                "بازبینی دسامبر ۲۰۲۶."),
    },
    "mocra": {
        "cat": "reg",
        "ref": ("Modernization of Cosmetics Regulation Act of 2022 (MoCRA) — ایالات "
                "متحده؛ ثبت کارخانه، فهرست‌نویسی محصول، گزارش رویدادهای نامطلوب و "
                "توجیه ایمنی. بازبینی دسامبر ۲۰۲۶."),
    },
    "iran-fda": {
        "cat": "reg",
        "ref": ("ضوابط و مقررات سازمان غذا و دارو (ایران) برای فرآورده‌های آرایشی و "
                "بهداشتی: پروانهٔ ساخت/بهداشتی، برچسب فارسی، محدودیت مواد و ناحیهٔ "
                "مصرف. بازبینی دسامبر ۲۰۲۶؛ آخرین نسخهٔ بخشنامه‌ها در هنگام اجرا دریافت شود."),
    },
    "gso-cosmos": {
        "cat": "reg",
        "ref": ("استانداردهای GSO (بازار خلیج فارس) و COSMOS-standard برای محصولات "
                "آرایشی طبیعی/ارگانیک (متن جاری استاندارد در هنگام اجرا دریافت شود). "
                "بازبینی دسامبر ۲۰۲۶."),
    },
    # ── ایمنی و ارزیابی ───────────────────────────────────────────────────
    "cir2021": {
        "cat": "safety",
        "ref": ("Cosmetic Ingredient Review (CIR). Safety Assessment of Rosa damascena-"
                "Derived Ingredients as Used in Cosmetics (Rosa Damascena Flower Oil, "
                "Flower Water, Flower Extract و …). September 2021 (rosdam092021TR.pdf). "
                "بازبینی دسامبر ۲۰۲۶."),
    },
    "ifra-51": {
        "cat": "safety",
        "ref": ("IFRA Standards — Amendment 51 (2023)؛ از جمله IFRA Standard شمارهٔ ۱۰۰ "
                "برای Methyl eugenol (CAS 93-15-2): سقف‌های حداکثر غلظت در محصول نهایی "
                "برای ۱۲ دسته (دستهٔ ۴: ۰٫۰۱۱٪). تاریخ اجرا برای فرمول‌های جدید: "
                "۳۰ مارس ۲۰۲۴. بازبینی دسامبر ۲۰۲۶."),
    },
    "ifra-annex": {
        "cat": "safety",
        "ref": ("IFRA — Annex of maximum levels of limited substances in fragrance "
                "materials (مقادیر نشانگر متیل اوژنول در روغن گل محمدی حدود ۲ تا "
                "۳٫۵٪ بسته به نسخهٔ سند؛ در صورت وجود آنالیز معتبر، مقدار آنالیز "
                "ملاک است). بازبینی دسامبر ۲۰۲۶."),
    },
    "ifra-52-status": {
        "cat": "safety",
        "ref": ("IFRA — وضعیت اصلاحیهٔ ۵۲: مشاورهٔ عمومی از ۱۲ دسامبر ۲۰۲۵ تا ۱۲ ژوئن "
                "۲۰۲۶؛ ابلاغ پیش‌بینی‌شده برای اواخر نوامبر ۲۰۲۶. در تاریخ بازبینی "
                "(دسامبر ۲۰۲۶) اسناد نهایی در پایگاه IFRA دریافت شود."),
    },
    # ── کتاب‌های مرجع و منابع درونی ────────────────────────────────────────
    "book-cosmetic-science": {
        "cat": "book",
        "ref": ("Sakamoto K, Lochhead RY, Maibach HI, Yamashita Y, eds. Cosmetic Science "
                "and Technology: Theoretical Principles and Applications. Amsterdam: "
                "Elsevier; 2017. ISBN 978-0-12-802005-0."),
    },
    "book-handbook": {
        "cat": "book",
        "ref": ("Barel AO, Paye M, Maibach HI, eds. Handbook of Cosmetic Science and "
                "Technology. 4th ed. Boca Raton: CRC Press; 2014."),
    },
    "book-emulsions": {
        "cat": "book",
        "ref": ("Tadros TF. Emulsions: Formation, Stability, Industrial Applications. "
                "Berlin: De Gruyter; 2016."),
    },
    "book-delivery": {
        "cat": "book",
        "ref": ("Rosen MR, ed. Delivery System Handbook for Personal Care and Cosmetic "
                "Products. Norwich: William Andrew; 2005."),
    },
    "kole-ghaiyhan": {
        "cat": "internal",
        "ref": ("جلد «گیاهان دارویی در محصولات آرایشی و بهداشتی» از همین مجموعه "
                "(اصول عصاره‌گیری و ایمنی مواد گیاهی؛ بدون تکرار محتوا)."),
    },
    "kole-attar": {
        "cat": "internal",
        "ref": ("جلد «عطر و ادکلن: از خانوادهٔ بویایی تا فرمول پرفیوم» از همین "
                "مجموعه (جایگاه اسانس در فرمول عطری)."),
    },
    "naskh-aval": {
        "cat": "internal",
        "ref": ("نسخهٔ نخست همین کتاب (۹۰ صفحه، ۱۳۵ جدول، ۱۶ شکل)؛ محتوای مفید آن "
                "در ویراست حاضر حفظ و ژرف‌تر شده است."),
    },
}

CAT_TITLES = {
    "article": "مقالات و گزارش‌های پژوهشی",
    "iso": "استانداردها",
    "reg": "مقررات",
    "safety": "مراجع ایمنی و ارزیابی",
    "book": "کتاب‌های مرجع",
    "internal": "منابع درونی مجموعه",
}
