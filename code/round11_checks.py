"""Round 11: checks around GPT's round-11 report. EXPLORATORY: chosen after the results were seen, none of it enters the verdict.

1. GPT found that Rodin A's M1 over its axisymmetric twin depends on the radius of the sphere. Here M1 and M2 are computed for
   both Rodin models, both twins, the references and the proximity bundle at several radii, and the written rule is applied at each.
2. GPT offered T(5,1) against T(5,12) as a counterexample to "the winding pattern costs field on the axis". What can actually be
   said: for any filament path the current averaged about an axis needs no more wire than the path and has the same AXIAL field on
   that axis. The transverse field is dropped by the average; it vanishes on the axis for paths with rotational symmetry.
3. Numerical intervals of the decision ratios (the definition GPT proposed), from the values accepted in the run record.

4. Not asked by GPT: the geometry files put all passes of a model on one line (winding_weight). Turn the passes apart and repeat.

    OMP_NUM_THREADS=1 python3 code/round11_checks.py    # about 15 minutes on two cores; run after protocol_run.py
"""
import csv
import math
from multiprocessing import Pool

import numpy as np
from scipy.optimize import minimize

import protocol_params as pp
from _paths import DATA
from fastfield import Model, load_model, segments_sum
from protocol_geometry import bundle_rings, knot_vertices, read_units
from protocol_run import OUT as RUN, decide, read_run_record, write_csv
from rodin_biot_savart import torus_xyz
from round4_checks import grad_frobenius, star_points
from round5_checks import fib_sphere
from round6_checks import R_BALL, m2_point
from round8_checks import starts
from round9_checks import surface_max_fibonacci
from round10_checks import twin_model, twin_rings, wire_of

RADII_M = (0.005, 0.0075, 0.009, 0.0095, 0.010, 0.011, 0.012)
N_START_SWEEP = 8          # starts per set and seed (the protocol uses 24); the 1 cm row is checked against the run record
STEP_M = 5e-6
SWEEP_MODELS = ("rodin_a", "twin_a", "rodin_b", "twin_b", "ref1", "ref2", "ref3", "ref4b", "bundle_b")


def min_distance(P, points):
    """Smallest distance from each point to the polyline P."""
    a, d = P[:-1], np.diff(P, axis=0)
    out = []
    for x in np.atleast_2d(points):
        t = np.clip(np.sum((x - a) * d, axis=1) / np.sum(d * d, axis=1), 0, 1)
        out.append(float(np.linalg.norm(a + t[:, None] * d - x, axis=1).min()))
    return np.array(out)


def sweep_model(name):
    if name.startswith("twin_"):
        unit, rings, sense = twin_rings("rodin_" + name[-1])
        wire_model, wire_twin = wire_of(unit, rings)
        return twin_model("rodin_" + name[-1], rings, sense, wire_model / wire_twin)
    if name == "bundle_b":
        r_in = float(min_distance(read_units("rodin_b")[0]["P"], np.zeros(3))[0])
        return Model(name, [dict(kind="rings", radius=r, z=z, sign=float(s), weight=w) for r, z, s, w in bundle_rings(r_in=r_in)])
    return load_model(name)


def multistart_on_ball(f, radius):
    """(best M2 of each seed, runs without success): the protocol's multi-start rule with fewer starts, on a ball of any radius."""
    by_seed, failed = [], 0
    for seed in pp.SEEDS_MULTISTART:
        S, I = starts(seed, radius=radius, n=N_START_SWEEP)
        values = []
        for s in np.vstack([S, I]):
            res = minimize(lambda x: -m2_point(x, f, STEP_M, radius=radius), s, method="Powell", options=dict(pp.POWELL_M2))
            values.append(float(-res.fun))
            failed += not res.success
        by_seed.append(max(values))
    return by_seed, failed


def sweep_job(job):
    """M1, M2 and M3 of one model on the ball of one radius."""
    name, radius = job
    f = sweep_model(name)
    m1 = surface_max_fibonacci(f, STEP_M, n_points=pp.M1_FIB_POINTS, n_refine=pp.M1_N_REFINE, radius=radius)
    P = fib_sphere(pp.M1_FIB_POINTS, radius)
    top = P[int(np.argmax(grad_frobenius(P, f, STEP_M)))]
    by_seed, failed = multistart_on_ball(f, radius)
    wire = ""
    if name.startswith("rodin_"):
        wire = round(float(min_distance(read_units(name)[0]["P"], top)[0]) * 1e3, 3)
    return dict(radius_cm=round(radius * 100, 2), model=name, M1=m1, M2=max(by_seed), M3=float(np.linalg.norm(f(np.zeros((1, 3)))[0])),
                M2_seed_spread_pct=100 * (max(by_seed) - min(by_seed)) / max(by_seed), M2_runs_not_success=failed,
                M1_polar_angle_deg=round(math.degrees(math.acos(float(np.clip(top[2] / radius, -1, 1)))), 2),
                M1_point_to_wire_mm=wire)


def radius_ratios(rows):
    """Ratios and the written rule at each radius."""
    out = []
    for radius in dict.fromkeys(r["radius_cm"] for r in rows):
        m = {r["model"]: r for r in rows if r["radius_cm"] == radius}
        reg = decide(m)
        sens = decide(m, references=pp.VALID_REFERENCES + (pp.SENSITIVITY_REFERENCE,))
        row = dict(radius_cm=radius)
        for label, model, other in (("A_over_twin", "rodin_a", "twin_a"), ("B_over_twin", "rodin_b", "twin_b"),
                                    ("B_over_bundle", "rodin_b", "bundle_b")):
            for k in ("M1", "M2", "M3"):
                row[f"{label}_{k}"] = round(m[model][k] / m[other][k], 4)
        for label, verdict in (("registered", reg), ("with_ref4b", sens)):
            for model, short in (("rodin_a", "A"), ("rodin_b", "B")):
                for k in ("M1", "M2", "M3"):
                    row[f"{short}_over_best_{label}_{k}"] = round(verdict["ratios"][model][k], 4)
            row[f"verdict_{label}"] = verdict["verdict"]
        out.append(row)
    return out


def radius_sweep(processes=2):
    jobs = [(name, radius) for radius in RADII_M for name in SWEEP_MODELS]
    with Pool(processes) as pool:
        rows = pool.map(sweep_job, jobs, chunksize=1)
    _, record = read_run_record()
    cols = dict(M1="M1_T_per_m_per_A", M2="M2_T2_per_m_per_A2", M3="M3_T_per_A")
    worst = max(abs(r[k] / float(record[r["model"]][c]) - 1) for r in rows if r["radius_cm"] == 1.0 and r["model"] in record
                for k, c in cols.items() if float(record[r["model"]][c]) != 0)
    return rows, worst


# ---------------------------------------------------------------- the field on the axis
def azimuthal_rings(P):
    """One ring per segment of a path: (rho, z, ampere-turns per ampere of path current).

    A segment with azimuthal length dl_phi at (rho, z), spread evenly about the axis, is a loop of dl_phi / (2 pi rho) turns, so
    the wire of these loops is the sum of |dl_phi|, never more than the length of the path."""
    mid, d = (P[:-1] + P[1:]) / 2, np.diff(P, axis=0)
    rho = np.hypot(mid[:, 0], mid[:, 1])
    dl_phi = (-mid[:, 1] * d[:, 0] + mid[:, 0] * d[:, 1]) / rho
    return rho, mid[:, 2], dl_phi / (2 * math.pi * rho)


def axis_bz(rho, z, turns, zz):
    return np.array([2e-7 * math.pi * np.sum(turns * rho ** 2 / (rho ** 2 + (h - z) ** 2) ** 1.5) for h in zz])


def closed_paths(n=4800):
    t = np.linspace(0, 2 * np.pi, n + 1)
    R, c, s = 3.2125e-2, math.cos(math.pi / 3), math.sin(math.pi / 3)
    yield "T(5,1) on the Rodin A torus", torus_xyz(5 * t, t)
    yield "T(5,12) (Rodin A)", knot_vertices(n)
    star = star_points()
    yield "chord star {12/5} (Rodin B)", np.vstack([star[i] + (star[i + 1] - star[i]) * np.linspace(0, 1, 400, endpoint=False)[:, None]
                                                    for i in range(len(star) - 1)] + [star[-1:]])
    yield "circle R = 3.2125 cm tilted 60 degrees", np.column_stack([R * np.cos(t), R * c * np.sin(t), R * s * np.sin(t)])
    rng = np.random.default_rng(11)
    for i in range(20):
        k = np.arange(1, 5)
        a, b = rng.normal(size=(2, 3, 4)) / k
        xyz = 0.01 * (np.cos(np.outer(t, k)) @ a.T + np.sin(np.outer(t, k)) @ b.T)
        # a circle about the axis keeps the path away from it and gives it a net turn
        yield f"random closed curve {i + 1}", xyz + 0.05 * np.column_stack([np.cos(t), np.sin(t), 0 * t])


def on_axis_rows():
    """Path against the average of its own current, on the axis."""
    zz = np.linspace(-0.02, 0.02, 9)
    rows = []
    for name, P in closed_paths():
        a, b = P[:-1], P[1:]
        rho, z, turns = azimuthal_rings(P)
        length = float(np.linalg.norm(b - a, axis=1).sum())
        wire = float(np.sum(2 * math.pi * rho * np.abs(turns)))
        on_axis = np.column_stack([0 * zz, 0 * zz, zz])
        B = segments_sum(on_axis, np.ascontiguousarray(a), np.ascontiguousarray(b))
        twin = axis_bz(rho, z, turns, zz)
        centre = B[len(zz) // 2]
        across = float(math.hypot(centre[0], centre[1]))
        equal_wire = float(twin[len(zz) // 2]) * length / wire
        rows.append(dict(path=name, length_m=f"{length:.6f}", twin_wire_over_path_wire=round(wire / length, 6),
                         Bz_max_rel_diff_path_vs_twin=f"{np.abs(B[:, 2] - twin).max() / np.abs(B[:, 2]).max():.1e}",
                         path_Bz_centre_T_per_A=f"{centre[2]:.6e}", path_Bacross_centre_T_per_A=f"{across:.6e}",
                         equal_wire_twin_Bz_centre_T_per_A=f"{equal_wire:.6e}",
                         path_abs_B_over_equal_wire_twin=round(float(np.linalg.norm(centre)) / abs(equal_wire), 4)))
    return rows


# ---------------------------------------------------------------- passes side by side instead of on one line
BUNDLE = "bundle"            # Rodin A only: 3 wide and 2 deep, the kindest packing for the ripple
SPACINGS = (("one line (the protocol model)", 0.0), ("compact 3 x 2 bundle, 0.5 mm pitch", BUNDLE),
            ("0.5 mm apart at the closest radius", 0.5e-3), ("1.0 mm apart at the closest radius", 1.0e-3),
            ("evenly over one 30 degree period", None))


def spread_model(name, spacing_m):
    """The model's passes as separate copies turned about the axis, same total wire.

    The geometry file is one path with winding_weight w: w passes on one mathematical line. Here there are ceil(w) copies of weight
    w / ceil(w), neighbours turned by spacing / (closest distance to the axis), or by 1/ceil(w) of the 12-fold period. The bundle
    (torus knot only) turns three columns by 0.5 mm and puts two layers at tube radius a - 0.25 mm and a + 0.25 mm."""
    unit = read_units(name)[0]
    P, w = unit["P"], unit["weight"]
    n = math.ceil(w)
    closest = float(min(np.hypot(*((P[:-1] + P[1:]) / 2)[:, :2].T).min(), np.hypot(P[:, 0], P[:, 1]).min()))
    if spacing_m == BUNDLE:
        step = 0.5e-3 / closest
        rho = np.hypot(P[:, 0], P[:, 1])
        R, a = (rho.max() + rho.min()) / 2, (rho.max() - rho.min()) / 2
        t = np.linspace(0, 2 * np.pi, len(P))
        layers = [torus_xyz(5 * t, 12 * t, R=R, a=a + h) for h in (-0.25e-3, 0.25e-3)]
        length = [np.linalg.norm(np.diff(Q, axis=0), axis=1).sum() for Q in layers]
        total = w * np.linalg.norm(np.diff(P, axis=0), axis=1).sum()
        # same ampere-turns in every copy and the same 10 m in all
        copies = [(Q, k * step, total / (3 * sum(length))) for Q in layers for k in (-1, 0, 1)]
    else:
        step = 2 * math.pi / 12 / n if spacing_m is None else spacing_m / closest
        copies = [(P, (k - (n - 1) / 2) * step, w / n) for k in range(n)]
    units = []
    for Q, angle, weight in copies:
        c, sn = math.cos(angle), math.sin(angle)
        units.append(dict(kind="paths", sign=unit["sign"], weight=weight,
                          P=np.ascontiguousarray(Q @ np.array([[c, sn, 0.0], [-sn, c, 0.0], [0.0, 0.0, 1.0]]))))
    return Model(f"{name} spread", units), len(units), math.degrees(step)


def spread_job(job):
    name, label, spacing, radius = job
    f, n, step = spread_model(name, spacing)
    m1 = surface_max_fibonacci(f, STEP_M, n_points=pp.M1_FIB_POINTS, n_refine=pp.M1_N_REFINE, radius=radius)
    best, failed = multistart_on_ball(f, radius)
    return dict(radius_cm=round(radius * 100, 2), model=name, passes=n, arrangement=label, turn_between_passes_deg=round(step, 4),
                M1=m1, M2=max(best), M3=float(np.linalg.norm(f(np.zeros((1, 3)))[0])), M2_runs_not_success=failed)


def spread_jobs():
    """Every arrangement on the protocol ball, and the 0.5 mm one on two larger balls."""
    jobs = [(name, label, s, R_BALL) for name in pp.MODELS for label, s in SPACINGS if not (s == BUNDLE and name != "rodin_a")]
    return jobs + [(name, label, s, radius) for radius in (0.011, 0.012) for name in pp.MODELS
                   for label, s in SPACINGS if s == 0.5e-3]


def spread_rows(processes=2):
    jobs = spread_jobs()
    with Pool(processes) as pool:
        rows = pool.map(spread_job, jobs, chunksize=1)
        keys = list(dict.fromkeys(("twin_" + name[-1], radius) for name, _, _, radius in jobs))
        twins = {(t["model"], t["radius_cm"]): t for t in pool.map(sweep_job, keys, chunksize=1)}
    _, record = read_run_record()
    for r in rows:
        twin = twins[("twin_" + r["model"][-1], r["radius_cm"])]
        for k, c in (("M1", "M1_T_per_m_per_A"), ("M2", "M2_T2_per_m_per_A2")):
            r[f"over_twin_{k}"] = round(r[k] / twin[k], 4)
            for label, refs in (("registered", pp.VALID_REFERENCES),
                                ("with_ref4b", pp.VALID_REFERENCES + (pp.SENSITIVITY_REFERENCE,))):
                on_record = r["radius_cm"] == 100 * R_BALL          # the record holds the references on the protocol ball only
                r[f"over_best_{label}_{k}"] = round(r[k] / max(float(record[x][c]) for x in refs), 4) if on_record else ""
        for k in ("M1", "M2", "M3"):
            r[k] = f"{r[k]:.9e}"
    return rows


# ---------------------------------------------------------------- numerical intervals of the decision ratios
def accepted_values():
    """{(geometry, metric): values the run accepts}: the converged steps of both M1 methods, the best of every start set of M2
    at every step, M3 as computed, and for Rodin A also the three polyline resolutions."""
    values = {}
    def add(g, k, v):
        values.setdefault((g, k), []).append(float(v))
    with open(RUN / "m1.csv") as fh:
        for r in csv.DictReader(fh):
            for h in pp.M1_STEPS_PRIMARY_M[-2:]:
                add(r["geometry"], "M1", r[f"primary_{h * 1e3:g}mm"])
            for h in pp.M1_STEPS_ORDER4_M[-2:]:
                add(r["geometry"], "M1", r[f"second_{h * 1e3:g}mm"])
    with open(RUN / "m2_sets.csv") as fh:
        for r in csv.DictReader(fh):
            add(r["geometry"], "M2", r["best"])
    _, record = read_run_record()
    for g, r in record.items():
        add(g, "M3", r["M3_T_per_A"])
    with open(RUN / "knot_convergence.csv") as fh:
        for r in csv.DictReader(fh):
            for k in ("M1", "M2", "M3"):
                add("rodin_a", k, r[k])
    return values


def interval_rows():
    v = accepted_values()
    rows = []
    for label, refs in (("registered", pp.VALID_REFERENCES), ("with_ref4b", pp.VALID_REFERENCES + (pp.SENSITIVITY_REFERENCE,))):
        for model in pp.MODELS:
            for k in ("M1", "M2", "M3"):
                best_low = max(min(v[(r, k)]) for r in refs)
                best_high = max(max(v[(r, k)]) for r in refs)
                low, high = min(v[(model, k)]) / best_high, max(v[(model, k)]) / best_low
                threshold = pp.M3_FLOOR if k == "M3" else pp.GRADIENT_MARGIN
                rows.append(dict(reading=label, model=model, metric=k, ratio_low=f"{low:.6f}", ratio_high=f"{high:.6f}",
                                 threshold=threshold, crosses_threshold=bool(low < threshold <= high)))
    return rows


def main():
    axis = on_axis_rows()
    write_csv(DATA / "round11_on_axis_twin.csv", axis)
    for r in axis[:4]:
        print(r)
    print("random curves: largest twin/path wire", max(r["twin_wire_over_path_wire"] for r in axis[4:]),
          "largest |B| / equal-wire twin", max(r["path_abs_B_over_equal_wire_twin"] for r in axis[4:]))
    intervals = interval_rows()
    write_csv(DATA / "round11_ratio_intervals.csv", intervals)
    print("intervals that cross a threshold:", [r for r in intervals if r["crosses_threshold"]] or "none")
    spread = spread_rows()
    write_csv(DATA / "round11_pass_spacing.csv", spread)
    for r in spread:
        print(r["radius_cm"], r["model"], "|", r["arrangement"], "| over twin M1", r["over_twin_M1"], "M2", r["over_twin_M2"],
              "| over best with Ref-4b M1", r["over_best_with_ref4b_M1"])
    rows, worst = radius_sweep()
    print(f"1 cm row against the run record: largest relative difference {worst:.1e}")
    write_csv(DATA / "round11_radius_sweep.csv",
              [{k: (f"{x:.9e}" if k in ("M1", "M2", "M3") else x) for k, x in r.items()} for r in rows])
    ratios = radius_ratios(rows)
    write_csv(DATA / "round11_radius_ratios.csv", ratios)
    for r in ratios:
        print(r["radius_cm"], "A/twin", r["A_over_twin_M1"], r["A_over_twin_M2"], "B/twin", r["B_over_twin_M1"], r["B_over_twin_M2"],
              "B/bundle", r["B_over_bundle_M1"], r["B_over_bundle_M2"], "|", r["verdict_registered"], "|", r["verdict_with_ref4b"])


if __name__ == "__main__":
    main()
