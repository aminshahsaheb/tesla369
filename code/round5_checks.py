"""Round-5 checks (evidence level C): what the round-5 review of GPT's reply needed.

Sources of the numbers (verify against the papers before citing):
  [RSI2013]  Table I (f, |Z|, I, B_theory, B_experiment).
  [GPT-R5]   GPT's round-5 report: the 2013 text says the current was *calculated* from the measured impedance
             (quoted sentence relayed, third-party host, grade P*); the rev-012 MLX90393 tables (re-read by Claude, see
             docs); the 1 % convergence criterion of the sphere metric is not met by the Rodin models at h = 0.625 mm.

What the script does
  1. current from impedance: with a constant drive V the rounded currents of Table I are I = V/|Z|; finds the range of V
     that reproduces all five printed currents, and the ratio B_exp / B_theory (the "implied true-current ratio" if the
     coil current were lower than the calculated one);
  2. small-coil numbers at the two wire pitches (0.11 mm and 0.0953 mm) with the smallest non-overlapping separation;
  3. sphere metric M1 = max |grad B|_F in a 1 cm sphere: (a) grid convergence down to h = 0.15625 mm for the cheap
     models, (b) segment convergence of the polyline used for the smooth knot, (c) M1 on the sphere *surface*:
     each component of grad B is harmonic in a wire-free region, so |grad B|_F^2 is subharmonic and its maximum over the
     ball sits on the boundary (maximum principle). The surface maximum is found by sampling plus local refinement and
     needs no grid; the interior grid maximum must not exceed it. M2 has no such principle and is checked empirically;
  4. equal-wire bookkeeping for the reference coils (turn numbers, centre field per metre of wire) - no M1/M2 ratio
     between models is printed here: those are the decision quantities of the protocol and are run only after it is frozen.

Outputs: data/round5_current_from_impedance.csv, data/round5_sphere_convergence.csv
"""
import csv
import math

import numpy as np
from scipy.optimize import minimize

from _paths import DATA, MU0
from rodin_biot_savart import polyline_field, torus_xyz
from rsi2013_vs_rmf2024 import RSI
from round4_checks import (LoopPair, cube_nodes, field_chunked, grad_frobenius, polyline_ab, sphere_nodes,
                           star_points, star_closed_form, models, pair_field, coil_axial_positions,
                           wire_diameter_from_resistance, R_OUT)

R_RING_CM = 3.2125


# ---------------------------------------------------------------- 1. current from impedance
def current_from_impedance():
    """Range of constant V for which round(V/|Z|, 2) reproduces every printed current of Table I."""
    Z = np.array([r[1] for r in RSI])
    I = np.array([r[2] for r in RSI])
    ok = [V for V in np.arange(10.90, 11.10, 0.001) if np.all(np.round(V / Z, 2) == I)]
    lo, hi = (min(ok), max(ok)) if ok else (None, None)
    Bth = np.array([r[3] for r in RSI])
    Bex = np.array([r[4] for r in RSI])
    rows = []
    for k, r in enumerate(RSI):
        rows.append(dict(f_Hz=r[0], Z_ohm=r[1], I_printed_A=r[2], I_from_11V_A=round(11.0 / r[1], 4),
                         printed_equals_rounded_11V=int(round(11.0 / r[1], 2) == r[2]),
                         Bexp_over_Bth=round(Bex[k] / Bth[k], 3)))
    return dict(V_min=None if lo is None else round(float(lo), 3), V_max=None if hi is None else round(float(hi), 3),
                n_ok=len(ok), rows=rows)


# ---------------------------------------------------------------- 2. small coil at two pitches
def small_coil_numbers():
    r = 1.1e-2
    out = {}
    for label, pitch in (("pitch 0.11 mm", 0.11e-3), ("pitch 0.0953 mm", wire_diameter_from_resistance())):
        s = 21 * pitch                       # coils touching: centre separation = coil length
        zs = np.concatenate([coil_axial_positions(21, pitch, -s / 2), coil_axial_positions(21, pitch, s / 2)])
        out[label] = dict(min_separation_mm=round(s * 1e3, 3), B_over_I_mT_per_A=round(pair_field(r, zs) * 1e3, 4))
    return out


# ---------------------------------------------------------------- 3. sphere metric
def knot_field(nseg, p=5, q=12):
    t = np.linspace(0, 2 * np.pi, nseg + 1)
    a, b = polyline_ab(torus_xyz(p * t, q * t))
    return lambda P: field_chunked(P, a, b)


def fib_sphere(n, radius):
    i = np.arange(n) + 0.5
    phi = np.arccos(1 - 2 * i / n)
    th = np.pi * (1 + 5 ** 0.5) * i
    return radius * np.column_stack([np.cos(th) * np.sin(phi), np.sin(th) * np.sin(phi), np.cos(phi)])


def to_xyz(angles, radius):
    ph, th = angles
    return radius * np.array([[math.cos(th) * math.sin(ph), math.sin(th) * math.sin(ph), math.cos(ph)]])


def surface_max_m1(field, radius=1.0e-2, n_coarse=20000, delta=2e-5, n_refine=12):
    """Maximum of |grad B|_F on the sphere surface: coarse Fibonacci sampling, then Nelder-Mead from the best points."""
    P = fib_sphere(n_coarse, radius)
    g = grad_frobenius(P, field, delta)
    order = np.argsort(g)[::-1][:n_refine]
    best = g[order[0]]

    def neg(a):
        return -grad_frobenius(to_xyz(a, radius), field, delta)[0]

    for k in order:
        x, y, z = P[k] / radius
        a0 = np.array([math.acos(z), math.atan2(y, x)])
        res = minimize(neg, a0, method="Nelder-Mead", options=dict(xatol=1e-7, fatol=1e-12, maxiter=300))
        best = max(best, -res.fun)
    return float(best), float(g.max())


def interior_max_m1(field, radius=1.0e-2, h=0.625e-3, stencil=None):
    """Lattice maximum inside the ball; stencil defaults to h (as in round 4), pass a small one to separate the two errors."""
    P = sphere_nodes(radius, h)
    return float(grad_frobenius(P, field, h if stencil is None else stencil).max())


def m2_values(P, field, delta):
    """|grad(B^2/2)| at points P (T^2/m per A^2)."""
    g = np.zeros((len(P), 3))
    for j in range(3):
        e = np.zeros(3)
        e[j] = delta
        bp, bm = field(P + e), field(P - e)
        g[:, j] = (np.sum(bp * bp, axis=1) - np.sum(bm * bm, axis=1)) / (4 * delta)
    return np.linalg.norm(g, axis=1)


def m2_surface_and_interior(field, radius=1.0e-2, n_surface=20000, h=0.625e-3, delta=2e-5):
    surf = float(m2_values(fib_sphere(n_surface, radius), field, delta).max())
    inner = float(m2_values(sphere_nodes(radius, h), field, delta).max())
    return surf, inner


def sig(x, n=4):
    return float(f"{x:.{n}g}")


def sphere_convergence_rows():
    rows = []
    mods = models()
    cheap = {k: v for k, v in mods.items() if not k.startswith("Rodin A")}
    for name, fld in cheap.items():
        for h in (1.25e-3, 0.625e-3, 0.3125e-3, 0.15625e-3):
            rows.append(dict(model=name, what="grid max, stencil = h", h_mm=h * 1e3, nseg="", M1=sig(interior_max_m1(fld, h=h))))
    # smooth knot: segment convergence at fixed grid
    for nseg in (600, 1200, 2400):
        for h in (1.25e-3, 0.625e-3):
            rows.append(dict(model="Rodin A: smooth T(5,12), 1 path", what="grid max, stencil = h", h_mm=h * 1e3,
                             nseg=nseg, M1=sig(interior_max_m1(knot_field(nseg), h=h))))
    return rows


def surface_rows():
    rows = []
    mods = models()
    items = [(k, v, "") for k, v in mods.items() if not k.startswith("Rodin A")]
    for nseg in (1200, 2400, 4800):
        items.append(("Rodin A: smooth T(5,12), 1 path", knot_field(nseg), nseg))
    for name, fld, nseg in items:
        best, coarse = surface_max_m1(fld, n_coarse=20000 if nseg == "" else 8000)
        rows.append(dict(model=name, what="surface max (refined), stencil 0.02 mm", h_mm="", nseg=nseg, M1=sig(best)))
    return rows


# ---------------------------------------------------------------- 3e. MLX90393, datasheet rev 012 (18 Nov 2025)
# Constants below were read by Claude from the official Melexis PDF (WebFetch, round 5) and agree with GPT's tables.
# Which Table-20 cells are forbidden with the default HALLCONF = 0xC rests on the red shading of the PDF, which
# the text extraction did not show: that part stays "relayed by GPT".
MLX_TXYZ_MS = {  # DIG_FILT -> (OSR 0..3), Table 19, ms
    0: (1.27, 1.84, 3.00, 5.30),
    7: (25.65, 50.61, 100.53, 200.37),
}
MLX_ODR_HZ = {  # DIG_FILT -> (OSR 0..3), Table 20, Hz (permitted only with HALLCONF = 0x0 for the first cell(s))
    0: (716.9, 493.0, 303.4, 171.5),
    1: (622.7, 408.0, 241.5, 133.0),
    7: (35.4, 18.0, 9.0, 4.5),
}


def mlx_tconvm_us(osr, dig_filt):
    """One axis, microseconds: TCONVM = 67 + 64 * 2^OSR * (2 + 2^DIG_FILT)."""
    return 67 + 64 * 2 ** osr * (2 + 2 ** dig_filt)


def mlx_txyz_fit_ms(osr, dig_filt, c_us=493.0):
    """3 axes plus one overhead constant c fitted on the printed (0, 0) cell: reconstruction, not a datasheet formula."""
    return (3 * mlx_tconvm_us(osr, dig_filt) + c_us) / 1000.0


def mlx_rev012():
    rows = []
    for df, vals in MLX_TXYZ_MS.items():
        for osr, printed in enumerate(vals):
            rows.append(dict(DIG_FILT=df, OSR=osr, TXYZ_printed_ms=printed, TXYZ_fit_ms=round(mlx_txyz_fit_ms(osr, df), 3),
                             TCONVM_one_axis_us=mlx_tconvm_us(osr, df)))
    return dict(rows=rows, raw_single_axis_rate_Hz=round(1e6 / mlx_tconvm_us(0, 0), 0),
                max_odr_default_hallconf_Hz=493.0, max_odr_hallconf0_Hz=716.9,
                nyquist_default_Hz=246.5, nyquist_hallconf0_Hz=358.45,
                paper_gives=dict(OSR=None, DIG_FILT=None, rate=None, axes=None, rms_or_peak=None))


# ---------------------------------------------------------------- 4. equal-wire bookkeeping
def reference_bookkeeping(L=10.0, d=0.5e-3, rho=1.724e-8):
    R = R_RING_CM * 1e-2
    area = math.pi * (d / 2) ** 2
    res = rho * L / area
    n_loop = L / (2 * math.pi * R)
    per_m_loop = MU0 / (4 * math.pi * R * R) * 1e6                       # uT/A per m of wire, ring radius
    per_m_helm = (4 / 5) ** 1.5 * per_m_loop                           # Helmholtz pair at the same radius
    knot = torus_xyz(5 * np.linspace(0, 2 * np.pi, 40001), 12 * np.linspace(0, 2 * np.pi, 40001))
    path_len = float(np.sum(np.linalg.norm(np.diff(knot, axis=0), axis=1)))
    per_m_knot = polyline_field(knot, np.zeros(3))[2] / path_len * 1e6
    per_m_star = star_closed_form() / (12 * 2 * math.sqrt(R_OUT ** 2 - (R_OUT * math.cos(math.radians(75))) ** 2)) * 1e6
    return dict(R_ohm=round(res, 3), P_W=round(res, 3), loop_turns=round(n_loop, 2), helmholtz_turns_per_coil=round(n_loop / 2, 2),
                knot_path_m=round(path_len, 3), knot_passes_in_10m=round(L / path_len, 2),
                per_m_loop=round(per_m_loop, 1), per_m_helmholtz=round(per_m_helm, 1),
                per_m_knot=round(per_m_knot, 1), per_m_star=round(per_m_star, 1),
                M3_floor_vs_ref1=round(0.9 * per_m_loop, 1),
                knot_fraction_of_ref1=round(per_m_knot / per_m_loop, 3), star_fraction_of_ref1=round(per_m_star / per_m_loop, 3))


def write_csv(name, rows):
    with open(DATA / name, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)


def main():
    print("== 1. current from impedance ==")
    c = current_from_impedance()
    print(f"constant V reproducing all five printed currents: {c['V_min']} to {c['V_max']} V ({c['n_ok']} of 200 tested)")
    for r in c["rows"]:
        print("  ", r)
    write_csv("round5_current_from_impedance.csv", c["rows"])

    print("\n== 2. small coil, touching coils at two pitches ==")
    for k, v in small_coil_numbers().items():
        print("  ", k, v)

    print("\n== 3a/b. sphere M1, grid and segment convergence (T/m per A) ==")
    rows = sphere_convergence_rows()
    for r in rows:
        print("  ", r)
    print("\n== 3c. sphere M1 on the surface (maximum principle) ==")
    srows = surface_rows()
    for r in srows:
        print("  ", r)
    write_csv("round5_sphere_convergence.csv", rows + srows)

    print("\n== 3d. M2 = |grad(B^2/2)|: surface against interior grid (T^2/m per A^2) ==")
    m2rows = []
    for name, fld in models().items():
        if name.startswith("Rodin A"):
            fld = knot_field(1200)
            surf, inner = m2_surface_and_interior(fld, n_surface=6000, h=1.25e-3)
        else:
            surf, inner = m2_surface_and_interior(fld)
        m2rows.append(dict(model=name, M2_surface_max=sig(surf), M2_interior_grid_max=sig(inner),
                           interior_over_surface=round(inner / surf, 4)))
        print(f"   {name}: surface max {sig(surf)}  interior grid max {sig(inner)}  ratio {inner / surf:.4f}")
    write_csv("round5_m2_surface_vs_interior.csv", m2rows)

    print("\n== 3e. MLX90393 rev 012 ==")
    m = mlx_rev012()
    for r in m["rows"]:
        print("  ", r)
    print("  ", {k: v for k, v in m.items() if k != "rows"})
    write_csv("round5_mlx90393_rev012.csv", m["rows"])

    print("\n== 4. equal-wire bookkeeping ==")
    print("  ", reference_bookkeeping())


if __name__ == "__main__":
    main()
