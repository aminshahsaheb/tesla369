"""Order-of-magnitude coupling budget between a mT-level coil field and a cell.

Everything here is a back-of-envelope estimate (evidence level C: reproducible, but with
stated assumptions). The point is to rank candidate mechanisms, not to predict effects.

Operating points come from the 2013 RSI Table I (frequency, peak field, current), because it is the
only paper that links field, current and frequency for this coil. Whether the quoted field is peak
or RMS is not stated; peak is assumed (worst case for induction).

Outputs: data/biophysics_budget.csv
"""
import csv
import math

from _paths import AMU, DATA, KB, MUB, QE, T_BODY

KT = KB * T_BODY
OPERATING_POINTS = [  # f [Hz], B_exp [mT], I [A]
    (100, 4.13, 1.60),
    (800, 3.05, 1.25),
    (1500, 1.98, 0.89),
    (2450, 1.16, 0.60),
    (2500, 1.13, 0.59),
]
R_SERIES = 6.83  # ohm (2013 paper)


def faraday_E_peak(f, B_T, radius_m):
    """Peak induced E in a circular path of radius r perpendicular to a uniform sinusoidal B."""
    return 0.5 * radius_m * 2 * math.pi * f * B_T


def main():
    rows = []
    # --- 1. induced electric field and the potential across one cell -----------------
    for f, B_mT, I in OPERATING_POINTS:
        B = B_mT * 1e-3
        for r_cm, label in ((0.5, "tube radius ~5 mm"), (1.0, "r = 1 cm")):
            E = faraday_E_peak(f, B, r_cm * 1e-2)
            V_cell = E * 10e-6
            rows.append(dict(mechanism="Faraday induction", f_Hz=f, B_mT=B_mT,
                             detail=label, value=E, unit="V/m (peak)",
                             ratio_to_thermal=V_cell / (KT / QE)))
        rows.append(dict(mechanism="Joule heating in coil (I^2 R)", f_Hz=f, B_mT=B_mT,
                         detail=f"I={I} A, R={R_SERIES} ohm", value=I * I * R_SERIES, unit="W",
                         ratio_to_thermal=""))

    # --- 2. Lorentz force on an ion: cyclotron frequency vs collision rate -----------
    B = 4.13e-3
    m_na = 22.99 * AMU
    wc = QE * B / m_na
    rows.append(dict(mechanism="Lorentz (Na+ cyclotron)", f_Hz="", B_mT=4.13,
                     detail="omega_c; collision rate ~1e12 /s assumed", value=wc, unit="rad/s",
                     ratio_to_thermal=wc / 1e12))

    # --- 3. Zeeman energy ---------------------------------------------------------------
    rows.append(dict(mechanism="Zeeman energy mu_B B / kT", f_Hz="", B_mT=4.13,
                     detail="310 K", value=MUB * B / KT, unit="dimensionless",
                     ratio_to_thermal=MUB * B / KT))

    # --- 4. gradient force on a paramagnetic ion and on a magnetite nanoparticle ------
    thermal_force_1nm = KT / 1e-9
    thermal_force_10nm = KT / 10e-9
    for grad, tag in ((0.057, "toy-model gradient 0.057 T/m"), (0.4, "generous 0.4 T/m"), (4.0, "extreme 4 T/m")):
        F_gd = 7.9 * MUB * grad
        rows.append(dict(mechanism="Gradient force on Gd3+ (mu~7.9 mu_B)", f_Hz="", B_mT="",
                         detail=tag, value=F_gd, unit="N", ratio_to_thermal=F_gd / thermal_force_1nm))
    V = 4 / 3 * math.pi * (5e-9) ** 3
    m_mag = V * 4.8e5  # saturation magnetisation of magnetite ~4.8e5 A/m
    F_np = m_mag * 0.057
    rows.append(dict(mechanism="Gradient force on 10 nm magnetite particle", f_Hz="", B_mT="",
                     detail="m = %.2e J/T at saturation, grad 0.057 T/m" % m_mag, value=F_np,
                     unit="N", ratio_to_thermal=F_np / thermal_force_10nm))

    with open(DATA / "biophysics_budget.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    for r in rows:
        v = r["value"]
        rt = r["ratio_to_thermal"]
        print(f"{r['mechanism']:<46} f={str(r['f_Hz']):>5} B={str(r['B_mT']):>5} {r['detail']:<42} "
              f"{v:10.3e} {r['unit']:<14} ratio {('%.1e' % rt) if rt != '' else '-'}")

    # --- 5. a plausibility check on the reported coil resistance ------------------------
    print("\nwire-resistance sanity check for the 2013 coil (assumption-dependent)")
    n_loops, d_mean = 42, 2.2e-2
    length = n_loops * math.pi * d_mean
    rho = 1.68e-8
    area = rho * length / R_SERIES
    d_wire = math.sqrt(4 * area / math.pi)
    j = 1.6 / area
    print(f"  if the winding were 42 plain loops of 2.2 cm mean diameter: wire length {length:.2f} m;")
    print(f"  R = 6.83 ohm would need copper of d = {d_wire*1e3:.3f} mm, i.e. J = {j/1e6:.0f} A/mm^2 at 1.6 A")
    print("  (typical continuous ratings are a few A/mm^2) -> the stated turn count/diameter and R are not")
    print("  mutually consistent unless the wire is much longer or the resistance includes another element.")


if __name__ == "__main__":
    main()
