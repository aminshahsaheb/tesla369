"""Data-provenance and consistency analysis: 2013 RSI Table I vs 2024 RMF Table II.

Sources (numbers transcribed from the papers; verify against the PDFs before citing):
  [RSI2013] H. Perez, T. Cordova-Fraga, et al., "Portable device for magnetic stimulation:
            Assessment survival and proliferation in human lymphocytes",
            Rev. Sci. Instrum. 84 (2013) 094701, Table I.
            Reported coil: two identical coils in series, 21 turns each, mean diameter 2.2 cm,
            series resistance R = 6.83 ohm; one drive signal, no phase shift.
  [RMF2024] A. D. Ramirez-Galindo et al., "Vortex magnetic induction: Mathematical, geometric
            and experimental characterization", Rev. Mex. Fis. 70 (2024) 030901, Table II.
            No frequency is stated for Table II.

What the script does (evidence level C = independent, reproducible calculation):
  1. internal consistency of 2013 Table I: constant drive voltage V = I*|Z|, series R-L model,
     the paper's own exponential fit, the single-loop formula mu0*N/(2r);
  2. row-by-row comparison with 2024 Table II (experimental, theory, simulation);
  3. B/I ratios. In 2013 Table I frequency and current are perfectly confounded (V = I|Z| is about constant, so I falls
     as f rises), so a falling B/I cannot be assigned to frequency or to current from these five rows (round4_checks.py).

Outputs: data/rsi2013_table1_derived.csv, data/rmf2024_vs_rsi2013.csv
"""
import csv
import math

from _paths import DATA, MU0

# ---- [RSI2013] Table I ----------------------------------------------------------
RSI = [  # f [Hz], |Z| [ohm], I [A], B_theory [mT], B_experimental [mT], emf [V]
    (100, 6.86, 1.60, 3.80, 4.13, 0.20),
    (800, 8.78, 1.25, 2.97, 3.05, 0.85),
    (1500, 12.41, 0.89, 2.10, 1.98, 1.10),
    (2450, 18.26, 0.60, 1.42, 1.16, 1.14),
    (2500, 18.58, 0.59, 1.42, 1.13, 1.00),
]
R_SERIES = 6.83          # ohm, reported
N_TURNS = 2 * 21         # two coils in series, 21 turns each
R_MEAN = 2.2e-2 / 2      # m, "average diameter 2.2 cm"
FIT = lambda f: -0.97 + 5.32 * math.exp(-3.75e-4 * f)   # paper's fit of B_exp vs f [mT]

# ---- [RMF2024] Table II ---------------------------------------------------------
RMF = [  # I [A], theory, simulation, experiment [mT]
    (1.60, 3.90, 4.08, 4.13),
    (1.25, 3.01, 3.00, 3.05),
    (0.60, 1.30, 1.10, 1.16),
]


def main():
    rows = []
    for f, z, i, bt, be, emf in RSI:
        v_drive = i * z
        xl = math.sqrt(max(z * z - R_SERIES**2, 0.0))
        L_mH = xl / (2 * math.pi * f) * 1e3
        rows.append(
            dict(
                f_Hz=f, Z_ohm=z, I_A=i, B_theory_mT=bt, B_exp_mT=be, emf_V=emf,
                V_drive_V=round(v_drive, 3),
                L_inferred_mH=round(L_mH, 3),
                B_over_I_theory=round(bt / i, 3),
                B_over_I_exp=round(be / i, 3),
                exp_minus_theory_pct=round(100 * (be - bt) / bt, 1),
                fit_B_mT=round(FIT(f), 3),
                fit_residual_mT=round(be - FIT(f), 3),
                Joule_power_W=round(i * i * R_SERIES, 2),
            )
        )
    with open(DATA / "rsi2013_table1_derived.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    print("== 2013 Table I: internal consistency ==")
    for r in rows:
        print(r)
    vs = [r["V_drive_V"] for r in rows]
    Ls = [r["L_inferred_mH"] for r in rows]
    print(f"drive voltage V=I|Z|: min {min(vs):.2f}  max {max(vs):.2f}  spread {100*(max(vs)-min(vs))/min(vs):.1f}%")
    print(f"inferred series inductance: min {min(Ls):.3f} mH  max {max(Ls):.3f} mH (row at 100 Hz is least sensitive)")
    bi_t = [r["B_over_I_theory"] for r in rows]
    print(f"theory B/I: {bi_t}  mean {sum(bi_t)/len(bi_t):.3f} mT/A")
    loop = MU0 * N_TURNS / (2 * R_MEAN) * 1e3
    print(f"single-loop formula mu0*N/(2r), N={N_TURNS}, r={R_MEAN*100:.1f} cm -> {loop:.3f} mT/A "
          f"({100*(sum(bi_t)/len(bi_t)-loop)/loop:+.1f}% vs table mean)")

    # ---- Table II vs Table I ----------------------------------------------------
    print("\n== 2024 Table II vs 2013 Table I (matched by current) ==")
    cmp_rows = []
    for i, th, sim, ex in RMF:
        m = min(RSI, key=lambda r: abs(r[2] - i))
        match = abs(m[2] - i) < 1e-9
        cmp_rows.append(
            dict(
                I_A=i,
                matched_2013_f_Hz=m[0] if match else "",
                exp_2024_mT=ex, exp_2013_mT=m[4] if match else "",
                exp_identical=int(match and abs(m[4] - ex) < 1e-9),
                theory_2024_mT=th, theory_2013_mT=m[3] if match else "",
                theory_diff_pct=round(100 * (th - m[3]) / m[3], 1) if match else "",
                sim_2024_mT=sim,
                B_over_I_theory_2024=round(th / i, 3),
                B_over_I_sim_2024=round(sim / i, 3),
                B_over_I_exp_2024=round(ex / i, 3),
            )
        )
        print(cmp_rows[-1])
    with open(DATA / "rmf2024_vs_rsi2013.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(cmp_rows[0].keys()))
        w.writeheader()
        w.writerows(cmp_rows)

    print("\nObservations")
    print("* 2024 'experimental' = 2013 'experimental' in 3/3 matched rows (4.13, 3.05, 1.16 mT).")
    print("* 2024 'theory' differs from 2013 'theory' in 3/3 rows; 2024 'simulation' has no 2013 counterpart.")
    print("* 2013 theory B/I is constant (linear model); 2013 experiment B/I falls with frequency;")
    print("  2024 theory and simulation B/I are NOT constant, which a static linear model cannot explain.")


if __name__ == "__main__":
    main()
