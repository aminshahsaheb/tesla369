"""The T-layer run of protocol doc 09: geometry files in, M1 to M4 and the verdict of section 6 out.

Every model is read from data/protocol/ (current_sign and winding_weight included) and every number comes from protocol_params.py.
The run is a REHEARSAL until GPT and the human say yes to a freeze; its status is written into the report. It is not blind: the
weighted values were already seen (GPT, round 10) before this file existed.

    python3 code/protocol_run.py            # full run, writes data/protocol_run/
"""
import csv
import hashlib
import json
import math
import os
import shutil
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

import protocol_params as pp
from _paths import DATA, ROOT
from fastfield import KERNEL_BUILD, KERNEL_NAME, Model, load_model
from protocol_geometry import LENGTH, OUT as GEOMETRY_DIR, _path_length, geometries, knot_vertices, read_units, validate
from round4_checks import grad_frobenius
from round5_checks import fib_sphere, m2_values
from round6_checks import R_BALL, mean_abs_b_gauss, mean_abs_b_sobol, surface_max_independent
from round8_checks import starts
from round9_checks import environment_lines, final_value, lattice_nodes, powell_runs, surface_max_fibonacci

STATUS = "REHEARSAL, not frozen: no yes from GPT or from the human; values were seen before this run"
OUT = DATA / "protocol_run"


def pct(a, b):
    """|a - b| as a percentage of the larger magnitude (0 when both vanish)."""
    m = max(abs(a), abs(b))
    return 0.0 if m == 0 else 100.0 * abs(a - b) / m


# ---------------------------------------------------------------- metrics
def metric_m1(field):
    v1 = [surface_max_fibonacci(field, h, n_points=pp.M1_FIB_POINTS) for h in pp.M1_STEPS_PRIMARY_M]
    v2 = [surface_max_independent(field, h, order=4, n_log2=pp.M1_SOBOL_LOG2, n_refine=pp.M1_N_REFINE, seed=pp.SEED_M1_SOBOL)
          for h in pp.M1_STEPS_ORDER4_M]
    f1, f2 = final_value(v1, pp.M1_CONVERGED_PCT), final_value(v2, pp.M1_CONVERGED_PCT)
    interior = []
    for h in pp.M1_INTERIOR_LATTICE_M:
        P = lattice_nodes(h, (0.0, 0.0, 0.0))
        interior.append(float(max(grad_frobenius(P[i:i + 20000], field, pp.M1_STEPS_PRIMARY_M[-1]).max() for i in range(0, len(P), 20000))))
    ok_methods = f1 is not None and f2 is not None and pct(f1, f2) <= pp.M1_AGREE_PCT
    ok_interior = f1 is not None and max(interior) <= f1 * (1 + pp.M1_INTERIOR_LIMIT_PCT / 100)
    return dict(value=f1, primary=v1, second=v2, second_final=f2, methods_differ_pct=None if f1 is None or f2 is None else pct(f1, f2),
                interior=interior, interior_over_surface_pct=None if f1 is None else 100 * (max(interior) / f1 - 1),
                ok=bool(ok_methods and ok_interior))


def multistart(field, delta, name=""):
    """The multi-start rule at one difference step: (run rows, set rows, value, rule met)."""
    runs, sets, by = [], [], {"surface": [], "interior": []}
    all_best_ok = True
    for seed in pp.SEEDS_MULTISTART:
        S, I = starts(seed, n=pp.N_START)
        for kind, pts in (("surface", S), ("interior", I)):
            rr = powell_runs(field, pts, delta)
            best = max(range(len(rr)), key=lambda i: rr[i]["value"])
            all_best_ok &= rr[best]["success"]
            by[kind].append(rr[best]["value"])
            runs += [dict(geometry=name, delta_mm=delta * 1e3, seed=seed, start_set=kind, start_index=i, M2=f"{r['value']:.9e}",
                          success=r["success"], status=r["status"], nit=r["nit"], nfev=r["nfev"], end_r_mm=round(r["end_r_mm"], 4),
                          is_set_best=(i == best)) for i, r in enumerate(rr)]
            sets.append(dict(geometry=name, delta_mm=delta * 1e3, seed=seed, start_set=kind, best=f"{rr[best]['value']:.9e}",
                             best_run_success=rr[best]["success"], n_not_success=sum(not r["success"] for r in rr)))
    spread = {k: 100 * (max(v) - min(v)) / (sum(v) / len(v)) for k, v in by.items()}
    ok = all_best_ok and all(s <= pp.M2_SPREAD_LIMIT_PCT for s in spread.values())
    return runs, sets, max(by["surface"] + by["interior"]), bool(ok), spread


def lattice(field, name, optimiser):
    """Diagnostic lattice: per-shift rows, and checks (i) and (ii) of section 5."""
    rows, spreads, exceeds = [], [], []
    for h in pp.LATTICE_STEPS_M:
        vals = []
        for sx in pp.LATTICE_SHIFT_FRACTIONS:
            for sy in pp.LATTICE_SHIFT_FRACTIONS:
                for sz in pp.LATTICE_SHIFT_FRACTIONS:
                    P = lattice_nodes(h, (sx * h, sy * h, sz * h))
                    m = np.concatenate([m2_values(P[i:i + 20000], field, pp.LATTICE_DELTA_M) for i in range(0, len(P), 20000)])
                    shell = np.linalg.norm(P, axis=1) >= R_BALL - h
                    vals.append(float(m.max()))
                    rows.append(dict(geometry=name, h_mm=h * 1e3, shift=f"{sx:.4f} {sy:.4f} {sz:.4f}", n_nodes=len(P),
                                     volume_max=f"{m.max():.9e}", shell_max=f"{m[shell].max():.9e}"))
        spreads.append(100 * (max(vals) - min(vals)) / max(vals))
        exceeds.append(100 * (max(vals) / optimiser - 1))
    check_i = max(exceeds) <= pp.LATTICE_EXCEEDS_OPTIMISER_PCT
    check_ii = all(b <= a for a, b in zip(spreads, spreads[1:]))
    return rows, dict(shift_spread_pct=spreads, max_over_optimiser_pct=exceeds, check_i=bool(check_i), check_ii=bool(check_ii))


def metric_m2(field, name):
    runs, sets, values, ok_sets, spreads = [], [], [], True, []
    for delta in pp.M2_STEPS_M:
        r, s, v, ok, sp = multistart(field, delta, name)
        runs += r
        sets += s
        values.append(v)
        ok_sets &= ok
        spreads.append(sp)
    final = final_value(values, pp.M2_CONVERGED_PCT)
    surface = float(m2_values(fib_sphere(pp.M2_SURFACE_POINTS, R_BALL), field, pp.M2_STEPS_M[-1]).max())
    lat_rows, lat = lattice(field, name, values[-1])
    ok = final is not None and ok_sets and surface <= final * (1 + pp.LATTICE_EXCEEDS_OPTIMISER_PCT / 100)
    return dict(value=final, by_step=values, set_rule_met=ok_sets, surface_sample=surface, lattice=lat, spreads=spreads,
                ok=bool(ok)), runs, sets, lat_rows


def metric_m3(field):
    return float(np.linalg.norm(field(np.zeros((1, 3)))[0]))


def metric_m4(field):
    g = [mean_abs_b_gauss(field, n) for n in pp.M4_GL_ORDERS]
    q = [mean_abs_b_sobol(field, k, seed=pp.SEED_M4_SOBOL) for k in pp.M4_SOBOL_LOG2]
    ok = all(pct(*x) < pp.M4_LIMIT_PCT for x in ((g[-1], g[-2]), (q[-1], q[-2]), (g[-1], q[-1])))
    return dict(value=g[-1], gauss=g, sobol=q, ok=bool(ok))


def knot_model(nseg):
    P = knot_vertices(nseg)
    return Model(f"rodin_a_{nseg}", [dict(kind="paths", sign=1.0, weight=LENGTH / _path_length(P), P=P)])


def knot_convergence():
    """Rodin A against the number of polyline segments (same 10 m of wire each time).

    A convergence diagnostic only: M4 is taken at the second-finest Gauss order to save time and is not the M4 of the run."""
    rows = []
    for n in pp.KNOT_SEGMENTS_CHECK:
        f = knot_model(n)
        m1 = surface_max_fibonacci(f, pp.M1_STEPS_PRIMARY_M[-1], n_points=pp.M1_FIB_POINTS)
        m2 = multistart(f, pp.M2_STEPS_M[-1])[2]
        rows.append(dict(segments=n, M1=m1, M2=m2, M3=metric_m3(f), M4=mean_abs_b_gauss(f, pp.M4_GL_ORDERS[-2])))
    spread = {k: pct(max(r[k] for r in rows), min(r[k] for r in rows)) for k in ("M1", "M2", "M3", "M4")}
    return rows, spread, all(v <= pp.KNOT_LIMIT_PCT for v in spread.values())


# ---------------------------------------------------------------- decision rule (doc 09, section 6)
def decide(metrics, references=pp.VALID_REFERENCES, checks_failed=()):
    """Apply the written rule to {name: {"M1":, "M2":, "M3":}}. Returns the verdict, the ratios and the passes.

    The sentence "No advantage if both models fail the 10 % margin in M1 or in M2, or both fail M3" can be read two ways:
    (a) both fail M1, or both fail M2; (b) each model fails at least one of M1, M2. (a) is applied; (b) is reported beside it.
    """
    best = {k: max(metrics[r][k] for r in references) for k in ("M1", "M2", "M3")}
    ratios = {m: {k: metrics[m][k] / best[k] for k in best} for m in pp.MODELS}
    passes = {m: {"M1": ratios[m]["M1"] >= pp.GRADIENT_MARGIN, "M2": ratios[m]["M2"] >= pp.GRADIENT_MARGIN,
                  "M3": ratios[m]["M3"] >= pp.M3_FLOOR} for m in pp.MODELS}
    a, b = (passes[m] for m in pp.MODELS)
    def no_advantage(per_model_reading):
        if per_model_reading:
            return all(not (p["M1"] and p["M2"]) for p in (a, b)) or (not a["M3"] and not b["M3"])
        return any(not a[k] and not b[k] for k in ("M1", "M2", "M3"))

    def verdict_for(per_model_reading):
        if checks_failed:
            return "inconclusive"
        if all(a.values()) and all(b.values()):
            return "advantage"
        if no_advantage(per_model_reading):
            return "no advantage"
        return "inconclusive"

    return dict(verdict=verdict_for(False), verdict_other_reading=verdict_for(True), references=list(references), best_reference=best,
                ratios=ratios, passes=passes, checks_failed=list(checks_failed))


# ---------------------------------------------------------------- provenance
# the inputs of a run: the same list is hashed and asked of `git status` (GPT, round 11: the status looked at fewer paths)
HASHED_PATTERNS = ("code/*.py", "code/*.c", "tests/*.py", "data/protocol/*", "requirements*.txt", "docs/en/09-protocol-draft.md",
                   "docs/fa/09-protocol-draft.md", "data/round6_reference_points.csv", "Makefile")
# the files a run writes before verdict.json; verdict.json carries their hashes and is written last
RUN_OUTPUTS = ("metrics.csv", "m1.csv", "m2_runs.csv", "m2_sets.csv", "m2_lattice.csv", "m4.csv", "knot_convergence.csv",
               "hashes.txt", "environment.txt")


def sha256_file(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def hashed_files():
    return sorted({p for pat in HASHED_PATTERNS for p in ROOT.glob(pat) if p.is_file()})


def uncommitted_inputs():
    return git("status", "--porcelain", "--", *HASHED_PATTERNS)


def read_run_record(folder=OUT):
    """(verdict, {geometry: metrics row}) of a complete run made from the present geometry files, otherwise ValueError."""
    folder = Path(folder)
    if not (folder / "verdict.json").is_file():
        raise ValueError("no verdict.json: the run did not finish")
    verdict = json.loads((folder / "verdict.json").read_text())
    sums = verdict.get("outputs_sha256", {})
    if set(sums) != set(RUN_OUTPUTS):
        raise ValueError("verdict.json does not list the outputs of this run")
    for name, digest in sums.items():
        if not (folder / name).is_file() or sha256_file(folder / name) != digest:
            raise ValueError(f"{name} is not the file written by run {verdict['run_id']}")
    hashes = (folder / "hashes.txt").read_text().splitlines()
    if not verdict["run_id"].endswith(hashlib.sha256(chr(10).join(hashes).encode()).hexdigest()[:12]):
        raise ValueError("hashes.txt does not belong to the run id")
    recorded = {path: digest for digest, path in (line.split("  ", 1) for line in hashes) if path.startswith("data/protocol/")}
    present = {p.relative_to(ROOT).as_posix(): sha256_file(p) for p in ROOT.glob("data/protocol/*") if p.is_file()}
    if recorded != present:
        raise ValueError("the geometry files have changed since the run")
    with open(folder / "metrics.csv") as fh:
        rows = {r["geometry"]: r for r in csv.DictReader(fh)}
    if set(rows) != set(geometries()):
        raise ValueError("metrics.csv does not hold exactly the geometries of the protocol")
    return verdict, rows


def git(*args):
    try:
        return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return "unknown"


def write_csv(path, rows):
    with open(path, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)


def main():
    t0 = time.time()
    names = list(geometries())
    problems = {n: validate(n, GEOMETRY_DIR) for n in names}
    if any(problems.values()):
        sys.exit(f"invalid geometry, nothing computed: { {n: p[:3] for n, p in problems.items() if p} }")
    OUT.mkdir(exist_ok=True)
    started = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    hashes = [f"{sha256_file(p)}  {p.relative_to(ROOT).as_posix()}" for p in hashed_files()]
    commit, dirty = git("rev-parse", "HEAD"), bool(uncommitted_inputs())
    run_id = f"{started}-{hashlib.sha256(chr(10).join(hashes).encode()).hexdigest()[:12]}"
    cc = shutil.which("gcc") or shutil.which("cc")
    env = environment_lines() + [f"field kernel {KERNEL_NAME}, {KERNEL_BUILD}",
                                 subprocess.run([cc, "--version"], capture_output=True, text=True).stdout.splitlines()[0] if cc else "no compiler"]

    metrics, rows_metrics, rows_m1, rows_runs, rows_sets, rows_lat, rows_m4, failed = {}, [], [], [], [], [], [], []
    for name in names:
        t = time.time()
        f = load_model(name)
        units = read_units(name)
        m1 = metric_m1(f)
        m2, runs, sets, lat_rows = metric_m2(f, name)
        m3 = metric_m3(f)
        m4 = metric_m4(f)
        rows_runs += runs
        rows_sets += sets
        rows_lat += lat_rows
        metrics[name] = {"M1": m1["value"], "M2": m2["value"], "M3": m3, "M4": m4["value"]}
        rows_metrics.append(dict(geometry=name, raw_length_m=f"{sum(u['raw_length'] for u in units):.9f}",
                                 effective_length_m=f"{sum(u['weight'] * u['raw_length'] for u in units):.9f}",
                                 M1_T_per_m_per_A=f"{m1['value']:.9e}", M2_T2_per_m_per_A2=f"{m2['value']:.9e}", M3_T_per_A=f"{m3:.9e}",
                                 M4_T_per_A=f"{m4['value']:.9e}", M1_ok=m1["ok"], M2_ok=m2["ok"], M4_ok=m4["ok"],
                                 lattice_check_i=m2["lattice"]["check_i"], lattice_check_ii=m2["lattice"]["check_ii"]))
        rows_m1.append(dict(geometry=name, **{f"primary_{h * 1e3:g}mm": f"{v:.9e}" for h, v in zip(pp.M1_STEPS_PRIMARY_M, m1["primary"])},
                            **{f"second_{h * 1e3:g}mm": f"{v:.9e}" for h, v in zip(pp.M1_STEPS_ORDER4_M, m1["second"])},
                            methods_differ_pct=f"{m1['methods_differ_pct']:.6f}",
                            interior_over_surface_pct=f"{m1['interior_over_surface_pct']:.4f}", ok=m1["ok"]))
        rows_m4.append(dict(geometry=name, **{f"gauss_{n}": f"{v:.9e}" for n, v in zip(pp.M4_GL_ORDERS, m4["gauss"])},
                            **{f"sobol_2^{k}": f"{v:.9e}" for k, v in zip(pp.M4_SOBOL_LOG2, m4["sobol"])}, ok=m4["ok"]))
        if name not in pp.BESIDE_ONLY:
            for key, ok in (("M1", m1["ok"]), ("M2", m2["ok"]), ("lattice (i)", m2["lattice"]["check_i"]),
                            ("lattice (ii)", m2["lattice"]["check_ii"])):
                if not ok and name != pp.SENSITIVITY_REFERENCE:
                    failed.append(f"{name}: {key}")
        print(f"{name}: M1 {m1['value']:.6e} M2 {m2['value']:.6e} M3 {m3:.6e} M4 {m4['value']:.6e} "
              f"ok={m1['ok']},{m2['ok']},{m4['ok']} lattice={m2['lattice']['check_i']},{m2['lattice']['check_ii']} ({time.time() - t:.0f} s)",
              flush=True)

    knot_rows, knot_spread, knot_ok = knot_convergence()
    if not knot_ok:
        failed.append("rodin_a: polyline convergence")
    print("knot convergence", {k: round(v, 4) for k, v in knot_spread.items()}, knot_ok, flush=True)

    verdict = decide(metrics, checks_failed=failed)
    sensitivity = decide(metrics, references=pp.VALID_REFERENCES + (pp.SENSITIVITY_REFERENCE,), checks_failed=failed)
    out = dict(status=STATUS, run_id=run_id, commit=commit, uncommitted_changes_in_inputs=dirty, registered=verdict,
               sensitivity_with_ref4b=sensitivity, knot_spread_pct=knot_spread,
               not_defined_in_draft=["stability under geometry", "overlap of uncertainty intervals",
                                     "step of the M1 interior lattice (chosen: protocol_params.M1_INTERIOR_LATTICE_M)",
                                     "point count of the M2 surface sample (chosen: protocol_params.M2_SURFACE_POINTS)"])

    (OUT / "verdict.json").unlink(missing_ok=True)     # an interrupted write leaves no verdict, so no reader accepts it
    write_csv(OUT / "metrics.csv", rows_metrics)
    write_csv(OUT / "m1.csv", rows_m1)
    write_csv(OUT / "m2_runs.csv", rows_runs)
    write_csv(OUT / "m2_sets.csv", rows_sets)
    write_csv(OUT / "m2_lattice.csv", rows_lat)
    write_csv(OUT / "m4.csv", rows_m4)
    write_csv(OUT / "knot_convergence.csv", [{k: (f"{v:.9e}" if isinstance(v, float) else v) for k, v in r.items()} for r in knot_rows])
    (OUT / "hashes.txt").write_text("\n".join(hashes) + "\n")
    (OUT / "environment.txt").write_text("\n".join(env) + "\n")
    out["outputs_sha256"] = {name: sha256_file(OUT / name) for name in RUN_OUTPUTS}
    (OUT / "verdict.json.tmp").write_text(json.dumps(out, indent=2) + "\n")
    os.replace(OUT / "verdict.json.tmp", OUT / "verdict.json")
    print(f"registered verdict: {verdict['verdict']} | with Ref-4b: {sensitivity['verdict']} | checks failed: {failed or 'none'}")
    print(f"run id {run_id}, commit {commit[:7]}{' + uncommitted changes' if dirty else ''}, {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
