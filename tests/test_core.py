"""Consistency tests for the numerical claims in the dossier.

Run:  python3 -m unittest discover -s tests -v      (from the repository root)

These tests do not prove physics. They check that the code reproduces the arithmetic facts
and the data-consistency findings that the documents state, so a change in a script that
silently changes a published number fails here.
"""
import math
import sys
import unittest
from math import gcd
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "code"))

from mod9_structure import base_table, digital_root, digital_root_by_iteration, mult_order, orbit, units  # noqa: E402
from power_systems import SYSTEMS, power  # noqa: E402
from rodin_biot_savart import (MU0, circle_loop, polyline_field, torus_knot)  # noqa: E402
from rsi2013_vs_rmf2024 import R_MEAN, R_SERIES, RMF, RSI, N_TURNS  # noqa: E402
import round3_checks as r3  # noqa: E402


class TestModularStructure(unittest.TestCase):
    def test_digital_root_matches_iteration_in_many_bases(self):
        for base in range(3, 17):
            for n in range(1, 3000):
                self.assertEqual(digital_root(n, base), digital_root_by_iteration(n, base), (base, n))

    def test_digital_root_is_residue_mod_base_minus_one(self):
        for n in range(1, 2000):
            self.assertEqual(digital_root(n, 10) % 9, n % 9)

    def test_doubling_circuit(self):
        self.assertEqual(orbit(2, 9), [1, 2, 4, 8, 7, 5])

    def test_orders_in_unit_group_mod_9(self):
        self.assertEqual({a: mult_order(a, 9) for a in units(9)}, {1: 1, 2: 6, 4: 3, 5: 6, 7: 3, 8: 2})

    def test_three_six_swap_depends_only_on_multiplier_mod_3(self):
        for u in units(9):
            expected = 3 if u % 3 == 1 else 6
            self.assertEqual((3 * u) % 9, expected, u)

    def test_nine_is_always_a_fixed_point(self):
        for n in range(1, 500):
            self.assertEqual(digital_root(9 * n), 9)

    def test_special_trio_needs_composite_modulus(self):
        rows = {r["base"]: r for r in base_table(range(3, 31))}
        self.assertEqual(rows[10]["num_nonzero_nonunits"], 2)   # {3, 6}
        self.assertEqual(rows[12]["num_nonzero_nonunits"], 0)   # modulus 11 is prime
        self.assertEqual(rows[8]["num_nonzero_nonunits"], 0)    # modulus 7 is prime

    def test_base_rate_of_three_six_nine(self):
        hits = sum(1 for n in range(1, 90001) if digital_root(n) in (3, 6, 9))
        self.assertEqual(hits * 3, 90000)


class TestPolyphasePower(unittest.TestCase):
    @staticmethod
    def _span(phases):
        p = power(phases)
        return float(p.max() - p.min())

    def test_single_phase_pulsates(self):
        self.assertGreater(self._span([0]), 0.9)

    def test_two_phase_90_is_constant(self):
        self.assertLess(self._span([0, 90]), 1e-9)
        self.assertAlmostEqual(float(power([0, 90]).mean()), 1.0, places=6)

    def test_two_phase_180_pulsates(self):
        self.assertGreater(self._span([0, 180]), 1.9)

    def test_three_phase_is_constant(self):
        self.assertLess(self._span([0, 120, 240]), 1e-9)
        self.assertAlmostEqual(float(power([0, 120, 240]).mean()), 1.5, places=6)

    def test_systems_registry_is_consistent(self):
        self.assertEqual(len(SYSTEMS), 4)


class TestBiotSavart(unittest.TestCase):
    def test_circular_loop_centre_field(self):
        R = 3.2125e-2
        B = polyline_field(circle_loop(R), np.zeros(3))
        self.assertLess(abs(B[2] - MU0 / (2 * R)) / (MU0 / (2 * R)), 1e-5)
        self.assertLess(abs(B[0]) + abs(B[1]), 1e-9)

    def test_centre_field_depends_on_p_not_q(self):
        o = np.zeros(3)
        b = {k: polyline_field(torus_knot(*k, n=20000), o)[2] for k in [(1, 5), (1, 12), (1, 60), (5, 12), (12, 5)]}
        for k in [(1, 12), (1, 60)]:
            self.assertAlmostEqual(b[k] / b[(1, 5)], 1.0, places=3)
        self.assertAlmostEqual(b[(5, 12)] / b[(1, 5)], 5.0, places=3)
        self.assertAlmostEqual(b[(12, 5)] / b[(1, 5)], 12.0, places=3)

    def test_div_b_free_by_construction_of_closed_loop(self):
        # closed polyline: field must be finite and symmetric under z -> -z reflection of the loop plane
        R = 3.2125e-2
        up = polyline_field(circle_loop(R), np.array([0, 0, 1e-2]))[2]
        dn = polyline_field(circle_loop(R), np.array([0, 0, -1e-2]))[2]
        self.assertAlmostEqual(up / dn, 1.0, places=9)


class TestRsi2013Consistency(unittest.TestCase):
    def test_drive_voltage_constant_within_two_percent(self):
        v = [I * Z for (_, Z, I, _, _, _) in RSI]
        self.assertLess((max(v) - min(v)) / np.mean(v), 0.02)
        self.assertAlmostEqual(float(np.mean(v)), 11.0, delta=0.1)

    def test_inferred_inductance_is_constant_above_800_hz(self):
        L = []
        for f, Z, _, _, _, _ in RSI:
            if f >= 800:
                L.append(math.sqrt(Z ** 2 - R_SERIES ** 2) / (2 * math.pi * f))
        self.assertLess((max(L) - min(L)) / np.mean(L), 0.02)
        self.assertAlmostEqual(float(np.mean(L)) * 1e3, 1.10, delta=0.02)

    def test_theory_field_per_ampere_is_constant(self):
        ratio = [Bt / I for (_, _, I, Bt, _, _) in RSI]
        self.assertTrue(all(abs(r - 2.377) / 2.377 < 0.02 for r in ratio), ratio)

    def test_single_loop_formula_matches_theory_column(self):
        b_per_a = MU0 * N_TURNS / (2 * R_MEAN) * 1e3   # mT per A
        self.assertAlmostEqual(b_per_a, 2.399, places=2)
        mean_theory = np.mean([Bt / I for (_, _, I, Bt, _, _) in RSI])
        self.assertLess(abs(mean_theory - b_per_a) / b_per_a, 0.012)

    def test_measured_field_per_ampere_falls_with_frequency(self):
        be = [Be / I for (_, _, I, _, Be, _) in RSI]
        self.assertTrue(all(a > b for a, b in zip(be, be[1:])), be)
        self.assertAlmostEqual(be[0], 2.581, places=3)
        self.assertAlmostEqual(be[-1], 1.915, delta=0.001)

    def test_joule_heating_at_lowest_frequency(self):
        self.assertAlmostEqual(1.60 ** 2 * R_SERIES, 17.48, places=2)


class TestRmf2024Versus2013(unittest.TestCase):
    MATCH = {1.60: 100, 1.25: 800, 0.60: 2450}

    def test_experimental_column_equals_2013_at_all_three_rows(self):
        rsi = {f: (I, Bt, Be) for (f, _, I, Bt, Be, _) in RSI}
        for I, th, sim, ex in RMF:
            f = self.MATCH[I]
            self.assertEqual(rsi[f][0], I)
            self.assertEqual(rsi[f][2], ex)

    def test_theory_column_differs_from_2013_theory(self):
        rsi = {f: Bt for (f, _, _, Bt, _, _) in RSI}
        diffs = [round(100 * (th - rsi[self.MATCH[I]]) / rsi[self.MATCH[I]], 1) for I, th, _, _ in RMF]
        self.assertEqual(diffs, [2.6, 1.3, -8.5])

    def test_2024_theory_and_simulation_are_not_proportional_to_current(self):
        for idx in (1, 2):   # theory, simulation
            r = [row[idx] / row[0] for row in RMF]
            self.assertGreater((max(r) - min(r)) / np.mean(r), 0.05)


class TestRound3(unittest.TestCase):
    def test_rounding_cannot_make_table2_ratios_equal(self):
        for row in r3.rounding_table():
            self.assertEqual(row["rounding_can_equalise_1p60_vs_0p60"], 0)
            self.assertEqual(row["rounding_can_equalise_1p60_vs_1p25"], 0)

    def test_offset_model_reproduces_gpt_numbers_and_is_unphysical(self):
        expected = {"theory": (2.604, -0.258), "simulation": (2.973, -0.692), "experiment": (2.962, -0.626)}
        for name, (k, b) in expected.items():
            f = r3.offset_fit(name)
            self.assertAlmostEqual(f["k_mT_per_A"], k, places=3)
            self.assertAlmostEqual(f["offset_mT"], b, places=3)
            self.assertLess(f["offset_mT"], -0.2)          # a field of about -0.3 to -0.7 mT at zero current

    def test_simulation_attenuates_like_experiment_not_like_theory(self):
        att = r3.attenuation()
        self.assertAlmostEqual(att["simulation"][1], att["experiment"][1], delta=0.01)
        self.assertLess(abs(att["simulation"][2] - att["experiment"][2]), abs(att["theory"][2] - att["experiment"][2]))

    def test_simulation_matches_experiment_attenuation_in_row_2_but_not_row_3_within_rounding(self):
        iv = r3.attenuation_intervals()
        ov = lambda a, b: max(a[0], b[0]) <= min(a[1], b[1])
        self.assertTrue(ov(iv["simulation"][0], iv["experiment"][0]))
        self.assertFalse(ov(iv["simulation"][1], iv["experiment"][1]))
        self.assertFalse(ov(iv["theory"][0], iv["experiment"][0]))
        self.assertFalse(ov(iv["theory"][1], iv["experiment"][1]))

    def test_smooth_t512_one_path_value_and_convergence(self):
        b = r3.bz_knot(5, 12, n=40000)
        self.assertAlmostEqual(b, 89.956, delta=0.005)
        self.assertAlmostEqual(r3.bz_knot(5, 12, n=10000), b, delta=0.01)

    def test_round2_pair_value_is_the_kronspice_slope_over_twelve(self):
        d = r3.puzzle_205()
        self.assertAlmostEqual(d["round2_pair_times_12_mT_per_A"], 2.4672, places=4)
        for s in d["kronspice_readme_slopes_mT_per_A"]:
            self.assertAlmostEqual(s, 2.467, delta=0.001)

    def test_round2_pair_cannot_come_from_a_smooth_t512_by_changing_the_tube_radius(self):
        d = r3.puzzle_205()
        self.assertGreater(d["needed_per_path_uT_per_A"], d["thin_ring_limit_p5_uT_per_A"])
        for v in d["sensitivity_to_tube_radius"].values():
            self.assertLess(abs(v - 89.956) / 89.956, 0.03)

    def test_independent_instruments_rarely_print_identical_numbers_three_times(self):
        _, p_half = r3.coincidence_probability(0.005)
        _, p_two = r3.coincidence_probability(0.02)
        self.assertLess(p_half, 0.05)
        self.assertLess(p_two, 1e-3)
        self.assertGreater(p_half, p_two)

    def test_two_coil_placements_for_2013_description(self):
        g = r3.two_coil_geometry()
        self.assertAlmostEqual(g["coincident_mT_per_A"], 2.399, delta=0.002)
        self.assertAlmostEqual(g["helmholtz_spacing_mT_per_A"], 1.717, delta=0.003)

    def test_2013_experimental_ratio_is_low_pass_like_with_corner_near_2_5_khz(self):
        fcs = [fc for _, _, fc in r3.single_pole_corner()]
        self.assertTrue(all(2000 < fc < 3000 for fc in fcs))

    def test_wire_implied_by_6p83_ohm(self):
        w = r3.wire_check()
        self.assertAlmostEqual(w["length_m"], 2.903, places=3)
        self.assertAlmostEqual(w["diameter_mm"], 0.0953, places=4)


if __name__ == "__main__":
    unittest.main()
