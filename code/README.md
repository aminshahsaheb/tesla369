# code/

Plain Python (3.10+), dependencies: numpy, pandas, matplotlib. Run from anywhere; paths are resolved
relative to the repository root by `_paths.py`. Run the scripts as normal programs (not with
`python -I`, which hides the shared `_paths` module).

| Script | Layer | What it does | Writes |
|---|---|---|---|
| `mod9_structure.py` | A: numbers | digital root = residue mod (b-1); the x2 orbit; unit groups and element orders; table for bases 3-30 | `data/base_b_digital_root.csv` |
| `power_systems.py` | E1 | instantaneous power of 1-, 2- and 3-phase systems | `data/polyphase_power.csv` |
| `rsi2013_vs_rmf2024.py` | C: data | consistency checks on the 2013 Table I; comparison with the 2024 Table II | `data/rsi2013_table1_derived.csv`, `data/rmf2024_vs_rsi2013.csv` |
| `rodin_biot_savart.py` | B-C: geometry to field | exact Biot-Savart for polylines, torus knots T(p,q), station polygon, gradient tensor | `data/biot_savart_toy_model.csv`, `data/biot_savart_gradients.csv` |
| `round3_checks.py` | C: data (round 3) | rounding intervals, offset model, attenuation pattern, bookkeeping for 205.6 vs 179.9 uT/A, wire check, coincidence toy, two-coil placements, low-pass corner | `data/rmf2024_rounding_and_offset.csv` |
| `round4_checks.py` | C: data (round 4) | star polygon {12/5} with convergence table, current-frequency confound and exponents of the 2013 and 2024 columns, small-coil picture of the 2013 device, stress test of the gradient protocol (cube against wire-free sphere), wire efficiency, MLX90393 timing arithmetic | `data/round4_*.csv` |
| `round5_checks.py` | C: data (round 5) | current from impedance (constant-drive window), small-coil values at two pitches, sphere gradient metric with the maximum principle (surface maxima, lattice and polyline convergence), M2 surface against lattice, MLX90393 rev 012 timing, equal-wire bookkeeping | `data/round5_current_from_impedance.csv`, `data/round5_sphere_convergence.csv`, `data/round5_m2_surface_vs_interior.csv`, `data/round5_mlx90393_rev012.csv` |
| `round6_checks.py` | C: data (round 6) | exact constant-drive voltage window, equal-wire percentages, M1 robustness (finite-difference step, order, Sobol sampler), M2 multi-start search, M4 volume mean by two quadratures, H5 required source resistance and inductance and their fits, buildable compact bundle, reference points for hand-checking another implementation | `data/round6_m1_robustness.csv`, `data/round6_m2_methods.csv`, `data/round6_m4_volume_mean.csv`, `data/round6_h5_required_source_impedance.csv`, `data/round6_h5_source_fits.csv`, `data/round6_compact_bundle.csv`, `data/round6_reference_points.csv` |
| `round7_checks.py` | C: data (round 7) | M4 against the knot polyline (240 to 4800 segments), bounded passive series R-L-C fits to the 2013 ratios (H5), comparison of GPT's round-7 numbers with the repository | `data/round7_m4_polyline.csv`, `data/round7_h5_rlc_fits.csv`, `data/round7_gpt_comparison.csv` |
| `protocol_geometry.py` | protocol (rounds 7 and 8) | writes, reads back and validates the geometry files of the protocol draft (ideal independent loops, 10 m of wire each; `current_sign` and `winding_weight`; paths and rings; `manifest.csv` and `manifest_units.csv` with raw, weight and effective length; `validate()` recomputes the effective length from the file and never raises on bad content: non-numeric fields, negative ring radius, zero-length segments and so on are reported as problems) | `data/protocol/*.csv` |
| `round8_checks.py` | C: data and protocol (round 8) | same-envelope fit table, the multi-start rule of protocol v2.4 run once as a method test (3 seeds x 24 surface and 24 interior starts), GPT's independent R-L-C residuals and the ratios to the 100 Hz value | `data/round8_envelope_fit.csv`, `data/round8_multistart_method_test.csv`, `data/round8_h5_ratios_and_rlc_residuals.csv` |
| `protocol_params.py` | protocol (round 9) | the single source of every seed and optimiser setting of the protocol draft (multi-start seeds 202601 to 202603, Sobol seeds 202604 and 202605, Powell settings, lattice steps, acceptance limits); the scripts import it and a test compares it with both draft documents | imported by `round6_checks.py`, `round8_checks.py`, `round9_checks.py` |
| `round9_checks.py` | C: data and protocol (round 9) | the multi-start rule run on all four models (Rodin A included) with a record for every optimiser run, the M2 lattice as a diagnostic (eight shifts, three steps), M1 as written in the draft (20000 Fibonacci points, Powell, three steps) and the second method (order 4); writes the environment file | `data/round9_multistart_runs.csv`, `_sets.csv`, `_summary.csv`, `data/round9_m2_lattice_shifts.csv`, `_summary.csv`, `data/round9_m1_spec_methods.csv`, `data/environment.txt` (about 8 minutes) |
| `fastfield.py`, `segments_kernel.c` | protocol (round 10) | the weighted field of a geometry file (every path or ring times `current_sign` x `winding_weight`); Biot-Savart segment kernel in C, built with gcc into `code/_build/`, with a NumPy fallback | - |
| `protocol_run.py` | protocol (round 10) | reads the seven geometries from `data/protocol/`, computes M1 to M4 with their checks, applies the decision rule twice (registered, and with Ref-4b) and records hashes, environment and run id. A **rehearsal**: the protocol is not frozen (about 13 minutes) | `data/protocol_run/` |
| `round10_checks.py` | C: data and protocol (round 10) | GPT's values against the run; printed Eq. 6 of the 2024 paper (divergence, far slope, direction); two exploratory comparisons devised after the results (plain bundle at Rodin B's distance, axisymmetric ring twins) | `data/round10_*.csv` |
| `round11_checks.py` | C: data and protocol (round 11) | exploratory, outside the decision rule: M1 and M2 on balls of seven radii; what the current averaged about an axis bounds (axial field only); intervals of the decision ratios; the passes of a model turned apart instead of lying on one line. About 15 minutes on two cores; run with `OMP_NUM_THREADS=1` | `data/round11_*.csv` |
| `round12_checks.py` | C: data and protocol (round 12) | exploratory, outside the decision rule: the smallest distance between the copies of the round-11 spacing test; Rodin A as six whole turns in bundles of 0.5 mm wire that do not overlap, and GPT's 0.65 mm candidate, each against its own twin and the references; M1 again with finer segments (round 13). About twenty minutes on two cores; run with `OMP_NUM_THREADS=1` | `data/round12_*.csv` |
| `biophysics_estimates.py` | D: coupling | Faraday, Joule, cyclotron, Zeeman and gradient-force estimates at the 2013 operating points | `data/biophysics_budget.csv` |
| `make_figures.py` | - | the thirteen figures (English-only labels) | `figures/*.png` |

Conventions

* Evidence level of each script is stated in its docstring (M = mathematical fact, C = reproducible
  calculation with stated assumptions, T = toy model).
* Torus knot T(p, q): the wire makes p turns around the main axis and q turns around the tube cross-section.
* Numbers transcribed from papers are in the script headers and in `data/README.md`; check them against the
  publisher's PDF before citing.
* Do not copy code from third-party repositories into this one without checking its licence
  (the `kronspice` project mentioned in the rounds is GPL-3.0 or commercial).

Tests: `python3 -m unittest discover -s tests -v` from the repository root.
