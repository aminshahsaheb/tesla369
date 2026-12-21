"""Round 7: checks that follow GPT's round-7 reply.

1. M4 of the smooth knot against polyline length (GPT's 8.99986e-5 equals the 2400-segment value; round 6 used 1200).
2. H5 with a series capacitor (GPT: an R-L-C source cannot be excluded from five rows). Passive, bounded fits.
3. Comparison of GPT's printed independent numbers with this repository's round-6 values.
"""
import csv

import numpy as np
from scipy.optimize import least_squares

from _paths import DATA
from rsi2013_vs_rmf2024 import RSI, R_SERIES
from round5_checks import knot_field, sig
from round6_checks import bundle_best, mean_abs_b_gauss, mean_abs_b_sobol, write_csv


def m4_polyline_rows(nsegs=(240, 600, 1200, 2400, 4800)):
    rows = []
    ref = None
    for n in nsegs:
        f = knot_field(n)
        g = mean_abs_b_gauss(f, 10)
        s = mean_abs_b_sobol(f, 15)
        ref = g if n == nsegs[-1] else ref
        rows.append(dict(segments=n, M4_gauss_T_per_A=sig(g, 7), M4_sobol_T_per_A=sig(s, 7)))
    last = rows[-1]["M4_gauss_T_per_A"]
    for r in rows:
        r["change_vs_finest_pct"] = round(100 * (r["M4_gauss_T_per_A"] - last) / last, 4)
    return rows


def _data():
    f = np.array([r[0] for r in RSI], float)
    Z = np.array([r[1] for r in RSI])
    q = np.array([r[4] / r[3] for r in RSI])
    R = R_SERIES
    X = np.sqrt(Z ** 2 - R ** 2)
    half = 0.5 * (0.005 / np.array([r[4] for r in RSI]) + 0.005 / np.array([r[3] for r in RSI])) * q
    return f, Z, q, R, X, half


def h5_rlc_fits(n_starts=60, seed=5):
    """q = k |Z_coil| / |Z_coil + Zs|, Zs = Rs + j(w Ls - 1/(w Cs)). Passive bounds: Rs, Ls >= 0, Cs > 0."""
    f, Z, q, R, X, half = _data()
    w = 2 * np.pi * f
    rng = np.random.default_rng(seed)

    def model(p, with_rs):
        k, ls, ic = p[0], p[1] * 1e-3, p[2] * 1e3            # Ls in mH, 1/C in kF^-1 -> 1/C [1/F] = ic*1e3
        rs = p[3] if with_rs else 0.0
        xs = w * ls - ic / w
        return k * Z / np.sqrt((R + rs) ** 2 + (X + xs) ** 2)

    out = []
    for label, with_rs in (("k, Ls, Cs (series L and C)", False), ("k, Rs, Ls, Cs (series R, L and C)", True)):
        lo = [0.5, 0.0, 0.0] + ([0.0] if with_rs else [])
        hi = [1.5, 20.0, 1e3] + ([50.0] if with_rs else [])   # 1/C up to 1e6 F^-1 (C down to 1 uF)
        best = None
        for _ in range(n_starts):
            p0 = [rng.uniform(0.8, 1.2), rng.uniform(0, 3), rng.uniform(0, 50)] + ([rng.uniform(0, 5)] if with_rs else [])
            s = least_squares(lambda p: model(p, with_rs) - q, p0, bounds=(lo, hi))
            if best is None or s.cost < best.cost:
                best = s
        resid = model(best.x, with_rs) - q
        ic = best.x[2] * 1e3
        c_uF = (1e6 / ic) if ic > 1e-12 else float("inf")
        f0 = (1 / (2 * np.pi * np.sqrt(best.x[1] * 1e-3 * (1 / ic)))) if ic > 1e-12 and best.x[1] > 0 else float("nan")
        out.append(dict(model=label, k=round(float(best.x[0]), 4), Ls_mH=round(float(best.x[1]), 4),
                        Cs_uF=round(float(c_uF), 1) if np.isfinite(c_uF) else "inf",
                        Rs_ohm=round(float(best.x[3]), 3) if with_rs else 0.0,
                        series_resonance_Hz=round(float(f0), 1) if np.isfinite(f0) else "none",
                        rms_residual=round(float(np.sqrt(np.mean(resid ** 2))), 4),
                        residual_over_rounding_halfwidth=round(float(np.max(np.abs(resid) / half)), 2),
                        parameters=len(best.x), data_points=len(q)))
    return out


# GPT's printed independent values (round 7), for the comparison table
GPT_R7 = {
    "M1 Rodin A": (0.004337335, 0.0043373),
    "M1 Rodin B": (0.06379974, 0.0638),
    "M1 Helmholtz": (0.000125781, 1.2578e-4),
    "M1 anti-Helmholtz": (0.000966312, 9.6631e-4),
    "M2 Rodin A (multi-start)": (1.75472e-7, 1.7547e-7),
    "M2 Rodin B (multi-start)": (1.30611e-5, 1.3061e-5),
    "M2 Helmholtz (multi-start)": (2.84665e-9, 2.8466e-9),
    "M2 anti-Helmholtz (multi-start)": (5.92682e-9, 5.9268e-9),
    "M4 Rodin A (2400 segments)": (8.99986e-5, 8.99986e-5),     # compared with this repo's 2400-segment value below
    "M4 Rodin B": (1.82411e-4, 1.82411e-4),
    "M4 Helmholtz": (2.799e-5, 2.799e-5),
    "M4 anti-Helmholtz": (4.04129e-6, 4.04129e-6),
    "Ref-4b centre field per metre, 0.50 mm (uT/A per m)": (396.764, None),
    "Ref-4b centre field per metre, 0.55 mm (uT/A per m)": (388.176, None),
    "Ref-4b turns, 0.50 mm": (103.124, None),
    "Ref-4b turns, 0.55 mm": (102.548, None),
}


def comparison_rows(m4_rows):
    m4_2400 = [r for r in m4_rows if r["segments"] == 2400][0]["M4_gauss_T_per_A"]
    b05, _ = bundle_best()
    b055, _ = bundle_best(d=0.55e-3)
    live = {"Ref-4b centre field per metre, 0.50 mm (uT/A per m)": b05["uT_per_A_per_m"],
            "Ref-4b centre field per metre, 0.55 mm (uT/A per m)": b055["uT_per_A_per_m"],
            "Ref-4b turns, 0.50 mm": b05["turns"], "Ref-4b turns, 0.55 mm": b055["turns"]}
    rows = []
    for k, (gpt, mine) in GPT_R7.items():
        if k.startswith("M4 Rodin A"):
            mine = m4_2400
        if mine is None:
            mine = live[k]
        rows.append(dict(quantity=k, gpt_value=gpt, repo_value=round(mine, 7) if mine > 1e-3 else mine, difference_pct=round(100 * (gpt - mine) / mine, 4)))
    return rows


def main():
    print("== 1. M4 of the smooth knot against polyline length ==")
    m4 = m4_polyline_rows(); [print("  ", r) for r in m4]
    write_csv("round7_m4_polyline.csv", m4)
    print("\n== 2. H5 with a series capacitor ==")
    h = h5_rlc_fits(); [print("  ", r) for r in h]
    write_csv("round7_h5_rlc_fits.csv", h)
    print("\n== 3. GPT's independent values against the repository ==")
    c = comparison_rows(m4); [print("  ", r) for r in c]
    write_csv("round7_gpt_comparison.csv", c)


if __name__ == "__main__":
    main()
