#!/usr/bin/env python3
"""Independent stoichiometric and mass-balance tests for formules.json."""
from decimal import Decimal
from pathlib import Path
import json
import math

ROOT = Path(__file__).resolve().parents[2]
PATH = ROOT / "content/livres/piling-asidi-fa/production/formules.json"
D = Decimal


def close(a, b, tol=1e-3):
    assert abs(a - b) <= tol, (a, b, tol)


def main():
    payload = json.loads(PATH.read_text(encoding="utf-8"))
    fs = payload["formulas"]
    assert len(fs) == 8
    assert [f["id"] for f in fs] == [f"F{i}" for i in range(1, 9)]
    for f in fs:
        assert f["status"] == "پیشنهادی و آزمایش‌نشده"
        assert not f["laboratory_release"]["tested"]
        assert not f["laboratory_release"]["human_use_allowed"]
        assert not f["laboratory_release"]["sale_allowed"]
        rows = f["ingredients"]
        assert len({r["inci"] for r in rows}) == len(rows)
        total = sum((D(r["percent"]) for r in rows), D(0))
        assert total == D("100.00"), (f["id"], total)
        assert f["mass_audit"]["total_percent"] == "100.00"
        for r in rows:
            p = D(r["percent"])
            assert p > 0 and p == p.quantize(D("0.01"))
            assert D(0) < D(r["assay_fraction"]) <= D(1)
            assert D(0) <= D(r["known_water_fraction"]) <= D(1)
            assert D(r["assay_fraction"]) + D(r["known_water_fraction"]) <= D("1.0001")
            for forbidden in ("q.s", "به‌قدر کافی", "اختیاری", "تا رسیدن"):
                assert forbidden.lower() not in (r["percent"] + " " + r["role"]).lower()
        water = next(D(r["percent"]) for r in rows if r["inci"] == "Aqua (Water)")
        assert water == D(f["mass_audit"]["added_water_percent"])
        known = sum((D(r["percent"]) * D(r["known_water_fraction"]) for r in rows), D(0))
        close(float(known), f["mass_audit"]["known_water_before_reaction_g_per_100g"], 1e-7)
        base_row = next(r for r in rows if r["inci"].startswith("Sodium Hydroxide"))
        base_moles = float(D(base_row["percent"]) * D("0.10") / D("40.00"))
        phenoxy = sum(D(r["percent"]) * D("0.90") for r in rows if r["inci"].startswith("Phenoxyethanol"))
        assert phenoxy <= D("1.00")
        m = f["acid_model"]
        kind = m["type"]
        if kind in ("ideal_monoprotic_hh", "ideal_diprotic_equilibrium", "ideal_coupled_lactone_acid_salt_equilibrium"):
            acid_row = next(r for r in rows if "active_key" in r)
            active = float(D(acid_row["percent"]) * D(acid_row["assay_fraction"]))
        if kind == "ideal_monoprotic_hh":
            mw, pka = m["molecular_weight_g_mol"], m["pKa_25C"]
            n = active / mw
            close(n * 1000, m["total_acid_mmol_per_100g"], 0.002)
            r = base_moles / (n - base_moles)
            ph = pka + math.log10(r)
            close(ph, m["stoichiometric_estimate_pH_from_rounded_charge"], 0.0002)
            close(ph, m["design_target_pH"], 0.01)
            f_neut = r / (1 + r)
            close(n * (1 - f_neut) * mw, m["unionized_acid_g_per_100g"], 0.0002)
            close(2.302585093 * n * 1000 * f_neut * (1 - f_neut),
                  m["incremental_buffer_mmol_NaOH_per_100g_per_pH"], 0.002)
            salt_mw = mw - 1.008 + 22.98977
            lhs = active + base_moles * 40.00
            rhs = n * (1 - f_neut) * mw + n * f_neut * salt_mw + base_moles * 18.015
            close(lhs, rhs, 0.012)  # rounded tabular molecular weights
            close(base_moles * 18.015, m["reaction_water_g_per_100g"], 0.0002)
        elif kind == "ideal_diprotic_equilibrium":
            mw = m["molecular_weight_g_mol"]
            n = active / mw
            ph = m["stoichiometric_estimate_pH_from_rounded_charge"]
            h = 10 ** (-ph)
            ka1, ka2 = 10 ** (-m["pKa1_25C"]), 10 ** (-m["pKa2_25C"])
            r1, r2 = ka1 / h, ka1 * ka2 / h**2
            den = 1 + r1 + r2
            a0, a1, a2 = 1 / den, r1 / den, r2 / den
            close(a0 + a1 + a2, 1, 1e-10)
            close(base_moles, n * (a1 + 2 * a2), 2e-5)
            close(a0, m["species_fraction_H2A"], 2e-5)
            close(ph, m["design_target_pH"], 0.01)
            replacement = mw - 1.008 + 22.98977
            lhs = active + base_moles * 40.00
            rhs = n * (a0 * mw + a1 * replacement + a2 * (mw + 2 * (replacement - mw))) + base_moles * 18.015
            close(lhs, rhs, 0.015)
            close(base_moles * 18.015, m["reaction_water_g_per_100g"], 0.0002)
        else:
            n = active / 178.14
            ph = m["stoichiometric_estimate_pH_from_rounded_charge"]
            kh, ka = 7.7, 1.99e-4
            rr = ka / 10 ** (-ph)
            den = 1 / kh + 1 + rr
            fl, fha, fa = (1 / kh) / den, 1 / den, rr / den
            close(fl + fha + fa, 1, 1e-10)
            close(base_moles, n * fa, 2e-5)
            close(fl, m["equilibrium_fraction_delta_lactone"], 2e-5)
            close(fha, m["equilibrium_fraction_unionized_gluconic_acid"], 2e-5)
            close(ph, m["design_target_pH"], 0.01)
            # Direct base ring-opening has zero net water; each residual HA holds one water.
            lhs = active + base_moles * 40.00
            rhs = n * (fl * 178.14 + fha * 196.16 + fa * 218.14) - n * fha * 18.015
            close(lhs, rhs, 0.01)
            close(-n * fha * 18.015, m["net_reaction_water_g_per_100g"], 0.0002)
        known_plus = float(known) + f["mass_audit"]["reaction_water_g_per_100g"]
        close(known_plus, f["mass_audit"]["known_water_plus_net_reaction_g_per_100g"], 0.0002)
        assert known_plus > 0

    by_id = {f["id"]: f for f in fs}
    def active(fid):
        f = by_id[fid]
        r = next(r for r in f["ingredients"] if "active_key" in r)
        return D(r["percent"]) * D(r["assay_fraction"])
    assert active("F2") == active("F8") == D("4.9995")
    for a, b in zip(by_id["F2"]["ingredients"], by_id["F8"]["ingredients"]):
        if not a["inci"].startswith(("Aqua", "Sodium Hydroxide")):
            assert a == b
    assert by_id["F2"]["acid_model"]["unionized_acid_g_per_100g"] > by_id["F8"]["acid_model"]["unionized_acid_g_per_100g"]
    assert by_id["F2"]["acid_model"]["remaining_unionized_acid_mmol_per_100g"] > by_id["F8"]["acid_model"]["remaining_unionized_acid_mmol_per_100g"]
    # Local differential buffer capacity is distinct from total remaining acid reserve.
    assert by_id["F8"]["acid_model"]["incremental_buffer_mmol_NaOH_per_100g_per_pH"] > by_id["F2"]["acid_model"]["incremental_buffer_mmol_NaOH_per_100g_per_pH"]

    s3 = by_id["F3"]["solubility_screen"]
    assert 0 < s3["vant_Hoff_extrapolated_mass_solubility_percent_5C_NOT_MEASURED"] < s3["binary_mass_solubility_percent_20C"] < s3["binary_mass_solubility_percent_25C"]
    assert s3["ideal_unionized_to_extrapolated_5C_ratio"] < 0.35
    assert by_id["F3"]["acid_model"]["active_input_g_per_100g"] < 2.0
    s5 = by_id["F5"]["solubility_screen"]
    assert s5["approximate_dissolved_share_of_100_g_L_input"] < 10
    print("PASS: 8 exact 100.00% formulas; assay, NaOH, water/reaction mass, coupled GDL, diprotic azelaic, pair F2/F8 and solubility screens")


if __name__ == "__main__":
    main()
