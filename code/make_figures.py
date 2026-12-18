"""Generate every figure in figures/ from the CSV files in data/ (run the other scripts first).

Design notes: English-only labels (Persian text shapes badly in matplotlib; the Persian docs embed
the same figures with Persian captions). Palette: first slots of a validated categorical palette,
light surface; direct labels everywhere because several fills are below 3:1 contrast on white.
"""
import math

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

from _paths import DATA, FIG
from mod9_structure import base_table, orbit
from rodin_biot_savart import polyline_field, station_polygon, torus_knot, torus_xyz

BLUE, ORANGE, AQUA, YELLOW = "#257de0", "#f47230", "#00b894", "#f2a600"
INK, INK2, GRID, AXIS = "#191919", "#666666", "#e7e7e7", "#c2c2c2"
GOOD, WARN, SERIOUS, CRIT = "#0aac23", "#fbb315", "#f18a59", "#dc3c3d"

plt.rcParams.update({
    "figure.facecolor": "white", "axes.facecolor": "white", "savefig.facecolor": "white",
    "font.family": "DejaVu Sans", "font.size": 10, "text.color": INK,
    "axes.edgecolor": AXIS, "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2,
    "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True,
    "grid.color": GRID, "grid.linewidth": 0.8, "axes.axisbelow": True,
    "axes.titlesize": 11, "axes.titleweight": "bold", "axes.titlelocation": "left",
})
SAVE = dict(dpi=170, bbox_inches="tight")


def fig01_mod9():
    fig, ax = plt.subplots(figsize=(6.2, 6.4))
    ax.set_aspect("equal"); ax.axis("off"); ax.grid(False)
    pos = {d: (math.cos(math.radians(90 - 40 * (d % 9))), math.sin(math.radians(90 - 40 * (d % 9)))) for d in range(1, 10)}
    cyc = orbit(2, 9) + [1]
    for a, b in zip(cyc[:-1], cyc[1:]):
        ax.add_patch(FancyArrowPatch(pos[a], pos[b], connectionstyle="arc3,rad=-0.12", arrowstyle="-|>",
                                     mutation_scale=16, lw=2, color=BLUE, shrinkA=17, shrinkB=17))
    ax.add_patch(FancyArrowPatch(pos[3], pos[6], connectionstyle="arc3,rad=0.15", arrowstyle="<|-|>",
                                 mutation_scale=16, lw=2, color=ORANGE, shrinkA=17, shrinkB=17))
    for d, (x, y) in pos.items():
        col = BLUE if d in (1, 2, 4, 5, 7, 8) else (ORANGE if d in (3, 6) else AQUA)
        ax.add_patch(plt.Circle((x, y), 0.105, color=col, zorder=3, lw=0))
        ax.text(x, y, str(d), ha="center", va="center", color="white", fontsize=14, fontweight="bold", zorder=4)
    # self-loop on 9: an open circle arc above the node, arrowhead at its end
    x9, y9 = pos[9]
    cx, cy, r = x9, y9 + 0.20, 0.085
    th = np.linspace(np.deg2rad(-65), np.deg2rad(245), 80)
    ax.plot(cx + r * np.cos(th), cy + r * np.sin(th), color=AQUA, lw=2, solid_capstyle="round")
    ax.annotate("", xy=(cx + r * np.cos(th[-1]), cy + r * np.sin(th[-1])),
                xytext=(cx + r * np.cos(th[-6]), cy + r * np.sin(th[-6])),
                arrowprops=dict(arrowstyle="-|>", color=AQUA, lw=2, mutation_scale=12))
    ax.text(0, 0.52, "\u00d72 mod 9", ha="center", fontsize=13, fontweight="bold")
    ax.text(0, -1.30, "Blue: orbit of 1 under \u00d72 in the unit group (Z/9Z)*, cyclic of order 6.\n"
                      "Orange: 3 \u2194 6  (3\u00d72 = 6,  6\u00d72 = 12 \u2261 3).   Teal: 9 \u2192 9  (9 \u2261 0 mod 9).\n"
                      "Digital root = residue mod 9.  The ideal {0,3,6} exists only because 9 = 3\u00b2.",
            ha="center", va="top", fontsize=9, color=INK2, linespacing=1.5)
    ax.set_xlim(-1.35, 1.35); ax.set_ylim(-1.75, 1.4)
    ax.set_title("The \"doubling circuit\" is arithmetic modulo 9", loc="center", pad=6)
    fig.savefig(FIG / "fig01_mod9_doubling_circuit.png", **SAVE); plt.close(fig)


def fig02_base_b():
    rows = base_table(range(3, 31))
    df = pd.DataFrame(rows)
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(8.2, 5.6), sharex=True)
    colors = [BLUE if b == 10 else AXIS for b in df.base]
    a1.bar(df.base, df.num_nonzero_nonunits, color=colors, width=0.7)
    a1.set_ylabel("non-zero non-units\nmodulo (base - 1)")
    a1.set_title("Which bases have a \"special trio\" like {3, 6, 9}?")
    a1.annotate("base 10: {3, 6}", (10, 2.1), xytext=(4.2, 7.6), color=BLUE, fontsize=10, fontweight="bold",
                arrowprops=dict(arrowstyle="-", color=BLUE))
    a1.annotate("base 12: none\n(modulus 11 is prime)", (12, 0.2), xytext=(12, 10.4), ha="center", color=INK2, fontsize=9,
                arrowprops=dict(arrowstyle="-", color=AXIS))
    d2 = df[df.order_of_2 != ""].copy()
    d2["o"] = d2.order_of_2.astype(float)
    a2.scatter(d2.base, d2.o, s=34, color=[BLUE if b == 10 else INK2 for b in d2.base], zorder=3)
    a2.annotate("base 10: order of 2 is 6", (10, 6.4), xytext=(4.0, 16), color=BLUE, fontsize=10, fontweight="bold",
                arrowprops=dict(arrowstyle="-", color=BLUE))
    a2.set_ylabel("multiplicative order of 2")
    a2.set_xlabel("number base b   (digital root = residue mod b - 1; even moduli omitted: 2 is not a unit)")
    a2.set_xticks(range(3, 31, 3))
    fig.tight_layout()
    fig.savefig(FIG / "fig02_base_dependence.png", **SAVE); plt.close(fig)


def fig03_power():
    t = np.linspace(0, 1, 1000)
    w = 2 * np.pi
    sys_ = [("single-phase", [0], BLUE), ("two-phase 90 deg", [0, 90], ORANGE),
            ("two-phase 180 deg", [0, 180], YELLOW), ("three-phase 120 deg", [0, 120, 240], AQUA)]
    fig, ax = plt.subplots(figsize=(7.8, 4.4))
    for name, ph, c in sys_:
        p = sum(np.sin(w * t - np.deg2rad(x)) ** 2 for x in ph)
        ax.plot(t, p, color=c, lw=2)
    # constants: label at the right edge, level with the line; oscillating ones: label at a peak
    ax.text(1.015, 1.5, "three-phase 120 deg\n(constant 1.5)", color=INK, va="center", fontsize=9.5)
    ax.text(1.015, 1.0, "two-phase 90 deg\n(constant 1.0)", color=INK, va="center", fontsize=9.5)
    ax.text(0.25, 2.07, "two-phase 180 deg: swings 0 to 2", color=INK, ha="center", fontsize=9.5)
    ax.text(0.25, 0.42, "single-phase\nswings 0 to 1", color=INK, ha="center", va="center", fontsize=9.5, linespacing=1.3)
    ax.set_xlim(0, 1); ax.set_ylim(-0.05, 2.3)
    ax.set_xlabel("time (one period)"); ax.set_ylabel("instantaneous power (per unit, resistive loads)")
    ax.set_title("Constant instantaneous power does not need three phases")
    fig.subplots_adjust(right=0.80)
    fig.savefig(FIG / "fig03_polyphase_power.png", **SAVE); plt.close(fig)


def fig04_rsi2013():
    d = pd.read_csv(DATA / "rsi2013_table1_derived.csv")
    f = np.linspace(80, 2600, 300)
    fit = -0.97 + 5.32 * np.exp(-3.75e-4 * f)
    fig, ax = plt.subplots(1, 3, figsize=(13.2, 4.0))
    a = ax[0]
    a.plot(f, fit, color=AXIS, lw=1.6, ls="--")
    a.plot(d.f_Hz, d.B_theory_mT, color=BLUE, lw=2, marker="o", ms=7)
    a.plot(d.f_Hz, d.B_exp_mT, color=ORANGE, lw=2, marker="o", ms=7)
    a.text(1500, 2.95, "theory (Biot-Savart\nfrom measured current)", color=BLUE, fontsize=9.5, fontweight="bold")
    a.text(1250, 0.55, "measured (gaussmeter)", color=ORANGE, fontsize=9.5, fontweight="bold")
    a.text(300, 4.35, "paper's exponential fit", color=INK2, fontsize=9)
    a.set_xlabel("frequency (Hz)"); a.set_ylabel("field at the sample (mT)")
    a.set_title("(a) Field falls with frequency"); a.set_ylim(0.5, 4.8)
    b = ax[1]
    b.plot(d.f_Hz, d.B_over_I_theory, color=BLUE, lw=2, marker="o", ms=7)
    b.plot(d.f_Hz, d.B_over_I_exp, color=ORANGE, lw=2, marker="o", ms=7)
    b.text(900, 2.50, "theory: constant 2.38 mT/A\n(linear model)", color=BLUE, fontsize=9.5, fontweight="bold")
    b.text(120, 1.90, "measured: falls with f", color=ORANGE, fontsize=9.5, fontweight="bold")
    b.set_ylim(1.7, 2.8); b.set_xlabel("frequency (Hz)"); b.set_ylabel("B / I  (mT per ampere)")
    b.set_title("(b) \"Non-linearity\" is a frequency effect")
    c = ax[2]
    c.scatter(d.f_Hz, d.V_drive_V, s=50, color=AQUA, zorder=3)
    c.axhline(11.0, color=AXIS, lw=1)
    c.set_ylim(0, 14); c.set_xlabel("frequency (Hz)"); c.set_ylabel("V = I x |Z|  (volts)")
    c.text(120, 12.2, "drive voltage constant within 0.8 %,\nso current falls as |Z| rises (R-L: L = 1.10 mH)",
           color=INK, fontsize=9)
    c.set_title("(c) Fixed voltage, rising impedance")
    fig.suptitle("2013 RSI paper, Table I: the data behind the three rows reused in 2024", x=0.01, ha="left",
                 fontsize=12, fontweight="bold", y=1.03)
    fig.tight_layout()
    fig.savefig(FIG / "fig04_rsi2013_table1.png", **SAVE); plt.close(fig)


def fig05_rmf_vs_rsi():
    from matplotlib.patches import Patch
    cur = ["1.60 A\n(100 Hz in 2013)", "1.25 A\n(800 Hz)", "0.60 A\n(2450 Hz)"]
    th13 = [3.80, 2.97, 1.42]; th24 = [3.90, 3.01, 1.30]; sim24 = [4.08, 3.00, 1.10]; ex = [4.13, 3.05, 1.16]
    curr = np.array([1.60, 1.25, 0.60])
    x = np.arange(3); w = 0.2
    series = [("2013 theory", th13, BLUE), ("2024 theory", th24, ORANGE), ("2024 simulation", sim24, AQUA),
              ("experiment (identical in 2013 and 2024)", ex, YELLOW)]
    fig, ax = plt.subplots(1, 2, figsize=(12.6, 4.6), gridspec_kw=dict(width_ratios=[1.25, 1]))
    a = ax[0]
    for k, (name, vals, col) in enumerate(series):
        xs = x + (k - 1.5) * w
        a.bar(xs, vals, width=w - 0.02, color=col)
        for xx, v in zip(xs, vals):
            a.text(xx, v + 0.06, f"{v:.2f}", ha="center", fontsize=8.5, color=INK)
    a.set_xticks(x); a.set_xticklabels(cur); a.set_ylabel("field at centre (mT)"); a.set_ylim(0, 4.8)
    a.set_title("(a) Experimental values coincide, theory does not")
    b = ax[1]
    ordr = np.argsort(curr)
    for name, vals, col in series:
        b.plot(curr[ordr], (np.array(vals) / curr)[ordr], marker="o", ms=7, lw=2, color=col)
    b.set_xlabel("current (A)"); b.set_ylabel("B / I (mT per ampere)"); b.set_ylim(1.7, 2.8)
    b.set_title("(b) A static model gives constant B/I")
    b.text(0.62, 2.62, "only the 2013 theory is constant;\nthe other three fall toward 0.6 A", color=INK2, fontsize=9)
    fig.suptitle("2024 RMF Table II compared with 2013 RSI Table I", x=0.01, ha="left", fontsize=12, fontweight="bold", y=1.02)
    fig.tight_layout()
    fig.legend([Patch(color=c) for _, _, c in series], [n for n, _, _ in series], loc="upper center",
               bbox_to_anchor=(0.5, 0.0), ncol=4, frameon=False, fontsize=9.5, handlelength=1.2, columnspacing=1.8)
    fig.savefig(FIG / "fig05_table2_2024_vs_table1_2013.png", **SAVE); plt.close(fig)


def fig06_toy_model():
    fig = plt.figure(figsize=(12.4, 5.0))
    ax = fig.add_subplot(1, 2, 1, projection="3d", computed_zorder=False)
    u = np.linspace(0, 2 * np.pi, 60); v = np.linspace(0, 2 * np.pi, 30)
    U, V = np.meshgrid(u, v)
    X, Y, Z = (torus_xyz(U, V)[..., i] * 100 for i in range(3))
    ax.plot_wireframe(X, Y, Z, color=GRID, lw=0.5, rstride=2, cstride=3)
    k = torus_knot(5, 12, 4000) * 100
    ax.plot(k[:, 0], k[:, 1], k[:, 2], color=BLUE, lw=0.9)
    ax.set_box_aspect((1, 1, 0.45)); ax.set_axis_off()
    ax.view_init(elev=52, azim=-50)
    ax.set_title("T(5,12): 5 turns around the axis,\n12 passes through the aperture", loc="left")
    b = fig.add_subplot(1, 2, 2)
    d = pd.read_csv(DATA / "biot_savart_toy_model.csv")
    names = ["T(1,5)", "T(1,12)", "T(1,60)", "T(5,12)", "T(12,5)"]
    vals = [float(d[d.geometry.str.startswith(n)].Bz_centre_uT_per_A.iloc[0]) for n in names]
    cols = [BLUE if n.startswith("T(1,") else (ORANGE if n == "T(5,12)" else AXIS) for n in names]
    b.bar(names, vals, color=cols, width=0.62)
    for i, v in enumerate(vals):
        b.text(i, v + 4, f"{v:.1f}", ha="center", fontsize=9.5)
    b.set_ylabel("centre field of one winding (\u00b5T per A)")
    b.set_title("Centre field is set by p (toroidal circuits), not by q")
    b.text(0.02, 0.95, "p = 1 for the three blue bars:\nq = 5, 12 and 60 give the same 17.99 \u00b5T/A", transform=b.transAxes,
           va="top", fontsize=9.5, color=INK2)
    b.set_ylim(0, 250)
    fig.savefig(FIG / "fig06_rodin_toy_model.png", **SAVE); plt.close(fig)


def fig07_budget():
    items = [
        ("Faraday: induced voltage across one cell\n(vs kT/q)", 2.4e-6, 3.5e-5),
        ("Zeeman energy (vs kT)", 8.9e-6, 8.9e-6),
        ("Lorentz: Na+ cyclotron rate\n(vs collision rate)", 1.7e-8, 1.7e-8),
        ("Gradient force on a 10 nm\nmagnetite particle (vs thermal)", 3.3e-8, 3.3e-8),
        ("Gradient force on a Gd3+ ion\n(vs thermal)", 9.8e-13, 6.8e-11),
    ]
    fig, ax = plt.subplots(figsize=(8.8, 4.6))
    for i, (name, lo, hi) in enumerate(items[::-1]):
        if lo != hi:
            ax.plot([lo, hi], [i, i], color=BLUE, lw=5, solid_capstyle="round")
        ax.plot([lo, hi], [i, i], color=BLUE, ls="none", marker="o", ms=9, mec="white", mew=1.5)
        lab = f"{lo:.1e}" if lo == hi else f"{lo:.1e} to {hi:.1e}"
        ax.text(max(hi, lo) * 3.0, i, lab, va="center", fontsize=9, color=INK)
    ax.set_yticks(range(len(items))); ax.set_yticklabels([n for n, _, _ in items[::-1]], fontsize=9)
    ax.set_ylim(-0.6, len(items) - 0.4)
    ax.set_xscale("log"); ax.set_xlim(1e-13, 1e3)
    ax.axvline(1, color=CRIT, lw=1.4)
    ax.text(1.6, 2.0, "1 = comparable\nwith thermal noise", color=INK, fontsize=9, va="center")
    ax.set_xlabel("estimated effect relative to its thermal reference (log scale)")
    ax.set_title("At 1-4 mT every direct coupling path is far below thermal noise")
    ax.grid(axis="y", visible=False)
    fig.tight_layout()
    fig.savefig(FIG / "fig07_coupling_budget.png", **SAVE); plt.close(fig)


def fig08_chain():
    fig, ax = plt.subplots(figsize=(13.0, 5.3))
    ax.set_xlim(0, 13); ax.set_ylim(0, 5.3); ax.axis("off"); ax.grid(False)
    boxes = [("A", "Number\nstructure", "Z/9Z,\ndigital root"), ("B", "Winding\ngeometry", "p, q, N,\nstations"),
             ("C", "Magnetic\nfield", "B(r), grad B"), ("D", "Stimulus at\nthe cell", "E, heat, force,\nspin"),
             ("E", "Biological\nendpoints", "viability, A-beta,\napoptosis")]
    xs = [0.2, 2.85, 5.5, 8.15, 10.8]
    for (k, t1, t2), x in zip(boxes, xs):
        ax.add_patch(FancyBboxPatch((x, 3.05), 2.0, 1.75, boxstyle="round,pad=0.02,rounding_size=0.12", fc="#f4f6f8", ec=AXIS))
        ax.add_patch(plt.Circle((x + 0.25, 4.55), 0.17, color=INK2, lw=0, zorder=3))
        ax.text(x + 0.25, 4.55, k, ha="center", va="center", color="white", fontsize=9, fontweight="bold", zorder=4)
        ax.text(x + 1.05, 4.15, t1, ha="center", va="center", fontsize=10.5, fontweight="bold", linespacing=1.15)
        ax.text(x + 1.0, 3.45, t2, ha="center", va="center", fontsize=8.8, color=INK2, linespacing=1.2)
    links = [(2.2, 2.85, "free design choices;\nno derivation from mod 9", "OPEN", SERIOUS, INK),
             (4.85, 5.5, "Biot-Savart /\nMaxwell", "SOLID", GOOD, "white"),
             (7.5, 8.15, "all direct paths\nfar below noise", "PARTIAL", WARN, INK),
             (10.15, 10.8, "mixed results, one\nnetwork, no replication", "WEAK", SERIOUS, INK)]
    for x0, x1, txt, st, col, tcol in links:
        ym = 3.9
        ax.add_patch(FancyArrowPatch((x0, ym), (x1, ym), arrowstyle="-|>", mutation_scale=14, lw=1.8, color=INK2))
        xm = (x0 + x1) / 2
        ax.plot([xm, xm], [ym - 0.08, 2.75], color=AXIS, lw=1.0, zorder=0)
        ax.add_patch(FancyBboxPatch((xm - 0.5, 2.4), 1.0, 0.36, boxstyle="round,pad=0.01,rounding_size=0.08", fc=col, ec="none"))
        ax.text(xm, 2.58, st, ha="center", va="center", fontsize=9, fontweight="bold", color=tcol)
        ax.text(xm, 2.2, txt, ha="center", va="top", fontsize=8.5, color=INK2)
    ax.add_patch(FancyBboxPatch((0.2, 0.15), 12.6, 0.95, boxstyle="round,pad=0.02,rounding_size=0.1", fc="white", ec=CRIT, lw=1.2))
    ax.add_patch(FancyBboxPatch((0.35, 0.45), 1.5, 0.36, boxstyle="round,pad=0.01,rounding_size=0.08", fc=CRIT, ec="none"))
    ax.text(1.1, 0.63, "NO MECHANISM", ha="center", va="center", fontsize=8.5, fontweight="bold", color="white")
    ax.text(2.1, 0.63, "Shortcut  A -> C:  \"the numbers 3-6-9 themselves change the physics\".  No pathway, no prediction, no test.",
            va="center", fontsize=9.5)
    ax.text(0.2, 5.25, "Evidence chain from number theory to biology: each arrow is a separate claim",
            fontsize=12, fontweight="bold", va="top")
    fig.savefig(FIG / "fig08_evidence_chain.png", **SAVE); plt.close(fig)


def fig09_rounding_offset():
    """Round 3: rounding cannot equalise B/I; the offset model has a negative intercept."""
    import round3_checks as r3
    from matplotlib.patches import Patch
    from rsi2013_vs_rmf2024 import RMF
    curr = np.array([r[0] for r in RMF])
    cols = [("2024 theory", ORANGE, 1, "theory"), ("2024 simulation", AQUA, 2, "simulation"),
            ("experiment", YELLOW, 3, "experiment")]
    fig, ax = plt.subplots(1, 2, figsize=(12.4, 4.8))
    a = ax[0]
    for label, col, idx, key in cols:
        bi = np.array([r[idx] / r[0] for r in RMF])
        lo = np.array([r3.ratio_interval(r[idx], r[0])[0] for r in RMF])
        hi = np.array([r3.ratio_interval(r[idx], r[0])[1] for r in RMF])
        a.errorbar(curr, bi, yerr=[bi - lo, hi - bi], fmt="o", ms=7, lw=2.2, capsize=5, color=col, mec="white", mew=1.2)
        k0 = r3.offset_fit(key)["through_origin_k"]
        a.hlines(k0, 0.5, 1.75, colors=col, linestyles=(0, (3, 3)), lw=1.3)
    a.set_xlim(0.5, 1.75); a.set_ylim(1.7, 2.8)
    a.set_xlabel("current (A)"); a.set_ylabel("B / I (mT per ampere)")
    a.set_title("(a) Bars: what rounding allows. Dashes: best constant")
    a.text(0.72, 1.95, "at 0.60 A no bar reaches its dashed line:\nrounding cannot explain the trend", fontsize=8.8, color=INK2)
    b = ax[1]
    xs = np.linspace(0, 1.8, 50)
    for k, (label, col, idx, key) in enumerate(cols):
        f = r3.offset_fit(key)
        yy = np.array([r[idx] for r in RMF])
        b.plot(xs, f["k_mT_per_A"] * xs + f["offset_mT"], color=col, lw=1.8)
        b.plot(curr, yy, "o", ms=7, color=col, mec="white", mew=1.2)
        b.text(0.98, 0.40 - 0.07 * k, f"{label}: b = {f['offset_mT']:+.2f} mT", transform=b.transAxes, ha="right",
               fontsize=9, color=INK2)
    b.axhline(0, color=INK2, lw=1.0)
    b.set_xlim(0, 1.8); b.set_ylim(-0.9, 5.0)
    b.set_xlabel("current (A)"); b.set_ylabel("field at centre (mT)")
    b.set_title("(b) B = kI + b fits 3 points with b < 0 at I = 0")
    fig.suptitle("2024 Table II: rounding and the offset model (round 3)", x=0.01, ha="left", fontsize=12, fontweight="bold", y=1.02)
    fig.tight_layout()
    fig.legend([Patch(color=c) for _, c, _, _ in cols], [n for n, _, _, _ in cols], loc="upper center",
               bbox_to_anchor=(0.5, 0.0), ncol=3, frameon=False, fontsize=9.5, handlelength=1.2, columnspacing=1.8)
    fig.savefig(FIG / "fig09_rounding_and_offset.png", **SAVE); plt.close(fig)


if __name__ == "__main__":
    for fn in (fig01_mod9, fig02_base_b, fig03_power, fig04_rsi2013, fig05_rmf_vs_rsi, fig06_toy_model, fig07_budget, fig08_chain, fig09_rounding_offset):
        fn(); print("ok", fn.__name__)
