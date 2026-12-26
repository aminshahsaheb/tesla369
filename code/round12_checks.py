"""Round 12: GPT's buildability question. EXPLORATORY: chosen after the results were seen, none of it enters the verdict.

GPT found that the "0.5 mm side by side" copies of round 11 (N54) come closer than 0.5 mm, and offered six whole turns with a
0.65 mm pitch that beat their own axisymmetric twin on M1 by 1.31 (6000 points; M2 not computed). Here:

1. the smallest centreline distance of the round-11 arrangements;
2. six whole turns of T(5,12), 10 m in all, as rectangular bundles (columns x layers = 6x1, 3x2, 2x3, 1x6) whose 0.5 mm wires
   touch and do not overlap;
3. GPT's 3 x 2 candidate, rebuilt here;
each against its own twin and against the references, with M1 by the protocol's rule, M2 and M3;
4. (round 13) M1 of each layout again with 4800 and 9600 segments per turn. The 2400 of the geometry file read M1 about 0.1 % low,
   which is more than the distance of GPT's candidate from the 1.10 margin.

A layout here is six closed loops. Series joints, leads and insulation tolerance are not modelled.

    OMP_NUM_THREADS=1 python3 code/round12_checks.py    # about twenty minutes on two cores; run after protocol_run.py
"""
import math
from multiprocessing import Pool

import numpy as np
from scipy.optimize import brentq
from scipy.spatial import cKDTree

import protocol_params as pp
from _paths import DATA
from fastfield import Model
from protocol_geometry import read_units
from protocol_run import decide, read_run_record, write_csv
from rodin_biot_savart import torus_xyz
from round6_checks import R_BALL
from round9_checks import surface_max_fibonacci
from round10_checks import twin_model, twin_rings
from round11_checks import BUNDLE, SPACINGS, STEP_M, multistart_on_ball, spread_model

N_TURNS = 6                 # whole turns; Rodin A's equal-wire weight is 5.89, so the path is shrunk by about 2 %
D_WIRE = 0.5e-3             # outer diameter assumed for the wire
WIRE_M = 10.0
N_SEG = 2400                # segments per turn, as in the geometry file
SEGMENT_LADDER = (2400, 4800, 9600)
N_GAP = 100_000             # points per turn for the distance search
GPT_PITCH = 0.65e-3
LAYOUTS = (("flat ribbon, 6 x 1", 6, 1, None), ("bundle 3 x 2", 3, 2, None), ("bundle 2 x 3", 2, 3, None),
           ("radial stack, 1 x 6", 1, 6, None), ("GPT's candidate, 3 x 2 at 0.65 mm", 3, 2, GPT_PITCH))


def nominal_torus():
    P = read_units("rodin_a")[0]["P"]
    rho = np.hypot(P[:, 0], P[:, 1])
    return (rho.max() + rho.min()) / 2, (rho.max() - rho.min()) / 2


def turn(R, a, angle, n):
    """One closed T(5,12) on the torus (R, a), turned by `angle` about the axis: n + 1 points."""
    t = np.linspace(0, 2 * np.pi, n + 1)
    return torus_xyz(5 * t + angle, 12 * t, R=R, a=a)


def offsets(count, pitch):
    return (np.arange(count) - (count - 1) / 2) * pitch


def whole_turn_scale(layers, layer_pitch, n_seg=N_SEG):
    """Uniform scale of (R, a) at which six whole turns use exactly 10 m; the layer offsets are not scaled."""
    R, a = nominal_torus()
    columns = N_TURNS // layers

    def excess(s):
        return columns * sum(float(np.linalg.norm(np.diff(turn(s * R, s * a + h, 0.0, n_seg), axis=0), axis=1).sum())
                             for h in offsets(layers, layer_pitch)) - WIRE_M
    return brentq(excess, 0.8, 1.2, xtol=1e-13)


def smallest_gap(curves):
    """Smallest distance between points of different closed curves (metres)."""
    trees = [cKDTree(c) for c in curves]
    return float(min(trees[i].query(curves[j])[0].min() for i in range(len(curves)) for j in range(i + 1, len(curves))))


def build(columns, layers, pitch, n_seg=N_SEG):
    """(scale, column angle step, layer pitch). With pitch None the wires touch: the layers are D_WIRE apart and the column angle
    is solved on the layer that comes closest to the axis. With a pitch, GPT's rule: pitch / (closest radius of the winding)."""
    R, a = nominal_torus()
    layer_pitch = pitch or D_WIRE
    s = whole_turn_scale(layers, layer_pitch, n_seg)
    outer = s * a + offsets(layers, layer_pitch).max()
    if columns == 1:
        return s, 0.0, layer_pitch
    if pitch:
        return s, pitch / (s * R - (s * a + pitch / 2)), layer_pitch
    first = turn(s * R, outer, 0.0, N_GAP)[:-1]
    step = brentq(lambda x: smallest_gap([first, turn(s * R, outer, x, N_GAP)[:-1]]) - D_WIRE,
                  0.8 * D_WIRE / (s * R - outer), 2.0 * D_WIRE / (s * R - outer), xtol=1e-9)
    return s, step, layer_pitch


def placements(columns, layers, s, step, layer_pitch):
    """(tube radius, angle about the axis) of the six turns."""
    _, a = nominal_torus()
    return [(s * a + h, k) for h in offsets(layers, layer_pitch) for k in offsets(columns, step)]


def layout_model(name, columns, layers, s, step, layer_pitch, n_seg=N_SEG):
    R, _ = nominal_torus()
    sign = read_units("rodin_a")[0]["sign"]
    return Model(name, [dict(kind="paths", sign=sign, weight=1.0, P=np.ascontiguousarray(turn(s * R, tube, angle, n_seg)))
                        for tube, angle in placements(columns, layers, s, step, layer_pitch)])


def layout_twin(name, columns, layers, s, layer_pitch, n_a=240):
    """The layout's current averaged about the axis (5 turns about the axis per copy), scaled to the same 10 m."""
    R, a = nominal_torus()
    v = 2 * math.pi * np.arange(n_a) / n_a
    rings = []
    for h in offsets(layers, layer_pitch):
        tube = s * a + h
        rings += list(zip(s * R + tube * np.cos(v), tube * np.sin(v), np.full(n_a, 5 * columns / n_a)))
    wire = sum(2 * math.pi * r * n for r, _, n in rings)
    return twin_model(name, rings, twin_rings("rodin_a")[2], WIRE_M / wire)


def metrics_of(f):
    m1 = surface_m1(f)
    best, failed = multistart_on_ball(f, R_BALL)
    return dict(M1=m1, M2=max(best), M3=float(np.linalg.norm(f(np.zeros((1, 3)))[0]))), failed


def layout_job(job):
    label, columns, layers, pitch = job
    R, _ = nominal_torus()
    s, step, layer_pitch = build(columns, layers, pitch)
    fine = [turn(s * R, tube, angle, N_GAP)[:-1] for tube, angle in placements(columns, layers, s, step, layer_pitch)]
    coarse = [turn(s * R, tube, angle, N_SEG) for tube, angle in placements(columns, layers, s, step, layer_pitch)]
    model, failed = metrics_of(layout_model(label, columns, layers, s, step, layer_pitch))
    twin, failed_twin = metrics_of(layout_twin(label, columns, layers, s, layer_pitch))
    return dict(layout=label, columns=columns, layers=layers, scale=s, column_step_deg=math.degrees(step),
                layer_pitch_mm=layer_pitch * 1e3 if layers > 1 else 0.0, smallest_gap_mm=smallest_gap(fine) * 1e3,
                closest_to_axis_cm=min(float(np.hypot(c[:, 0], c[:, 1]).min()) for c in fine) * 100,
                wire_m=sum(float(np.linalg.norm(np.diff(c, axis=0), axis=1).sum()) for c in coarse),
                model=model, twin=twin, M2_runs_not_success=failed + failed_twin)


def layout_rows(processes=2):
    with Pool(processes) as pool:
        results = pool.map(layout_job, LAYOUTS, chunksize=1)
    _, record = read_run_record()
    cols = dict(M1="M1_T_per_m_per_A", M2="M2_T2_per_m_per_A2", M3="M3_T_per_A")
    known = {g: {k: float(r[c]) for k, c in cols.items()} for g, r in record.items()}
    rows = []
    for r in results:
        model, twin = r.pop("model"), r.pop("twin")
        row = dict(r)
        for k in ("scale", "column_step_deg", "layer_pitch_mm", "smallest_gap_mm", "closest_to_axis_cm", "wire_m"):
            row[k] = round(row[k], 6)
        for k in ("M1", "M2", "M3"):
            row[k] = f"{model[k]:.9e}"
            row[f"twin_{k}"] = f"{twin[k]:.9e}"
            row[f"over_twin_{k}"] = round(model[k] / twin[k], 4)
        # the written rule with this layout in Rodin A's place (Rodin B as recorded)
        both = dict(known, rodin_a=model)
        for label, refs in (("registered", pp.VALID_REFERENCES), ("with_ref4b", pp.VALID_REFERENCES + (pp.SENSITIVITY_REFERENCE,))):
            verdict = decide(both, references=refs)
            for k in ("M1", "M2", "M3"):
                row[f"over_best_{label}_{k}"] = round(verdict["ratios"]["rodin_a"][k], 6)    # 4 digits hid 1.099977 < 1.10
            row[f"verdict_{label}"] = verdict["verdict"]
        rows.append(row)
    return rows


def surface_m1(f):
    return surface_max_fibonacci(f, STEP_M, n_points=pp.M1_FIB_POINTS, n_refine=pp.M1_N_REFINE, radius=R_BALL)


def convergence_job(job):
    (label, columns, layers, pitch), n_seg = job
    s, step, layer_pitch = build(columns, layers, pitch, n_seg)          # ten metres on the same polyline
    return dict(layout=label, segments_per_turn=n_seg, scale=s,
                M1=surface_m1(layout_model(label, columns, layers, s, step, layer_pitch, n_seg)),
                twin_M1=surface_m1(layout_twin(label, columns, layers, s, layer_pitch)))


def convergence_rows(processes=2):
    with Pool(processes) as pool:
        rows = pool.map(convergence_job, [(layout, n) for layout in LAYOUTS for n in SEGMENT_LADDER], chunksize=1)
    _, record = read_run_record()
    best = max(float(record[x]["M1_T_per_m_per_A"]) for x in pp.VALID_REFERENCES)        # plain loops: no polyline error
    return [dict(layout=r["layout"], segments_per_turn=r["segments_per_turn"], scale=round(r["scale"], 8),
                 M1=f"{r['M1']:.9e}", twin_M1=f"{r['twin_M1']:.9e}", over_twin_M1=round(r["M1"] / r["twin_M1"], 6),
                 over_best_registered_M1=round(r["M1"] / best, 6)) for r in rows]


def gap_rows():
    """Smallest centreline distance of the round-11 arrangements of Rodin A's passes."""
    rows = []
    for label, spacing in SPACINGS:
        if spacing == 0.0:
            continue
        model, n, _ = spread_model("rodin_a", spacing)
        fine = []
        for _, a_, b_ in model.segments:
            P = np.vstack([a_, b_[-1:]])
            x = np.linspace(0, len(P) - 1, 20 * (len(P) - 1), endpoint=False)
            i = x.astype(int)
            fine.append(P[i] + (x - i)[:, None] * (P[i + 1] - P[i]))
        rows.append(dict(arrangement=label, copies=n, smallest_gap_mm=round(smallest_gap(fine) * 1e3, 4),
                         overlaps_0p5mm_wire=bool(smallest_gap(fine) < D_WIRE - 1e-6),
                         bundle=spacing == BUNDLE))
    return rows


def main():
    gaps = gap_rows()
    write_csv(DATA / "round12_pass_gaps.csv", gaps)
    for r in gaps:
        print(r["arrangement"], "| smallest gap mm", r["smallest_gap_mm"])
    rows = layout_rows()
    write_csv(DATA / "round12_layouts.csv", rows)
    for r in rows:
        print(f"{r['layout']} | gap {r['smallest_gap_mm']} mm, inner {r['closest_to_axis_cm']} cm, wire {r['wire_m']} m | over twin "
              f"M1 {r['over_twin_M1']} M2 {r['over_twin_M2']} M3 {r['over_twin_M3']} | over best M1 {r['over_best_registered_M1']} "
              f"M2 {r['over_best_registered_M2']} M3 {r['over_best_registered_M3']} | {r['verdict_registered']} | "
              f"{r['verdict_with_ref4b']}")
    ladder = convergence_rows()
    write_csv(DATA / "round12_convergence.csv", ladder)
    for r in ladder:
        print(r["layout"], r["segments_per_turn"], "| over twin M1", r["over_twin_M1"], "| over best M1", r["over_best_registered_M1"])


if __name__ == "__main__":
    main()
