"""Round 9: checks that follow GPT's round-9 reply (protocol draft v2.5).

1. The M2 multi-start rule again, now with a record of every optimiser run (success flag, iterations, evaluations, end point) so that a
   failed or truncated run cannot hide (GPT: "the code does not store the success of each run").
2. The M2 lattice as a diagnostic: all eight shifts at the three steps, per-shift values, the spread over the shifts, and the ratio to the
   multi-start value. GPT found that the lattice maximum depends on the shift (Helmholtz 24 % at 1 mm); it is a boundary effect because
   the gradient of B^2/2 grows towards the surface of the ball. Reproduced here; the draft now keeps the lattice out of the decision value.
3. M1 exactly as written in the draft: primary method (20000 Fibonacci points + Powell, second-order steps 0.02/0.01/0.005 mm) and second
   method (scrambled Sobol 2^13, seed 202604, fourth-order steps 0.04/0.02 mm, Powell), on all four models including Rodin A.
4. The environment record (Python, platform, package versions) that the final run has to hash.

Seeds, optimiser settings and tolerances come from protocol_params.py (one source, tested).
"""
import math
import platform
import sys
import time
from importlib import metadata

import numpy as np
from scipy.optimize import minimize

from _paths import DATA
from protocol_params import (LATTICE_EXCEEDS_OPTIMISER_PCT, LATTICE_STEPS_M, M1_AGREE_PCT, M1_N_REFINE, M1_SOBOL_LOG2, M1_STEPS_ORDER4_M,
                             M2_DELTA, M2_SPREAD_LIMIT_PCT, N_START, POWELL_M1, POWELL_M2, SEED_M1_SOBOL, SEEDS_MULTISTART)
from round4_checks import grad_frobenius, models
from round5_checks import fib_sphere, knot_field, m2_values, sig, to_xyz
from round6_checks import R_BALL, m2_point, surface_max_independent, write_csv
from round8_checks import starts

ROD_A = "Rodin A: smooth T(5,12), 1 path"
KNOT_SEGMENTS = 2400


def all_models():
    mods = dict(models())
    mods[ROD_A] = knot_field(KNOT_SEGMENTS)
    return mods


# ---------------------------------------------------------------- 1. multi-start with a record of every run
def powell_runs(field, S, delta=M2_DELTA):
    runs = []
    for s in S:
        res = minimize(lambda x: -m2_point(x, field, delta), s, method="Powell", options=dict(POWELL_M2))
        x = np.asarray(res.x, float)
        runs.append(dict(value=float(-res.fun), success=bool(res.success), status=int(res.status), nit=int(res.nit), nfev=int(res.nfev),
                         start_r_mm=float(np.linalg.norm(s) * 1e3), end_r_mm=float(np.linalg.norm(x) * 1e3),
                         at_boundary=bool(np.linalg.norm(x) >= 0.999 * R_BALL), message=str(res.message).replace(",", ";")))
    return runs


def multistart_records(models_to_run=None, n_start=N_START, seeds=SEEDS_MULTISTART, mods=None):
    """(per-run rows, per-set summary rows, per-model rows). A set is the 24 starts of one seed on the surface or in the interior."""
    mods = mods or all_models()
    run_rows, set_rows, model_rows = [], [], []
    for name, fld in mods.items():
        if models_to_run and name not in models_to_run:
            continue
        t0 = time.time()
        by = {"surface": [], "interior": []}
        for sd in seeds:
            S, I = starts(sd, n=n_start)
            for kind, pts in (("surface", S), ("interior", I)):
                runs = powell_runs(fld, pts)
                best = max(range(len(runs)), key=lambda i: runs[i]["value"])
                for i, r in enumerate(runs):
                    run_rows.append(dict(model=name, seed=sd, start_set=kind, start_index=i, M2_per_A2=f"{r['value']:.9e}",
                                         success=r["success"], status=r["status"], nit=r["nit"], nfev=r["nfev"], start_r_mm=round(r["start_r_mm"], 4),
                                         end_r_mm=round(r["end_r_mm"], 4), at_boundary=r["at_boundary"], is_set_best=(i == best), message=r["message"]))
                v = runs[best]["value"]
                by[kind].append(v)
                set_rows.append(dict(model=name, seed=sd, start_set=kind, n_runs=len(runs), n_success=sum(r["success"] for r in runs),
                                     n_not_success=sum(not r["success"] for r in runs), set_best_M2_per_A2=f"{v:.9e}",
                                     best_run_success=runs[best]["success"], best_run_at_boundary=runs[best]["at_boundary"]))
        mr = dict(model=name, n_start=n_start, seeds="/".join(map(str, seeds)), seconds=round(time.time() - t0, 1))
        for kind in ("surface", "interior"):
            a = by[kind]
            mr[f"{kind}_spread_pct"] = round(100 * (max(a) - min(a)) / (sum(a) / len(a)), 6)
            mr[f"{kind}_values"] = " ".join(f"{v:.9e}" for v in a)
        mr["max_M2_per_A2"] = f"{max(by['surface'] + by['interior']):.9e}"
        mr["runs_not_success"] = sum(not r["success"] for r in run_rows if r["model"] == name)
        mr["rule_met"] = bool(mr["surface_spread_pct"] <= M2_SPREAD_LIMIT_PCT and mr["interior_spread_pct"] <= M2_SPREAD_LIMIT_PCT
                              and all(s["best_run_success"] for s in set_rows if s["model"] == name))
        model_rows.append(mr)
    return run_rows, set_rows, model_rows


# ---------------------------------------------------------------- 2. M2 lattice as a diagnostic
def lattice_nodes(h, shift_xyz, radius=R_BALL):
    k = int(radius / h) + 2
    ax = [np.arange(-k, k + 1) * h + s for s in shift_xyz]
    X, Y, Z = np.meshgrid(*ax, indexing="ij")
    P = np.column_stack([X.ravel(), Y.ravel(), Z.ravel()])
    return P[np.linalg.norm(P, axis=1) <= radius]


def lattice_rows(field, name, steps=LATTICE_STEPS_M):
    rows = []
    for h in steps:
        for sx in (0.0, h / 3):
            for sy in (0.0, h / 3):
                for sz in (0.0, h / 3):
                    P = lattice_nodes(h, (sx, sy, sz))
                    m = np.concatenate([m2_values(P[i:i + 40000], field, M2_DELTA) for i in range(0, len(P), 40000)])
                    shell = np.linalg.norm(P, axis=1) >= R_BALL - h
                    rows.append(dict(model=name, h_mm=h * 1e3, shift=f"{'h/3' if sx else '0'},{'h/3' if sy else '0'},{'h/3' if sz else '0'}",
                                     n_nodes=len(P), M2_volume_max=float(m.max()), M2_shell_max=float(m[shell].max())))
    return rows


def lattice_summary(rows, optimiser):
    out = []
    for name in dict.fromkeys(r["model"] for r in rows):
        for h in dict.fromkeys(r["h_mm"] for r in rows if r["model"] == name):
            rr = [r for r in rows if r["model"] == name and r["h_mm"] == h]
            v = [r["M2_volume_max"] for r in rr]
            opt = optimiser[name]
            out.append(dict(model=name, h_mm=h, n_shifts=len(rr), n_nodes=rr[0]["n_nodes"], lattice_max_over_shifts=f"{max(v):.6e}",
                            lattice_min_over_shifts=f"{min(v):.6e}", shift_range_pct_of_max=round(100 * (max(v) - min(v)) / max(v), 2),
                            multistart_value=f"{opt:.6e}", lattice_max_over_multistart_pct=round(100 * max(v) / opt, 3),
                            lattice_does_not_exceed=bool(max(v) <= opt * (1 + LATTICE_EXCEEDS_OPTIMISER_PCT / 100))))
    return out


# ---------------------------------------------------------------- 3. M1 exactly as written in the draft
def surface_max_fibonacci(field, h, n_points=20000, n_refine=M1_N_REFINE, radius=R_BALL):
    """Primary method of M1: Fibonacci sampling of the sphere, second-order stencil h, Powell refinement of the best points."""
    P = fib_sphere(n_points, radius)
    g = grad_frobenius(P, field, h)
    idx = np.argsort(g)[::-1][:n_refine]
    best = float(g[idx[0]])

    def neg(a):
        return -float(grad_frobenius(to_xyz(a, radius), field, h)[0])

    for k in idx:
        x, y, z = P[k] / radius
        res = minimize(neg, np.array([math.acos(z), math.atan2(y, x)]), method="Powell", options=dict(POWELL_M1))
        best = max(best, -res.fun)
    return best


def final_value(values, tol_pct=1.0):
    """Final-value rule: the finest step if the last two steps differ by at most tol_pct, otherwise None (not converged)."""
    a, b = values[-2], values[-1]
    return b if abs(a - b) / b * 100 <= tol_pct else None


def m1_rows(mods=None):
    mods = mods or all_models()
    rows = []
    for name, fld in mods.items():
        t0 = time.time()
        v1 = [surface_max_fibonacci(fld, h) for h in (2e-5, 1e-5, 5e-6)]
        v2 = [surface_max_independent(fld, h, order=4, n_log2=M1_SOBOL_LOG2, n_refine=M1_N_REFINE, seed=SEED_M1_SOBOL) for h in M1_STEPS_ORDER4_M]
        f1, f2 = final_value(v1), final_value(v2)
        agree = None if (f1 is None or f2 is None) else 100 * abs(f1 - f2) / f1
        rows.append(dict(model=name, primary_h0_02=f"{v1[0]:.9e}", primary_h0_01=f"{v1[1]:.9e}", primary_h0_005=f"{v1[2]:.9e}",
                         primary_final="not converged" if f1 is None else f"{f1:.9e}",
                         second_h0_04=f"{v2[0]:.9e}", second_h0_02=f"{v2[1]:.9e}", second_final="not converged" if f2 is None else f"{f2:.9e}",
                         methods_differ_pct="" if agree is None else round(agree, 6),
                         within_limit=(agree is not None and agree <= M1_AGREE_PCT), sobol_seed=SEED_M1_SOBOL,
                         seconds=round(time.time() - t0, 1)))
    return rows


# ---------------------------------------------------------------- 4. environment record
def environment_lines():
    pk = ["numpy", "scipy", "pandas", "matplotlib"]
    lines = [f"python {sys.version.split()[0]}", f"implementation {platform.python_implementation()}", f"platform {platform.platform()}",
             f"machine {platform.machine()}"]
    for p in pk:
        try:
            lines.append(f"{p} {metadata.version(p)}")
        except metadata.PackageNotFoundError:
            lines.append(f"{p} NOT INSTALLED")
    return lines


def main():
    mods = all_models()
    print("== environment ==")
    env = environment_lines()
    print("\n".join(env))
    (DATA / "environment.txt").write_text("\n".join(env) + "\n")

    print("\n== 1. multi-start rule with a record of every run ==")
    run_rows, set_rows, model_rows = multistart_records(mods=mods)
    for r in model_rows:
        print(r)
    write_csv("round9_multistart_runs.csv", run_rows)
    write_csv("round9_multistart_sets.csv", set_rows)
    write_csv("round9_multistart_summary.csv", model_rows)
    optimiser = {r["model"]: float(r["max_M2_per_A2"]) for r in model_rows}

    print("\n== 2. M2 lattice, all eight shifts (diagnostic) ==")
    lat = []
    for name, fld in mods.items():
        steps = LATTICE_STEPS_M[:1] if name == ROD_A else LATTICE_STEPS_M      # the 2400-segment knot costs 7 s per shift at 1 mm and 8 times that at 0.5 mm: check only 1 mm here
        t0 = time.time()
        lat += lattice_rows(fld, name, steps)
        print(f"   {name}: {time.time() - t0:.0f} s")
    ls = lattice_summary(lat, optimiser)
    for r in ls:
        print(r)
    write_csv("round9_m2_lattice_shifts.csv", [{k: (f"{v:.6e}" if isinstance(v, float) else v) for k, v in r.items()} for r in lat])
    write_csv("round9_m2_lattice_summary.csv", ls)

    print("\n== 3. M1 as written in the draft: primary and second method ==")
    m1 = m1_rows(mods)
    for r in m1:
        print(r)
    write_csv("round9_m1_spec_methods.csv", m1)


if __name__ == "__main__":
    main()
