"""Round 8: checks that follow GPT's round-8 reply (protocol draft v2.4).

1. Same-envelope fit table (GPT's table): which geometries fit the envelope of radius 49.75 mm, |z| <= 17.625 mm, wire >= 12.5 mm from the centre.
2. The multi-start rule as GPT proposed it (3 fixed seeds x 24 surface starts and 24 interior starts, surface and interior maxima reported
   separately, spread over mean <= 0.5 %), run once on the four test models as a METHOD test. The decision geometries are not touched.
3. GPT's independent R-L-C fit against Claude's, and the normalised ratio table of the H5 hypotheses.
"""
import math
import time

import numpy as np
from scipy.optimize import minimize

from _paths import DATA
from protocol_geometry import OUT, read_units
from round4_checks import models
from round5_checks import knot_field, sig
from round6_checks import R_BALL, m2_point, write_csv
from rsi2013_vs_rmf2024 import RSI

SEEDS = (202601, 202602, 202603)       # repeat seeds of the multi-start rule (doc 09 v2.4, section 5)
N_START = 24                            # surface starts and interior starts, per seed
POWELL = dict(xtol=1e-6, ftol=1e-13, maxiter=300)
ENVELOPE = dict(r_out=49.75e-3, z_half=17.625e-3, d_min=12.5e-3)


# ---------------------------------------------------------------- 1. envelope fit
def envelope_rows(out=OUT):
    rows = []
    for name in ("ref1", "ref2", "ref3", "ref4", "ref4b", "rodin_a", "rodin_b"):
        us = read_units(name, out)
        rmax, zmax, dmin = 0.0, 0.0, 1e9
        for u in us:
            if u["kind"] == "rings":
                rmax, zmax, dmin = max(rmax, u["radius"]), max(zmax, abs(u["z"])), min(dmin, math.hypot(u["radius"], u["z"]))
            else:
                P = u["P"]
                rho = np.hypot(P[:, 0], P[:, 1])
                rmax, zmax = max(rmax, float(rho.max())), max(zmax, float(np.abs(P[:, 2]).max()))
                a, b = P[:-1], P[1:]
                d = b - a
                s = np.clip(-np.sum(a * d, axis=1) / np.sum(d * d, axis=1), 0.0, 1.0)   # closest point of each segment to the origin
                dmin = min(dmin, float(np.linalg.norm(a + s[:, None] * d, axis=1).min()))
        ok = rmax <= ENVELOPE["r_out"] + 1e-9 and zmax <= ENVELOPE["z_half"] + 1e-9 and dmin >= ENVELOPE["d_min"] - 1e-9
        rows.append(dict(geometry=name, r_max_mm=round(rmax * 1e3, 3), z_abs_max_mm=round(zmax * 1e3, 3),
                         wire_min_distance_from_centre_mm=round(dmin * 1e3, 3), fits_envelope="yes" if ok else "no"))
    return rows


# ---------------------------------------------------------------- 2. multi-start rule
def starts(seed, radius=R_BALL, n=N_START):
    rng = np.random.default_rng(seed)
    v = rng.normal(size=(n, 3))
    surface = radius * v / np.linalg.norm(v, axis=1)[:, None]
    w = rng.normal(size=(n, 3))
    w /= np.linalg.norm(w, axis=1)[:, None]
    interior = w * radius * (rng.random(n) ** (1 / 3))[:, None]
    return surface, interior


def best_of(field, S, delta=2e-5):
    best = -1.0
    for s in S:
        res = minimize(lambda x: -m2_point(x, field, delta), s, method="Powell", options=POWELL)
        best = max(best, -res.fun)
    return best


def multistart_rows(models_to_run=None, n_start=N_START, seeds=SEEDS):
    mods = dict(models())
    mods["Rodin A: smooth T(5,12), 1 path"] = knot_field(2400)
    rows = []
    for name, fld in mods.items():
        if models_to_run and name not in models_to_run:
            continue
        surf, inter = [], []
        t0 = time.time()
        for sd in seeds:
            S, I = starts(sd, n=n_start)
            surf.append(best_of(fld, S))
            inter.append(best_of(fld, I))
        sp = lambda a: 100 * (max(a) - min(a)) / (sum(a) / len(a))
        rows.append(dict(model=name, n_start=n_start, seeds="/".join(map(str, seeds)),
                         surface_maxima=" ".join(f"{sig(v, 6):.6g}" for v in surf), surface_spread_pct=round(sp(surf), 4),
                         interior_maxima=" ".join(f"{sig(v, 6):.6g}" for v in inter), interior_spread_pct=round(sp(inter), 4),
                         seconds=round(time.time() - t0, 1)))
    return rows


# ---------------------------------------------------------------- 3. R-L-C comparison
def rlc_residuals(k, Rs, Ls, Cs):
    from rsi2013_vs_rmf2024 import R_SERIES
    f = np.array([r[0] for r in RSI], float)
    Z = np.array([r[1] for r in RSI])
    q = np.array([r[4] / r[3] for r in RSI])
    X = np.sqrt(Z ** 2 - R_SERIES ** 2)
    w = 2 * np.pi * f
    Zc = R_SERIES + 1j * X
    Zs = Rs + 1j * (w * Ls - 1 / (w * Cs))
    return k * np.abs(Zc) / np.abs(Zc + Zs) - q


def h5_rows():
    q = np.array([r[4] / r[3] for r in RSI])
    f = [r[0] for r in RSI]
    norm = q / q[0]
    res = rlc_residuals(1.26663, 0.0, 0.6710e-3, 304.96e-6)
    gpt = [-0.00007, 0.01234, -0.05516, 0.01210, 0.03165]
    return [dict(f_Hz=int(fi), q=round(float(qi), 4), q_over_q100=round(float(ni), 4), drop_vs_100Hz_pct=round(100 * (1 - float(ni)), 1),
                 rlc_model_minus_data=round(float(ri), 5), gpt_printed_residual=g)
            for fi, qi, ni, ri, g in zip(f, q, norm, res, gpt)]


def main():
    print("== 1. same-envelope fit ==")
    er = envelope_rows()
    for r in er:
        print(r)
    write_csv("round8_envelope_fit.csv", er)
    print("\n== 3. H5 ratios and R-L-C residuals ==")
    hr = h5_rows()
    for r in hr:
        print(r)
    write_csv("round8_h5_ratios_and_rlc_residuals.csv", hr)
    print("\n== 2. multi-start rule, method test on the four test models ==")
    mr = multistart_rows()
    for r in mr:
        print(r)
    write_csv("round8_multistart_method_test.csv", mr)


if __name__ == "__main__":
    main()
