"""Geometry and current-direction files of the T-layer protocol draft (doc 09, section 4).

Two file kinds, both written to data/protocol/ and both in metres:
  *_paths.csv  path_id, vertex_index, x_m, y_m, z_m, current_sign, winding_weight   (closed polylines)
  *_rings.csv  ring_id, radius_m, z_m, current_sign, winding_weight                 (exact circles about the z axis)
`winding_weight` is a dimensionless positive factor: the number of passes (paths) or turns (rings) of the same filament. The effective
current of a unit is I_eff = I0 x current_sign x winding_weight; the weight is not a current. It may be fractional in layer T only
and must never be read as a fractional physical turn of a real winding. Raw geometric length x winding_weight = effective wire length.
`current_sign` +1: the current runs in the direction of increasing vertex index (paths), or counter-clockwise seen from +z (rings).
"Ideal independent filaments; no connection or return wires" holds for every file (layer T).
"""
import csv
import itertools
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
                        note="ideal thin-filament model: smooth torus knot T(5,12), R = 3.2125 cm, a = 1.7625 cm, 2400 segments; no claim of correspondence to the real winding"),
        "rodin_b": dict(kind="paths", rows=[(1, i, *v, +1, LENGTH / _path_length(star)) for i, v in enumerate(star)],
                        note="ideal thin-filament model: planar chord star {12/5} on R = 4.975 cm, chords with geometric intersections in the plane; no claim of buildability"),
        "ref1": dict(kind="rings", rows=[(1, R_RING, 0.0, +1, n1)], note="plain loops, r = 3.2125 cm, plane z = 0"),
        "ref2": dict(kind="rings", rows=[(1, R_RING, -h, +1, n1 / 2), (2, R_RING, +h, +1, n1 / 2)], note="Helmholtz pair, gap r, co-directed"),
        "ref3": dict(kind="rings", rows=[(1, R_RING, -R_RING * math.sqrt(3) / 2, +1, n1 / 2),
                                         (2, R_RING, +R_RING * math.sqrt(3) / 2, -1, n1 / 2)], note="anti-Helmholtz pair, gap sqrt(3) r"),
        "ref4": dict(kind="rings", rows=[(1, R_APERTURE, 0.0, +1, n4)],
                     note="IDEAL compact-loop benchmark: 109.76 turns in one plane, not buildable; reported beside, not in the decision rule"),
        "ref4b": dict(kind="rings", rows=[(i + 1, r, zz, s, w) for i, (r, zz, s, w) in enumerate(bundle_rings())],
                      note="IDEALISED compact multilayer ring benchmark (sensitivity reading only): 0.5 mm wire, square packing, inner radius 1.45 cm, 22 axial positions; "
                           "rings, no helix, no leads; the last ring is a fractional winding_weight (a mathematical approximation)"),
    }


PATH_HEAD = ["path_id", "vertex_index", "x_m", "y_m", "z_m", "current_sign", "winding_weight"]
RING_HEAD = ["ring_id", "radius_m", "z_m", "current_sign", "winding_weight"]
MANIFEST_HEAD = ["geometry", "file", "kind", "n_units", "raw_length_m", "total_winding_weight", "effective_length_m", "note"]
UNITS_HEAD = ["geometry", "unit_id", "kind", "current_sign", "winding_weight", "raw_length_m", "effective_length_m"]


def _raw_length_ring(radius):
    return 2 * math.pi * radius


def write_all(out=OUT):
    """Write the geometry files, manifest.csv (per geometry) and manifest_units.csv (per path or ring)."""
    out.mkdir(exist_ok=True)
    manifest, units = [], []
    for name, g in geometries().items():
        if g["kind"] == "paths":
            fname = f"{name}_paths.csv"
            rows = [(r[0], r[1], f"{r[2]:.9e}", f"{r[3]:.9e}", f"{r[4]:.9e}", r[5], f"{r[6]:.9f}") for r in g["rows"]]
            head = PATH_HEAD
        else:
            fname = f"{name}_rings.csv"
            rows = [(r[0], f"{r[1]:.9e}", f"{r[2]:.9e}", r[3], f"{r[4]:.9f}") for r in g["rows"]]
            head = RING_HEAD
        with open(out / fname, "w", newline="") as fh:
            w = csv.writer(fh)
            w.writerow(head)
            w.writerows(rows)
    # manifests are computed from the files just written, not from the generating arrays
    for name, g in geometries().items():
        fname = f"{name}_{g['kind']}.csv"
        us = read_units(name, out)
        for u in us:
            units.append(dict(geometry=name, unit_id=u["id"], kind=g["kind"], current_sign=int(u["sign"]),
                              winding_weight=round(u["weight"], 9), raw_length_m=round(u["raw_length"], 9),
                              effective_length_m=round(u["weight"] * u["raw_length"], 9)))
        manifest.append(dict(geometry=name, file=fname, kind=g["kind"], n_units=len(us),
                             raw_length_m=round(sum(u["raw_length"] for u in us), 9),
                             total_winding_weight=round(sum(u["weight"] for u in us), 6),
                             effective_length_m=round(sum(u["weight"] * u["raw_length"] for u in us), 9), note=g["note"]))
    for fname, head, rows in (("manifest.csv", MANIFEST_HEAD, manifest), ("manifest_units.csv", UNITS_HEAD, units)):
        with open(out / fname, "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=head)
            w.writeheader()
            w.writerows(rows)
    return manifest


def read_units(name, out=OUT):
    """Units (paths or rings) read back from the file: id, sign, winding weight, raw length, geometry arrays."""
    paths, rings = out / f"{name}_paths.csv", out / f"{name}_rings.csv"
    units = []
    if paths.exists():
        with open(paths) as fh:
            rows = list(csv.DictReader(fh))
        ids = []
        for r in rows:
            if r["path_id"] not in ids:
                ids.append(r["path_id"])
        for pid in ids:
            rr = [r for r in rows if r["path_id"] == pid]
            P = np.array([[float(r["x_m"]), float(r["y_m"]), float(r["z_m"])] for r in rr])
            units.append(dict(id=pid, kind="paths", P=P, sign=float(rr[0]["current_sign"]), weight=float(rr[0]["winding_weight"]),
                              raw_length=_path_length(P)))
        return units
    with open(rings) as fh:
        for r in csv.DictReader(fh):
            units.append(dict(id=r["ring_id"], kind="rings", radius=float(r["radius_m"]), z=float(r["z_m"]),
                              sign=float(r["current_sign"]), weight=float(r["winding_weight"]),
                              raw_length=_raw_length_ring(float(r["radius_m"]))))
    return units


def _num(v, kind=float):
    """Parse one CSV field; None when it is not a finite number of the kind asked for."""
    try:
        x = kind(v)
    except (TypeError, ValueError):
        return None
    return x if (kind is int or math.isfinite(x)) else None


def validate(name, out=OUT, length=LENGTH, tol=1e-6):
    """Problems found in one geometry's file (empty list = valid); never raises on bad content.

    GPT's round-8 checklist item 1, tightened after round 9: a non-numeric field is a reported problem, not an exception, and every unit
    (ring or path) must be physical on its own: positive radius, positive raw length, positive weight, no zero-length segment.
    A correct total length is not enough (a negative ring radius can be compensated by another unit's weight).
    """
    bad = []
    paths, rings = out / f"{name}_paths.csv", out / f"{name}_rings.csv"
    if not (paths.exists() or rings.exists()):
        return [f"{name}: file missing"]
    is_paths = paths.exists()
    f = paths if is_paths else rings
    try:
        with open(f) as fh:
            reader = csv.DictReader(fh)
            rows = list(reader)
            head = reader.fieldnames
    except (OSError, csv.Error, UnicodeDecodeError) as e:
        return [f"{name}: file cannot be read ({type(e).__name__})"]
    if head != (PATH_HEAD if is_paths else RING_HEAD):
        return [f"{name}: header {head}"]
    if not rows:
        return [f"{name}: no data rows"]
    if any(None in r or any(v is None for v in r.values()) for r in rows):
        return [f"{name}: a row has a missing or extra field"]
    idkey = "path_id" if is_paths else "ring_id"
    ints = ("vertex_index",) if is_paths else ()
    for line, r in enumerate(rows, start=2):
        for k, v in r.items():
            if k == idkey:
                if not v.strip():
                    bad.append(f"{name}: line {line}: empty {k}")
                continue
            x = _num(v, int if k in ints else float)
            if x is None:
                bad.append(f"{name}: line {line}: {k}={v!r} is not a finite {'integer' if k in ints else 'number'}")
            elif k in ("x_m", "y_m", "z_m", "radius_m") and abs(x) > 1.0:
                bad.append(f"{name}: line {line}: |{k}| > 1 m (units are metres)")
    if bad:
        return bad
    for line, r in enumerate(rows, start=2):
        if float(r["current_sign"]) not in (1.0, -1.0):
            bad.append(f"{name}: line {line}: current_sign must be +1 or -1")
        if not float(r["winding_weight"]) > 0:
            bad.append(f"{name}: line {line}: winding_weight must be positive")
        if not is_paths and not float(r["radius_m"]) > 0:
            bad.append(f"{name}: line {line}: ring radius must be positive")
    ids = [r[idkey] for r in rows]
    if is_paths:
        order = list(dict.fromkeys(ids))
        runs = [k for k, _ in itertools.groupby(ids)]
        if len(runs) != len(order):
            bad.append(f"{name}: rows of one path are not contiguous")
        for pid in order:
            rr = [r for r in rows if r["path_id"] == pid]
            if len({r["current_sign"] for r in rr}) != 1 or len({r["winding_weight"] for r in rr}) != 1:
                bad.append(f"{name}: path {pid}: current_sign and winding_weight must be the same at every vertex")
            if [int(r["vertex_index"]) for r in rr] != list(range(len(rr))):
                bad.append(f"{name}: path {pid}: vertex_index must run 0..n-1")
            P = np.array([[float(r["x_m"]), float(r["y_m"]), float(r["z_m"])] for r in rr])
            if len(P) < 4:
                bad.append(f"{name}: path {pid}: a closed path needs at least 4 rows (3 distinct vertices and the return)")
                continue
            if np.linalg.norm(P[-1] - P[0]) > 1e-9:
                bad.append(f"{name}: path {pid} is not closed")
            seg = np.linalg.norm(np.diff(P, axis=0), axis=1)
            if not np.all(seg > 0):
                bad.append(f"{name}: path {pid}: zero-length segment (repeated vertex)")
            if not _path_length(P) > 0:
                bad.append(f"{name}: path {pid}: raw length must be positive")
    elif len(set(ids)) != len(ids):
        bad.append(f"{name}: ring_id values are not distinct")
    if bad:
        return bad
    units = read_units(name, out)
    for u in units:
        if not u["raw_length"] > 0 or not u["weight"] * u["raw_length"] > 0:
            bad.append(f"{name}: unit {u['id']}: raw and effective length must each be positive")
    eff = sum(u["weight"] * u["raw_length"] for u in units)
    if abs(eff - length) > tol:
        bad.append(f"{name}: effective length {eff:.9f} m, expected {length} m")
    return bad


def load_field(name, out=OUT):
    """Field function B(P) in T per ampere, read back from the files (not from the generating code)."""
    units = read_units(name, out)
    if units[0]["kind"] == "paths":
        parts = [(u["sign"] * u["weight"], *polyline_ab(u["P"])) for u in units]
        return lambda Q: sum(c * field_chunked(Q, a, b) for c, a, b in parts)
    return lambda Q: sum(u["weight"] * loop_field(Q, u["radius"], u["z"], u["sign"]) for u in units)


def wire_length_from_files(name, out=OUT):
    """Effective wire length recomputed from the geometry file itself (sum of winding_weight x raw length)."""
    return sum(u["weight"] * u["raw_length"] for u in read_units(name, out))


def centre_field_per_metre_uT(name, out=OUT):
    B = load_field(name, out)(np.zeros((1, 3)))[0]
    return float(B[2]) / wire_length_from_files(name, out) * 1e6


if __name__ == "__main__":
    for m in write_all():
        print({k: m[k] for k in ("geometry", "n_units", "raw_length_m", "total_winding_weight", "effective_length_m")})
    for n in geometries():
        print(n, round(centre_field_per_metre_uT(n), 3), "uT/A per m", validate(n) or "valid")
