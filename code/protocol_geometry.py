"""Geometry and current-direction files of the T-layer protocol draft (doc 09, section 4).

Two file kinds, both written to data/protocol/ and both in metres:
  *_paths.csv  path_id, vertex_index, x_m, y_m, z_m, current_sign, weight     (closed polylines)
  *_rings.csv  ring_id, radius_m, z_m, current_sign, weight                   (exact circles about the z axis)
`weight` is the number of passes (paths) or turns (rings) of the same filament; it may be fractional in layer T only.
`current_sign` +1: the current runs in the direction of increasing vertex index (paths), or counter-clockwise seen from +z (rings).
"Ideal independent filaments; no connection or return wires" holds for every file (layer T).
"""
import csv
import math

import numpy as np

from _paths import DATA, MU0
from rodin_biot_savart import torus_xyz
from round4_checks import R_OUT, field_chunked, loop_field, polyline_ab, star_points

OUT = DATA / "protocol"
LENGTH = 10.0           # m of wire in every geometry of the equal-wire protocol
R_RING = 3.2125e-2
KNOT_SEGMENTS = 2400
D_WIRE = 0.5e-3
R_APERTURE = 1.45e-2


def _path_length(P):
    return float(np.sum(np.linalg.norm(np.diff(P, axis=0), axis=1)))


def knot_vertices(nseg=KNOT_SEGMENTS):
    t = np.linspace(0, 2 * np.pi, nseg + 1)
    return torus_xyz(5 * t, 12 * t)


def bundle_rings(n_axial=22, r_in=R_APERTURE, d=D_WIRE, length=LENGTH):
    """Same allocation as round6_checks.bundle_center_field: layers outward, each ring weight <= 1, stop at `length`."""
    z = (np.arange(n_axial) - (n_axial - 1) / 2) * d
    used, k, rows = 0.0, 0, []
    while used < length:
        r = r_in + k * d
        for zz in z:
            w = min(1.0, (length - used) / (2 * math.pi * r))
            if w <= 0:
                break
            rows.append((r, float(zz), +1, w))
            used += w * 2 * math.pi * r
        k += 1
    return rows


def geometries():
    kn, star = knot_vertices(), star_points()
    n1 = LENGTH / (2 * math.pi * R_RING)
    n4 = LENGTH / (2 * math.pi * R_APERTURE)
    h = R_RING / 2
    return {
        "rodin_a": dict(kind="paths", rows=[(1, i, *v, +1, LENGTH / _path_length(kn)) for i, v in enumerate(kn)],
                        note="smooth torus knot T(5,12), R = 3.2125 cm, a = 1.7625 cm, 2400 segments, passes = 10 m / path length"),
        "rodin_b": dict(kind="paths", rows=[(1, i, *v, +1, LENGTH / _path_length(star)) for i, v in enumerate(star)],
                        note="planar chord star {12/5} on R = 4.975 cm; skeleton only, chords cross in the plane"),
        "ref1": dict(kind="rings", rows=[(1, R_RING, 0.0, +1, n1)], note="plain loops, r = 3.2125 cm, plane z = 0"),
        "ref2": dict(kind="rings", rows=[(1, R_RING, -h, +1, n1 / 2), (2, R_RING, +h, +1, n1 / 2)], note="Helmholtz pair, gap r, co-directed"),
        "ref3": dict(kind="rings", rows=[(1, R_RING, -R_RING * math.sqrt(3) / 2, +1, n1 / 2),
                                         (2, R_RING, +R_RING * math.sqrt(3) / 2, -1, n1 / 2)], note="anti-Helmholtz pair, gap sqrt(3) r"),
        "ref4": dict(kind="rings", rows=[(1, R_APERTURE, 0.0, +1, n4)],
                     note="IDEAL compact-loop benchmark: 109.76 turns in one plane, not buildable; reported beside, not in the decision rule"),
        "ref4b": dict(kind="rings", rows=[(i + 1, r, zz, s, w) for i, (r, zz, s, w) in enumerate(bundle_rings())],
                      note="IDEALISED compact multilayer ring benchmark (candidate): 0.5 mm wire, square packing, inner radius 1.45 cm, 22 axial positions; "
                           "rings, no helix, no leads; fractional last ring"),
    }


def write_all():
    OUT.mkdir(exist_ok=True)
    manifest = []
    for name, g in geometries().items():
        if g["kind"] == "paths":
            fname = f"{name}_paths.csv"
            head = ["path_id", "vertex_index", "x_m", "y_m", "z_m", "current_sign", "weight"]
            rows = [(r[0], r[1], f"{r[2]:.9e}", f"{r[3]:.9e}", f"{r[4]:.9e}", r[5], f"{r[6]:.9f}") for r in g["rows"]]
            P = np.array([[r[2], r[3], r[4]] for r in g["rows"]])
            wire = g["rows"][0][6] * _path_length(P)
            turns = g["rows"][0][6]
        else:
            fname = f"{name}_rings.csv"
            head = ["ring_id", "radius_m", "z_m", "current_sign", "weight"]
            rows = [(r[0], f"{r[1]:.9e}", f"{r[2]:.9e}", r[3], f"{r[4]:.9f}") for r in g["rows"]]
            wire = sum(r[4] * 2 * math.pi * r[1] for r in g["rows"])
            turns = sum(r[4] for r in g["rows"])
        with open(OUT / fname, "w", newline="") as fh:
            w = csv.writer(fh)
            w.writerow(head)
            w.writerows(rows)
        manifest.append(dict(geometry=name, file=fname, kind=g["kind"], wire_length_m=round(wire, 6),
                             passes_or_turns=round(turns, 4), note=g["note"]))
    with open(OUT / "manifest.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(manifest[0].keys()))
        w.writeheader()
        w.writerows(manifest)
    return manifest


def load_field(name):
    """Field function B(P) in T per ampere, read back from the files (not from the generating code)."""
    paths = OUT / f"{name}_paths.csv"
    rings = OUT / f"{name}_rings.csv"
    if paths.exists():
        with open(paths) as fh:
            rows = list(csv.DictReader(fh))
        P = np.array([[float(r["x_m"]), float(r["y_m"]), float(r["z_m"])] for r in rows])
        s, w = float(rows[0]["current_sign"]), float(rows[0]["weight"])
        a, b = polyline_ab(P)
        return lambda Q: s * w * field_chunked(Q, a, b)
    with open(rings) as fh:
        rows = list(csv.DictReader(fh))
    spec = [(float(r["radius_m"]), float(r["z_m"]), float(r["current_sign"]), float(r["weight"])) for r in rows]
    return lambda Q: sum(w * loop_field(Q, R, z0, s) for R, z0, s, w in spec)


def wire_length_from_files(name):
    with open(OUT / "manifest.csv") as fh:
        m = [r for r in csv.DictReader(fh) if r["geometry"] == name][0]
    return float(m["wire_length_m"])


def centre_field_per_metre_uT(name):
    B = load_field(name)(np.zeros((1, 3)))[0]
    return float(B[2]) / wire_length_from_files(name) * 1e6


if __name__ == "__main__":
    for m in write_all():
        print(m)
    for n in geometries():
        print(n, round(centre_field_per_metre_uT(n), 3), "uT/A per m")
