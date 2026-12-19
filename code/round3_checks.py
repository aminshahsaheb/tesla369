"""Round-3 checks on the 2024 Table II and on the 205.6 vs 179.9 uT/A puzzle (evidence level C).

Sources of the numbers (verify against the papers before citing):
  [RMF2024]  Table II, publisher PDF (read in round 3): I = 1.60, 1.25, 0.60 A; theory, simulation, experiment in mT.
  [GPT-R2]   GPT's round-2 reconstruction of the kronspice Rodin geometry: path lengths 1.60074 m and 1.85294 m per
             circuit, 205.604 uT/A per circuit pair, 12 fitted circuits -> about 2.467 mT/A.
  [KRON-RM]  kronspice README table as relayed by GPT in round 3 (not opened by Claude): 3.948, 3.084, 1.480 mT
             at 1.60, 1.25, 0.60 A.

What the script does
  1. rounding test: can the printed precision (+-0.005 mT, +-0.005 A) make B/I equal across the three rows?
  2. offset model B = k I + b (GPT's model 5): reproduce its numbers and show why it is a re-description;
  3. relative attenuation of B/I against the 1.60 A row for theory, simulation and experiment columns;
  4. bookkeeping for 205.6 uT/A: where it comes from, what a smooth T(5,12) gives, and what geometry change would be
     needed to reach 102.8 uT/A per path;
  5. the wire-diameter implied by 6.83 ohm for 42 turns of 2.2 cm diameter.

Output: data/rmf2024_rounding_and_offset.csv
"""
import csv
import math

import numpy as np

from _paths import DATA, MU0
from rodin_biot_savart import A_TUBE, R_RING, polyline_field, torus_xyz, wire_length
from rsi2013_vs_rmf2024 import RMF

DB = 0.005   # mT, half of the last printed digit
DI = 0.005   # A

COLUMNS = {"theory": 1, "simulation": 2, "experiment": 3}   # index into an RMF row (I, theory, sim, exp)


def ratio_interval(b, i, db=DB, di=DI):
    """Range of B/I allowed by rounding of both numbers."""
    return (b - db) / (i + di), (b + db) / (i - di)


def overlaps(a, b):
    return max(a[0], b[0]) <= min(a[1], b[1])


def rounding_table():
    rows = []
    for name, idx in COLUMNS.items():
        iv = [ratio_interval(r[idx], r[0]) for r in RMF]
        rows.append(
            dict(
                column=name,
                BI_1p60=round(RMF[0][idx] / RMF[0][0], 4), BI_1p25=round(RMF[1][idx] / RMF[1][0], 4),
                BI_0p60=round(RMF[2][idx] / RMF[2][0], 4),
                lo_1p60=round(iv[0][0], 4), hi_1p60=round(iv[0][1], 4),
                lo_0p60=round(iv[2][0], 4), hi_0p60=round(iv[2][1], 4),
                rounding_can_equalise_1p60_vs_0p60=int(overlaps(iv[0], iv[2])),
                rounding_can_equalise_1p60_vs_1p25=int(overlaps(iv[0], iv[1])),
            )
        )
    return rows


def offset_fit(name):
    """Least squares B = k I + b through three points, plus the through-the-origin slope."""
    idx = COLUMNS[name]
    I = np.array([r[0] for r in RMF])
    B = np.array([r[idx] for r in RMF])
    A = np.vstack([I, np.ones_like(I)]).T
    (k, b), *_ = np.linalg.lstsq(A, B, rcond=None)
    resid = B - A @ np.array([k, b])
    k0 = float(I @ B / (I @ I))
    return dict(column=name, k_mT_per_A=round(float(k), 3), offset_mT=round(float(b), 3),
                max_abs_resid_mT=round(float(np.max(np.abs(resid))), 4), through_origin_k=round(k0, 3),
                through_origin_resid_at_0p60_mT=round(float(B[2] - k0 * I[2]), 3))


def attenuation():
    out = {}
    for name, idx in COLUMNS.items():
        r = [row[idx] / row[0] for row in RMF]
        out[name] = [round(x / r[0], 3) for x in r]
    return out


def attenuation_intervals():
    """Worst-case rounding interval of the B/I ratio of rows 2 and 3 to row 1, for each Table II column."""
    import itertools
    I = [r[0] for r in RMF]
    out = {}
    for name, idx in COLUMNS.items():
        B = [r[idx] for r in RMF]
        rows = []
        for k in (1, 2):
            vals = []
            for db in itertools.product((-DB, DB), repeat=2):
                for di in itertools.product((-DI, DI), repeat=2):
                    vals.append(((B[k] + db[0]) / (I[k] + di[0])) / ((B[0] + db[1]) / (I[0] + di[1])))
            rows.append((round(min(vals), 3), round(max(vals), 3)))
        out[name] = rows
    return out


def knot(p, q, R=R_RING, a=A_TUBE, n=40000):
    t = np.linspace(0, 2 * np.pi, n + 1)
    return torus_xyz(p * t, q * t, R, a)


def bz_knot(p, q, R=R_RING, a=A_TUBE, n=40000):
    return polyline_field(knot(p, q, R, a, n), np.zeros(3))[2] * 1e6   # uT/A


def bisect(f, lo, hi, tol=1e-6):
    flo = f(lo)
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        fm = f(mid)
        if (fm > 0) == (flo > 0):
            lo, flo = mid, fm
        else:
            hi = mid
        if hi - lo < tol:
            break
    return 0.5 * (lo + hi)


def puzzle_205():
    one_path = bz_knot(5, 12)
    pair_smooth = 2 * one_path
    per_pair_r2 = 205.604                      # uT/A, GPT round-2 (kronspice-like chord geometry)
    kron_slope_from_pair = 12 * per_pair_r2 / 1000.0   # mT/A with 12 circuits
    kron_readme = [(3.948, 1.60), (3.084, 1.25), (1.480, 0.60)]
    kron_slopes = [b / i for b, i in kron_readme]
    thin_ring_limit = 5 * MU0 / (2 * R_RING) * 1e6     # p = 5 circuits of a ring of radius R (a -> 0)
    target_per_path = per_pair_r2 / 2
    R_needed = bisect(lambda R: bz_knot(5, 12, R=R, n=8000) - target_per_path, 0.0178, 0.05) * 100
    sens = {f"a{d:+.0f}mm": round(float(bz_knot(5, 12, a=A_TUBE + d * 1e-3, n=8000)), 3) for d in (-2, -1, 1, 2)}
    exp_k0 = offset_fit("experiment")["through_origin_k"]
    return dict(
        smooth_T512_one_path_uT_per_A=round(float(one_path), 3),
        smooth_T512_two_equal_paths_uT_per_A=round(float(pair_smooth), 3),
        round2_pair_uT_per_A=per_pair_r2,
        ratio_round2_to_smooth=round(float(per_pair_r2 / pair_smooth), 4),
        round2_pair_times_12_mT_per_A=round(kron_slope_from_pair, 4),
        kronspice_readme_slopes_mT_per_A=[round(s, 4) for s in kron_slopes],
        least_squares_through_origin_experiment_mT_per_A=exp_k0,
        thin_ring_limit_p5_uT_per_A=round(thin_ring_limit, 3),
        needed_per_path_uT_per_A=target_per_path,
        ring_radius_needed_cm_for_that_with_a_fixed=round(float(R_needed), 3),
        smooth_T512_path_length_m=round(wire_length(knot(5, 12)), 4),
        sensitivity_to_tube_radius=sens,
    )


def wire_check(n_turns=42, d_coil=2.2e-2, R=6.83, rho=1.68e-8):
    length = n_turns * math.pi * d_coil
    area = rho * length / R
    d = math.sqrt(4 * area / math.pi)
    return dict(length_m=round(length, 3), area_mm2=round(area * 1e6, 5), diameter_mm=round(d * 1e3, 4))


def coincidence_probability(sigma_rel, values=(4.13, 3.05, 1.16), step=0.01):
    """Toy model [T]: two independent instruments, each with relative error sigma_rel, measure the same field and print
    it rounded to `step` mT. Probability that the printed numbers coincide at every row.
    P(same printed value) is approximated by E[max(0, 1 - |d|/step)], d = difference of the two readings."""
    p_all = 1.0
    per_row = []
    for v in values:
        sd = math.sqrt(2.0) * sigma_rel * v
        d = np.linspace(-6 * sd, 6 * sd, 24001)
        dens = np.exp(-0.5 * (d / sd) ** 2) / (sd * math.sqrt(2 * math.pi))
        p = float(np.sum(dens * np.clip(1 - np.abs(d) / step, 0, None)) * (d[1] - d[0]))
        per_row.append(round(p, 4))
        p_all *= p
    return per_row, p_all


def two_coil_geometry(n_each=21, r=1.1e-2):
    """Centre fields (mT/A) for the 2013 description under two placements (assumption: coaxial circular coils)."""
    coincident = MU0 * 2 * n_each / (2 * r) * 1e3            # both coils on the same plane: one 42-turn loop
    helmholtz = (4 / 5) ** 1.5 * MU0 * n_each / r * 1e3       # spacing = radius, midpoint, two coils of n_each turns
    return dict(coincident_mT_per_A=round(coincident, 3), helmholtz_spacing_mT_per_A=round(helmholtz, 3))


def single_pole_corner():
    """2013 Table I experiment: B/I relative to the 100 Hz row, read as a first-order low-pass 1/sqrt(1+(f/fc)^2).
    Returns the corner frequency implied by each higher-frequency row (evidence level C). This is a re-description,
    one reading among several: in 2013 Table I the current falls as f rises (fixed voltage), so the same five numbers
    are equally described by an offset or a power law in I (see round4_checks.py). Origin NOT identified."""
    from rsi2013_vs_rmf2024 import RSI
    ref = RSI[0][4] / RSI[0][2]
    out = []
    for f, _, i, _, be, _ in RSI[1:]:
        r = (be / i) / ref
        fc = f / math.sqrt(1.0 / r ** 2 - 1.0)
        out.append((f, round(r, 3), round(fc)))
    return out


def main():
    rt = rounding_table()
    fits = [offset_fit(n) for n in COLUMNS]
    with open(DATA / "rmf2024_rounding_and_offset.csv", "w", newline="", encoding="utf-8") as fh:
        rows = [{**r, **{k: v for k, v in f.items() if k != "column"}} for r, f in zip(rt, fits)]
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    print("== 1. Rounding cannot equalise B/I across rows ==")
    for r in rt:
        print(r)
    print("\n== 2. Offset model B = kI + b (GPT model 5) ==")
    for f in fits:
        print(f)
    print("  three points, two parameters: one degree of freedom. A negative offset of 0.3 to 0.7 mT at I = 0 has no")
    print("  physical meaning for a formula (theory) or a linear air-core FEM (simulation); it re-describes, not explains.")
    print("\n== 3. B/I relative to the 1.60 A row ==")
    for k, v in attenuation().items():
        print(f"  {k:10s} {v}")
    print("  worst-case rounding intervals of those ratios (row 2, row 3):")
    for k, v in attenuation_intervals().items():
        print(f"    {k:10s} {v}")
    print("\n== 4. Bookkeeping for 205.6 uT/A ==")
    for k, v in puzzle_205().items():
        print(f"  {k}: {v}")
    print("\n== 5. Wire implied by 6.83 ohm ==")
    print(" ", wire_check())
    print("\n== 6. Toy: chance that two independent instruments print identical numbers in 3 of 3 rows ==")
    for sig in (0.005, 0.01, 0.02, 0.05):
        per_row, p_all = coincidence_probability(sig)
        print(f"  instrument error {100*sig:.1f} % each: per row {per_row}  all three {p_all:.2e}")
    print("  (a toy statement about independent re-measurement; it says nothing about intent or about which explanation is true)")
    print("\n== 7a. 2013 experiment B/I read as a first-order low-pass (f, ratio to 100 Hz, implied corner Hz); one reading among several, see round4_checks.py ==")
    print(" ", single_pole_corner())
    print("\n== 7. 2013 description: centre field of two 21-turn coils of radius 1.1 cm ==")
    print(" ", two_coil_geometry(), " (table theory slope: 2.377 mT/A)")


if __name__ == "__main__":
    main()
