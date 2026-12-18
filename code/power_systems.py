"""Instantaneous power of polyphase systems with resistive loads (per unit).

Corrects a common claim: "three phases is the minimum number of phases that gives
constant instantaneous power". A balanced two-phase system (90 deg apart) already
has constant instantaneous power. Three-phase won historically for conductor
economy and simple rotating fields, not because it is the minimum.

Output: data/polyphase_power.csv
"""
import csv

import numpy as np

from _paths import DATA

W = 2 * np.pi
t = np.linspace(0.0, 1.0, 100001)


def power(phases_deg):
    return sum(np.sin(W * t - np.deg2rad(p)) ** 2 for p in phases_deg)


SYSTEMS = {
    "single-phase": [0],
    "two-phase 90 deg (Tesla-style, 4-wire)": [0, 90],
    "two-phase 180 deg (not balanced)": [0, 180],
    "three-phase 120 deg": [0, 120, 240],
}


def main():
    rows = []
    for name, ph in SYSTEMS.items():
        p = power(ph)
        rows.append(
            dict(system=name, p_min=round(float(p.min()), 6), p_max=round(float(p.max()), 6),
                 p_mean=round(float(p.mean()), 6), constant=bool(np.ptp(p) < 1e-9))
        )
        print(rows[-1])
    with open(DATA / "polyphase_power.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)


if __name__ == "__main__":
    main()
