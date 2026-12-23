"""Round-6 checks (evidence level C unless stated): what the round-6 review of GPT's reply needed.

GPT (round 6) reproduced N34 and N36, could not reproduce N35 numerically in its environment (graded [N]), asked for
(a) a finite-difference step test of M1, (b) a stronger search for M2 than "surface plus lattice", (c) a precise M4,
(d) the required source impedance for H5, and challenged Ref-4 as a buildable reference.  This script answers them with
independent-method checks by Claude (they are not a second author's reproduction: the ledger keeps that distinction).

  1. N34: exact interval of constant V from the rounding bounds (no grid) and the integer-millivolt count;
  2. N36: precise percentages and the benchmark ratios against Ref-4;
  3. N35 robustness: M1 surface maximum with three finite-difference steps (0.02, 0.01, 0.005 mm), a fourth-order stencil,
     a Sobol sampler and a different optimiser (Powell) - agreement with the round-5 value is the test;
  4. M2: multi-start maximisation inside and on the ball against surface sampling and lattice (the maximum principle
     does not hold for M2, so a search is needed);
  5. M4 as a volume mean with two independent quadratures;
  6. H5: required extra source impedance row by row, with the calibration factor k free or fixed, and two-parameter source
     models (series resistance, series inductance) fitted to B_exp / B_theory;
  7. a buildable compact bundle (touching 0.5 mm wire, inner radius 1.45 cm, 10 m): centre field per metre.

Outputs: data/round6_*.csv.  No inter-model ratio of M1 or M2 is printed: those stay with the frozen run.
"""
import csv
import math

import numpy as np
from scipy.optimize import minimize, least_squares
from scipy.stats import qmc

from _paths import DATA, MU0
from rsi2013_vs_rmf2024 import RSI, R_SERIES
from round4_checks import grad_frobenius, models, sphere_nodes
from round5_checks import fib_sphere, knot_field, m2_values, reference_bookkeeping, sig, to_xyz
from protocol_params import SEED_M1_SOBOL, SEED_M4_SOBOL, POWELL_M1

R_BALL = 1.0e-2


# ---------------------------------------------------------------- 1. exact V window
def v_window_exact():
    Z = np.array([r[1] for r in RSI]); I = np.array([r[2] for r in RSI])
    lo = float(np.max(Z * (I - 0.005))); hi = float(np.min(Z * (I + 0.005)))
    mv = [v / 1000 for v in range(10900, 11100) if lo <= v / 1000 < hi]
    return dict(V_lo=lo, V_hi=hi, n_millivolt_steps=len(mv), width_percent=100 * (hi - lo) / ((hi + lo) / 2))


# ---------------------------------------------------------------- 2. N36 percentages and benchmark ratios
def n36_percentages():
    b = reference_bookkeeping()
    # recompute from unrounded values to avoid the rounding of the printed 53.0 and 69.3
    R = 3.2125e-2
    ref1 = MU0 / (4 * math.pi * R * R) * 1e6
    ref2 = (4 / 5) ** 1.5 * ref1
    ref4 = MU0 / (4 * math.pi * 1.45e-2 ** 2) * 1e6
    knot, star = float(b["per_m_knot"]), float(b["per_m_star"])
    return dict(ref1=ref1, ref2=ref2, ref4=ref4, knot=knot, star=star,
                knot_over_ref1=100 * knot / ref1, knot_over_ref2=100 * knot / ref2,
                star_over_ref1=100 * star / ref1, star_over_ref2=100 * star / ref2,
                knot_over_ref4=100 * knot / ref4, star_over_ref4=100 * star / ref4)


# ---------------------------------------------------------------- 3. M1 robustness
def grad_frob4(P, field, h):
    """Fourth-order central differences: (-f(x+2h) + 8 f(x+h) - 8 f(x-h) + f(x-2h)) / (12 h), Frobenius norm."""
    G = np.zeros((len(P), 3, 3))
    for j in range(3):
        e = np.zeros(3); e[j] = h
        G[:, :, j] = (-field(P + 2 * e) + 8 * field(P + e) - 8 * field(P - e) + field(P - 2 * e)) / (12 * h)
    return np.sqrt(np.sum(G * G, axis=(1, 2)))


def sobol_sphere(n_log2, radius, seed=SEED_M1_SOBOL):
    u = qmc.Sobol(d=2, scramble=True, seed=seed).random_base2(n_log2)
    phi = np.arccos(1 - 2 * u[:, 0]); th = 2 * np.pi * u[:, 1]
    return radius * np.column_stack([np.cos(th) * np.sin(phi), np.sin(th) * np.sin(phi), np.cos(phi)])


def surface_max_independent(field, h, order=2, n_log2=13, n_refine=8, radius=R_BALL, seed=SEED_M1_SOBOL):
    """Sobol sampling of the sphere, Powell refinement, stencil h (order 2 or 4). The seed is the protocol's (202604); round 6 used the default 7."""
    gfun = grad_frobenius if order == 2 else grad_frob4
    P = sobol_sphere(n_log2, radius, seed=seed)
    g = gfun(P, field, h)
    idx = np.argsort(g)[::-1][:n_refine]
    best = float(g[idx[0]])

    def neg(a):
        return -float(gfun(to_xyz(a, radius), field, h)[0])

    for k in idx:
        x, y, z = P[k] / radius
        res = minimize(neg, np.array([math.acos(z), math.atan2(y, x)]), method="Powell",
                       options=dict(POWELL_M1))
        best = max(best, -res.fun)
    return best


def m1_robustness(nseg_knot=2400):
    rows = []
    mods = dict(models())
    mods["Rodin A: smooth T(5,12), 1 path"] = knot_field(nseg_knot)
    for name, fld in mods.items():
        for order, hs in ((2, (2e-5, 1e-5, 5e-6)), (4, (4e-5, 2e-5))):
            for h in hs:
                n_log2 = 12 if name.startswith("Rodin A") else 13
                v = surface_max_independent(fld, h, order=order, n_log2=n_log2, n_refine=6 if name.startswith("Rodin A") else 8)
                rows.append(dict(model=name, stencil_order=order, step_mm=h * 1e3, M1_surface_max=sig(v, 5),
                                 sampler="Sobol 2^%d + Powell" % n_log2))
    return rows


# ---------------------------------------------------------------- 4. M2 search
def m2_point(x, field, delta=2e-5, radius=R_BALL):
    """M2 at one point; a point outside the ball is projected onto the surface (so the search is confined)."""
    x = np.asarray(x, float)
    r = np.linalg.norm(x)
    if r > radius:
        x = x * (radius / r)
    return float(m2_values(x[None, :], field, delta)[0])


def m2_search(field, n_surface_start=12, n_ball_start=12, seed=3, radius=R_BALL):
    rng = np.random.default_rng(seed)
    starts = list(fib_sphere(n_surface_start, radius))
    for _ in range(n_ball_start):
        v = rng.normal(size=3); v /= np.linalg.norm(v)
        starts.append(v * radius * rng.random() ** (1 / 3))
    best, where = -1.0, None
    for s in starts:
        res = minimize(lambda x: -m2_point(x, field), s, method="Powell", options=dict(xtol=1e-6, ftol=1e-13, maxiter=300))
        if -res.fun > best:
            x = res.x if np.linalg.norm(res.x) <= radius else res.x * radius / np.linalg.norm(res.x)
            best, where = -res.fun, float(np.linalg.norm(x) / radius)
    return best, where


def m2_methods(nseg_knot=1200):
    rows = []
    mods = dict(models())
    mods["Rodin A: smooth T(5,12), 1 path"] = knot_field(nseg_knot)
    for name, fld in mods.items():
        surf = float(m2_values(fib_sphere(4000 if name.startswith("Rodin A") else 12000, R_BALL), fld, 2e-5).max())
        lat = float(m2_values(sphere_nodes(R_BALL, 1.25e-3 if name.startswith("Rodin A") else 0.625e-3), fld, 2e-5).max())
        opt, rel_r = m2_search(fld, n_surface_start=6 if name.startswith("Rodin A") else 12,
                               n_ball_start=6 if name.startswith("Rodin A") else 12)
        rows.append(dict(model=name, M2_surface_sampling=sig(surf, 5), M2_lattice_same_stencil=sig(lat, 5),
                         M2_multistart_max=sig(opt, 5), opt_over_surface=round(opt / surf, 4),
                         lattice_over_surface=round(lat / surf, 4), argmax_radius_over_R=round(rel_r, 3)))
    return rows


# ---------------------------------------------------------------- 5. M4 volume mean
def mean_abs_b_gauss(field, n, radius=R_BALL):
    """(1/V) integral of |B| over the ball: Gauss-Legendre in r (weight r^2) and cos(theta), uniform in phi."""
    xr, wr = np.polynomial.legendre.leggauss(n)
    r = 0.5 * radius * (xr + 1); wr = 0.5 * radius * wr
    xc, wc = np.polynomial.legendre.leggauss(n)
    nphi = 2 * n
    phi = (np.arange(nphi) + 0.5) * 2 * np.pi / nphi
    R_, C_, F_ = np.meshgrid(r, xc, phi, indexing="ij")
    S = np.sqrt(1 - C_ ** 2)
    P = np.column_stack([(R_ * S * np.cos(F_)).ravel(), (R_ * S * np.sin(F_)).ravel(), (R_ * C_).ravel()])
    W = (wr[:, None, None] * R_ ** 2 * wc[None, :, None] * (2 * np.pi / nphi)).ravel()
    return float(np.sum(W * np.linalg.norm(field(P), axis=1)) / (4 / 3 * np.pi * radius ** 3))


def mean_abs_b_sobol(field, n_log2, radius=R_BALL, seed=SEED_M4_SOBOL):
    u = qmc.Sobol(d=3, scramble=True, seed=seed).random_base2(n_log2)
    r = radius * u[:, 0] ** (1 / 3); c = 1 - 2 * u[:, 1]; ph = 2 * np.pi * u[:, 2]
    s = np.sqrt(1 - c * c)
    P = np.column_stack([r * s * np.cos(ph), r * s * np.sin(ph), r * c])
    return float(np.mean(np.linalg.norm(field(P), axis=1)))


def m4_rows(nseg_knot=1200):
    rows = []
    mods = dict(models())
    mods["Rodin A: smooth T(5,12), 1 path"] = knot_field(nseg_knot)
    for name, fld in mods.items():
        g = [mean_abs_b_gauss(fld, n) for n in (6, 10, 14, 18)]
        q = [mean_abs_b_sobol(fld, k) for k in (12, 14, 16)]
        rows.append(dict(model=name, **{f"GL_n{n}_T_per_A": sig(v, 6) for n, v in zip((6, 10, 14, 18), g)},
                         **{f"Sobol_2^{k}_T_per_A": sig(v, 6) for k, v in zip((12, 14, 16), q)},
                         GL_last_step_change_pct=round(100 * abs(g[-1] - g[-2]) / g[-1], 4),
                         GL_vs_Sobol_pct=round(100 * abs(g[-1] - q[-1]) / g[-1], 4)))
    return rows


# ---------------------------------------------------------------- 6. H5 source models
def h5_tables():
    f = np.array([r[0] for r in RSI], float); Z = np.array([r[1] for r in RSI])
    q = np.array([r[4] / r[3] for r in RSI])
    R = R_SERIES
    X = np.sqrt(Z ** 2 - R ** 2); L = X / (2 * np.pi * f)
    out = []
    for k_label, kk in (("k = 1 (GPT)", 1.0), ("k = q(100 Hz), calibration absorbed", q[0])):
        r = q / kk                                     # I_true / I_calc implied
        zt = Z / r                                     # total impedance seen by the source
        rs = np.sqrt(np.maximum(zt ** 2 - X ** 2, 0)) - R
        ls = (np.sqrt(np.maximum(zt ** 2 - R ** 2, 0)) - X) / (2 * np.pi * f) * 1e3
        for i in range(len(f)):
            out.append(dict(assumption=k_label, f_Hz=f[i], q=round(q[i], 3), I_true_over_I_calc=round(r[i], 3),
                            Rs_needed_ohm=round(float(rs[i]), 3), Ls_needed_mH=round(float(ls[i]), 3),
                            zt_below_R_note="" if zt[i] >= R else "|Z|/r below R: no passive source impedance can do it"))
    return out


def h5_fits():
    f = np.array([r[0] for r in RSI], float); Z = np.array([r[1] for r in RSI])
    q = np.array([r[4] / r[3] for r in RSI]); R = R_SERIES
    X = np.sqrt(Z ** 2 - R ** 2)
    half = 0.5 * (0.005 / np.array([r[4] for r in RSI]) + 0.005 / np.array([r[3] for r in RSI])) * q   # rounding half-width of q
    res = []
    models_ = {
        "k only (no source impedance)": (lambda p: p[0] * np.ones_like(f), [1.0]),
        "k, constant Rs": (lambda p: p[0] * Z / np.sqrt((R + p[1]) ** 2 + X ** 2), [1.0, 0.5]),
        "k, constant Ls (mH)": (lambda p: p[0] * Z / np.sqrt(R ** 2 + (X + 2 * np.pi * f * p[1] * 1e-3) ** 2), [1.0, 0.5]),
        "k, constant Rs, constant Ls": (lambda p: p[0] * Z / np.sqrt((R + p[1]) ** 2 + (X + 2 * np.pi * f * p[2] * 1e-3) ** 2), [1.0, 0.1, 0.1]),
    }
    for name, (fn, p0) in models_.items():
        s = least_squares(lambda p: fn(p) - q, p0)
        resid = fn(s.x) - q
        res.append(dict(model=name, params=" ".join(f"{v:.4g}" for v in s.x), rms_residual=round(float(np.sqrt(np.mean(resid ** 2))), 4),
                        max_abs_residual=round(float(np.max(np.abs(resid))), 4),
                        residual_over_rounding_halfwidth=round(float(np.max(np.abs(resid) / half)), 2)))
    return res


def emf_over_fB():
    out = []
    for f, z, i, bt, be, emf in RSI:
        out.append(dict(f_Hz=f, emf_V=emf, emf_over_f_Bexp=round(emf / (f * be) * 1e4, 3), emf_over_f_Bth=round(emf / (f * bt) * 1e4, 3)))
    return out


# ---------------------------------------------------------------- 7. buildable compact bundle
def bundle_center_field(n_axial, r_in=1.45e-2, d=0.5e-3, length=10.0):
    """Touching square-packed wire, n_axial turns per layer, layers outward from r_in; stops at `length` of wire."""
    z = (np.arange(n_axial) - (n_axial - 1) / 2) * d
    used, B, k, turns = 0.0, 0.0, 0, 0.0
    rmax = r_in
    while used < length:
        r = r_in + k * d
        per_turn = 2 * np.pi * r
        for zz in z:
            w = min(1.0, (length - used) / per_turn)
            if w <= 0:
                break
            B += w * MU0 * r * r / (2 * (r * r + zz * zz) ** 1.5)
            used += w * per_turn; turns += w; rmax = r
        k += 1
    return dict(n_axial=n_axial, layers=k, turns=turns, B_per_A_mT=B * 1e3, uT_per_A_per_m=B / length * 1e6,
                outer_radius_mm=(rmax + d / 2) * 1e3, half_height_mm=(n_axial * d / 2) * 1e3)


def bundle_best(d=0.5e-3):
    rows = [bundle_center_field(n, d=d) for n in range(1, 121)]
    best = max(rows, key=lambda r: r["B_per_A_mT"])
    return best, rows


def write_csv(name, rows):
    with open(DATA / name, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)


REF_POINTS_CM = ((0.5, 0.0, 0.0), (0.0, 0.7, 0.0), (0.3, 0.3, 0.5), (0.0, 0.0, 0.9))


def reference_points(delta=2e-5, nseg=2400):
    """B, |grad B|_F and |grad(B^2/2)| per ampere (one pass or the stated pair) at a few fixed points in the 1 cm ball.
    Meant for hand-checking another implementation when the full surface search cannot be run."""
    mods = dict(models())
    mods["Rodin A: smooth T(5,12), 1 path"] = knot_field(nseg)
    P = np.array(REF_POINTS_CM) * 1e-2
    rows = []
    for name, fld in mods.items():
        B = fld(P)
        g = grad_frobenius(P, fld, delta)
        m2 = m2_values(P, fld, delta)
        for k, pt in enumerate(REF_POINTS_CM):
            def z(v):  # round-off noise from symmetry (|v| < 1e-15 T/A) is written as 0
                return 0.0 if abs(v) < 1e-15 else sig(float(v))
            rows.append({"model": name, "x_cm": pt[0], "y_cm": pt[1], "z_cm": pt[2],
                         "Bx_T_per_A": z(B[k, 0]), "By_T_per_A": z(B[k, 1]),
                         "Bz_T_per_A": z(B[k, 2]), "gradB_F_T_per_m_per_A": sig(float(g[k])),
                         "M2_T2_per_m_per_A2": sig(float(m2[k])), "stencil_mm": delta * 1e3})
    return rows


def main():
    print("== 1. exact V window ==")
    v = v_window_exact(); print("  ", v)
    print("\n== 2. N36 percentages ==")
    p = n36_percentages(); print("  ", {k: round(x, 3) for k, x in p.items()})

    print("\n== 3. M1 robustness: Sobol + Powell, steps and orders ==")
    r3 = m1_robustness(); [print("  ", r) for r in r3]
    write_csv("round6_m1_robustness.csv", r3)

    print("\n== 4. M2: surface sampling, lattice, multi-start ==")
    r4 = m2_methods(); [print("  ", r) for r in r4]
    write_csv("round6_m2_methods.csv", r4)

    print("\n== 5. M4 volume mean, two quadratures ==")
    r5 = m4_rows(); [print("  ", r) for r in r5]
    write_csv("round6_m4_volume_mean.csv", r5)

    print("\n== 6. H5 ==")
    t = h5_tables(); [print("  ", r) for r in t]
    write_csv("round6_h5_required_source_impedance.csv", t)
    ft = h5_fits(); [print("  ", r) for r in ft]
    write_csv("round6_h5_source_fits.csv", ft)
    print("  emf / (f B):", emf_over_fB())

    print("\n== 7. buildable compact bundle ==")
    best, rows = bundle_best()
    print("  ", {k: round(v, 3) for k, v in best.items()})
    for n in (1, 5, 10, 20, 40):
        print("  ", {k: round(v, 3) for k, v in rows[n - 1].items()})
    write_csv("round6_compact_bundle.csv", [{k: round(v, 4) for k, v in r.items()} for r in rows])
    best_e, _ = bundle_best(d=0.55e-3)
    print("   with 0.55 mm pitch (enamel allowance):", {k: round(v, 3) for k, v in best_e.items()})

    print("\n== 8. reference points for hand-checking another implementation ==")
    r8 = reference_points(); [print("  ", r) for r in r8]
    write_csv("round6_reference_points.csv", r8)


if __name__ == "__main__":
    main()
