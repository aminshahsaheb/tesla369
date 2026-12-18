# 04 The Rodin coil: data and physics (layers B and C)

## 4.1 The two papers and what they contain

| | 2013 RSI paper | 2024 RMF paper |
|---|---|---|
| Reference | Pérez H., Córdova-Fraga T. et al., *Rev. Sci. Instrum.* 84, 094701, "Portable device for magnetic stimulation: assessment of survival and proliferation in human lymphocytes" | Ramírez-Galindo A. D. et al., *Rev. Mex. Fis.* 70, 030901, "Vortex magnetic induction: mathematical, geometric and experimental characterization", DOI 10.31349/RevMexFis.70.030901 |
| Device | two identical coils in series (21 turns each, mean diameter 2.2 cm), one drive signal, no phase shift | Rodin-type toroid in a dodecagon configuration, outer diameter 9.95 cm, aperture 2.9 cm, 12 of 36 proposed poles; winding pattern described as two coils in series |
| Field type | **oscillating**, not rotating | steady-state model; scanned with a triaxial MLX90393 sensor on an XYZ table, 0.5 cm steps |
| Reports | five operating points (100 to 2500 Hz): impedance, current, theoretical and measured field, emf | three rows (1.60, 1.25, 0.60 A): theory, simulation, experiment, at the centre of the geometry |
| Not reported | statistics for the biology (no n per group or p-values in the extraction); inconsistent text (5 vs 7 days) | turns, wire gauge, frequency or waveform, uncertainties; scan volume given inconsistently |

Also in the 2024 paper `[P]`: Eq. (7) is B = curl A, yet the text calls it "the magnetic field gradient"; the stated
biological rationale (gradient matters) is a hypothesis for which no gradient is measured; the "up to 60 %" advantage
over a Helmholtz coil cites a paper on *electric*-field disruption of amyloid aggregation (Saikia et al., 2019),
which is not a Rodin-versus-Helmholtz comparison; and the reference list (24 entries) does **not** include the 2013 RSI paper
(`[P*]`, checked 2026-12-17 by text extraction).

A companion paper, Ramírez-Galindo et al., *Research in Computing Science* 153(1), 2024, "Generation of Magnetic Gradients
for Biological Systems Stimulation", is **not about the Rodin coil**: it compares a single coil, a Helmholtz pair and a
figure-eight coil, with gradients of about 1, 0.0001 and 0.1 mT/m. (It was received in 2022 and appeared in the 2024 volume.)

## 4.2 The 2013 table is internally consistent `[C]`

![2013 Table I](../../figures/fig04_rsi2013_table1.png)

Computed by `code/rsi2013_vs_rmf2024.py`:

* drive voltage V = I x |Z| is 10.96 to 11.05 V across all five rows (0.8 % spread): a fixed-voltage source;
* with the reported series resistance 6.83 ohm, the inferred inductance is about 1.10 mH at 800 to 2500 Hz (1.02 mH at
  100 Hz, where rounding dominates);
* the theoretical field per ampere is constant, 2.36 to 2.41 mT/A (mean about 2.377), as a linear model requires; a single
  loop formula mu0 N / (2 r) with N = 42, r = 1.1 cm gives 2.399 mT/A, within 1 %;
* the *measured* field per ampere falls with frequency (2.581, 2.440, 2.225, 1.933, 1.915 mT/A). This is a frequency effect,
  not nonlinearity in current: the rows are at different frequencies. The paper's exponential fit reproduces the
  experimental column to within 0.08 mT.

## 4.3 The 2024 experimental column equals the 2013 one `[N]`

![2024 vs 2013](../../figures/fig05_table2_2024_vs_table1_2013.png)

Matching the 2024 rows to the 2013 rows by current (1.60, 1.25, 0.60 A correspond to 100, 800, 2450 Hz):

| | 2013 theory | 2024 theory | 2024 simulation | experiment 2013 | experiment 2024 |
|---|---|---|---|---|---|
| 1.60 A | 3.80 | 3.90 | 4.08 | 4.13 | 4.13 |
| 1.25 A | 2.97 | 3.01 | 3.00 | 3.05 | 3.05 |
| 0.60 A | 1.42 | 1.30 | 1.10 | 1.16 | 1.16 |

* **Experimental values are identical at table resolution in 3 of 3 rows.** The theory columns differ (+2.6 %, +1.3 %,
  -8.5 %). The simulation column has no 2013 counterpart.
* The 2024 paper gives no frequency and does not cite the 2013 paper. It reports a scanning triaxial magnetometer; the 2013
  paper describes its own measurement set-up (a gaussmeter, per the text extraction). Dimensions are quoted differently
  (2013: mean diameter 2.2 cm per coil; 2024: outer diameter 9.95 cm, aperture 2.9 cm), and both papers describe two coils in
  series. Whether the 2024 coil is the 2013 device is not stated.
* Most parsimonious explanation: the numbers were reused (or the same device was re-measured and reported identically).
  That explanation is **unproven**. Alternatives: same physical device and same operating points re-measured; coincidence
  (very unlikely at three rows to three significant digits); transcription from a shared internal data file.
  The right step is to ask the authors. This dossier alleges no intent.
* A residual anomaly remains: the 2024 theory (2.438, 2.408, 2.167 mT/A) and simulation (2.550, 2.400, 1.833 mT/A) are
  *not* constant per ampere, which a static linear model cannot produce. GPT's frequency explanation covers only the
  experimental column. Open (doc 08, R3.3).

## 4.4 Toy Biot-Savart model of a Rodin-type winding `[T]`

![Toy model](../../figures/fig06_rodin_toy_model.png)

Assumptions: R = (9.95 + 2.9)/4 = 3.2125 cm (ring radius), tube radius a = (9.95 - 2.9)/4 = 1.7625 cm; exact Biot-Savart
for straight segments (validated on a circular loop: relative error 2.1e-7); torus knot T(p, q) with p turns around the main
axis and q around the tube cross-section. Rodin-Volk's "12 around the cross-section, 5 around the circumference" is T(5, 12).

| Winding | wire per pass | centre field per ampere per pass |
|---|---|---|
| 12-station polygon (30 deg x 150 deg) | 44.9 cm | 21.4 uT |
| T(1,5), T(1,12), T(1,60) | 59.4, 134.6, 664.8 cm | **17.99 uT (identical)** |
| T(5,12) | 169.8 cm | 89.96 uT (= 5 x 17.99) |
| T(12,5) | 249.6 cm | 215.9 uT (= 12 x 17.99) |

Findings: the centre field depends on p only (the number of toroidal circuits), not on q or any numerology; an ideal toroid
has no field outside its winding (Ampere), so a mT field at the aperture centre means the effective winding has a net circuit
around the axis. To reach the measured 2.377 mT/A with T(5,12) takes about 26.4 passes (about 44.9 m of wire).

**Corrections after round 2.** My earlier N_eff of about 121 assumed the station-polygon (T(1,5)-type) convention and is superseded
by the T(5,12) convention that Rodin-Volk and GPT both use. GPT's independent model (205.6 uT/A per circuit pair) is about
14 % above 2 x 89.96 = 179.9 uT/A; its code was not reproduced here, so the difference is unresolved (wire diameter, fill
factor and bundle geometry are candidates).

## 4.5 Open physical questions

* Heating: with R = 6.83 ohm the Joule power at 1.60 A is 17.5 W (10.7 W at 1.25 A, 2.5 W at 0.60 A). Temperature control in the
  cell experiments is not documented in the extraction. This is a real confounder.
* Wire sanity check (assumption-dependent): 42 plain loops of 2.2 cm diameter is about 2.9 m of wire; reaching 6.83 ohm with
  that length needs copper of about 0.095 mm diameter (about 224 A per mm^2 at 1.6 A). Stated turns, diameter and R may be
  mutually inconsistent, or R includes leads and a driver. To be checked in the full text.
* A fair comparison (equal ampere-turns, equal wire length and resistance, same scan path) between Rodin, a plain toroid and a
  Helmholtz pair has not been published. Until it exists, "the geometry has an advantage" is untested.
