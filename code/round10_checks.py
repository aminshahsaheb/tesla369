"""Round 10: checks around GPT's round-10 report. Run after protocol_run.py.

1. GPT's equal-wire values (its audit archive, r10_independent_results/equalwire_metrics.csv) against the protocol run.
2. Printed Eq. 6 of the 2024 article: divergence, far-field slope and direction against the two polygons (GPT's tests,
   reproduced independently).
3. EXPLORATORY, not part of the decision rule and chosen after the results were seen: a plain compact bundle (same construction as
   Ref-4b) whose inner radius equals Rodin B's closest approach, to separate "where the wire is" from "how it is wound".
4. EXPLORATORY, also chosen after the results: the "axisymmetric twin" of each Rodin model, that is coaxial rings carrying the
   model's current averaged over rotations about the axis. No radius is chosen by hand. The twin needs less wire, so it is scaled
   up to the model's 10 m before the metrics are compared.
"""
import math

import numpy as np

import protocol_params as pp
from _paths import DATA
from fastfield import Model, segments_sum
from protocol_geometry import bundle_rings, read_units
from protocol_run import metric_m3, multistart, read_run_record, write_csv
from round9_checks import surface_max_fibonacci

# GPT, round 10 (values as printed in its CSV): M1 T/(m A), M2 T^2/(m A^2), M3 mT/A, M4 T/A
GPT = {"rodin_a": (0.02554045810669527, 6.085412717410426e-06, 0.5297416366744385, 0.0005299603609194804),
       "rodin_b": (0.553187048472221, 0.0009818940835835475, 1.5610528238957815, 0.0015816220689321785),
       "ref1": (0.027501417015033926, 2.0110701825306366e-05, 0.9689775772576177, 0.0009695738449497726),
       "ref2": (0.0031157320910055646, 1.7467346291232718e-06, 0.6933439140407529, 0.0006933449037960164),
       "ref3": (0.023936694832648993, 3.6367694803495945e-06, 0.0, 0.00010010768371833645)}


def run_metrics():
    """Rows of the run record, only if it is complete and made from the present geometry files (GPT, round 11)."""
    return read_run_record()[1]


def gpt_comparison():
    ours, rows = run_metrics(), []
    cols = (("M1", "M1_T_per_m_per_A", 1.0), ("M2", "M2_T2_per_m_per_A2", 1.0), ("M3", "M3_T_per_A", 1e-3), ("M4", "M4_T_per_A", 1.0))
    for name, vals in GPT.items():
        for (key, col, scale), v in zip(cols, vals):
            a, b = float(ours[name][col]), v * scale
            rows.append(dict(geometry=name, metric=key, this_repo=f"{a:.9e}", gpt=f"{b:.9e}",
                             difference_pct="" if a == 0 and b == 0 else f"{100 * (b - a) / a:.5f}"))
    return rows


def eq6_printed(p, R=1.0):
    """Eq. 6 as typeset (page 2), the common factor mu0 N I left out."""
    x, y, z = p
    r, a = math.sqrt(x * x + y * y + z * z), math.hypot(x, y)
    v = np.array([z * x / (a * r) - 24 * y / a, z * y / (a * r) - 24 * x / a, -a / r])
    return r / (4 * (r - R) ** 2) * v


def eq6_checks(h=1e-5):
    rows = []
    for p in ((2.0, 0.6, 1.4), (3.0, 0.4, 0.7), (0.3, 0.6, 2.0), (1.5, 1.5, 1.5)):
        J = np.column_stack([(eq6_printed(np.add(p, e)) - eq6_printed(np.subtract(p, e))) / (2 * h) for e in h * np.eye(3)])
        rows.append(dict(x_over_R=p[0], y_over_R=p[1], z_over_R=p[2], abs_div_over_norm_jacobian=round(abs(np.trace(J)) / np.linalg.norm(J), 4)))
    d = np.array([1.0, 0.5, 0.7]) / math.sqrt(1.74)
    slope = math.log(np.linalg.norm(eq6_printed(100 * d)) / np.linalg.norm(eq6_printed(20 * d))) / math.log(5)
    return rows, slope


def eq6_directions():
    """Angle between printed Eq. 6 and the Biot-Savart field of a convex 12-gon and of the {12/5} star (both on radius R = 1).
    The smaller of the angle and its supplement is given, so the sense of the current does not matter."""
    points = np.array([(2.0, 0.6, 1.4), (3.0, 0.4, 0.7), (0.3, 0.6, 2.0), (1.5, 1.5, 1.5)])
    fields = {}
    for key, step in (("convex_12", 1), ("star_12_5", 5)):
        t = np.arange(13) * 2 * math.pi * step / 12
        v = np.column_stack((np.cos(t), np.sin(t), np.zeros(13)))
        fields[key] = segments_sum(points, v[:-1], v[1:])
    rows = []
    for i, p in enumerate(points):
        e = eq6_printed(p)
        row = dict(x_over_R=p[0], y_over_R=p[1], z_over_R=p[2])
        for key, B in fields.items():
            c = abs(float(np.dot(e, B[i]))) / (np.linalg.norm(e) * np.linalg.norm(B[i]))
            row[f"angle_deg_{key}"] = round(math.degrees(math.acos(min(c, 1.0))), 2)
        rows.append(row)
    return rows


def proximity_control():
    """Exploratory. Rodin B against a plain bundle at the same closest distance from the centre."""
    P = read_units("rodin_b")[0]["P"]
    a, b = P[:-1], P[1:]
    t = np.clip(-np.sum(a * (b - a), axis=1) / np.sum((b - a) ** 2, axis=1), 0, 1)
    r_in = float(np.linalg.norm(a + t[:, None] * (b - a), axis=1).min())
    units = [dict(kind="rings", radius=r, z=z, sign=float(s), weight=w) for r, z, s, w in bundle_rings(r_in=r_in)]
    f = Model("bundle_at_rodin_b_distance", units)
    m1 = surface_max_fibonacci(f, pp.M1_STEPS_PRIMARY_M[-1], n_points=pp.M1_FIB_POINTS)
    m2 = multistart(f, pp.M2_STEPS_M[-1])[2]
    m3 = metric_m3(f)
    rodin = run_metrics()["rodin_b"]
    return [dict(model=f"compact bundle, inner radius {r_in * 1e2:.4f} cm, 10 m", inner_radius_cm=f"{r_in * 1e2:.6f}",
                 M1=f"{m1:.6e}", M2=f"{m2:.6e}", M3_T_per_A=f"{m3:.6e}",
                 rodin_b_over_this_M1=round(float(rodin["M1_T_per_m_per_A"]) / m1, 4),
                 rodin_b_over_this_M2=round(float(rodin["M2_T2_per_m_per_A2"]) / m2, 4),
                 rodin_b_over_this_M3=round(float(rodin["M3_T_per_A"]) / m3, 4))]


def twin_rings(name, n_a=240, n_b=64):
    """Rings with the azimuthal average of one Rodin model's current: (units of the model, rings (r, z, ampere-turns), sense).

    Rodin A, torus knot: the tube angle v is uniform along the path, so the average is (turns about the axis) x weight spread
    evenly in v on the torus (the poloidal part makes a field only inside the tube).
    Rodin B, chords at distance p from the centre: with r = p cosh(u) the averaged azimuthal ampere-turns are
    (number of chords) x weight x du / (pi cosh u); the radial currents of the in and out halves cancel."""
    unit = read_units(name)[0]
    P, w = unit["P"], unit["weight"]
    rho = np.hypot(P[:, 0], P[:, 1])
    turns = float(np.sum(np.diff(np.unwrap(np.arctan2(P[:, 1], P[:, 0]))))) / (2 * math.pi)
    sense = unit["sign"] * math.copysign(1, turns)
    if name == "rodin_a":
        R, a = (rho.max() + rho.min()) / 2, (rho.max() - rho.min()) / 2
        v = 2 * math.pi * np.arange(n_a) / n_a
        rings = zip(R + a * np.cos(v), a * np.sin(v), np.full(n_a, abs(turns) * w / n_a))
    else:
        s0, s1 = P[:-1], P[1:]
        t = np.clip(-np.sum(s0 * (s1 - s0), axis=1) / np.sum((s1 - s0) ** 2, axis=1), 0, 1)
        dist = float(np.linalg.norm(s0 + t[:, None] * (s1 - s0), axis=1).min())
        U = math.acosh(rho.max() / dist)
        x, g = np.polynomial.legendre.leggauss(n_b)
        u, du = U * (x + 1) / 2, U * g / 2
        rings = zip(dist * np.cosh(u), np.zeros(n_b), (len(P) - 1) * w * du / (math.pi * np.cosh(u)))
    return unit, list(rings), sense


def twin_model(name, rings, sense, scale=1.0):
    return Model(f"twin of {name}", [dict(kind="rings", radius=r, z=z, sign=sense, weight=scale * n) for r, z, n in rings])


def wire_of(unit, rings):
    """(wire of the model, wire the twin needs), metres."""
    P, w = unit["P"], unit["weight"]
    return float(np.linalg.norm(np.diff(P, axis=0), axis=1).sum()) * w, sum(2 * math.pi * r * n for r, _, n in rings)


def axisymmetric_twins(n_a=240, n_b=64):
    """Each Rodin model against its twin scaled up to the same 10 m."""
    rows = []
    z_axis = np.array([(0.0, 0.0, z) for z in (0.0, 0.005, 0.01, 0.03)])
    record = run_metrics()
    for name in ("rodin_a", "rodin_b"):
        unit, rings, sense = twin_rings(name, n_a, n_b)
        wire_model, wire_twin = wire_of(unit, rings)
        turns = float(np.sum(np.diff(np.unwrap(np.arctan2(unit["P"][:, 1], unit["P"][:, 0]))))) / (2 * math.pi)
        model = Model(name, read_units(name))
        axis_diff = np.abs(twin_model(name, rings, sense)(z_axis) - model(z_axis)).max() / np.abs(model(z_axis)).max()
        f = twin_model(name, rings, sense, wire_model / wire_twin)
        m1 = surface_max_fibonacci(f, pp.M1_STEPS_PRIMARY_M[-1], n_points=pp.M1_FIB_POINTS)
        m2 = multistart(f, pp.M2_STEPS_M[-1])[2]
        m3 = metric_m3(f)
        ours = record[name]
        rows.append(dict(model=name, turns_about_axis=round(abs(turns), 6), wire_fraction_needed_by_twin=round(wire_twin / wire_model, 4),
                         axis_field_max_rel_diff=f"{axis_diff:.2e}", twin_M1=f"{m1:.6e}", twin_M2=f"{m2:.6e}", twin_M3_T_per_A=f"{m3:.6e}",
                         model_over_twin_M1=round(float(ours["M1_T_per_m_per_A"]) / m1, 4),
                         model_over_twin_M2=round(float(ours["M2_T2_per_m_per_A2"]) / m2, 4),
                         model_over_twin_M3=round(float(ours["M3_T_per_A"]) / m3, 4)))
    return rows


def main():
    cmp_rows = gpt_comparison()
    write_csv(DATA / "round10_gpt_comparison.csv", cmp_rows)
    print("largest difference from GPT, %:", max(abs(float(r["difference_pct"])) for r in cmp_rows if r["difference_pct"]))
    rows, slope = eq6_checks()
    write_csv(DATA / "round10_eq6_divergence.csv", rows)
    print("Eq. 6 printed: divergence ratios", [r["abs_div_over_norm_jacobian"] for r in rows], "far slope", round(slope, 3))
    ang = eq6_directions()
    write_csv(DATA / "round10_eq6_directions.csv", ang)
    print("Eq. 6 printed: angles to the polygons, degrees", [(r["angle_deg_convex_12"], r["angle_deg_star_12_5"]) for r in ang])
    ctl = proximity_control()
    write_csv(DATA / "round10_proximity_control.csv", ctl)
    print("exploratory control:", ctl[0])
    twins = axisymmetric_twins()
    write_csv(DATA / "round10_axisymmetric_twins.csv", twins)
    for row in twins:
        print("exploratory twin:", row)


if __name__ == "__main__":
    main()
