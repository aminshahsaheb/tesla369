"""Round-4 checks (evidence level C unless noted): star polygon, the current-frequency confound in the
2013 table, a small-coil picture of the 2013 device, and a stress test of the pre-registered gradient protocol.

Sources of the numbers (verify against the papers before citing):
  [RSI2013]  Table I (f, |Z|, I, B_theory, B_experiment): rows at 100, 800, 1500, 2450, 2500 Hz.
  [RMF2024]  Table II (I = 1.60, 1.25, 0.60 A; theory, simulation, experiment in mT).
  [GPT-R4]   GPT's round-4 star-polygon model {12/5}: 12 points at R = 4.975 cm, 150 deg apart, straight chords,
             result 180.039 uT/A per path (relayed; reproduced here from the closed form and by quadrature).

What the script does
  1. star polygon {12/5}: closed form, exact polyline, and a midpoint-rule convergence table;
  2. confound: in 2013 Table I the drive is close to a fixed voltage, so I falls as f rises. Frequency and current
     are perfectly rank-correlated and the five rows cannot separate "frequency effect" from "current effect".
     It also gives power-law exponents of B against I for all columns;
  3. small-coil picture: two coaxial 21-turn coils, r = 1.1 cm, wire 0.0953 mm (implied by 6.83 ohm), field at the
     centre against coil separation;
  4. protocol stress test: the pre-registered metric G_max = max |grad B|_F over a 5 cm cube centred on the
     geometry is evaluated at grid steps 5, 2.5, 1.25 and 0.625 mm and at shifted grid origins. If the cube contains
     wire the value is set by the grid, not by the physics. A wire-free sphere is the alternative;
  5. wire efficiency: centre field per metre of wire for a plain loop and for T(5,12);
  6. MLX90393 timing arithmetic from the conversion-time formula of the 2015 datasheet (rev 002, as surfaced by a
     web search; the rev-012 table that GPT quotes was NOT opened by Claude).

Outputs: data/round4_confound.csv, data/round4_star_polygon.csv, data/round4_small_coil.csv,
         data/round4_gmax_stress.csv
"""
import csv
import math

import numpy as np

from _paths import DATA, MU0
from rodin_biot_savart import A_TUBE, R_RING, polyline_field, torus_xyz, wire_length
from rsi2013_vs_rmf2024 import RMF, RSI

R_OUT = 9.95e-2 / 2          # m, outer radius of the 2024 torus (star-polygon vertices)
R_APERTURE = 2.9e-2 / 2      # m


# ---------------------------------------------------------------- 1. star polygon {n/step}
def star_points(R=R_OUT, n=12, step=5):
    ang = np.deg2rad(360.0 * step / n) * np.arange(n + 1)
    return np.column_stack([R * np.cos(ang), R * np.sin(ang), np.zeros(n + 1)])


def star_closed_form(R=R_OUT, n=12, step=5):
    """Bz at the centre per ampere (T/A): n identical chords at distance d from the centre."""
    half = math.pi * step / n                      # half the central angle of one chord
    d = R * math.cos(half)
    return n * MU0 / (4 * math.pi * d) * 2 * math.sin(half)


def star_chord_distance(R=R_OUT, n=12, step=5):
    return R * math.cos(math.pi * step / n)


def star_midpoint(nsub, R=R_OUT, n=12, step=5):
    """Midpoint-rule Biot-Savart at the origin, each chord cut into nsub pieces (T/A)."""
    pts = star_points(R, n, step)
    bz = 0.0
    for a, b in zip(pts[:-1], pts[1:]):
        t = (np.arange(nsub) + 0.5) / nsub
        mid = a + np.outer(t, b - a)
        dl = (b - a) / nsub
        rr = -mid
        cross = np.cross(dl, rr)
        bz += np.sum(cross[:, 2] / np.linalg.norm(rr, axis=1) ** 3)
    return MU0 / (4 * np.pi) * bz


def star_table():
    exact = polyline_field(star_points(), np.zeros(3))[2]
    rows = [dict(nsub="exact_polyline", Bz_uT_per_A=round(exact * 1e6, 3), rel_err_pct=0.0),
            dict(nsub="closed_form", Bz_uT_per_A=round(star_closed_form() * 1e6, 3),
                 rel_err_pct=round(100 * (star_closed_form() - exact) / exact, 6))]
    for k in (1, 2, 4, 8, 16, 32, 64, 128, 256):
        v = star_midpoint(k)
        rows.append(dict(nsub=k, Bz_uT_per_A=round(v * 1e6, 3), rel_err_pct=round(100 * (v - exact) / exact, 5)))
    return rows


# ---------------------------------------------------------------- 2. confound I vs f in 2013 Table I
def rank_corr(x, y):
    rx = np.argsort(np.argsort(x))
    ry = np.argsort(np.argsort(y))
    return float(np.corrcoef(rx, ry)[0, 1])


def confound_table():
    """Per-row quantities for 2013 Table I (rows at 100 ... 2500 Hz)."""
    rows = []
    for f, z, i, bt, be, emf in RSI:
        rows.append(dict(f_Hz=f, Z_ohm=z, I_A=i, V_drive=round(z * i, 3), Bth_over_I=round(bt / i, 4),
                         Bexp_over_I=round(be / i, 4)))
    return rows


def powerlaw_exponent(I, B):
    """Exponent n in B ~ I^n from the end points (0.60 A and 1.60 A) and from a log-log least squares fit."""
    I = np.asarray(I, float)
    B = np.asarray(B, float)
    ends = math.log(B[0] / B[-1]) / math.log(I[0] / I[-1])
    slope, _ = np.polyfit(np.log(I), np.log(B), 1)
    return float(ends), float(slope)


def exponents():
    out = []
    cols2024 = {"2024 theory": 1, "2024 simulation": 2, "2024 experiment": 3}
    I = [r[0] for r in RMF]
    for name, idx in cols2024.items():
        e, s = powerlaw_exponent(I, [r[idx] for r in RMF])
        out.append(dict(column=name, exponent_ends=round(e, 3), exponent_loglog_fit=round(s, 3)))
    I13 = [r[2] for r in RSI]
    for name, idx in (("2013 theory", 3), ("2013 experiment", 4)):
        e, s = powerlaw_exponent(I13, [r[idx] for r in RSI])
        out.append(dict(column=name, exponent_ends=round(e, 3), exponent_loglog_fit=round(s, 3)))
    return out


def two_models_2013():
    """Three descriptions of the five 2013 experiment values B(I, f), each with two free parameters:
       (a) B = k I + b                     (offset; depends on I only)
       (b) B = a I / sqrt(1 + (f/fc)^2)    (single-pole low-pass; depends on f)
       (c) B = a I^n                       (power law; depends on I only)
    Because the drive is close to a fixed voltage, I falls monotonically with f (rank correlation -1), so the five
    rows cannot say whether the data depend on I or on f. Residuals are in mT (rms over the five rows)."""
    f = np.array([r[0] for r in RSI], float)
    I = np.array([r[2] for r in RSI], float)
    B = np.array([r[4] for r in RSI], float)
    A = np.vstack([I, np.ones_like(I)]).T
    (k, c), *_ = np.linalg.lstsq(A, B, rcond=None)
    rms_off = float(np.sqrt(np.mean((B - A @ np.array([k, c])) ** 2)))
    best = None
    for fc in np.linspace(500, 20000, 4000):
        g = I / np.sqrt(1 + (f / fc) ** 2)
        a0 = float(g @ B / (g @ g))
        s_ = float(np.sqrt(np.mean((B - a0 * g) ** 2)))
        if best is None or s_ < best[0]:
            best = (s_, fc, a0)
    n, lna = np.polyfit(np.log(I), np.log(B), 1)
    rms_pow = float(np.sqrt(np.mean((B - np.exp(lna) * I ** n) ** 2)))
    return dict(
        rank_corr_I_f=round(rank_corr(I, f), 3),
        offset_k_mT_per_A=round(float(k), 3), offset_b_mT=round(float(c), 3), offset_rms_mT=round(rms_off, 4),
        lowpass_fc_Hz=round(float(best[1]), 0), lowpass_a_mT_per_A=round(float(best[2]), 3),
        lowpass_rms_mT=round(float(best[0]), 4),
        power_n=round(float(n), 3), power_a=round(float(np.exp(lna)), 3), power_rms_mT=round(rms_pow, 4),
        printed_resolution_mT=0.01,
    )


# ---------------------------------------------------------------- 3. small-coil picture of the 2013 device
def coil_axial_positions(n_turns, pitch, centre):
    return centre + (np.arange(n_turns) - (n_turns - 1) / 2) * pitch


def pair_field(r, zs):
    """Field at the origin of coaxial filament loops of radius r at axial positions zs (T/A)."""
    return float(np.sum(MU0 * r * r / (2 * (r * r + zs * zs) ** 1.5)))


def wire_diameter_from_resistance(R=6.83, length=None, rho=1.68e-8):
    if length is None:
        length = 42 * math.pi * 2.2e-2
    return 2 * math.sqrt(rho * length / (R * math.pi))


def small_coil_rows():
    r = 1.1e-2
    d_bare = wire_diameter_from_resistance()
    rows = []
    for label, pitch in (("bare 0.0953 mm", d_bare), ("enamelled 0.11 mm", 0.11e-3), ("AWG38 0.101 mm + film 0.115", 0.115e-3)):
        for s_mm in (0.0, 1.728, 2.0, 2.5, 3.0, 4.0, 6.0, 11.0):
            s = s_mm * 1e-3
            zs = np.concatenate([coil_axial_positions(21, pitch, -s / 2), coil_axial_positions(21, pitch, s / 2)])
            half_len = 21 * pitch / 2
            overlap = s < 21 * pitch
            rows.append(dict(wire=label, pitch_mm=round(pitch * 1e3, 4), centre_separation_mm=s_mm,
                             coils_overlap=int(overlap), B_over_I_mT_per_A=round(pair_field(r, zs) * 1e3, 4),
                             coil_length_mm=round(2 * half_len * 1e3, 3)))
    return rows


def two_ring_separation_for(target_mT=2.377, r=1.1e-2, n=21):
    """Separation s of two ideal 21-turn rings that gives the target centre field (formula of GPT round 4).
    Returns None if the target exceeds the coincident-rings maximum 42 mu0 /(2 r)."""
    if target_mT > MU0 * 2 * n / (2 * r) * 1e3:
        return None
    lo, hi = 0.0, 0.02
    f = lambda s: MU0 * n * r * r / (r * r + (s / 2) ** 2) ** 1.5 * 1e3 - target_mT
    for _ in range(100):
        mid = 0.5 * (lo + hi)
        if f(mid) > 0:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


# ---------------------------------------------------------------- 4. protocol stress test
def segments_field(P, a, b):
    """Exact Biot-Savart field (T/A) of straight segments a->b at points P (Np,3). Vectorised over points."""
    d = b - a
    L = np.linalg.norm(d, axis=1)
    u = d / L[:, None]
    ra = P[:, None, :] - a[None, :, :]
    rb = P[:, None, :] - b[None, :, :]
    z = np.einsum("psj,sj->ps", ra, u)
    cross = np.cross(u[None, :, :], ra)
    h2 = np.einsum("psj,psj->ps", cross, cross)
    na = np.linalg.norm(ra, axis=2)
    nb = np.linalg.norm(rb, axis=2)
    h2 = np.maximum(h2, 1e-20)
    fac = ((L[None, :] - z) / nb + z / na) / h2
    return MU0 / (4 * np.pi) * np.sum(cross * fac[:, :, None], axis=1)


def field_chunked(P, a, b, chunk=3000):
    out = np.empty_like(P)
    for i in range(0, len(P), chunk):
        out[i:i + chunk] = segments_field(P[i:i + chunk], a, b)
    return out


def grad_frobenius(P, field, h):
    """|dB_i/dx_j|_F per ampere at points P by central differences with step h; `field(P)` returns (Np,3)."""
    g2 = np.zeros(len(P))
    for j in range(3):
        e = np.zeros(3)
        e[j] = h
        dB = (field(P + e) - field(P - e)) / (2 * h)
        g2 += np.sum(dB * dB, axis=1)
    return np.sqrt(g2)


def polyline_ab(points):
    return points[:-1], points[1:]


AXIS_SERIES_LIMIT = 1e-3      # rho/R below which the near-axis series replaces the elliptic form


def loop_field_broadcast(rho, z, R):
    """(B_rho / rho, B_z) in T/A of circular loops of radius R at axial offset z; rho, z, R broadcast against each other.

    The textbook elliptic-integral form of B_rho subtracts two nearly equal numbers close to the axis and loses all precision there
    (round 10: at rho = 1e-11 m it was wrong by a factor of 590 and an optimiser climbed that noise). Below AXIS_SERIES_LIMIT the
    Taylor series about the axis is used (next term of relative order (rho/R)^4 = 1e-12 at the switch).
    """
    from scipy.special import ellipe, ellipk
    rho, z, R = np.broadcast_arrays(rho, z, R)
    near = rho < AXIS_SERIES_LIMIT * R
    rs = np.where(near, AXIS_SERIES_LIMIT * R, rho)                    # safe value where the series is used instead
    al2 = R * R + rs ** 2 + z ** 2 - 2 * R * rs
    be2 = R * R + rs ** 2 + z ** 2 + 2 * R * rs
    k2 = 1 - al2 / be2
    K, E = ellipk(k2), ellipe(k2)
    C = MU0 / np.pi
    bz = C / (2 * np.sqrt(be2)) * (K + (R * R - rs ** 2 - z ** 2) / al2 * E)
    q = C * z / (2 * rs * rs * np.sqrt(be2)) * (-K + (R * R + rs ** 2 + z ** 2) / al2 * E)
    d = R * R + z ** 2
    c = MU0 * R * R / 2
    b0 = c * d ** -1.5                                                 # on-axis field and its z derivatives
    b1 = -3 * c * z * d ** -2.5
    b2 = 3 * c * (4 * z ** 2 - R * R) * d ** -3.5
    b3 = 3 * c * z * (15 * R * R - 20 * z ** 2) * d ** -4.5
    q = np.where(near, -b1 / 2 + rho ** 2 * b3 / 16, q)
    bz = np.where(near, b0 - rho ** 2 * b2 / 4, bz)
    return q, bz


def loop_field(P, R, z0, sign=1.0):
    """Exact field (T/A) of a circular loop of radius R at height z0 (axis z), at points P (Np,3); stable on and near the axis."""
    x, y = P[:, 0], P[:, 1]
    q, bz = loop_field_broadcast(np.hypot(x, y), P[:, 2] - z0, R)
    return sign * np.column_stack([q * x, q * y, bz])


class LoopPair:
    """Two coaxial loops, separated by `gap`; sign2 = +1 (Helmholtz-like) or -1 (anti-Helmholtz)."""

    def __init__(self, R, gap, sign2):
        self.R, self.gap, self.sign2 = R, gap, sign2

    def field(self, P):
        return loop_field(P, self.R, +self.gap / 2) + loop_field(P, self.R, -self.gap / 2, self.sign2)


def cube_nodes(half, h, shift=0.0):
    k = int(round(half / h))
    g = (np.arange(-k, k + 1) * h + shift)
    X, Y, Z = np.meshgrid(g, g, g, indexing="ij")
    return np.column_stack([X.ravel(), Y.ravel(), Z.ravel()])


def sphere_nodes(radius, h):
    P = cube_nodes(radius, h)
    return P[np.linalg.norm(P, axis=1) <= radius + 1e-12]


def models():
    t = np.linspace(0, 2 * np.pi, 601)
    kn = torus_xyz(5 * t, 12 * t)
    sa, sb = polyline_ab(star_points())
    ka, kb = polyline_ab(kn)
    return {
        "Rodin A: smooth T(5,12), 1 path": lambda P: field_chunked(P, ka, kb),
        "Rodin B: chord star {12/5}, 1 path": lambda P: field_chunked(P, sa, sb),
        "Helmholtz R=3.2125 cm": LoopPair(3.2125e-2, 3.2125e-2, +1).field,
        "anti-Helmholtz R=3.2125 cm": LoopPair(3.2125e-2, 3.2125e-2 * math.sqrt(3), -1).field,
    }


def gmax_stress(cube_half=2.5e-2):
    """Cube test. The smooth knot is the expensive model (600 segments), so it only gets the two coarse grids."""
    hs_default = (5e-3, 2.5e-3, 1.25e-3)
    hs_knot = (5e-3, 2.5e-3)
    rows = []
    for name, fld in models().items():
        for h in (hs_knot if name.startswith("Rodin A") else hs_default):
            for shift, label in ((0.0, "0"), (h / 3, "h/3")):
                P = cube_nodes(cube_half, h, shift=shift)
                g = grad_frobenius(P, fld, h)
                rows.append(dict(model=name, region="5 cm cube", h_mm=h * 1e3, shift=label,
                                 Gmax_T_per_m_per_A=sig(float(g.max()))))
    return rows


def gmax_sphere(radius=1.0e-2, hs=(2.5e-3, 1.25e-3, 0.625e-3)):
    rows = []
    for name, fld in models().items():
        for h in hs:
            P = sphere_nodes(radius, h)
            g = grad_frobenius(P, fld, h)
            rows.append(dict(model=name, region="sphere r=1 cm", h_mm=h * 1e3, shift="0",
                             Gmax_T_per_m_per_A=sig(float(g.max()))))
    return rows


def wire_efficiency():
    """Centre field per metre of wire (uT/A per m)."""
    one_path = polyline_field(torus_xyz(5 * np.linspace(0, 2 * np.pi, 40001), 12 * np.linspace(0, 2 * np.pi, 40001)),
                              np.zeros(3))[2]
    L = wire_length(torus_xyz(5 * np.linspace(0, 2 * np.pi, 40001), 12 * np.linspace(0, 2 * np.pi, 40001)))
    out = {"T(5,12) smooth": one_path / L * 1e6}
    for name, r in (("plain loops r=3.2125 cm", R_RING), ("plain loops r=1.45 cm", R_APERTURE)):
        out[name] = MU0 / (4 * math.pi * r * r) * 1e6      # B/L = mu0 / (4 pi r^2)
    out["star {12/5} chords"] = star_closed_form() / (12 * 2 * math.sqrt(R_OUT ** 2 - star_chord_distance() ** 2)) * 1e6
    return out


# ---------------------------------------------------------------- 6. MLX90393 timing arithmetic (rev 002 formula)
# SUPERSEDED in round 5 by the official rev 012 formula and tables: see round5_checks.mlx_rev012(). Kept to show
# what the older revision said (its 0.776 ms cycle and 644 Hz Nyquist must not be quoted for the current part).
def mlx_tconvm_ms(osr, dig_filt):
    return (2 + 2 ** dig_filt) * 2 ** osr * 0.064


def mlx_timing():
    t_min = mlx_tconvm_ms(0, 0)
    t_max = mlx_tconvm_ms(3, 7)
    t_active = 0.008
    t_temp = 0.192
    cycle_xyz_min = t_active + 3 * t_min + t_temp          # ms, TCONV_BURSTWOC with m = 3 and the shortest settings
    return dict(tconvm_min_ms=round(t_min, 3), tconvm_max_ms=round(t_max, 2),
                cycle_xyz_min_ms=round(cycle_xyz_min, 3), max_xyz_rate_Hz=round(1000 / cycle_xyz_min, 0),
                nyquist_Hz=round(500 / cycle_xyz_min, 0))


def sig(x, n=3):
    """Round to n significant figures (gradients span four orders of magnitude)."""
    return float(f"{x:.{n}g}")


def write_csv(name, rows):
    path = DATA / name
    with open(path, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)


def main():
    print("== 1. star polygon {12/5}: R = 4.975 cm, chord distance d = R cos 75 deg ==")
    print(f"chord distance from centre: {star_chord_distance()*100:.4f} cm (aperture radius {R_APERTURE*100:.2f} cm)")
    st = star_table()
    for r in st:
        print("  ", r)
    one = star_closed_form()
    print(f"one path {one*1e6:.3f} uT/A, two co-directed paths {2*one*1e6:.3f}; "
          f"pairs for 2.377 mT/A: {2.377e-3/(2*one):.2f}, for 2.440: {2.440e-3/(2*one):.2f}; 21 pairs: {21*2*one*1e3:.3f} mT/A")
    smooth = polyline_field(torus_xyz(5 * np.linspace(0, 2 * np.pi, 40001), 12 * np.linspace(0, 2 * np.pi, 40001)),
                            np.zeros(3))[2]
    print(f"numerology check: star/smooth per path = {one/smooth:.4f}; (360.077/205.604) = {2*one*1e6/205.604:.4f} vs 21/12 = 1.75")
    write_csv("round4_star_polygon.csv", st)

    print("\n== 2. confound of I and f in 2013 Table I ==")
    ct = confound_table()
    for r in ct:
        print("  ", r)
    print("rank correlation I vs f:", rank_corr([r[2] for r in RSI], [r[0] for r in RSI]))
    print("power-law exponents of B against I:")
    ex = exponents()
    for r in ex:
        print("  ", r)
    m2 = two_models_2013()
    print("two descriptions of the 2013 experiment B/I:", m2)
    write_csv("round4_confound.csv", ct)

    print("\n== 3. small-coil picture (two 21-turn coaxial coils, r = 1.1 cm) ==")
    print(f"wire diameter implied by 6.83 ohm over 2.903 m copper at 20 C: {wire_diameter_from_resistance()*1e3:.4f} mm")
    s1, s2 = two_ring_separation_for(2.377), two_ring_separation_for(2.440)
    print(f"ideal rings: separation giving 2.377 mT/A = {s1*1e3:.3f} mm; giving 2.440 = "
          f"{'unreachable' if s2 is None else f'{s2*1e3:.3f} mm'} (coincident maximum {MU0*42/(2*1.1e-2)*1e3:.4f}); "
          f"100 Hz experiment row 2.581 exceeds it by {100*(2.5812/(MU0*42/(2*1.1e-2)*1e3)-1):.1f} %; Helmholtz spacing = 11.0 mm")
    sc = small_coil_rows()
    for r in sc:
        if r["wire"].startswith("enamelled") or r["centre_separation_mm"] in (0.0, 11.0):
            print("  ", r)
    write_csv("round4_small_coil.csv", sc)

    print("\n== 4. protocol stress test (G_max = max |grad B|_F per ampere, T/m/A) ==")
    gs = gmax_stress()
    for r in gs:
        print("  ", r)
    sp = gmax_sphere()
    for r in sp:
        print("  ", r)
    write_csv("round4_gmax_stress.csv", gs + sp)

    print("\n== 5. centre field per metre of wire (uT/A per m) ==")
    for k, v in wire_efficiency().items():
        print(f"  {k}: {v:.2f}")

    print("\n== 6. MLX90393 timing from the 2015 (rev 002) formula ==")
    print("  ", mlx_timing())


if __name__ == "__main__":
    main()
