#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Rediger le livre «گلاب و عصارهٔ گل محمدی در فرمولاسیون» (slug golab-gol-mohammadi-fa).

جمع‌بندی از ماژول‌های `scripts/gol/`:
  * حل ارجاع‌های `[[key]]` به شمارهٔ فارسی [ر n] بر اساس نخستین ارجاع
  * تولید فصل منابع از `gol/sources.py`
  * نوشتن صفحات مقدماتی (حقوق، شناسنامه، دربارهٔ نویسنده)
  * راستی‌آزمایی: کلید ناشناخته، شماره‌گذاری تکراری جدول/شکل، جمع فرمول‌ها
  * نوشتن meta.json با آمار واقعی

Usage: /tmp/venv/bin/python scripts/rediger-golab-gol-mohammadi-fa.py
"""
from __future__ import annotations

import importlib
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))

from gol.sources import SOURCES, CAT_TITLES  # noqa: E402

BOOK = REPO / "content/livres/golab-gol-mohammadi-fa"
SLUG = "golab-gol-mohammadi-fa"
PERSIAN = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")


def fa_num(n) -> str:
    return str(n).translate(PERSIAN)


# ── مانیفست: (نام فایل، ماژول) به ترتیب کتاب ────────────────────────────────
MANIFEST = [
    ("00-pishgoftar.md", "gol.ch00"),
    ("01-giahshenasi-hoviyat.md", "gol.ch01"),
    ("02-az-gol-ta-faravareh.md", "gol.ch02"),
    ("03-tarkib-shimiayi.md", "gol.ch03"),
    ("04-mabani-taqtir.md", "gol.ch04"),
    ("05-tarrahi-frayand-taqtir.md", "gol.ch05"),
    ("06-golab-yekatchah-dovatchah.md", "gol.ch06"),
    ("07-olof-varzesh-baridard.md", "gol.ch07"),
    ("08-bazdeh-kheiliat-hessy.md", "gol.ch08"),
    ("09-mavad-farrar-shakhes.md", "gol.ch09"),
    ("10-tahlil-kontroul-kheiliat.md", "gol.ch10"),
    ("11-estandard-sazi-coa.md", "gol.ch11"),
    ("12-taghalob-esalat.md", "gol.ch12"),
    ("13-mikrobioloji-negahdari.md", "gol.ch13"),
    ("14-sazegari-hallalha.md", "gol.ch14"),
    ("15-paydari-rayheh-bastebandi.md", "gol.ch15"),
    ("16-karboord-mahsoolat.md", "gol.ch16"),
    ("17-eimani-mogarrat-barchasb.md", "gol.ch17"),
    ("18-kargah-formoula.md", "gol.ch18"),
    # 19-manabe.md تولید می‌شود؛ 20 و 21 ماژول‌اند
    ("20-vazhenameh.md", "gol.ch20"),
    ("21-payvastha.md", "gol.ch21"),
]

FRONT_MATTER = [
    "preliminaires/01-hoghogh.md",
    "preliminaires/02-shenasnameh.md",
    "preliminaires/03-darbareh-nevisande.md",
    "chapitres/00-pishgoftar.md",
]


def load_chapters() -> list[tuple[str, str]]:
    out = []
    for fname, mod in MANIFEST:
        m = importlib.import_module(mod)
        md = m.MD.strip() + "\n"
        out.append((fname, md))
    return out


# ── حل ارجاع‌ها ──────────────────────────────────────────────────────────────
CITE_RE = re.compile(r"\[\[([a-z0-9\-]+)\]\]")


def resolve_citations(chapters: list[tuple[str, str]]):
    order: list[str] = []
    for _, md in chapters:
        for k in CITE_RE.findall(md):
            if k not in SOURCES:
                raise SystemExit(f"ERROR: citation key unknown: {k}")
            if k not in order:
                order.append(k)
    # منابع مشورت‌شده اما بدون ارجاع در متن نیز فهرست می‌شوند
    for k in SOURCES:
        if k not in order:
            order.append(k)
    num = {k: i + 1 for i, k in enumerate(order)}

    def repl(m):
        return "[ر " + fa_num(num[m.group(1)]) + "]"

    return [(f, CITE_RE.sub(repl, md)) for f, md in chapters], num


def build_manabe(num: dict[str, int]) -> str:
    lines = ["# ۱۹. منابع",
             "",
             "شمارهٔ هر منبع، شمارهٔ ارجاع در متن است. هیچ DOI یا شمارهٔ استانداردی "
             "در این فصل حدس زده نشده است؛ مدخل‌های بدون DOI با عنوان دقیق و بدون "
             "افزودن شناسهٔ ساختگی ثبت شده‌اند. تاریخ بازبینی منابع و وضعیت "
             "مقرراتی: **دسامبر ۲۰۲۶**.",
             "",
             "![منابع و نقطه‌های بحرانی در یک نگاه](../images/svg/manabe-va-noqat.svg)",
             "",
             "**شکل ۱۹-۱.** منابع و نقطه‌های بحرانی در یک نگاه؛ کدام منبع، کدام "
             "تصمیم را پشتیبانی می‌کند. طراحی اختصاصی مجموعه؛ بازترسیم با ذکر "
             "منبع آزاد است. روابط کیفی‌اند و دادهٔ آزمایشگاهی جدید محسوب نمی‌شوند.",
             "",
             "## ۱۹-۱ روش انتخاب و راستی‌آزمایی منابع",
             "",
             "معیارهای ورود هر منبع به این فهرست: (۱) هویت قابل راستی‌آزمایی "
             "(DOI تأییدشده، شمارهٔ استاندارد رسمی، یا ناشر شناخته‌شده)؛ (۲) "
             "ارتباط مستقیم با موضوع (گل محمدی، فرآورده‌هایش، استاندارد، مقررات "
             "یا روش آزمون)؛ (۳) برچسب صادقانهٔ «بدون DOI تأییدشده» برای گزارش‌ها "
             "و پایگاه‌ها. منابع مروری مانند مجموعه‌مقالات رایگان MDPI به‌عنوان "
             "«مرور» معرفی شده‌اند نه «دادهٔ اولیه».",
             ""]
    by_cat: dict[str, list[tuple[int, str]]] = {c: [] for c in CAT_TITLES}
    for k, n in sorted(num.items(), key=lambda kv: kv[1]):
        by_cat[SOURCES[k]["cat"]].append((n, SOURCES[k]["ref"]))
    for cat, title in CAT_TITLES.items():
        items = by_cat.get(cat) or []
        if not items:
            continue
        lines.append(f"## ۱۹-{fa_num(list(CAT_TITLES).index(cat) + 2)} {title}")
        lines.append("")
        lines.append("| # | مرجع |")
        lines.append("|---|---|")
        for n, ref in items:
            lines.append(f"| {fa_num(n)} | {ref} |")
        lines.append("")
    lines.append("## راهنمای مطالعهٔ منابع")
    lines.append("")
    lines.append("فهرست بالا، نقشهٔ اولویت است. فرمولاتور با چکیدهٔ CIR (2021) شروع "
                 "کند، سپس سقف‌های IFRA (51 و 52) و مقررات بازار هدف (1223/2009 و "
                 "اصلاحات، 2023/1545) را کنار دست بگذارد؛ مطالعات Dobreva (2017 و "
                 "2021) و Raeber (2023) زبان داده را می‌آموزند. تولیدکنندهٔ گلاب، "
                 "مبانی تقطیر را با داده‌های هندی و بلغاری (HIC 2020) تطبیق دهد و "
                 "ISO 9842 و ISO 212/210/211 را کف استاندارد خود بداند. کنترل "
                 "کیفیت: Do (2015) برای فلسفهٔ تقلب، دو مقالهٔ Raeber برای ابزار "
                 "نوین، ISO 11930 و TR 18811 برای میکروب و پایداری. منابع «بدون "
                 "DOI تأییدشده» کم‌ارزش نیستند؛ فقط مسیر دسترسی متفاوت دارند — "
                 "عنوان و سال را ذکر کنید و نسخهٔ کامل را بایگانی کنید.")
    lines.append("")
    lines.append("## چگونه یک منبع را ارزیابی کنیم")
    lines.append("")
    lines.append("پیش از استناد، شش پرسش را بپرسید: (۱) داوری هم‌قطار دارد؟ (۲) "
                 "DOI واقعی است (در وب‌سایت ناشر تأیید شود)؟ (۳) روش آماری و "
                 "اندازهٔ نمونه گزارش شده؟ (۴) پشتیبانی مالی و تعارض منافع اعلام "
                 "شده؟ (۵) نتایج آزمایشگاهی‌اند یا کاربردی؟ (۶) بازهٔ زمانی و "
                 "مکانی نمونه‌ها چیست؟ اگر سه پرسش بی‌پاسخ ماند، از آن منبع فقط "
                 "برای زمینه استفاده کنید، نه برای اعداد. این همان قاعدهٔ فصل "
                 "اول است: ادعا، شاهد، مرز.")
    lines.append("")
    lines.append("## یادداشت‌های انتقادی منابع")
    lines.append("")
    lines.append("- بازه‌های ترکیب شیمیایی در متن، همیشه با نام منبع و نسخهٔ استاندارد "
                 "همراهند و «بازهٔ مرجع» نامیده می‌شوند؛ نه دادهٔ آزمایشگاهی این مجموعه.")
    lines.append("- شواهد آزمایشگاهی (in vitro) و مطالعات حیوانی، اثربخشی بالینی یا "
                 "درمان بیماری محسوب نمی‌شوند. مرور نظام‌مند Nayebi و همکاران "
                 "[[nayebi2017]] نشان می‌دهد کارآزمایی‌های انسانی موجود اندک و "
                 "عمدتاً با کیفیت روش‌شناختی پایین‌اند.")
    lines.append("- استانداردها با ذکر نسخه و تاریخ بازبینی آمده‌اند؛ پیش از هر "
                 "تصمیم نظارتی، آخرین نسخهٔ رسمی از ناشر استاندارد دریافت شود.")
    lines.append("")
    return "\n".join(lines)


# ── صفحات مقدماتی ───────────────────────────────────────────────────────────
def prelim_hoghogh() -> str:
    return f"""# حقوق نشر و اطلاعات انتشار

**گلاب و عصارهٔ گل محمدی در فرمولاسیون**

از تقطیر و استانداردسازی تا ایمنی، میکروبیولوژی، پایداری و هفت فرمول کامل

نویسنده: **Dr. Aria Moradkhani**  ·  PharmD, University of Tehran  ·  Cosmetic & Personal-Care Formulation Specialist

ناشر: مجموعهٔ انتشاراتی علمی **Zeology (زیبولوژی)** — مجموعهٔ فرمولاسیون و بهداشت.

ویراست علمی دوم، دسامبر ۲۰۲۶. تاریخ بازبینی منابع و خلاصهٔ وضعیت مقرراتی: ۱۲ دسامبر ۲۰۲۶.

تمامی حقوق مادی و معنوی این اثر متعلق به نویسنده است. هیچ بخشی از این کتاب بدون
اجازهٔ کتبی نویسنده، به هر شکلی قابل بازتولید یا توزیع نیست.

فرمول‌ها و روش‌های این کتاب جنبهٔ آموزشی-مهندسی دارند و پیش از عرضهٔ تجاری باید از
نظر ایمنی، پایداری و انطباق با مقررات بازار هدف ارزیابی و اعتبارسنجی شوند. این کتاب
جایگزین مشورت پزشکی نیست و هیچ ادعای درمانی را تأیید نمی‌کند.
"""


def prelim_shenasnameh(stats: dict) -> str:
    return f"""# شناسنامه و اطلاعات کتاب

| قلم | مقدار |
|---|---|
| عنوان | گلاب و عصارهٔ گل محمدی در فرمولاسیون |
| عنوان انگلیسی | Rose Water (Golab) and Damask Rose Derivatives in Formulation |
| نویسنده | Dr. Aria Moradkhani — PharmD, University of Tehran |
| زبان | فارسی (راست‌چین) |
| ویراست | ویراست علمی دوم، دسامبر ۲۰۲۶ |
| ساختار | {fa_num(stats['chapitresPrincipaux'])} فصل اصلی + پیش‌گفتار + منابع + واژه‌نامه + پیوست‌ها |
| فرمول‌های کامل | {fa_num(stats['formulesCompletes'])} فرمول با جمع دقیق ۱۰۰٫۰۰٪ و محاسبهٔ ایمنی |
| جدول‌ها | {fa_num(stats['tableaux'])} جدول |
| شکل‌ها | {fa_num(stats['svg'])} شکل + {fa_num(stats['photos'])} تصویر آموزشی |
| منابع | {fa_num(stats['references'])} مرجع (استانداردها با نسخه و تاریخ بازبینی) |
| مخزن | daroobankcom-lab/plateforme-formulation-fa |
| شناسهٔ انتشاراتی | golab-gol-mohammadi-fa |

شماره‌گذاری فصل‌ها، جدول‌ها و شکل‌ها در سراسر کتاب یکتاست. شمارهٔ صفحات در
فهرست مطالب، شمارهٔ واقعی صفحات نسخهٔ PDF است.
"""


def prelim_nevisande() -> str:
    return """# دربارهٔ نویسنده

![تصویر رسمی نویسنده، دکتر آریا مرادخانی](../images/auteur/dr-aria-moradkhani.jpg =184)

**Dr. Aria Moradkhani** — PharmD, University of Tehran — Cosmetic & Personal-Care Formulation Specialist.

نویسنده، داروساز (PharmD دانشگاه تهران) و متخصص فرمولاسیون محصولات آرایشی و مراقبت
شخصی است. تمرکز حرفه‌ای او بر پیوند دادن شیمی مواد اولیه به تصمیم‌های عملی
فرمولاسیون است: از خواندن برگهٔ آنالیز یک بچ گلاب و تشخیص انحراف پروفایل
کروماتوگرافی، تا طراحی فاز آبی یک تونر، انتخاب سامانهٔ حل‌سازی برای اسانس، تدوین
پروتکل پایداری و تنظیم ادعایی که بتوان از آن در برابر مرجع نظارتی دفاع کرد.

نگاه او در این کتاب، نگاه «مادهٔ اولیه به‌عنوان یک سامانهٔ شیمیایی مستند» است. گلاب،
اسانس گل محمدی و عصارهٔ گل محمدی در بازار گاه با یک واژهٔ واحد — «عصارهٔ گل» — عرضه
می‌شوند، در حالی که محصول تقطیر آبی‌اند یا روغن فرار یا کنسانترهٔ حلالی؛ ترکیب،
غلظت، بار میکروبی، رفتار فرمولی و سقف مصرف متفاوتی دارند. تفکیک همین‌ها، محور
تألیف این جلد است.

روش کار نویسنده در مجموعهٔ زیبولوژی سه‌گامه است و در سراسر این کتاب جاری است:
نخست، تعریف دقیق پرسش فنی (گلاب در این تونر چه می‌کند؟ این اسانس با چه سقفی
ایمن است؟). دوم، تبدیل پاسخ به سنجهٔ قابل اندازه‌گیری: pH، عدد پراکسید، محتوای
متیل اوژنول، بار میکروبی، شفافیت، نتیجهٔ آزمون پایداری. سوم، مستندسازی تصمیم:
مشخصات پذیرش، کارت بچ، شرایط نگهداری و متن ادعای قابل دفاع.

در حوزهٔ آموزش، تأکید او بر جدا کردن مرزهاست: مرز میان گلاب و اسانس و عصاره؛ میان
بازده جرمی و کیفیت حسی؛ میان شواهد آزمایشگاهی و نتیجهٔ بالینی؛ میان ادعای آرایشی و
ادعای درمانی؛ میان «۱۰۰٪ طبیعی» به‌عنوان شعار بازار و مشخصات پذیرش قابل آزمون؛ و
سرانجام میان فرمولی که روی کاغذ جمع درصدهایش درست است و محصولی که پس از شش ماه
نگهداری همچنان شفاف، ایمن و خوش‌بو مانده است.

نویسنده در این کتاب از ارائهٔ دادهٔ آزمایشگاهی ساختگی، نقل نتیجهٔ بالینی بدون منبع،
و معرفی فرمول آموزشی به‌عنوان محصول اعتبارسنجی‌شده پرهیز کرده است. تمام مثال‌های
عددی فرضی برچسب آموزشی دارند؛ تمام بازه‌های ترکیب شیمیایی «بازهٔ مرجع» نامیده شده و
به استاندارد یا مقاله‌ای مشخص ارجاع داده شده‌اند؛ و تمام فرمول‌های این کتاب، با
وجود دقت در جمع درصدها و محاسبهٔ ایمنی، نیازمند ساخت آزمایشگاهی و اعتبارسنجی
مستقل پیش از عرضه‌اند.

**معرفی رسمی نویسنده در این کتاب منحصر به همین صفحه است**: PharmD دانشگاه تهران،
متخصص فرمولاسیون محصولات آرایشی و مراقبت شخصی. هیچ مدرک، سمت یا سابقهٔ دیگری به
آن افزوده نشده است. تصویر این صفحه، پروندهٔ رسمی موجود در مخزن ناشر
(public/images/auteur/dr-aria-moradkhani.jpg) است.
"""


# ── راستی‌آزمایی ─────────────────────────────────────────────────────────────
TAB_NUM = re.compile(r"\*\*جدول ([0-9۰-۹]+)-([0-9۰-۹]+)\.\*\*")
FIG_NUM = re.compile(r"\*\*شکل ([0-9۰-۹]+)-([0-9۰-۹]+)\.\*\*")
SEP = re.compile(r"^\s*\|?[\s:|-]+\|?\s*$")
FA = "۰۱۲۳۴۵۶۷۸۹"
NUM_RE = re.compile(r"\d+(?:\.\d+)?")
TOT_RE = re.compile(r"جمع|مجموع|تکمیل|Total", re.I)


def norm_num(s: str) -> str:
    s = "".join(str(FA.index(c)) if c in FA else c for c in s)
    return s.replace("٫", ".").replace("٬", "").replace("،", "")


def validate(chapters: list[tuple[str, str]]) -> tuple[int, int]:
    problems = []
    formula_count = 0
    for fname, md in chapters:
        ch = fname.split("-")[0].split("_")[0]
        for pat, kind in ((TAB_NUM, "جدول"), (FIG_NUM, "شکل")):
            seen = {}
            for m in pat.finditer(md):
                key = (m.group(1), m.group(2))
                seen[key] = seen.get(key, 0) + 1
            dup = [k for k, v in seen.items() if v > 1]
            if dup:
                problems.append(f"{fname}: duplicate {kind} numbers {dup}")
        # sum-check formula tables
        lines = md.split("\n")
        i = 0
        while i < len(lines):
            if (lines[i].lstrip().startswith("|") and i + 1 < len(lines)
                    and SEP.match(lines[i + 1])):
                head = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                rows, j = [], i + 2
                while j < len(lines) and lines[j].lstrip().startswith("|"):
                    rows.append([c.strip() for c in lines[j].strip().strip("|").split("|")])
                    j += 1
                col = next((k for k, h in enumerate(head)
                            if re.search(r"درصد وزنی", h)), None)
                if col is not None:
                    formula_count += 1
                    total, numeric = 0.0, 0
                    for r in rows:
                        if len(r) <= col:
                            continue
                        if TOT_RE.search(" ".join(r)):
                            continue
                        cell = norm_num(r[col])
                        if "تا" in cell or "–" in cell or "-" in cell:
                            continue
                        m = NUM_RE.search(cell)
                        if m:
                            total += float(m.group(0))
                            numeric += 1
                    if numeric >= 3 and abs(total - 100) > 0.01:
                        problems.append(
                            f"{fname}: formula table sums {total:.2f} (not 100.00)")
                i = j
                continue
            i += 1
    if problems:
        print("\n".join("ERROR: " + p for p in problems))
        raise SystemExit(1)
    return formula_count, 0


ABSTRACTS = {
    "00-pishgoftar.md": "در این فصل: چرا این کتاب نوشته شد، قاعدهٔ «ادعا، شاهد، مرز»، ساختار چهاربخشی، نقشهٔ خواندن برای خواننده‌های مختلف، و محدودیت‌های صادقانهٔ مجموعه.",
    "01-giahshenasi-hoviyat.md": "در این فصل: خاستگاه سه‌والدی گل محمدی، تمایز از رزهای باغی، کلید شناسایی میدانی، جغرافیای کشت، آناتومی گل، نشانگرهای مولکولی هویت، و بازه‌های مرجع ISO برای ارقام.",
    "02-az-gol-ta-faravareh.md": "در این فصل: چهار فرآوردهٔ اصلی (گلاب، اسانس، کانکریت، ابسولوت)، مسیر تولید هر یک، اقتصاد بازده، مشخصات فیزیکی تمایزدهنده، درجه‌بندی تجاری، و برگهٔ تصمیم فرمولاتور.",
    "03-tarkib-shimiayi.md": "در این فصل: ترکیبات فرار و غیرفرار، زیست‌سنتز دو بزرگ‌راهی، فنیل‌اتانول و ترپن‌ها، OAV و نقش بویایی، مقایسهٔ عددی گلاب و اسانس، و گلیکوزیدها.",
    "04-mabani-taqtir.md": "در این فصل: اصل هم‌جوشی و فشار بخار، سه روش تقطیر، آناتومی دستگاه، Clevenger، کیفیت عددی آب، روش‌های نوین، و خط‌زمانی یک تقطیر نمونه.",
    "05-tarrahi-frayand-taqtir.md": "در این فصل: تراز جرم و انرژی با مثال عددی، نقش کیفی قطعات، جداکنازی اسانس، بهینه‌سازی با DoE، مطالعات موردی کارگاهی، و گذار مقیاس.",
    "06-golab-yekatchah-dovatchah.md": "در این فصل: تعریف صریح یک‌آتشه و دو آتشهٔ دوگانه، شیمی تقطیر مجدد، اقتصاد دوآتشه، واژه‌های بازاری و ترجمهٔ فنی‌شان، و قواعد برچسب صادق.",
    "07-olof-varzesh-baridard.md": "در این فصل: ساعت برداشت، زنجیرهٔ سرد، خشک‌کردن، خاک و آب، هرس و آفات، ریسک اقلیمی، و نقشهٔ تصمیم خریدار فصل.",
    "08-bazdeh-kheiliat-hessy.md": "در این فصل: تفکیک بازده جرمی از کیفیت حسی، ریاضیات بازده، آزمون‌های استاندارد حسی، پروتکل پانل، و مطالعات موردی تصمیم‌گیری.",
    "09-mavad-farrar-shakhes.md": "در این فصل: نشانگرهای شاخص، نسبت C/G، خواندن کروماتوگرام، کمی‌سازی با استاندارد داخلی، کایرال، و ساختار COA عددی.",
    "10-tahlil-kontroul-kheiliat.md": "در این فصل: نقشهٔ نمونه‌برداری، روش‌های میکروبی، LOD/LOQ، اعتبارسنجی روش، جدول جامع سنجه‌ها، و مدیریت نتیجهٔ خارج از بازه.",
    "11-estandard-sazi-coa.md": "در این فصل: ساختار مشخصات پذیرش، چک‌لیست COA، شناسنامهٔ ماده، مدیریت OOS، کنترل تغییر، امتیاز تأمین‌کننده، و فرهنگ کیفیت.",
    "12-taghalob-esalat.md": "در این فصل: الگوهای تقلب، هرم چندلایهٔ تشخیص، درخت تصمیم، مطالعات موردی، روش‌های پیشرفته (کایرال/ایزوتوپ)، و اقتصاد صداقت.",
    "13-mikrobioloji-negahdari.md": "در این فصل: کنترل میکروبی، طراحی آزمون چالش، سیستم‌های نگهدارنده، اکسیداسیون و PAO، و مطالعات موردی سیستم نگهداری.",
    "14-sazegari-hallalha.md": "در این فصل: ماتریس سازگاری، سیستم‌های حل‌سازی، HLB و امولسیون‌ها، عیب‌یابی فرمول، pH و بافرها، و مطالعات موردی مقیاس.",
    "15-paydari-rayheh-bastebandi.md": "در این فصل: تخریب رایحه با نور/اکسیژن/دما، فضای خالی، آنتیاکسیدان‌ها، آزمون‌های بسته‌بندی، PAO، و نقشهٔ تصمیم ظرف.",
    "16-karboord-mahsoolat.md": "در این فصل: کاربردهای فرمولاسیون (تونر تا بی‌آب)، تولید صنعتی، GMP، تصفیهٔ خط، انبارش، هزینه‌های پنهان، و فراخوان.",
    "17-eimani-mogarrat-barchasb.md": "در این فصل: سه سطح شواهد، محاسبه و سقف‌های IFRA، آلرژن‌ها، CPSR/PIF، مقررات سه بازار، و مرز ادعای آرایشی در برابر درمانی.",
    "18-kargah-formoula.md": "در این فصل: هفت فرمول کامل (F1 تا F7) با جمع دقیق ۱۰۰٫۰۰٪، محاسبهٔ ایمنی متیل اوژنول، روش‌های ساخت، کنترل‌ها، و مسیر اعتبارسنجی.",
    "20-vazhenameh.md": "در این فصل: واژه‌نامهٔ فنی فارسی-انگلیسی برای مراجعهٔ سریع در کار روزمرهٔ فرمولاسیون، کنترل کیفیت و تولید.",
    "21-payvastha.md": "در این پیوست‌ها: فرم‌های آمادهٔ کار (شناسنامه، مشخصات، COA، پایداری، بچ، شکایت)، چک‌لیست‌ها، و صفحه‌های شماتیک آموزشی.",
}


def insert_abstracts(chapters: list[tuple[str, str]]) -> list[tuple[str, str]]:
    out = []
    for fname, md in chapters:
        abst = ABSTRACTS.get(fname)
        if abst:
            lines = md.split("\n")
            # insert after first heading line
            for i, ln in enumerate(lines):
                if ln.startswith("# "):
                    lines.insert(i + 2, f"> {abst}")
                    lines.insert(i + 3, "")
                    break
            md = "\n".join(lines)
        out.append((fname, md))
    return out


def word_count(chapters: list[tuple[str, str]]) -> int:
    words = 0
    for _, md in chapters:
        for line in md.split("\n"):
            if line.lstrip().startswith("|") or line.lstrip().startswith("!["):
                continue
            words += len(line.split())
    return words


def main() -> None:
    chapters = load_chapters()
    chapters = insert_abstracts(chapters)
    chapters, num = resolve_citations(chapters)

    # اعتبارسنجی پیش از نوشتن
    formula_count, _ = validate(chapters)

    chap_dir = BOOK / "chapitres"
    prelim_dir = BOOK / "preliminaires"
    chap_dir.mkdir(parents=True, exist_ok=True)
    prelim_dir.mkdir(parents=True, exist_ok=True)

    # پاک‌سازی خروجی‌های پیشین (فایل‌های همین کتاب)
    for f in chap_dir.glob("*.md"):
        f.unlink()
    for f in prelim_dir.glob("*.md"):
        f.unlink()

    stats = {
        "mots": 0,
        "tableaux": 0,
        "svg": 0,
        "photos": 6,
        "chapitresPrincipaux": 18,
        "formulesCompletes": formula_count,
        "annexes": 20,
        "references": len(num),
        "pagesReelles": 0,
        "pagesReellesPdf": 0,
    }

    # منابع (پیش از شمارش نهایی چون خودش ارجاع دارد)
    manabe = build_manabe(num)
    manabe = CITE_RE.sub(lambda m: "[ر " + fa_num(num[m.group(1)]) + "]", manabe)
    chapters.insert(len(chapters) - 2, ("19-manabe.md", manabe))

    texts = "\n".join(md for _, md in chapters)
    stats["mots"] = word_count(chapters)
    stats["tableaux"] = len(re.findall(r"\n\|[-: |]+\n", texts)) if False else \
        sum(1 for _, md in chapters
            for i, line in enumerate(md.split("\n"))
            if line.startswith("|---") or line.startswith("| ---") or re.match(r"^\|\s*[-:]", line))
    stats["svg"] = sum(1 for _, md in chapters for _ in re.findall(r"\.svg\)", md))

    for fname, md in chapters:
        (chap_dir / fname).write_text(md, encoding="utf-8")

    (prelim_dir / "01-hoghogh.md").write_text(prelim_hoghogh(), encoding="utf-8")
    (prelim_dir / "02-shenasnameh.md").write_text(prelim_shenasnameh(stats),
                                                  encoding="utf-8")
    (prelim_dir / "03-darbareh-nevisande.md").write_text(prelim_nevisande(),
                                                         encoding="utf-8")

    # meta.json
    meta_path = BOOK / "meta.json"
    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    meta.update({
        "slug": SLUG,
        "titre": "گلاب و عصارهٔ گل محمدی در فرمولاسیون",
        "sousTitre": ("از گیاه‌شناسی و تقطیر تا استانداردسازی، ایمنی، پایداری و "
                      "فرمولاسیون عملی گلاب، اسانس و عصارهٔ گل محمدی"),
        "auteur": "Dr. Aria Moradkhani",
        "auteurTitre": ("PharmD, University of Tehran — Cosmetic & Personal-Care "
                        "Formulation Specialist"),
        "langue": "fa",
        "edition": "ویراست علمی دوم، دسامبر ۲۰۲۶",
        "statut": ("نسخهٔ بازسازی‌شدهٔ علمی — ۱۸ فصل اصلی، ۷ فرمول کامل، واژه‌نامه، "
                   "منابع و ۲۰ پیوست"),
        "cible": ("فرمولاتورها، کنترل کیفیت، تولیدکنندگان گلاب و اسانس، دانشجویان "
                  "داروسازی و علوم آرایشی"),
        "dateRevision": "2026-12-12",
        "photoAuteur": "public/images/auteur/dr-aria-moradkhani.jpg",
        "couverture": f"images/couverture/couverture-{SLUG}.jpg",
        "frontMatter": FRONT_MATTER,
        "chapitres": [f"chapitres/{f}" for f, _ in chapters],
        "stats": stats,
    })
    meta.setdefault("titreAnglais",
                    "Rose Water and Damask Rose Derivatives in Formulation")
    meta_path.write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n",
                         encoding="utf-8")

    print(f"OK: {len(chapters)} chapters, {stats['mots']:,} words, "
          f"{formula_count} formula tables, {len(num)} refs → {BOOK}")


if __name__ == "__main__":
    main()
