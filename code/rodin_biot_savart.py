"""Toy Biot-Savart model of Rodin-type windings on a torus (evidence level T: toy model).

Purpose: separate what follows from geometry alone from what is only a number-game.

Geometry (2024 RMF paper): outer diameter 9.95 cm, aperture 2.9 cm
   R = (D_out + D_ap)/4 = 3.2125 cm   (ring radius, centre of the tube)
   a = (D_out - D_ap)/4 = 1.7625 cm   (tube radius)
Convention used here: torus knot T(p, q): the wire goes p times around the main axis
(toroidal) and q times around the tube cross-section (poloidal):  phi = p t, theta = q t.
   Rodin-Volk: "12 times around the cross-section, 5 times around the circumference" -> T(5,12).

Results that do NOT depend on guesses (checked below):
  * code validation: single circular loop reproduces mu0 I /(2R) to < 1e-5 relative error;
  * the field at the centre of the aperture is proportional to p (number of toroidal circuits)
    and independent of q (number of poloidal passes);
  * div B = 0 and curl B = 0 at the centre (a consistency test of the numerics).

What this model cannot tell: the real number of turns, wire gauge, or exact path of any
experimental coil (not published), and the frequency response.

Outputs: data/biot_savart_toy_model.csv, data/biot_savart_gradients.csv
"""
import csv

import numpy as np

from _paths import DATA, MU0

R_RING = 3.2125e-2
A_TUBE = 1.7625e-2


def polyline_field(points: np.ndarray, r: np.ndarray, current: float = 1.0) -> np.ndarray:
    """Exact field of a closed polyline carrying `current` at point r (Biot-Savart for straight segments)."""
    a = points[:-1]
    b = points[1:]
    d = b - a
    L = np.linalg.norm(d, axis=1)
    u = d / L[:, None]
    ra = r - a
    rb = r - b
    z = np.einsum("ij,ij->i", u, ra)
    cross = np.cross(u, ra)
    h2 = np.einsum("ij,ij->i", cross, cross)
    na = np.linalg.norm(ra, axis=1)
    nb = np.linalg.norm(rb, axis=1)
    ok = h2 > 1e-24
    fac = np.zeros_like(h2)
    fac[ok] = ((L[ok] - z[ok]) / nb[ok] + z[ok] / na[ok]) / h2[ok]
    return MU0 * current / (4 * np.pi) * np.sum(cross * fac[:, None], axis=0)


def torus_xyz(phi, theta, R=R_RING, a=A_TUBE):
    rho = R + a * np.cos(theta)
    return np.stack([rho * np.cos(phi), rho * np.sin(phi), a * np.sin(theta)], axis=-1)


def circle_loop(R, n=4000):
    t = np.linspace(0, 2 * np.pi, n + 1)
    return np.stack([R * np.cos(t), R * np.sin(t), np.zeros_like(t)], axis=-1)


def torus_knot(p, q, n=40000):
    t = np.linspace(0, 2 * np.pi, n + 1)
    return torus_xyz(p * t, q * t)


def station_polygon(n_stations=12, dphi_deg=30.0, dtheta_deg=150.0):
    """Closed polygon through stations phi_k = k*dphi, theta_k = k*dtheta (k = 0..n)."""
    k = np.arange(n_stations + 1)
    return torus_xyz(np.deg2rad(dphi_deg) * k, np.deg2rad(dtheta_deg) * k)


def wire_length(points):
    return float(np.sum(np.linalg.norm(np.diff(points, axis=0), axis=1)))


def gradient_tensor(points, r0=np.zeros(3), h=2e-4):
    """G[i,j] = dB_i/dx_j at r0 by central differences, per ampere (T/m)."""
    G = np.zeros((3, 3))
    for j in range(3):
        e = np.zeros(3)
        e[j] = h
        G[:, j] = (polyline_field(points, r0 + e) - polyline_field(points, r0 - e)) / (2 * h)
    return G


def main():
    # 1. validation against the analytic loop field
    Rloop = 3.2125e-2
    num = polyline_field(circle_loop(Rloop), np.zeros(3))[2]
    ana = MU0 / (2 * Rloop)
    print(f"validation: loop B_z numeric {num:.9e}  analytic {ana:.9e}  rel.err {abs(num-ana)/ana:.1e}")
    assert abs(num - ana) / ana < 1e-5

    # 2. geometries
    cases = {
        "station polygon (12 stations, 30 deg x 150 deg)  ~ T(1,5)": station_polygon(),
        "T(1,5)": torus_knot(1, 5),
        "T(1,12)": torus_knot(1, 12),
        "T(1,60)": torus_knot(1, 60, 120000),
        "T(5,12)  (Rodin-Volk convention)": torus_knot(5, 12),
        "T(12,5)": torus_knot(12, 5),
    }
    rows, grads = [], []
    for name, pts in cases.items():
        B = polyline_field(pts, np.zeros(3))
        G = gradient_tensor(pts)
        rows.append(
            dict(
                geometry=name,
                wire_length_cm=round(wire_length(pts) * 100, 2),
                Bz_centre_uT_per_A=round(B[2] * 1e6, 3),
                Bxy_centre_uT_per_A=round(float(np.hypot(B[0], B[1])) * 1e6, 3),
            )
        )
        grads.append(
            dict(
                geometry=name,
                dBx_dy_uT_per_mm=round(G[0, 1] * 1e3, 4),
                dBy_dx_uT_per_mm=round(G[1, 0] * 1e3, 4),
                dBx_dz_uT_per_mm=round(G[0, 2] * 1e3, 4),
                dBz_dx_uT_per_mm=round(G[2, 0] * 1e3, 4),
                max_abs_diag_uT_per_mm=round(float(np.max(np.abs(np.diag(G)))) * 1e3, 4),
                div_B=float(np.trace(G)),
                curl_B_norm=float(np.linalg.norm([G[2, 1] - G[1, 2], G[0, 2] - G[2, 0], G[1, 0] - G[0, 1]])),
            )
        )
        print(rows[-1])
    with open(DATA / "biot_savart_toy_model.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    with open(DATA / "biot_savart_gradients.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(grads[0].keys()))
        w.writeheader()
        w.writerows(grads)

    # 3. centre field vs p and q (the key structural result)
    print("\ncentre field per pass, B_z [uT/A]:")
    base = polyline_field(torus_knot(1, 12), np.zeros(3))[2] * 1e6
    for p, q in [(1, 5), (1, 12), (1, 60), (2, 12), (5, 12), (12, 5)]:
        bz = polyline_field(torus_knot(p, q), np.zeros(3))[2] * 1e6
        print(f"  T({p},{q}): {bz:8.3f}   ratio to T(1,12): {bz/base:6.3f}")

    # 4. how many passes would reproduce the 2013 'theory' slope (2.377 mT/A)?
    target = 2.377e-3
    for name in ("T(5,12)  (Rodin-Volk convention)", "T(1,5)"):
        bz = polyline_field(cases[name], np.zeros(3))[2]
        n = target / bz
        print(f"passes needed for {target*1e3:.3f} mT/A with {name}: {n:.1f} (wire {n*wire_length(cases[name]):.1f} m)")


if __name__ == "__main__":
    main()
