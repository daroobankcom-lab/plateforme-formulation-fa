#!/usr/bin/env python3
"""Generate the eight closed, untested workshop formulas and their audit trail.

Mass sums use Decimal. Acid/base values are ideal screening estimates at 25 °C,
never measured release specifications. No customer-facing file is modified.
"""
from __future__ import annotations

from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
import hashlib
import json
import math

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "content/livres/piling-asidi-fa/production"
D = Decimal
Q = D("0.01")
WATER_MW = 18.015
NAOH_MW = 40.00
STATUS = "پیشنهادی و آزمایش‌نشده"


def r2(value: Decimal) -> Decimal:
    return value.quantize(Q, rounding=ROUND_HALF_UP)


def ing(phase: str, inci: str, percent, role: str, *, assay="1", water="0", key=None, note=""):
    return {
        "phase": phase,
        "inci": inci,
        "percent": str(percent),
        "assay_fraction": str(assay),
        "known_water_fraction": str(water),
        "role": role,
        **({"active_key": key} if key else {}),
        **({"note": note} if note else {}),
    }


def water(percent: Decimal):
    return ing("A", "Aqua (Water)", f"{percent:.2f}", "حلال و جبران جرم تا ۱۰۰٫۰۰٪؛ آب دی‌یونیزه")


def naoh(percent: Decimal):
    return ing("D", "Sodium Hydroxide (محلول ۱۰٪ وزنی/وزنی)", f"{percent:.2f}",
               "شارژ آغازین تنظیم pH؛ مقدار نهایی فقط با سند بازبینی‌شدهٔ بچ", assay="0.10", water="0.90")


def mono_model(formula, key, mw, pka, target_ph):
    acid_row = next(i for i in formula["ingredients"] if i.get("active_key") == key)
    active = D(acid_row["percent"]) * D(acid_row["assay_fraction"])
    moles = float(active / D(str(mw)))
    ratio = 10 ** (target_ph - pka)
    neutralized = ratio / (1 + ratio)
    ideal_solution = D(str(moles * neutralized * NAOH_MW * 10))
    solution = r2(ideal_solution)
    formula["ingredients"].append(naoh(solution))
    base_moles = float(solution * D("0.10") / D(str(NAOH_MW)))
    actual_ratio = base_moles / (moles - base_moles)
    actual_f = actual_ratio / (1 + actual_ratio)
    actual_ph = pka + math.log10(actual_ratio)
    formula["acid_model"] = {
        "type": "ideal_monoprotic_hh",
        "active_key": key,
        "molecular_weight_g_mol": mw,
        "pKa_25C": pka,
        "design_target_pH": target_ph,
        "stoichiometric_estimate_pH_from_rounded_charge": round(actual_ph, 4),
        "active_input_g_per_100g": float(active),
        "total_acid_mmol_per_100g": round(moles * 1000, 3),
        "unionized_fraction": round(1 - actual_f, 5),
        "unionized_acid_g_per_100g": round(moles * (1 - actual_f) * mw, 4),
        "neutralized_fraction": round(actual_f, 5),
        "remaining_unionized_acid_mmol_per_100g": round(moles * (1 - actual_f) * 1000, 3),
        "incremental_buffer_mmol_NaOH_per_100g_per_pH": round(2.302585093 * moles * 1000 * actual_f * (1 - actual_f), 3),
        "reaction_water_g_per_100g": round(base_moles * WATER_MW, 4),
        "scope": "فعل‌وانفع‌ها یک، بدون یون‌های دیگر، بدون تصحیح قدرت یونی و چگالی؛ تخمین طراحی، نه نتیجهٔ دستگاه pH",
    }


def diprotic_model(formula, key, mw, pka1, pka2, target_ph):
    row = next(i for i in formula["ingredients"] if i.get("active_key") == key)
    active = D(row["percent"]) * D(row["assay_fraction"])
    moles = float(active / D(str(mw)))
    ka1, ka2 = 10 ** (-pka1), 10 ** (-pka2)

    def species(ph):
        h = 10 ** (-ph)
        r1 = ka1 / h
        r2 = ka1 * ka2 / (h * h)
        den = 1 + r1 + r2
        return 1 / den, r1 / den, r2 / den

    a0, a1, a2 = species(target_ph)
    mean_eq = a1 + 2 * a2
    solution = r2(D(str(moles * mean_eq * NAOH_MW * 10)))
    formula["ingredients"].append(naoh(solution))
    base_moles = float(solution * D("0.10") / D(str(NAOH_MW)))
    target_mean = base_moles / moles
    lo, hi = 0.0, 10.0
    for _ in range(100):
        mid = (lo + hi) / 2
        s0, s1, s2 = species(mid)
        if s1 + 2 * s2 < target_mean:
            lo = mid
        else:
            hi = mid
    ph = (lo + hi) / 2
    a0, a1, a2 = species(ph)
    delta = 0.0001
    b_hi = moles * sum(v * k for v, k in zip(species(ph + delta), (0, 1, 2)))
    b_lo = moles * sum(v * k for v, k in zip(species(ph - delta), (0, 1, 2)))
    beta = (b_hi - b_lo) * 1000 / (2 * delta)
    formula["acid_model"] = {
        "type": "ideal_diprotic_equilibrium",
        "active_key": key,
        "molecular_weight_g_mol": mw,
        "pKa1_25C": pka1,
        "pKa2_25C": pka2,
        "design_target_pH": target_ph,
        "stoichiometric_estimate_pH_from_rounded_charge": round(ph, 4),
        "active_input_g_per_100g": float(active),
        "total_acid_mmol_per_100g": round(moles * 1000, 3),
        "species_fraction_H2A": round(a0, 5),
        "species_fraction_HA_minus": round(a1, 5),
        "species_fraction_A2_minus": round(a2, 5),
        "neutral_H2A_g_per_100g_if_all_dissolved": round(moles * a0 * mw, 4),
        "mean_added_equivalents_per_mol": round(target_mean, 5),
        "incremental_buffer_mmol_NaOH_per_100g_per_pH": round(beta, 3),
        "reaction_water_g_per_100g": round(base_moles * WATER_MW, 4),
        "scope": "مدل تعادلی ایده‌آل در آب؛ در سوسپانسیون واقعی، حل‌شدگی، اشباع نمک و فعالیت یونی تعیین‌کننده‌اند",
    }


def gdl_model(formula, key, target_ph):
    # Sawyer & Bagger / classic coupled equilibrium at 25 °C:
    # K_h = [HA]/[L] = 7.7; K_a = 1.99e-4 (pKa 3.701).
    mw_l, mw_ha, mw_na = 178.14, 196.16, 218.14
    kh, ka = 7.7, 1.99e-4
    pka = -math.log10(ka)
    row = next(i for i in formula["ingredients"] if i.get("active_key") == key)
    active = D(row["percent"]) * D(row["assay_fraction"])
    moles = float(active / D(str(mw_l)))
    ratio = ka / (10 ** (-target_ph))
    den = 1 / kh + 1 + ratio
    charge_fraction = ratio / den
    solution = r2(D(str(moles * charge_fraction * NAOH_MW * 10)))
    formula["ingredients"].append(naoh(solution))
    base_moles = float(solution * D("0.10") / D(str(NAOH_MW)))
    f = base_moles / moles
    actual_ratio = f * (1 + 1 / kh) / (1 - f)
    den = 1 / kh + 1 + actual_ratio
    fl, fha, fa = (1 / kh) / den, 1 / den, actual_ratio / den
    ph = pka + math.log10(actual_ratio)

    def sodium_for_ph(value):
        rr = ka / (10 ** (-value))
        return moles * rr / (1 / kh + 1 + rr)

    delta = 0.0001
    beta = (sodium_for_ph(ph + delta) - sodium_for_ph(ph - delta)) * 1000 / (2 * delta)
    formula["acid_model"] = {
        "type": "ideal_coupled_lactone_acid_salt_equilibrium",
        "active_key": key,
        "constants_25C": {"Kh_HA_over_L": kh, "Ka": ka, "pKa": round(pka, 4)},
        "molecular_weights_g_mol": {"GDL": mw_l, "gluconic_acid": mw_ha, "sodium_gluconate": mw_na},
        "design_target_pH": target_ph,
        "stoichiometric_estimate_pH_from_rounded_charge": round(ph, 4),
        "GDL_input_g_per_100g": float(active),
        "total_GDL_equivalent_mmol_per_100g": round(moles * 1000, 3),
        "equilibrium_fraction_delta_lactone": round(fl, 5),
        "equilibrium_fraction_unionized_gluconic_acid": round(fha, 5),
        "equilibrium_fraction_gluconate_salt": round(fa, 5),
        "unionized_gluconic_acid_g_per_100g": round(moles * fha * mw_ha, 4),
        "remaining_lactone_g_per_100g": round(moles * fl * mw_l, 4),
        "slow_base_to_full_gluconate_mmol_per_100g": round((moles - base_moles) * 1000, 3),
        "incremental_buffer_mmol_NaOH_per_100g_per_pH": round(beta, 3),
        "net_reaction_water_g_per_100g": round(-moles * fha * WATER_MW, 4),
        "scope": "مدل تعادل کوپله در ۲۵ درجه؛ γ-لاکتون، فعل‌وانفع، املاح و سینتیک واقعی لحاظ نشده‌اند؛ FAV ثابت GDL نامعتبر است",
        "primary_reference": "Sawyer DT, Bagger JB. J Am Chem Soc. 1959;81(20):5302–5306. DOI: 10.1021/ja01529a014",
    }


def finish(formula):
    nonwater = sum((D(i["percent"]) for i in formula["ingredients"]), D(0))
    added_water = D(100) - nonwater
    assert added_water > 0, (formula["id"], added_water)
    formula["ingredients"].insert(0, water(added_water))
    total = sum((D(i["percent"]) for i in formula["ingredients"]), D(0))
    assert total == D("100.00"), (formula["id"], total)
    known_water = sum((D(i["percent"]) * D(i["known_water_fraction"]) for i in formula["ingredients"]), D(0))
    reaction_water = D(str(formula["acid_model"].get("reaction_water_g_per_100g",
                         formula["acid_model"].get("net_reaction_water_g_per_100g", 0))))
    formula["mass_audit"] = {
        "total_percent": f"{total:.2f}",
        "added_water_percent": f"{added_water:.2f}",
        "known_water_before_reaction_g_per_100g": float(known_water),
        "reaction_water_g_per_100g": float(reaction_water),
        "known_water_plus_net_reaction_g_per_100g": float(known_water + reaction_water),
        "water_accounting_limit": "رطوبت نامعلوم پودرها و آب غیرآزاد لحاظ نشده؛ جایگزین Karl Fischer نیست",
    }
    formula["status"] = STATUS
    formula["laboratory_release"] = {
        "tested": False,
        "human_use_allowed": False,
        "sale_allowed": False,
        "required": ["اندازه‌گیری pH با روش و دمای معتبر", "پایداری و سازگاری بسته‌بندی",
                     "ارزیابی حفاظت میکروبی و حدود میکروبی", "کنترل رئولوژی/فاز/بلور",
                     "ارزیابی ایمنی محصول نهایی و اثبات ادعا", "بازبینی مقررات بازار هدف"],
    }
    return formula


def common_preservative():
    return ing("D", "Phenoxyethanol (and) Ethylhexylglycerin (ترکیب ۹۰/۱۰)", "1.00",
               "سامانهٔ نگهدارندهٔ نامزد؛ اثربخشی بدون چلنج‌تست اثبات نشده",
               note="۰٫۹۰٪ فنوکسی‌اتانول در محصول نهایی؛ حدود بازار هدف جداگانه بررسی شود")


def make_formulas():
    fs = []

    f = {"id": "F1", "title": "لوسیون بدن لاکتیک ۵٪ فعال", "format": "امولسیون O/W ماندگار روی بدن",
         "ph_specification": "۳٫۹ تا ۴٫۱ در ۲۵ °C پس از ۲۴ ساعت؛ معیار آزمون، نه عدد اندازه‌گیری‌شده",
         "ingredients": [
             ing("A", "Glycerin", "4.00", "مرطوب‌کننده"),
             ing("A", "Propanediol", "4.00", "هومکتانت و کمک‌حلال"),
             ing("A", "Lactic Acid (محلول ۸۸٪)", "5.68", "اسید آلفا‌هیدروکسی؛ ورودی اسید فعال", assay="0.88", water="0.12", key="lactic"),
             ing("A", "Panthenol", "0.50", "عامل مرطوب‌کننده/تسکین‌دهندهٔ کمکی"),
             ing("B", "Caprylic/Capric Triglyceride", "5.00", "امولیانت"),
             ing("B", "Squalane", "3.00", "امولیانت سبک"),
             ing("B", "Cetearyl Alcohol", "3.00", "هم‌امولسیفیایر و سازندهٔ ساختار"),
             ing("B", "Polysorbate 60", "2.20", "امولسیفیایر غیریونی"),
             ing("B", "Sorbitan Stearate", "1.30", "هم‌امولسیفیایر غیریونی"),
             ing("C", "Hydroxyethylcellulose", "0.40", "پایدارکنندهٔ رئولوژی غیریونی"),
             common_preservative(),
         ]}
    mono_model(f, "lactic", 90.08, 3.86, 4.0)
    fs.append(finish(f))

    def glycolic(fid, title, target):
        x = {"id": fid, "title": title, "format": "ژل‌سرم آبی ماندگار؛ عضو زوج کنترل‌شدهٔ گلیکولیک",
             "controlled_pair": "F2/F8",
             "ph_specification": f"هدف طراحی {target:.1f}؛ دامنهٔ آزمون ±۰٫۱۰ در ۲۵ °C پس از ۲۴ ساعت",
             "ingredients": [
                 ing("A", "Glycerin", "3.00", "مرطوب‌کننده"),
                 ing("A", "Propanediol", "5.00", "هومکتانت و کمک‌حلال"),
                 ing("A", "Betaine", "2.00", "هومکتانت اسمولیت"),
                 ing("A", "Panthenol", "0.50", "مرطوب‌کنندهٔ کمکی"),
                 ing("C", "Hydroxyethylcellulose", "0.45", "ژل‌کنندهٔ غیریونی"),
                 ing("A", "Glycolic Acid (خلوص ۹۹٪)", "5.05", "اسید آلفا‌هیدروکسی؛ ورودی یکسان در F2 و F8", assay="0.99", key="glycolic"),
                 common_preservative(),
             ]}
        mono_model(x, "glycolic", 76.05, 3.83, target)
        return finish(x)

    fs.append(glycolic("F2", "ژل گلیکولیک ۵٪ — طراحی pH ۳٫۶", 3.6))

    f = {"id": "F3", "title": "تونر هیدروالکلی سالیسیلیک ۱٪", "format": "محلول ماندگار کم‌ویسکوز؛ درب Flip-top، هرگز اسپری مه‌پاش",
         "ph_specification": "شارژ محاسبه‌شده برای pH آبی ۳٫۳؛ pH ظاهری محلول الکلی و روش رقیق‌سازی باید جداگانه اعتبارسنجی شود",
         "ingredients": [
             ing("B", "Alcohol Denat. (اتانول ۹۶٪ وزنی/وزنی)", "36.46", "هم‌حلال؛ ۳۵٫۰۰ گرم اتانول خالص در ۱۰۰ گرم", assay="0.96", water="0.04"),
             ing("B", "Propylene Glycol", "8.00", "هم‌حلال و هومکتانت"),
             ing("A", "Glycerin", "3.00", "کاهش حس خشکی؛ تضمین‌کنندهٔ تحمل نیست"),
             ing("B", "Salicylic Acid (خلوص ۹۹٫۵٪)", "1.01", "اورتوهیدروکسی‌بنزوئیک اسید؛ لایه‌بردار/کومدولیتیک نامزد", assay="0.995", key="salicylic"),
             ing("A", "Panthenol", "0.50", "مرطوب‌کنندهٔ کمکی"),
             common_preservative(),
         ]}
    mono_model(f, "salicylic", 138.12, 2.985, 3.3)
    f["acid_model"]["scope"] = "شارژ اولیه بر پایهٔ pKa آبی؛ pKa و pH ظاهری در حدود ۳۵٪ اتانول تغییر می‌کند و مدل آبی برای ادعای FAV نهایی کافی نیست"
    f["solubility_screen"] = {
        "reference": "Akay S et al. Int J Thermophys. 2023;44:121. DOI: 10.1007/s10765-023-03224-z",
        "binary_reference_ethanol_mass_fraction": 0.40,
        "experimental_mole_fraction_solubility_293_15K": 0.00446,
        "experimental_mole_fraction_solubility_298_15K": 0.00526,
        "final_unionized_acid_estimate_percent": None,
        "caution": "پروپیلن‌گلیکول به‌صورت اعتبار حلالیت حساب نشده؛ رقت با آب، افت pH، تبخیر اتانول و سرما می‌توانند بلور بدهند",
    }
    fs.append(finish(f))

    f = {"id": "F4", "title": "ژل‌سرم گلوکونولاکتون ۸٪", "format": "ژل‌سرم آبی ماندگار با pH وابسته به زمان",
         "ph_specification": "هدف ۳٫۸ ± ۰٫۱۵ در ۲۵ °C پس از ۷۲ ساعت؛ خواندن لحظه‌ای معیار آزادسازی نیست",
         "ingredients": [
             ing("A", "Gluconolactone (GDL، خلوص ۹۹٫۵٪)", "8.04", "لاکتون حلقوی؛ منبع دینامیک اسید گلوکونیک", assay="0.995", key="gdl"),
             ing("A", "Glycerin", "3.00", "مرطوب‌کننده"),
             ing("A", "Propanediol", "4.00", "هومکتانت"),
             ing("A", "Betaine", "2.00", "اسمولیت"),
             ing("A", "Panthenol", "0.50", "مرطوب‌کنندهٔ کمکی"),
             ing("C", "Hydroxyethylcellulose", "0.60", "ژل‌کنندهٔ غیریونی؛ افت ویسکوزیته با نمک باید سنجیده شود"),
             common_preservative(),
         ]}
    gdl_model(f, "gdl", 3.8)
    fs.append(finish(f))

    f = {"id": "F5", "title": "کرم سوسپانسیون آزلائیک اسید ۱۰٪", "format": "امولسیون O/W ماندگار؛ سوسپانسیون کنترل‌شده، نه محلول شفاف",
         "ph_specification": "هدف ۴٫۰ ± ۰٫۱۵ در ۲۵ °C پس از ۲۴ ساعت و پس از تعادل مجدد بلورها",
         "ingredients": [
             ing("A", "Azelaic Acid میکرونایز (خلوص ۹۹٪)", "10.10", "دی‌کربوکسیلیک اسید؛ فاز معلق غالب", assay="0.99", key="azelaic"),
             ing("A", "Glycerin", "4.00", "مرطوب‌کننده"),
             ing("A", "Propanediol", "6.00", "هومکتانت و تغییردهندهٔ حلالیت"),
             ing("B", "Caprylic/Capric Triglyceride", "5.00", "امولیانت"),
             ing("B", "Squalane", "4.00", "امولیانت"),
             ing("B", "Cetearyl Alcohol", "3.50", "ساختاردهنده و هم‌امولسیفیایر"),
             ing("B", "Polysorbate 60", "2.40", "امولسیفیایر غیریونی"),
             ing("B", "Sorbitan Stearate", "1.60", "هم‌امولسیفیایر غیریونی"),
             ing("C", "Hydroxyethylcellulose", "0.80", "افزایش ویسکوزیته و کمک به تعلیق"),
             ing("A", "Panthenol", "0.50", "مرطوب‌کنندهٔ کمکی"),
             common_preservative(),
         ]}
    diprotic_model(f, "azelaic", 188.22, 4.55, 5.50, 4.0)
    m = f["acid_model"]
    s0 = 2.4  # g/L neutral acid in water at 20 °C, screening anchor only
    ph = m["stoichiometric_estimate_pH_from_rounded_charge"]
    h = 10 ** (-ph)
    ka1, ka2 = 10 ** (-4.55), 10 ** (-5.50)
    factor = 1 + ka1 / h + ka1 * ka2 / (h * h)
    f["solubility_screen"] = {
        "intrinsic_neutral_water_solubility_g_L_20C": s0,
        "ideal_ionization_multiplier_at_design_pH": round(factor, 4),
        "ideal_water_only_total_dissolved_g_L": round(s0 * factor, 3),
        "approximate_dissolved_share_of_100_g_L_input": round(s0 * factor, 2),
        "interpretation": "بخش عمده معلق است؛ پروپاندیول حلالیت را تغییر می‌دهد، پس اندازه و رشد بلور باید با میکروسکوپ/گرانولومتری رصد شود",
    }
    fs.append(finish(f))

    f = {"id": "F6", "title": "سرم ماندلیک اسید ۵٪", "format": "ژل‌سرم آبی ماندگار",
         "ph_specification": "هدف ۳٫۶ ± ۰٫۱۰ در ۲۵ °C پس از ۲۴ ساعت",
         "ingredients": [
             ing("A", "Mandelic Acid (خلوص ۹۹٪)", "5.05", "اسید آلفا‌هیدروکسی آروماتیک", assay="0.99", key="mandelic"),
             ing("A", "Glycerin", "3.00", "مرطوب‌کننده"),
             ing("A", "Propanediol", "5.00", "هومکتانت و کمک‌حلال"),
             ing("A", "Betaine", "2.00", "اسمولیت"),
             ing("A", "Panthenol", "0.50", "مرطوب‌کنندهٔ کمکی"),
             ing("C", "Hydroxyethylcellulose", "0.45", "ژل‌کنندهٔ غیریونی"),
             common_preservative(),
         ]}
    mono_model(f, "mandelic", 152.15, 3.41, 3.6)
    fs.append(finish(f))

    f = {"id": "F7", "title": "ژل‌ماسک شستنی لاکتیک ۶٪", "format": "ماسک ژل-خاک رس شستنی؛ پیلینگ حرفه‌ای نیست",
         "ph_specification": "هدف ۳٫۸ ± ۰٫۱۰ در ۲۵ °C پس از ۲۴ ساعت؛ زمان تماس مجاز فقط پس از آزمون محصول تعیین شود",
         "ingredients": [
             ing("A", "Lactic Acid (محلول ۸۸٪)", "6.82", "اسید آلفا‌هیدروکسی؛ ورودی فعال حدود ۶٪", assay="0.88", water="0.12", key="lactic"),
             ing("C", "Kaolin", "5.00", "پایهٔ خاک رس و تغییردهندهٔ بافت"),
             ing("A", "Glycerin", "5.00", "مرطوب‌کننده"),
             ing("A", "Propanediol", "5.00", "هومکتانت"),
             ing("C", "Hydroxyethylcellulose", "1.10", "ژل‌کننده و پایدارکنندهٔ تعلیق خاک رس"),
             ing("A", "Panthenol", "0.50", "مرطوب‌کنندهٔ کمکی"),
             common_preservative(),
         ]}
    mono_model(f, "lactic", 90.08, 3.86, 3.8)
    fs.append(finish(f))

    fs.append(glycolic("F8", "ژل گلیکولیک ۵٪ — طراحی pH ۴٫۰", 4.0))
    return fs


def solubility_screens(fs):
    f3 = next(f for f in fs if f["id"] == "F3")
    m = f3["acid_model"]
    unionized = m["unionized_acid_g_per_100g"]
    f3["solubility_screen"]["final_unionized_acid_estimate_percent"] = unionized

    def mass_solubility(x):
        # At w_ethanol=0.40, the paper reports x_ethanol=0.2068.
        mw_solvent = 0.2068 * 46.07 + (1 - 0.2068) * 18.015
        ratio = x / (1 - x) * 138.12 / mw_solvent
        return ratio / (1 + ratio) * 100

    s20 = mass_solubility(0.00446)
    s25 = mass_solubility(0.00526)
    # van't Hoff extrapolation outside the measured range: screening only.
    t1, t2, x1, x2 = 293.15, 298.15, 0.00446, 0.00526
    slope = math.log(x2 / x1) / (1 / t2 - 1 / t1)
    x5 = math.exp(math.log(x1) + slope * (1 / 278.15 - 1 / t1))
    s5 = mass_solubility(x5)
    f3["solubility_screen"].update({
        "binary_mass_solubility_percent_20C": round(s20, 3),
        "binary_mass_solubility_percent_25C": round(s25, 3),
        "vant_Hoff_extrapolated_mass_solubility_percent_5C_NOT_MEASURED": round(s5, 3),
        "ideal_unionized_to_experimental_20C_ratio": round(unionized / s20, 3),
        "ideal_unionized_to_extrapolated_5C_ratio": round(unionized / s5, 3),
    })


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    fs = make_formulas()
    solubility_screens(fs)
    assert len(fs) == 8
    assert all(f["status"] == STATUS for f in fs)
    f2 = next(f for f in fs if f["id"] == "F2")
    f8 = next(f for f in fs if f["id"] == "F8")
    a2 = {i["inci"]: i["percent"] for i in f2["ingredients"] if not i["inci"].startswith(("Aqua", "Sodium Hydroxide"))}
    a8 = {i["inci"]: i["percent"] for i in f8["ingredients"] if not i["inci"].startswith(("Aqua", "Sodium Hydroxide"))}
    assert a2 == a8
    payload = {
        "schema_version": 1,
        "generated_by": "scripts/piling-asidi-fa/build_formulas.py",
        "batch_basis_g": 100,
        "status": STATUS,
        "warning": "هیچ‌یک ساخته یا روی انسان آزمون نشده‌اند؛ جمع ۱۰۰٪ گواه ایمنی یا پایداری نیست.",
        "formulas": fs,
    }
    raw = json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
    (OUT / "formules.json").write_text(raw, encoding="utf-8")
    summary = []
    for f in fs:
        m = dict(f["acid_model"])
        summary.append({
            "id": f["id"], "total": f["mass_audit"]["total_percent"],
            "added_water": f["mass_audit"]["added_water_percent"],
            "pH_estimate": m["stoichiometric_estimate_pH_from_rounded_charge"],
            "free_or_unionized_g": m.get("unionized_acid_g_per_100g", m.get("unionized_gluconic_acid_g_per_100g")),
            "reserve_mmol_100g": m.get("remaining_unionized_acid_mmol_per_100g", m.get("slow_base_to_full_gluconate_mmol_per_100g")),
            "beta_mmol_100g_pH": m["incremental_buffer_mmol_NaOH_per_100g_per_pH"],
        })
    print(json.dumps({"sha256": hashlib.sha256(raw.encode()).hexdigest(), "formulas": summary}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
