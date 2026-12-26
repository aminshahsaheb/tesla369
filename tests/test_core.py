"""Consistency tests for the numerical claims in the dossier.

Run:  python3 -m unittest discover -s tests -v      (from the repository root)

These tests do not prove physics. They check that the code reproduces the arithmetic facts
and the data-consistency findings that the documents state, so a change in a script that
silently changes a published number fails here.
"""
import csv
import math
import re
import shutil
import subprocess
import sys
import unicodedata
import unittest
from unittest import mock
from math import gcd
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "code"))

from mod9_structure import base_table, digital_root, digital_root_by_iteration, mult_order, orbit, units  # noqa: E402
from power_systems import SYSTEMS, power  # noqa: E402
from rodin_biot_savart import (MU0, circle_loop, polyline_field, torus_knot)  # noqa: E402
from rsi2013_vs_rmf2024 import R_MEAN, R_SERIES, RMF, RSI, N_TURNS  # noqa: E402
import round3_checks as r3  # noqa: E402
import round4_checks as r4  # noqa: E402
import round5_checks as r5  # noqa: E402
import round6_checks as r6  # noqa: E402
import round7_checks as r7  # noqa: E402
import protocol_geometry as pg  # noqa: E402
import round8_checks as r8  # noqa: E402
import round9_checks as r9  # noqa: E402
import protocol_params as pp  # noqa: E402
from _paths import DATA, ROOT  # noqa: E402
import tempfile  # noqa: E402
import fastfield as ff  # noqa: E402
import protocol_run as prun  # noqa: E402
import round11_checks as r11  # noqa: E402
import round12_checks as r12  # noqa: E402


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


class TestRound4(unittest.TestCase):
    def test_star_polygon_closed_form_matches_exact_polyline(self):
        exact = polyline_field(r4.star_points(), np.zeros(3))[2]
        self.assertAlmostEqual(exact * 1e6, 180.039, places=3)
        self.assertAlmostEqual(r4.star_closed_form() * 1e6, exact * 1e6, places=6)
        self.assertAlmostEqual(r4.star_chord_distance() * 100, 1.2876, places=3)

    def test_star_midpoint_quadrature_converges_like_gpt_table(self):
        exact = r4.star_closed_form() * 1e6
        self.assertAlmostEqual(r4.star_midpoint(1) * 1e6, 695.616, places=2)
        self.assertAlmostEqual(r4.star_midpoint(8) * 1e6, 178.607, places=2)
        self.assertLess(abs(r4.star_midpoint(256) * 1e6 - exact) / exact, 1e-5)

    def test_star_is_not_the_smooth_knot_and_numerology_traps(self):
        smooth = polyline_field(torus_knot(5, 12), np.zeros(3))[2]
        ratio = r4.star_closed_form() / smooth
        self.assertAlmostEqual(ratio, 2.0014, places=3)            # a coincidence between unrelated geometries
        self.assertAlmostEqual(2 * r4.star_closed_form() * 1e6 / 205.604, 1.7513, places=3)   # near 21/12, not evidence

    def test_current_and_frequency_are_perfectly_confounded_in_2013(self):
        f = [r[0] for r in RSI]
        i = [r[2] for r in RSI]
        self.assertAlmostEqual(r4.rank_corr(i, f), -1.0, places=9)
        v = [r[1] * r[2] for r in RSI]
        self.assertLess((max(v) - min(v)) / np.mean(v), 0.01)       # fixed-voltage drive within 1 %

    def test_three_two_parameter_descriptions_fit_equally_well(self):
        m = r4.two_models_2013()
        self.assertAlmostEqual(m["offset_k_mT_per_A"], 2.961, places=3)
        self.assertAlmostEqual(m["offset_b_mT"], -0.63, places=2)
        for key in ("offset_rms_mT", "lowpass_rms_mT", "power_rms_mT"):
            self.assertLess(m[key], 0.03)                           # a few printed digits (0.01 mT) at most
        self.assertLess(abs(m["offset_rms_mT"] - m["lowpass_rms_mT"]), 0.005)

    def test_power_law_exponents_of_b_against_i(self):
        e = {r["column"]: r["exponent_ends"] for r in r4.exponents()}
        self.assertAlmostEqual(e["2024 theory"], 1.12, places=2)
        self.assertAlmostEqual(e["2024 simulation"], 1.336, places=3)
        self.assertAlmostEqual(e["2024 experiment"], 1.295, places=3)
        self.assertAlmostEqual(e["2013 theory"], 0.987, places=3)

    def test_100hz_experiment_row_exceeds_coincident_two_coil_bound(self):
        bound = MU0 * 42 / (2 * 1.1e-2) * 1e3                       # mT/A, all 42 turns in one plane
        self.assertAlmostEqual(bound, 2.399, places=3)
        self.assertGreater(RSI[0][4] / RSI[0][2], bound * 1.07)
        self.assertIsNone(r4.two_ring_separation_for(2.440))
        self.assertAlmostEqual(r4.two_ring_separation_for(2.377) * 1e3, 1.728, places=2)

    def test_finite_single_layer_coils_stay_below_ideal_rings(self):
        rows = [r for r in r4.small_coil_rows() if r["wire"].startswith("enamelled") and r["coils_overlap"] == 0]
        self.assertTrue(all(r["B_over_I_mT_per_A"] < 2.36 for r in rows))

    def test_loop_field_matches_polyline_and_helmholtz_centre(self):
        p = np.array([[0.004, 0.003, 0.006]])
        a = r4.loop_field(p, 3.2125e-2, 0.0)[0]
        b = polyline_field(circle_loop(3.2125e-2, 20000), p[0])
        self.assertLess(np.max(np.abs(a - b)) / np.max(np.abs(b)), 1e-6)
        h = r4.LoopPair(3.2125e-2, 3.2125e-2, +1).field(np.zeros((1, 3)))[0, 2]
        self.assertAlmostEqual(h, (4 / 5) ** 1.5 * MU0 / 3.2125e-2, places=12)

    def test_cube_metric_depends_on_grid_origin_when_wire_is_inside(self):
        fld = r4.models()["Rodin B: chord star {12/5}, 1 path"]
        h = 2.5e-3
        g0 = r4.grad_frobenius(r4.cube_nodes(2.5e-2, h), fld, h).max()
        g1 = r4.grad_frobenius(r4.cube_nodes(2.5e-2, h, shift=h / 3), fld, h).max()
        self.assertGreater(g0 / g1, 5.0)                            # same geometry, same h, origin shifted by h/3

    def test_sphere_metric_is_bounded_when_region_is_wire_free(self):
        # round 5 correction: bounded and stable to a few per cent for this model, but NOT shown to 1 % (see TestRound5)
        fld = r4.models()["Rodin B: chord star {12/5}, 1 path"]
        g = [r4.grad_frobenius(r4.sphere_nodes(1e-2, h), fld, h).max() for h in (1.25e-3, 0.625e-3)]
        self.assertLess(abs(g[0] - g[1]) / g[1], 0.05)

    def test_wire_efficiency_and_mlx_timing(self):
        w = r4.wire_efficiency()
        self.assertAlmostEqual(w["T(5,12) smooth"], 52.97, places=1)
        self.assertAlmostEqual(w["plain loops r=3.2125 cm"], 96.90, places=1)
        t = r4.mlx_timing()
        self.assertAlmostEqual(t["tconvm_min_ms"], 0.192, places=3)
        self.assertAlmostEqual(t["tconvm_max_ms"], 66.56, places=2)
        self.assertLess(t["nyquist_Hz"], 800)                       # XYZ+temperature cycle: Nyquist below 800 Hz


class TestRound5(unittest.TestCase):
    def test_one_constant_drive_reproduces_every_printed_2013_current(self):
        c = r5.current_from_impedance()
        self.assertTrue(all(r["printed_equals_rounded_11V"] == 1 for r in c["rows"]))     # I = 11.0 V / |Z|, rounded
        self.assertAlmostEqual(c["V_min"], 10.983, places=3)
        self.assertAlmostEqual(c["V_max"], 11.010, places=3)
        self.assertLess(c["V_max"] - c["V_min"], 0.03)                                    # window width about 0.25 %

    def test_ratio_of_experiment_to_theory_falls_with_frequency(self):
        r = [row["Bexp_over_Bth"] for row in r5.current_from_impedance()["rows"]]
        self.assertEqual(r, sorted(r, reverse=True))
        self.assertAlmostEqual(r[0], 1.087, places=3)
        self.assertAlmostEqual(r[-1], 0.796, places=3)

    def test_small_coil_value_depends_on_the_pitch(self):
        s = r5.small_coil_numbers()
        self.assertAlmostEqual(s["pitch 0.11 mm"]["B_over_I_mT_per_A"], 2.348, places=3)
        self.assertAlmostEqual(s["pitch 0.11 mm"]["min_separation_mm"], 2.31, places=2)
        self.assertAlmostEqual(s["pitch 0.0953 mm"]["B_over_I_mT_per_A"], 2.360, places=3)
        self.assertAlmostEqual(s["pitch 0.0953 mm"]["min_separation_mm"], 2.0, places=1)

    def test_gradient_maximum_in_a_wire_free_ball_is_on_its_surface(self):
        for name in ("Helmholtz R=3.2125 cm", "anti-Helmholtz R=3.2125 cm", "Rodin B: chord star {12/5}, 1 path"):
            fld = r4.models()[name]
            surf, _ = r5.surface_max_m1(fld, n_coarse=4000, n_refine=4)
            inner = r5.interior_max_m1(fld, h=1.25e-3, stencil=2e-5)       # same small stencil as the surface run
            self.assertLessEqual(inner, surf * 1.0005)                                     # subharmonic: boundary maximum

    def test_surface_maximum_values_for_the_cheap_models(self):
        f = r4.models()
        h, _ = r5.surface_max_m1(f["Helmholtz R=3.2125 cm"], n_coarse=4000, n_refine=4)
        a, _ = r5.surface_max_m1(f["anti-Helmholtz R=3.2125 cm"], n_coarse=4000, n_refine=4)
        b, _ = r5.surface_max_m1(f["Rodin B: chord star {12/5}, 1 path"], n_coarse=4000, n_refine=4)
        self.assertAlmostEqual(h, 1.258e-4, delta=0.01e-4)
        self.assertAlmostEqual(a, 9.663e-4, delta=0.02e-4)
        self.assertAlmostEqual(b, 0.0638, delta=0.0005)

    def test_knot_polyline_length_changes_the_surface_maximum_by_under_a_per_cent(self):
        m1 = r5.surface_max_m1(r5.knot_field(600), n_coarse=3000, n_refine=3)[0]
        m2 = r5.surface_max_m1(r5.knot_field(1200), n_coarse=3000, n_refine=3)[0]
        self.assertLess(abs(m1 - m2) / m2, 0.02)

    def test_equal_wire_bookkeeping(self):
        b = r5.reference_bookkeeping()
        self.assertAlmostEqual(b["R_ohm"], 0.878, places=3)
        self.assertAlmostEqual(b["loop_turns"], 49.54, places=2)
        self.assertAlmostEqual(b["knot_passes_in_10m"], 5.89, places=2)
        self.assertAlmostEqual(b["per_m_knot"], 52.97, places=1)
        self.assertLess(b["knot_fraction_of_ref1"], 0.9)          # smooth knot is below the 90 % M3 floor per metre of wire
        self.assertGreater(b["star_fraction_of_ref1"], 0.9)

    def test_mlx90393_rev012_reconstruction_matches_every_printed_cell(self):
        m = r5.mlx_rev012()
        for r in m["rows"]:
            self.assertAlmostEqual(r["TXYZ_fit_ms"], r["TXYZ_printed_ms"], delta=0.01)
        self.assertEqual(r5.mlx_tconvm_us(0, 0), 259)
        self.assertEqual(r5.mlx_tconvm_us(3, 7), 66627)
        self.assertAlmostEqual(m["nyquist_default_Hz"], 246.5)
        self.assertAlmostEqual(m["nyquist_hallconf0_Hz"], 358.45)
        self.assertGreater(m["raw_single_axis_rate_Hz"], 3800)


class TestRound6(unittest.TestCase):
    def test_exact_voltage_window(self):
        w = r6.v_window_exact()
        self.assertAlmostEqual(w["V_lo"], 10.98285, places=5)
        self.assertAlmostEqual(w["V_hi"], 11.0103, places=5)
        self.assertEqual(w["n_millivolt_steps"], 28)

    def test_equal_wire_percentages(self):
        p = r6.n36_percentages()
        self.assertAlmostEqual(p["knot_over_ref1"], 54.70, places=1)
        self.assertAlmostEqual(p["knot_over_ref2"], 76.44, places=1)          # 76.4, not 76.5
        self.assertAlmostEqual(p["star_over_ref1"], 161.1, places=1)
        self.assertAlmostEqual(p["star_over_ref2"], 225.1, places=1)
        self.assertAlmostEqual(p["knot_over_ref4"], 11.14, places=1)
        self.assertAlmostEqual(p["star_over_ref4"], 32.82, places=1)

    def test_m1_does_not_depend_on_stencil_or_order(self):
        f = r6.models()["Helmholtz R=3.2125 cm"]
        v = [r6.surface_max_independent(f, h, order=o, n_log2=11, n_refine=3) for o, h in ((2, 2e-5), (2, 5e-6), (4, 2e-5))]
        self.assertLess((max(v) - min(v)) / min(v), 0.005)
        self.assertAlmostEqual(v[0], 1.258e-4, delta=0.01e-4)

    def test_m2_search_finds_the_surface_for_chords(self):
        f = r6.models()["Rodin B: chord star {12/5}, 1 path"]
        best, rel_r = r6.m2_search(f, n_surface_start=4, n_ball_start=4)
        surf = float(r6.m2_values(r6.fib_sphere(4000, r6.R_BALL), f, 2e-5).max())
        self.assertAlmostEqual(rel_r, 1.0, places=2)
        self.assertGreaterEqual(best, 0.999 * surf)

    def test_m4_two_quadratures_agree(self):
        f = r6.models()["Rodin B: chord star {12/5}, 1 path"]
        g = r6.mean_abs_b_gauss(f, 12)
        q = r6.mean_abs_b_sobol(f, 14)
        self.assertLess(abs(g - q) / g, 0.005)
        self.assertAlmostEqual(g, 1.8241e-4, delta=0.002e-4)

    def test_h5_required_resistance_reproduces_gpt_table(self):
        rows = [r for r in r6.h5_tables() if r["assumption"].startswith("k = 1")]
        self.assertEqual([round(r["Rs_needed_ohm"], 3) for r in rows], [-0.551, -0.299, 1.287, 7.76, 8.873])

    def test_no_simple_passive_source_model_fits_the_ratio(self):
        fits = {r["model"]: r for r in r6.h5_fits()}
        self.assertGreater(fits["k, constant Ls (mH)"]["residual_over_rounding_halfwidth"], 10)
        self.assertGreater(fits["k, constant Rs"]["residual_over_rounding_halfwidth"], 10)
        self.assertIn("-", fits["k, constant Rs"]["params"].split()[1])        # the fitted Rs is negative: unphysical

    def test_compact_bundle_beats_both_rodin_models_per_metre(self):
        best, _ = r6.bundle_best()
        self.assertGreater(best["uT_per_A_per_m"], 380)
        self.assertLess(best["uT_per_A_per_m"], 475.6)                          # below the ideal planar benchmark
        self.assertGreaterEqual(best["half_height_mm"] * 2, 10)

    def test_reference_points_are_self_consistent(self):
        rows = r6.reference_points(nseg=600)
        self.assertEqual(len(rows), 16)
        h = [r for r in rows if r["model"].startswith("Helmholtz") and r["x_cm"] == 0.5][0]
        # Helmholtz centre field per ampere per turn is (4/5)^1.5 mu0 / R = 2.798e-5 T/A; 0.5 cm off-centre it moves by < 0.1 %
        self.assertAlmostEqual(h["Bz_T_per_A"] / 2.798e-5, 1.0, places=2)
        a = [r for r in rows if r["model"].startswith("anti-Helmholtz") and r["z_cm"] == 0.9][0]
        self.assertAlmostEqual(a["gradB_F_T_per_m_per_A"] / 9.416e-4, 1.0, places=2)


class TestRound7(unittest.TestCase):
    def test_m4_of_the_knot_depends_on_polyline_length_at_the_hundredth_percent(self):
        rows = r7.m4_polyline_rows(nsegs=(1200, 2400, 4800))
        v = {r["segments"]: r["M4_gauss_T_per_A"] for r in rows}
        self.assertAlmostEqual(v[2400], 8.99986e-5, delta=0.0002e-5)        # equals GPT's independent value
        self.assertLess(abs(v[1200] - v[4800]) / v[4800], 0.0005)           # 0.02 %: far inside the 0.5 % criterion

    def test_series_capacitor_does_not_rescue_h5(self):
        for r in r7.h5_rlc_fits(n_starts=20):
            self.assertGreater(r["residual_over_rounding_halfwidth"], 10)

    def test_ref4b_matches_gpt_independent_values(self):
        b, _ = r6.bundle_best()
        e, _ = r6.bundle_best(d=0.55e-3)
        self.assertAlmostEqual(b["uT_per_A_per_m"], 396.764, places=2)
        self.assertAlmostEqual(e["uT_per_A_per_m"], 388.176, places=2)
        self.assertAlmostEqual(b["turns"], 103.124, places=2)

    def test_protocol_files_have_exactly_ten_metres_of_wire(self):
        pg.write_all()
        for name in pg.geometries():
            self.assertAlmostEqual(pg.wire_length_from_files(name), 10.0, places=4)

    def test_protocol_files_reproduce_centre_field_per_metre(self):
        pg.write_all()
        want = {"rodin_a": 52.97, "rodin_b": 156.1, "ref1": 96.90, "ref2": 69.33, "ref4": 475.6, "ref4b": 396.76}
        for name, v in want.items():
            self.assertAlmostEqual(pg.centre_field_per_metre_uT(name) / v, 1.0, places=3, msg=name)
        self.assertAlmostEqual(pg.centre_field_per_metre_uT("ref3"), 0.0, places=6)   # opposed pair: no centre field

    def test_every_file_has_a_current_sign_and_a_weight(self):
        for name, g in pg.geometries().items():
            for r in g["rows"]:
                self.assertIn(r[-2], (-1, 1))
                self.assertGreater(r[-1], 0)


class TestRound8(unittest.TestCase):
    """GPT's round-8 checklist: winding_weight definition and validation, envelope table, multi-start rule, R-L-C reproduction."""

    @classmethod
    def setUpClass(cls):
        import tempfile
        cls.tmp = Path(tempfile.mkdtemp())
        pg.write_all(cls.tmp)

    @classmethod
    def tearDownClass(cls):
        import shutil
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def _copy(self, name):
        import shutil
        d = Path(self.tmp) / "bad"
        shutil.rmtree(d, ignore_errors=True)
        shutil.copytree(self.tmp, d)
        return d

    def test_every_geometry_file_validates(self):
        for name in pg.geometries():
            self.assertEqual(pg.validate(name, self.tmp), [], msg=name)

    def test_validation_catches_bad_weight_sign_header_and_open_path(self):
        d = self._copy("x")
        f = d / "ref1_rings.csv"
        f.write_text(f.read_text().replace("49.542394737", "-49.542394737"))
        self.assertTrue(any("positive" in m for m in pg.validate("ref1", d)))
        f.write_text(f.read_text().replace("-49.542394737", "49.542394737").replace("winding_weight", "weight"))
        self.assertTrue(any("header" in m for m in pg.validate("ref1", d)))
        g = d / "rodin_b_paths.csv"
        lines = g.read_text().splitlines()
        lines[-1] = lines[-1].replace("e-02", "e-03", 1)
        g.write_text("\n".join(lines) + "\n")
        self.assertTrue(any("not closed" in m for m in pg.validate("rodin_b", d)))
        h = d / "ref3_rings.csv"
        h.write_text(h.read_text().replace(",-1,", ",2,"))
        self.assertTrue(any("current_sign" in m for m in pg.validate("ref3", d)))

    def test_effective_length_is_recomputed_from_the_file_not_the_manifest(self):
        d = self._copy("y")
        f = d / "ref1_rings.csv"
        f.write_text(f.read_text().replace("49.542394737", "99.084789474"))
        self.assertAlmostEqual(pg.wire_length_from_files("ref1", d), 20.0, places=4)       # the manifest still says 10 m
        self.assertTrue(any("effective length" in m for m in pg.validate("ref1", d)))

    def test_manifests_record_raw_weight_and_effective_length(self):
        import csv
        with open(Path(self.tmp) / "manifest.csv") as fh:
            m = {r["geometry"]: r for r in csv.DictReader(fh)}
        self.assertAlmostEqual(float(m["rodin_a"]["raw_length_m"]), 1.698213, places=5)
        self.assertAlmostEqual(float(m["rodin_a"]["total_winding_weight"]), 5.888541, places=5)
        for r in m.values():
            self.assertAlmostEqual(float(r["effective_length_m"]), 10.0, places=6)

    def test_envelope_table_matches_gpt(self):
        fit = {r["geometry"]: r for r in r8.envelope_rows(self.tmp)}
        self.assertEqual(fit["ref3"]["fits_envelope"], "no")                    # rings at z = +-27.82 mm
        for n in ("ref1", "ref2", "ref4", "ref4b", "rodin_a", "rodin_b"):
            self.assertEqual(fit[n]["fits_envelope"], "yes", msg=n)
        self.assertAlmostEqual(fit["ref2"]["z_abs_max_mm"], 16.062, places=2)
        self.assertAlmostEqual(fit["rodin_b"]["wire_min_distance_from_centre_mm"], 12.876, places=2)

    def test_gpt_independent_rlc_fit_reproduces_and_h5_ratios(self):
        rows = r8.h5_rows()
        for r in rows:
            self.assertAlmostEqual(r["rlc_model_minus_data"], r["gpt_printed_residual"], delta=2e-5)
        self.assertEqual([round(r["q_over_q100"], 3) for r in rows], [1.0, 0.945, 0.868, 0.752, 0.732])
        self.assertEqual(rows[-1]["drop_vs_100Hz_pct"], 26.8)

    def test_multistart_rule_three_seeds_agree_on_a_test_model(self):
        r = r8.multistart_rows(models_to_run=["Helmholtz R=3.2125 cm"], n_start=4)[0]
        self.assertLess(r["surface_spread_pct"], 0.5)
        self.assertLess(r["interior_spread_pct"], 0.5)


class TestRound9(unittest.TestCase):
    """GPT's round-9 findings: validation of bad content, seeds in code equal seeds in the draft, dependencies, every optimiser run recorded."""

    @classmethod
    def setUpClass(cls):
        import tempfile
        cls.tmp = Path(tempfile.mkdtemp())
        pg.write_all(cls.tmp)

    @classmethod
    def tearDownClass(cls):
        import shutil
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def _copy(self):
        import shutil
        d = Path(self.tmp) / "bad"
        shutil.rmtree(d, ignore_errors=True)
        shutil.copytree(self.tmp, d)
        return d

    @staticmethod
    def _set(d, fname, row, col, value):
        import csv
        f = d / fname
        with open(f) as handle:
            rows = list(csv.reader(handle))
        rows[row][col] = value
        with open(f, "w", newline="") as handle:
            csv.writer(handle).writerows(rows)

    # ---- validation (GPT: ValueError on text, negative radius passed when another weight compensated)
    def test_non_numeric_content_is_a_reported_problem_not_an_exception(self):
        for col, val in ((5, "abc"), (1, "x"), (1, "1.5"), (2, "nan"), (4, "inf")):
            d = self._copy()
            self._set(d, "rodin_b_paths.csv", 1, col, val)
            problems = pg.validate("rodin_b", d)          # must not raise
            self.assertTrue(problems, msg=(col, val))

    def test_negative_ring_radius_is_rejected_even_when_total_length_is_compensated(self):
        d = self._copy()
        import csv
        with open(d / "ref2_rings.csv") as handle:
            rows = list(csv.reader(handle))
        r, w = float(rows[1][1]), float(rows[1][4])
        rows[1][1] = f"{-r:.9e}"
        rows[2][4] = f"{(10.0 - w * pg._raw_length_ring(-r)) / pg._raw_length_ring(r):.9f}"
        with open(d / "ref2_rings.csv", "w", newline="") as handle:
            csv.writer(handle).writerows(rows)
        eff = sum(u["weight"] * u["raw_length"] for u in pg.read_units("ref2", d))
        self.assertAlmostEqual(eff, 10.0, places=6)       # the total length alone would have passed
        self.assertTrue(any("radius must be positive" in m for m in pg.validate("ref2", d)))

    def test_repeated_vertex_and_short_or_empty_files_are_rejected(self):
        d = self._copy()
        import csv
        with open(d / "rodin_b_paths.csv") as fh:
            rows = list(csv.reader(fh))
        rows[2][2:5] = rows[1][2:5]
        with open(d / "rodin_b_paths.csv", "w", newline="") as fh:
            csv.writer(fh).writerows(rows)
        self.assertTrue(any("zero-length" in m for m in pg.validate("rodin_b", d)))
        (d / "ref1_rings.csv").write_text("ring_id,radius_m,z_m,current_sign,winding_weight\n")
        self.assertTrue(any("no data rows" in m for m in pg.validate("ref1", d)))
        (d / "ref3_rings.csv").write_text("ring_id,radius_m,z_m,current_sign,winding_weight\n1,3.2e-2\n")
        self.assertTrue(pg.validate("ref3", d))

    # ---- seeds and settings: the code runs what the draft says
    def test_function_defaults_are_the_protocol_seeds(self):
        import inspect
        self.assertEqual(inspect.signature(r6.sobol_sphere).parameters["seed"].default, 202604)
        self.assertEqual(inspect.signature(r6.surface_max_independent).parameters["seed"].default, 202604)
        self.assertEqual(inspect.signature(r6.mean_abs_b_sobol).parameters["seed"].default, 202605)
        self.assertEqual(pp.SEEDS_MULTISTART, (202601, 202602, 202603))
        self.assertIs(r8.SEEDS, pp.SEEDS_MULTISTART)
        self.assertEqual(r8.POWELL, pp.POWELL_M2)

    def test_second_method_of_m1_passes_the_protocol_seed_to_the_sampler(self):
        from unittest import mock
        seen = []
        real = r6.qmc.Sobol

        def spy(*a, **k):
            seen.append(k.get("seed"))
            return real(*a, **k)

        with mock.patch.object(r6.qmc, "Sobol", spy):
            r6.surface_max_independent(r4.models()["Helmholtz R=3.2125 cm"], 4e-5, order=4, n_log2=4, n_refine=1)
        self.assertEqual(seen, [202604])

    def test_the_draft_documents_state_the_seeds_the_code_uses(self):
        root = Path(__file__).resolve().parents[1]
        for lang in ("en", "fa"):
            text = (root / "docs" / lang / "09-protocol-draft.md").read_text()
            for seed in (*pp.SEEDS_MULTISTART, pp.SEED_M1_SOBOL, pp.SEED_M4_SOBOL):
                self.assertIn(str(seed), text, msg=(lang, seed))

    # ---- environment: every third-party package the code imports is in requirements.txt
    def test_requirements_list_every_imported_package(self):
        import re
        root = Path(__file__).resolve().parents[1]
        req = {re.split(r"[<>=!~ ]", line.strip())[0].lower() for line in (root / "requirements.txt").read_text().splitlines()
               if line.strip() and not line.startswith("#")}
        used = set()
        for f in list((root / "code").glob("*.py")) + list((root / "tests").glob("*.py")):
            for m in re.finditer(r"^\s*(?:from|import)\s+(numpy|scipy|pandas|matplotlib)\b", f.read_text(), re.M):
                used.add(m.group(1))
        self.assertTrue(used <= req, msg=f"imported but not in requirements.txt: {sorted(used - req)}")
        self.assertIn("scipy", req)
        pinned = (root / "requirements-pinned.txt").read_text()
        for pkg in ("numpy", "scipy", "pandas", "matplotlib"):
            self.assertRegex(pinned, rf"(?m)^{pkg}==\d")

    def test_environment_record_names_python_and_every_package(self):
        text = "\n".join(r9.environment_lines())
        for key in ("python ", "platform ", "numpy ", "scipy ", "pandas ", "matplotlib "):
            self.assertIn(key, text)

    # ---- the full multi-start rule (3 seeds x 24 surface + 24 interior) on the two cheap models, run records
    def test_full_multistart_rule_on_the_helmholtz_pair_with_run_records(self):
        mods = r4.models()
        pick = {k: mods[k] for k in ("Helmholtz R=3.2125 cm", "anti-Helmholtz R=3.2125 cm")}
        runs, sets, models = r9.multistart_records(mods=pick)
        self.assertEqual(len(runs), 2 * 3 * 48)
        self.assertEqual(len(sets), 2 * 3 * 2)
        for m in models:
            self.assertLessEqual(m["surface_spread_pct"], 0.5)
            self.assertLessEqual(m["interior_spread_pct"], 0.5)
            self.assertEqual(m["runs_not_success"], sum(not r["success"] for r in runs if r["model"] == m["model"]))
        self.assertTrue(all(m["rule_met"] for m in models))

    # ---- committed outputs of the round-9 run
    def _csv(self, name):
        import csv
        with open(DATA / name) as fh:
            return list(csv.DictReader(fh))

    def test_committed_multistart_records_cover_every_run_and_meet_the_rule(self):
        runs = self._csv("round9_multistart_runs.csv")
        self.assertEqual(len(runs), 4 * 3 * 48)
        summ = self._csv("round9_multistart_summary.csv")
        self.assertEqual(len(summ), 4)
        for m in summ:
            self.assertEqual(m["rule_met"], "True", msg=m["model"])
            self.assertEqual(int(m["runs_not_success"]), sum(r["success"] == "False" for r in runs if r["model"] == m["model"]))

    def test_committed_lattice_never_exceeds_the_multistart_value_and_its_shift_range_shrinks(self):
        ls = self._csv("round9_m2_lattice_summary.csv")
        self.assertTrue(all(r["lattice_does_not_exceed"] == "True" for r in ls))
        for name in {r["model"] for r in ls}:
            rr = sorted((r for r in ls if r["model"] == name), key=lambda r: -float(r["h_mm"]))
            rng = [float(r["shift_range_pct_of_max"]) for r in rr]
            self.assertEqual(rng, sorted(rng, reverse=True), msg=name)
        nodes = {float(r["h_mm"]): int(r["n_nodes"]) for r in ls if r["model"].startswith("Helmholtz")}
        for h, n in ((1.0, 4000), (0.5, 34000), (0.25, 268000)):
            self.assertLess(abs(nodes[h] - n) / n, 0.05, msg=h)

    def test_committed_m1_methods_agree_and_record_the_sobol_seed(self):
        for r in self._csv("round9_m1_spec_methods.csv"):
            self.assertEqual(r["within_limit"], "True", msg=r["model"])
            self.assertEqual(int(r["sobol_seed"]), 202604)


class TestRound10(unittest.TestCase):
    """GPT's round-10 report (weights and Ref-1 missing from the computed models) and the near-axis defect found while checking it."""

    def test_loop_field_is_accurate_on_and_near_the_axis(self):
        R, z0 = 0.032125, -0.0160625
        t = (np.arange(4000) + 0.5) * 2 * np.pi / 4000
        src = np.column_stack([R * np.cos(t), R * np.sin(t), np.full(len(t), z0)])
        dl = np.column_stack([-R * np.sin(t), R * np.cos(t), np.zeros(len(t))]) * (2 * np.pi / len(t))
        for rho in (0.0, 1e-11, 1e-9, 3.2e-5, 3.3e-5, 1e-3, 1e-2):
            P = np.array([[rho * np.cos(0.7), rho * np.sin(0.7), 0.004]])
            d = P[0] - src
            ref = 1e-7 * np.sum(np.cross(dl, d) / np.linalg.norm(d, axis=1)[:, None] ** 3, axis=0)
            got = r4.loop_field(P, R, z0)[0]
            np.testing.assert_allclose(got, ref, rtol=0, atol=1e-10 * np.linalg.norm(ref), err_msg=f"rho={rho}")

    def test_optimiser_cannot_climb_axis_noise(self):
        field = r4.models()["Helmholtz R=3.2125 cm"]
        pole = float(r4.grad_frobenius(np.array([[0.0, 0.0, 0.01]]), field, 5e-6)[0])
        found = r9.surface_max_fibonacci(field, 5e-6)
        self.assertAlmostEqual(found / pole, 1.0, places=6)

    def test_c_kernel_equals_numpy_kernel(self):
        if ff.KERNEL_NAME != "c":
            self.skipTest("no C compiler: the numpy kernel is in use")
        _, a, b = ff.load_model("rodin_a").segments[0]
        P = np.random.default_rng(1).uniform(-0.0057, 0.0057, (500, 3))
        np.testing.assert_allclose(ff.segments_sum(P, a, b), r4.field_chunked(P, a, b), rtol=1e-12, atol=1e-18)

    def test_models_carry_sign_and_weight_of_the_files(self):
        P = np.random.default_rng(2).uniform(-0.0057, 0.0057, (20, 3))
        w = pg.read_units("rodin_b")[0]["weight"]
        a, b = r4.polyline_ab(pg.read_units("rodin_b")[0]["P"])
        np.testing.assert_allclose(ff.load_model("rodin_b")(P), w * r4.field_chunked(P, a, b), rtol=1e-12, atol=1e-18)
        want = sum(u["sign"] * u["weight"] * r4.loop_field(P, u["radius"], u["z"]) for u in pg.read_units("ref3"))
        np.testing.assert_allclose(ff.load_model("ref3")(P), want, rtol=1e-12, atol=1e-18)
        self.assertLess(np.linalg.norm(ff.load_model("ref3")(np.zeros((1, 3)))), 1e-15)

    def test_model_loader_refuses_an_invalid_file(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "ref1_rings.csv").write_text("ring_id,radius_m,z_m,current_sign,winding_weight\n1,-0.03,0,1,5\n")
            with self.assertRaises(ValueError):
                ff.load_model("ref1", Path(d))

    def test_decision_rule_cases(self):
        def table(a, b):
            m = {r: {"M1": 1.0, "M2": 1.0, "M3": 1.0} for r in ("ref1", "ref2", "ref3")}
            m["ref3"]["M3"] = 0.0
            m["rodin_a"], m["rodin_b"] = (dict(zip(("M1", "M2", "M3"), v)) for v in (a, b))
            return m
        win, lose = (1.2, 1.2, 1.0), (0.5, 0.5, 0.5)
        self.assertEqual(prun.decide(table(win, win))["verdict"], "advantage")
        self.assertEqual(prun.decide(table(lose, lose))["verdict"], "no advantage")
        self.assertEqual(prun.decide(table(lose, win))["verdict"], "inconclusive")
        self.assertEqual(prun.decide(table(win, win), checks_failed=["x"])["verdict"], "inconclusive")
        split = prun.decide(table((0.5, 1.2, 1.0), (1.2, 0.5, 1.0)))       # the two readings of the sentence differ here
        self.assertEqual((split["verdict"], split["verdict_other_reading"]), ("inconclusive", "no advantage"))

    def test_protocol_numbers_match_the_draft(self):
        self.assertEqual(pp.M1_FIB_POINTS, 20000)
        self.assertEqual(pp.VALID_REFERENCES, ("ref1", "ref2", "ref3"))
        self.assertEqual((pp.GRADIENT_MARGIN, pp.M3_FLOOR), (1.10, 0.90))
        for doc in ("en", "fa"):
            text = (DATA.parent / "docs" / doc / "09-protocol-draft.md").read_text(encoding="utf-8")
            for needle in ("20000", "0.005", "202601", "1.10"):
                self.assertIn(needle, text)

    def test_committed_run_verdicts(self):
        import json
        rec = json.loads((DATA / "protocol_run" / "verdict.json").read_text(encoding="utf-8"))
        self.assertTrue(rec["status"].startswith("REHEARSAL, not frozen"))
        self.assertEqual(rec["registered"]["verdict"], "inconclusive")
        self.assertEqual(rec["sensitivity_with_ref4b"]["verdict"], "no advantage")
        self.assertEqual(rec["registered"]["checks_failed"], [])

    def test_committed_run_agrees_with_gpt_and_the_control_beats_rodin_b(self):
        import csv
        with open(DATA / "round10_gpt_comparison.csv") as fh:
            diffs = [abs(float(r["difference_pct"])) for r in csv.DictReader(fh) if r["difference_pct"]]
        self.assertEqual(len(diffs), 19)  # 5 geometries x 4 metrics, less the zero centre field of the opposed pair
        self.assertLess(max(diffs), 1e-3)
        with open(DATA / "round10_proximity_control.csv") as fh:
            ctl = next(csv.DictReader(fh))
        for key in ("M1", "M2", "M3"):
            self.assertLess(float(ctl[f"rodin_b_over_this_{key}"]), 1.0)

    def test_printed_eq6_is_not_divergence_free(self):
        import csv
        with open(DATA / "round10_eq6_divergence.csv") as fh:
            ratios = [float(r["abs_div_over_norm_jacobian"]) for r in csv.DictReader(fh)]
        self.assertEqual(len(ratios), 4)
        self.assertGreater(min(ratios), 0.3)

    def test_axisymmetric_twins(self):
        import csv
        with open(DATA / "round10_axisymmetric_twins.csv") as fh:
            rows = {r["model"]: r for r in csv.DictReader(fh)}
        for r in rows.values():
            self.assertLess(float(r["axis_field_max_rel_diff"]), 1e-3)
        # closed forms of the wire fraction, from the geometry files
        for name, expect in (("rodin_a", None), ("rodin_b", None)):
            unit = pg.read_units(name)[0]
            P = unit["P"]
            rho = np.hypot(P[:, 0], P[:, 1])
            if name == "rodin_a":
                R = (rho.max() + rho.min()) / 2
                expect = 5 * 2 * math.pi * R / np.linalg.norm(np.diff(P, axis=0), axis=1).sum()
            else:
                p = 4.975e-2 * math.cos(math.radians(75))
                expect = p * math.acosh(4.975e-2 / p) / math.sqrt(4.975e-2**2 - p**2)
            self.assertAlmostEqual(float(rows[name]["wire_fraction_needed_by_twin"]), expect, delta=2e-4)
        a, b = rows["rodin_a"], rows["rodin_b"]
        self.assertGreater(float(a["model_over_twin_M1"]), 1.10)
        self.assertLess(max(float(a["model_over_twin_M2"]), float(a["model_over_twin_M3"])), 0.9)
        self.assertLess(max(float(b[f"model_over_twin_{m}"]) for m in ("M1", "M2", "M3")), 0.9)

class TestRound11(unittest.TestCase):
    """GPT's round-11 report: three integrity faults in the run code, the radius of the sphere, and what the twin bounds."""

    def test_kernel_build_is_named_after_source_compiler_and_flags(self):
        cc = shutil.which("gcc") or shutil.which("cc")
        if cc is None:
            self.skipTest("no C compiler")
        key = ff._build_key(cc, b"source a")
        self.assertNotEqual(key, ff._build_key(cc, b"source b"))
        with mock.patch.object(ff, "CFLAGS", ff.CFLAGS + ["-DCHANGED"]):
            self.assertNotEqual(key, ff._build_key(cc, b"source a"))
        self.assertIn("library sha256", ff.KERNEL_BUILD)

    def test_git_status_is_asked_about_every_hashed_file(self):
        if not (ROOT / ".git").exists() or shutil.which("git") is None:
            self.skipTest("not a git checkout")
        listed = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard", "--", *prun.HASHED_PATTERNS],
                                cwd=ROOT, capture_output=True, text=True, check=True).stdout.split()
        self.assertEqual(sorted(listed), sorted(p.relative_to(ROOT).as_posix() for p in prun.hashed_files()))

    def test_run_record_is_refused_when_unfinished_or_altered(self):
        verdict, rows = prun.read_run_record()
        self.assertEqual(len(rows), 7)
        self.assertFalse(verdict["uncommitted_changes_in_inputs"])
        with tempfile.TemporaryDirectory() as d:
            copy = Path(d) / "run"
            shutil.copytree(prun.OUT, copy)
            prun.read_run_record(copy)
            with open(copy / "metrics.csv", "a") as fh:
                fh.write("\n")
            with self.assertRaisesRegex(ValueError, "metrics.csv"):
                prun.read_run_record(copy)
            (copy / "verdict.json").unlink()
            with self.assertRaisesRegex(ValueError, "did not finish"):
                prun.read_run_record(copy)

    def test_current_averaged_about_an_axis_bounds_the_axial_field_only(self):
        rows = {r["path"]: r for r in r11.on_axis_rows()}
        for r in rows.values():
            self.assertLessEqual(r["twin_wire_over_path_wire"], 1.0 + 1e-12, r["path"])
            self.assertLess(float(r["Bz_max_rel_diff_path_vs_twin"]), 1e-4, r["path"])
        single, rodin = rows["T(5,1) on the Rodin A torus"], rows["T(5,12) (Rodin A)"]
        self.assertAlmostEqual(float(single["path_Bz_centre_T_per_A"]) / float(rodin["path_Bz_centre_T_per_A"]), 1.0, places=4)
        self.assertLess(single["path_abs_B_over_equal_wire_twin"], 1.0)          # GPT's example is still below its own twin
        tilted = rows["circle R = 3.2125 cm tilted 60 degrees"]
        self.assertGreater(tilted["path_abs_B_over_equal_wire_twin"], 1.3)       # the full field is not bounded
        self.assertLess(float(rodin["path_Bacross_centre_T_per_A"]), 1e-12)      # rotational symmetry: axial only

    def test_committed_radius_sweep_and_intervals(self):
        _, record = prun.read_run_record()
        with open(DATA / "round11_radius_sweep.csv") as fh:
            sweep = {(float(r["radius_cm"]), r["model"]): r for r in csv.DictReader(fh)}
        for name in ("rodin_a", "rodin_b", "ref1", "ref2", "ref3", "ref4b"):
            for key, col in (("M1", "M1_T_per_m_per_A"), ("M2", "M2_T2_per_m_per_A2")):
                self.assertAlmostEqual(float(sweep[(1.0, name)][key]) / float(record[name][col]), 1.0, delta=1e-5, msg=(name, key))
        ratio = lambda r, a, b: float(sweep[(r, a)]["M1"]) / float(sweep[(r, b)]["M1"])
        self.assertAlmostEqual(ratio(0.5, "rodin_a", "twin_a"), 0.5943, places=3)
        self.assertGreater(ratio(1.0, "rodin_a", "twin_a"), 1.10)
        with open(DATA / "round11_ratio_intervals.csv") as fh:
            rows = list(csv.DictReader(fh))
        self.assertEqual(len(rows), 12)
        self.assertEqual({r["crosses_threshold"] for r in rows}, {"False"})
        with open(DATA / "round11_radius_ratios.csv") as fh:
            ratios = list(csv.DictReader(fh))
        self.assertEqual({r["verdict_registered"] for r in ratios}, {"inconclusive"})
        self.assertEqual({r["verdict_with_ref4b"] for r in ratios}, {"no advantage"})
        for r in ratios:                                                   # M3 does not depend on the radius and settles this
            self.assertLess(float(r["A_over_best_registered_M3"]), pp.M3_FLOOR)
            self.assertLess(float(r["B_over_best_with_ref4b_M3"]), pp.M3_FLOOR)
            self.assertLess(max(float(r[f"B_over_twin_{k}"]) for k in ("M1", "M2", "M3")), 0.9)

    def test_passes_turned_apart_keep_the_wire_and_the_centre_field(self):
        for name, spacing in (("rodin_a", 0.5e-3), ("rodin_a", r11.BUNDLE), ("rodin_b", None)):
            f, n, _ = r11.spread_model(name, spacing)
            wire = sum(abs(k) * np.linalg.norm(b - a, axis=1).sum() for k, a, b in f.segments)
            self.assertAlmostEqual(wire, 10.0, delta=1e-6, msg=(name, spacing))
            centre = np.linalg.norm(f(np.zeros((1, 3)))[0])
            self.assertAlmostEqual(centre / np.linalg.norm(ff.load_model(name)(np.zeros((1, 3)))[0]), 1.0, places=3)
        with open(DATA / "round11_pass_spacing.csv") as fh:
            rows = {(r["radius_cm"], r["model"], r["arrangement"]): r for r in csv.DictReader(fh)}
        a = lambda arrangement: float(rows[("1.0", "rodin_a", arrangement)]["over_twin_M1"])
        self.assertGreater(a("one line (the protocol model)"), 1.10)
        self.assertGreater(a("compact 3 x 2 bundle, 0.5 mm pitch"), 1.10)
        self.assertLess(a("0.5 mm apart at the closest radius"), 1.0)


class TestRound12(unittest.TestCase):
    """GPT's round-12 report: how close the copies of N54 come, and six whole turns that do not overlap."""

    def rows(self, name):
        with open(DATA / name) as fh:
            return list(csv.DictReader(fh))

    def test_nominal_half_millimetre_copies_come_closer_than_the_wire(self):
        gaps = {r["arrangement"]: float(r["smallest_gap_mm"]) for r in self.rows("round12_pass_gaps.csv")}
        self.assertAlmostEqual(gaps["0.5 mm apart at the closest radius"], 0.473, places=3)
        self.assertAlmostEqual(gaps["compact 3 x 2 bundle, 0.5 mm pitch"], 0.466, places=3)
        self.assertGreater(gaps["1.0 mm apart at the closest radius"], 0.5)

    def test_whole_turns_use_ten_metres_and_the_wires_only_touch(self):
        s, step, layer_pitch = r12.build(6, 1, None)
        R, a = r12.nominal_torus()
        curves = [r12.turn(s * R, tube, angle, r12.N_GAP)[:-1] for tube, angle in r12.placements(6, 1, s, step, layer_pitch)]
        self.assertAlmostEqual(r12.smallest_gap(curves), r12.D_WIRE, delta=2e-7)
        turns = [r12.turn(s * R, tube, angle, r12.N_SEG) for tube, angle in r12.placements(6, 1, s, step, layer_pitch)]
        self.assertAlmostEqual(sum(np.linalg.norm(np.diff(P, axis=0), axis=1).sum() for P in turns), 10.0, places=9)

    def test_layout_twin_has_the_same_wire_and_the_axial_field_bound(self):
        s, step, layer_pitch = r12.build(1, 6, None)
        twin = r12.layout_twin("twin", 1, 6, s, layer_pitch)
        self.assertAlmostEqual(float(np.sum(2 * math.pi * twin.radius * np.abs(twin.factor))), 10.0, places=9)
        model = r12.layout_model("model", 1, 6, s, step, layer_pitch)
        centre = np.zeros((1, 3))
        self.assertLess(np.linalg.norm(model(centre)), np.linalg.norm(twin(centre)))

    def test_no_layout_changes_a_verdict(self):
        rows = {r["layout"]: r for r in self.rows("round12_layouts.csv")}
        self.assertEqual(len(rows), 5)
        for r in rows.values():
            self.assertGreaterEqual(float(r["smallest_gap_mm"]), 0.5 - 1e-4)
            self.assertAlmostEqual(float(r["wire_m"]), 10.0, places=5)
            self.assertGreater(float(r["over_twin_M1"]), 1.0)
            self.assertLess(float(r["over_twin_M2"]), 1.0)
            self.assertLess(float(r["over_best_registered_M2"]), pp.GRADIENT_MARGIN)
            self.assertLess(float(r["over_best_registered_M3"]), pp.M3_FLOOR)
            self.assertEqual((r["verdict_registered"], r["verdict_with_ref4b"]), ("inconclusive", "no advantage"))
        flat, candidate = rows["flat ribbon, 6 x 1"], rows["GPT's candidate, 3 x 2 at 0.65 mm"]
        self.assertLess(float(flat["over_twin_M1"]), 1.10)
        self.assertAlmostEqual(float(candidate["over_twin_M1"]), 1.3074, places=4)
        self.assertLess(float(candidate["over_best_registered_M1"]), pp.GRADIENT_MARGIN)          # at 2400 segments only, see below
        self.assertGreater(float(rows["radial stack, 1 x 6"]["over_best_registered_M1"]), pp.GRADIENT_MARGIN)

    def test_finer_segments_raise_M1_and_only_the_candidate_crosses_the_margin(self):
        ladder = {}
        for r in self.rows("round12_convergence.csv"):
            ladder.setdefault(r["layout"], []).append(float(r["over_best_registered_M1"]))
        self.assertEqual(len(ladder), 5)
        for name, (a, b, c) in ladder.items():
            self.assertLess(a, b)
            self.assertLess(b, c)
            self.assertLess(c - b, 0.35 * (b - a))                                  # second order: about a quarter
            self.assertEqual(a < pp.GRADIENT_MARGIN <= c, name.startswith("GPT"), name)

    def test_summary_cites_only_rows_that_exist_in_the_ledger(self):
        for lang in ("en", "fa"):
            docs = DATA.parent / "docs" / lang
            ledger = set(re.findall(r"^\| ([A-Z]+\d+) \|", (docs / "07-evidence-ledger.md").read_text(encoding="utf-8"), re.M))
            summary = (docs / "10-summary.md").read_text(encoding="utf-8")
            lines = re.findall(r"^\d+\. .*\[([A-Z]\d+(?:, [A-Z]\d+)*)\]\s*$", summary, re.M)
            self.assertEqual(len(lines), 10, lang)
            for cited in lines:
                for row in cited.split(", "):
                    self.assertIn(row, ledger, (lang, row))


class TestPages(unittest.TestCase):
    """Faults found by the closing review (docs/en/11-closing.md, section 3), kept from coming back."""

    DOCS = ROOT / "docs"
    LRM = "\u200e"

    def persian_pages(self):
        return (sorted(self.DOCS.glob("fa/*.md")) + sorted(self.DOCS.glob("letters/*.fa.md"))
                + sorted(self.DOCS.glob("rounds/*claude-review.fa.md")) + [ROOT / "README.fa.md"])

    @staticmethod
    def blocks(text):
        """Paragraphs, list items, headings and table cells, each as one string (soft line breaks joined)."""
        out, current, fenced = [], [], False
        for line in text.split("\n") + [""]:
            stripped = line.strip()
            if stripped.startswith("```"):
                fenced = not fenced
                stripped = ""
            elif fenced:
                continue
            new = not stripped or stripped.startswith(("|", "#", ">", "<")) or re.match(r"([*-]|\d+\.)\s", stripped)
            if new and current:
                out.append(" ".join(current))
                current = []
            if stripped.startswith("|"):
                out.extend(stripped.strip("|").split("|"))
            elif stripped and not stripped.startswith("<"):
                current.append(re.sub(r"^(#+|>|[*-]|\d+\.)\s+", "", stripped))
        return out + ([" ".join(current)] if current else [])

    def test_persian_pages_use_latin_digits(self):
        for page in self.persian_pages():
            self.assertIsNone(re.search("[\u06f0-\u06f9]", page.read_text(encoding="utf-8")), page.name)

    def test_number_sequences_after_persian_text_read_left_to_right(self):
        """Without a mark, a right-to-left page shows 1-2-4 as 4-2-1."""
        for page in self.persian_pages():
            for block in self.blocks(page.read_text(encoding="utf-8")):
                block = re.sub(r"\]\([^)]*\)", "]", block)
                for m in re.finditer(r"\d+(?:[-\u2013\u00d7]\d+)+", block):
                    strong = [d for d in map(unicodedata.bidirectional, block[:m.start()]) if d in ("L", "R", "AL")]
                    self.assertNotEqual(strong[-1:], ["AL"], (page.name, block[max(0, m.start() - 30):m.end()]))

    def test_both_languages_carry_the_same_decimals(self):
        pairs = [(p, self.DOCS / "fa" / p.name) for p in sorted(self.DOCS.glob("en/*.md"))]
        pairs.append((ROOT / "README.md", ROOT / "README.fa.md"))
        for en, fa in pairs:
            found = [set(re.findall(r"\d+\.\d+", p.read_text(encoding="utf-8"))) for p in (en, fa)]
            self.assertEqual(found[0] ^ found[1], set(), en.name)

    def test_readmes_list_every_document(self):
        for lang, readme in (("en", "README.md"), ("fa", "README.fa.md")):
            text = (ROOT / readme).read_text(encoding="utf-8")
            for doc in sorted(self.DOCS.glob(lang + "/*.md")):
                if not doc.name.startswith("00-"):
                    self.assertIn(f"docs/{lang}/{doc.name}", text, readme)


if __name__ == "__main__":
    unittest.main()
