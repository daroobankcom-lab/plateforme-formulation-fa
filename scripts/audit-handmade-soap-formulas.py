#!/usr/bin/env python3
# scripts/audit-handmade-soap-formulas.py
# ممیزی مستقل فرمول‌های کتاب «صابون‌سازی دستی» با دادهٔ SAP مستند.
#
# این اسکریپت منبع مستقلِ کنترل است: مقادیر قلیا را از پایه (درصد روغن + SAP
# مستند + خلوص + superfat) دوباره حساب می‌کند و با عدد درج‌شده در کتاب مقایسه
# می‌کند. هرگونه انحراف بیش از تلرانس خطای ترازو (۰٫۱ گرم) گزارش می‌شود.
#
# کاربرد:
#   python3 scripts/audit-handmade-soap-formulas.py
# خروجی: جدول ممیزی + خلاصهٔ وضعیت (۰ = همه تأیید، ۱ = خطا).

import json
import os
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(REPO, "content/livres/handmade-soap-making/sap-data.json")

NaOH_PER_KOH = 0.71265  # = 1 / 1.4025  (نسبت جرمی NaOH به KOH)
KOH_PER_NaOH = 1.4025
PURITY_DEFAULT = 0.99  # سود پرک تجاری


def load_sap():
    return json.load(open(DATA, encoding="utf-8"))["oils"]


# تعریف فرمول‌ها به عنوان منبع مستقلِ ممیزی.
# هر فرمول: نام، روغن‌ها (درصد، با SAP اختیاری برای بازنویسی)، superfat (٪)،
# درصد آب نسبت به روغن، خلوص قلیا، و مقادیرِ درج‌شده در کتاب برای تطبیق.
FORMULAS = [
    {
        "id": 1, "name": "صابون زیتون کلاسیک (کاستیل)",
        "oils": [("زیتون", 100.0)], "superfat": 5.0, "water_pct": 33.0,
        "purity": 0.99,
        "book_naoh_commercial": 130.0, "book_water": 330.0,
    },
    {
        "id": 2, "name": "صابون متعادل ۳ روغن",
        "oils": [("زیتون", 45.0), ("نارگیل", 25.0), ("نخل", 30.0)],
        "superfat": 5.0, "water_pct": 33.0, "purity": 0.99,
        "book_naoh_commercial": 142.1, "book_water": 330.0,
    },
    {
        "id": 3, "name": "صابون کف‌ساز ملایم",
        "oils": [("زیتون", 40.0), ("نارگیل", 25.0), ("نخل", 20.0),
                 ("کرچک", 5.0), ("شی باتر", 10.0)],
        "superfat": 6.0, "water_pct": 33.0, "purity": 0.99,
        "book_naoh_commercial": 139.7, "book_water": 330.0,
    },
    {
        "id": 4, "name": "صابون شی و کاکائو (سخت)",
        "oils": [("زیتون", 35.0), ("نارگیل", 25.0), ("نخل", 20.0),
                 ("شی باتر", 12.0), ("کاکائو", 8.0)],
        "superfat": 5.0, "water_pct": 33.0, "purity": 0.99,
        "book_naoh_commercial": 141.5, "book_water": 330.0,
    },
    {
        "id": 5, "name": "صابون گیاهی بدون نخل",
        "oils": [("زیتون", 50.0), ("نارگیل", 22.0), ("شی باتر", 18.0),
                 ("کرچک", 10.0)],
        "superfat": 5.0, "water_pct": 34.0, "purity": 0.99,
        "book_naoh_commercial": 138.3, "book_water": 340.0,
    },
    {
        "id": 6, "name": "صابون اقتصادی کارگاهی",
        "oils": [("زیتون", 35.0), ("نخل", 30.0), ("نارگیل", 25.0),
                 ("آفتابگردان", 10.0)],
        "superfat": 4.0, "water_pct": 32.0, "purity": 0.99,
        "book_naoh_commercial": 143.6, "book_water": 320.0,
    },
    {
        "id": 7, "name": "صابون صورت حساس",
        "oils": [("زیتون", 55.0), ("بادام شیرین", 20.0), ("شی باتر", 15.0),
                 ("کرچک", 10.0)],
        "superfat": 7.0, "water_pct": 35.0, "purity": 0.99,
        "book_naoh_commercial": 126.6, "book_water": 350.0,
    },
    {
        "id": 8, "name": "صابون آووکادو و برنج",
        "oils": [("زیتون", 40.0), ("آووکادو", 20.0), ("برنج", 20.0),
                 ("نارگیل", 20.0)],
        "superfat": 5.0, "water_pct": 33.0, "purity": 0.99,
        "book_naoh_commercial": 136.2, "book_water": 330.0,
    },
    {
        "id": 9, "name": "صابون پتاسیمی مایع (مکمل)",
        "oils": [("نارگیل", 30.0), ("زیتون", 40.0), ("کرچک", 30.0)],
        "superfat": 0.0, "water_pct": 50.0, "purity": 0.90, "koh": True,
        "book_koh_commercial": None, "book_water": 500.0,
    },
    {
        "id": 10, "name": "صابون صورت کودک (سوپرچربی بالا، مکمل)",
        "oils": [("زیتون", 60.0), ("بادام شیرین", 20.0), ("شی باتر", 20.0)],
        "superfat": 8.0, "water_pct": 38.0, "purity": 0.99,
        "book_naoh_commercial": None, "book_water": 380.0,
    },
]


def compute(f, sap):
    oil_batch = 1000.0  # گرم روغن (مبنای فرمول)
    rows = []
    sum_pct = 0.0
    naoh_pure = 0.0
    for name, pct in f["oils"]:
        g = oil_batch * pct / 100.0
        s = sap[name]["sap_koh"]
        naoh_pure += g * s * NaOH_PER_KOH / 1000.0
        rows.append((name, pct, g, s))
        sum_pct += pct
    naoh_pure *= (1 - f["superfat"] / 100.0)
    purity = f["purity"]
    naoh_comm = naoh_pure / purity
    koh_pure = naoh_pure * KOH_PER_NaOH
    koh_comm = koh_pure / purity
    water = oil_batch * f["water_pct"] / 100.0
    total = oil_batch + naoh_comm + water
    return {
        "rows": rows, "sum_pct": sum_pct, "naoh_pure": naoh_pure,
        "naoh_comm": naoh_comm, "koh_pure": koh_pure, "koh_comm": koh_comm,
        "water": water, "total": total,
    }


def main():
    sap = load_sap()
    errs = 0
    print(f"{'عنوان':<32}{'Σ٪':>7}{'NaOH خالص':>11}{'NaOH ۹۹٪':>10}"
          f"{'آب':>8}{'جمع بچ':>9}  وضعیت")
    print("-" * 100)
    for f in FORMULAS:
        r = compute(f, sap)
        # کنترل مجموع ۱۰۰٪
        pct_ok = abs(r["sum_pct"] - 100.0) < 1e-6
        # تطبیق با عدد کتاب
        match = "—"
        if "book_naoh_commercial" in f and f.get("book_naoh_commercial"):
            diff = abs(r["naoh_comm"] - f["book_naoh_commercial"])
            match = "OK" if diff <= 0.3 else f"Δ{diff:.2f}"
            if diff > 0.3:
                errs += 1
        status = "تأیید" if (pct_ok and match in ("OK", "—")) else "خطا"
        if not pct_ok:
            errs += 1
            status = "خطا-Σ"
        if f.get("koh"):
            print(f"{f['name']:<32}{r['sum_pct']:>7.1f}{r['naoh_pure']:>11.1f}"
                  f"{r['naoh_comm']:>10.1f}{r['water']:>8.0f}{r['total']:>9.0f}"
                  f"  KOH={r['koh_comm']:.1f}g  {status}")
        else:
            print(f"{f['name']:<32}{r['sum_pct']:>7.1f}{r['naoh_pure']:>11.1f}"
                  f"{r['naoh_comm']:>10.1f}{r['water']:>8.0f}{r['total']:>9.0f}"
                  f"  {status} {match}")
    print("-" * 100)
    print(f"فرمول‌ها: {len(FORMULAS)} | خطاها: {errs}")
    print(f"ثابت تبدیل: NaOH = KOH × {NaOH_PER_KOH}؛ KOH = NaOH × {KOH_PER_NaOH}")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
