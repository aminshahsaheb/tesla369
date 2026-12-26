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
(`[P]`, checked in the publisher's typeset PDF in round 3; no pointer to an earlier device either). Further `[P]` facts: Table II gives no frequency, waveform or RMS/peak; the amplifier module runs from a 12 V supply; the MLX90393 range is quoted as "5-50 mT" with resolution "up to 0.161 uT" while Table II lists 1.16 to 4.13 mT; the scanned volume is "16 x 16 x 8 cm" in one place and "21 cm3" in another; the simulation is steady state; the cited biology used 1 to 2 mT and 50 to 75 Hz. Reference [12] (F. P. Perez 2008, radio-frequency exposure of human lymphocytes) is cited for "human lymphocytes"; it concerns another field type, and the 2013 vortex-field lymphocyte paper is absent (`[S]`, no error claimed).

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
* the *measured* field per ampere falls down the table (2.581, 2.440, 2.225, 1.933, 1.915 mT/A). **Correction (round 4):**
  rounds 2 and 3 called this "a frequency effect, not nonlinearity in current". That was not justified: the drive is a fixed
  voltage, so current falls as frequency rises (rank correlation -1.000) and the five rows cannot separate the two (N23).
  An offset in I (B = 2.961 I - 0.63 mT), a power law (B ~ I^1.30) and a low-pass in f (corner 2.7 kHz) all describe the
  column within a few printed digits (N24, fig10). The paper's own exponential fit in f reproduces the column to within
  0.08 mT, which is again a description, not a mechanism.

![Current and frequency are confounded](../../figures/fig10_confound_current_frequency.png)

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
  *not* constant per ampere, which a static linear model cannot produce. A frequency explanation cannot cover them (a
  steady-state model has no frequency). Exponents of B against I are 1.12 (theory) and 1.34 (simulation), against 1.30 for
  the experiment (N25). Open (doc 08, R5.3).
* **Round-3 checks** (`code/round3_checks.py`, fig09): (a) rounding of +-0.005 mT and +-0.005 A cannot equalise B/I across
  rows in any column (N12); (b) an offset model B = kI + b fits three points with b = -0.26, -0.69, -0.63 mT, one degree of
  freedom and no physical reading at zero current (N13); (c) relative to the 1.60 A row, the simulation column falls like
  the experiment column (0.941, 0.719 vs 0.945, 0.749) and not like the theory column (0.988, 0.889) (N14); (d) read as a
  first-order low-pass, the 2013 experiment column has corner frequencies 2.32 to 2.77 kHz (N22), one description among three (N24);
  (e) toy `[T]`: independent instruments with 0.5, 1, 2 % error would print identical numbers in 3 of 3 rows with probability
  about 1e-2, 1.5e-3, 2e-4 (N19); (f) the 2013 theory slope equals one 42-turn loop of radius 1.1 cm, while two coaxial
  21-turn coils at Helmholtz spacing (assumed) give 1.717 mT/A (N20).

![Rounding and offset](../../figures/fig09_rounding_and_offset.png)

* **Round-4 checks** (`code/round4_checks.py`, fig10 and fig11): (a) GPT's star polygon {12/5} is reproduced, 180.039 uT/A per
  path, but it is a planar skeleton, so it neither confirms nor refutes the kronspice number 205.6 (N26); (b) current and
  frequency are perfectly confounded in 2013 Table I (N23, N24, N25); (c) a small-coil picture (0.0953 mm wire, two
  coaxial 21-turn coils of radius 1.1 cm) gives 2.348 mT/A for touching coils at the 0.11 mm pitch (2.360 at the bare-wire
  pitch; corrected in round 5), while two experimental rows exceed the centre bound 2.399 (N27); (d) the pre-registered gradient metric over a 5 cm cube diverges as 1/h^2 because
  the cube contains wire (N31, fig11); (e) per metre of wire the smooth T(5,12) gives 53 uT/A against 97 for plain loops of
  the same radius (N33).

![Gradient-protocol stress test](../../figures/fig11_gmax_protocol_stress.png)

* **Round-5 checks** (`code/round5_checks.py`, fig12 and fig13): (a) one constant drive V between 10.983 and 11.010 V
  reproduces all five printed currents of the 2013 Table I, which agrees with the paper's own statement (relayed by GPT) that
  the current was calculated from the impedance; the controlled variable was therefore f, and B_exp / B_theory falls from
  1.087 to 0.796 over the table (N34, fig13); (b) in a wire-free ball the gradient metric has its maximum on the surface
  (maximum principle), so the round-4 lattice maxima under-read it and the "sphere converges" statement of round 4 was
  wrong; surface values are 0.0638 (chords), 0.00434 (smooth knot), 1.26e-4 (Helmholtz), 9.66e-4 T/m per A (N35, fig12);
  (c) equal wire (10 m of 0.5 mm copper) gives 49.54 plain turns or 5.89 knot passes, and the draft field floor M3 is already
  failed by the smooth knot per metre of wire (N36); (d) the MLX90393 numbers of round 4 were replaced by the official rev 012
  tables (N28).

![Sphere surface maximum](../../figures/fig12_sphere_surface_maximum.png)

![Current from impedance](../../figures/fig13_current_from_impedance.png)

* **Round-6 checks** (`code/round6_checks.py`, fig14): (a) GPT reproduced the voltage window of N34 (10.98285 to 11.0103 V) and
  the equal-wire numbers of N36; the smooth knot is 76.4 % of Ref-2 (not 76.5 %); (b) the M1 surface maximum does not change
  with the finite-difference step, the stencil order or the sampler, the M2 optimiser ends on the sphere surface in every
  start, and the M4 volume mean agrees between two quadratures to 0.001 % (N35, N39); (c) no one- or two-parameter passive
  series source model (constant Rs, constant Ls) reproduces the falling ratio B_exp / B_theory, so H5 needs a frequency-dependent
  source or sensor response and a measured true coil current (N37, fig14b); (d) a buildable compact bundle of the same 10 m
  of wire gives 396.8 uT/A per m, 7.5 times the smooth knot and 2.5 times the chord star, so field per metre cannot support a
  Rodin advantage claim (N38, fig14a).

![References and H5](../../figures/fig14_references_and_h5.png)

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

**Corrections after rounds 2 and 3.** My earlier N_eff of about 121 assumed the station-polygon (T(1,5)-type) convention and is superseded
by the T(5,12) convention that Rodin-Volk and GPT both use. The smooth T(5,12) value 89.956 uT/A per path is reproduced by
two independent codes (round 3; convergence by 38,400 segments). The figure 205.6 uT/A per circuit pair, which I had called
"GPT's independent model", is the round-2 reconstruction of the kronspice chord-path geometry (paths 1.60074 and 1.85294 m,
12 fitted circuits): 12 x 205.604 uT/A = 2.4672 mT/A equals the kronspice README slope of about 2.467 mT/A. It is a
different geometry, not an error, and it cannot be reached from the smooth knot by changing the tube radius (+-2 mm changes the field 2 to 4 %;
the thin-ring limit for five circuits is 97.8 uT/A; 102.8 uT/A per path would need a ring radius of 2.70 cm). N15.

## 4.5 Open physical questions

* Heating: with R = 6.83 ohm the Joule power at 1.60 A is 17.5 W (10.7 W at 1.25 A, 2.5 W at 0.60 A). Temperature control in the
  cell experiments is not documented in the extraction. This is a real confounder.
* Wire sanity check (assumption-dependent): 42 plain loops of 2.2 cm diameter is about 2.9 m of wire; reaching 6.83 ohm with
  that length needs copper of about 0.095 mm diameter (about 224 A per mm^2 at 1.6 A). Stated turns, diameter and R may be
  mutually inconsistent, or R includes leads and a driver. Round 3: the arithmetic is reproduced; where R was measured is not
  stated in the text, and the 2014 paper is relayed to give 6.38 ohm for a similar arrangement (N17).
* No published fair comparison (equal ampere-turns, equal wire length and resistance, same scan path) between Rodin, a plain toroid and a
  Helmholtz pair was found in the sources examined. The equal-wire rehearsal of this repository (4.9, 4.10) is a calculation on ideal filament
  models, not a measurement; for a real coil, "the geometry has an advantage" remains untested.

## 4.6 Round 7: the photograph of the real coil, and two checks

* **Fig. 3b of the 2024 article (page 3) is the photograph of the real coil** (N40). It is a top view of a toroid with a dense copper winding and plastic wedges. The authors overlaid 12 numbered points in the order 1, 6, 11, 4, 9, 2, 7, 12, 5, 10, 3, 8 and a return to 1, which is the {12/5} visit order, plus thin lines and a dodecagon as a schematic. The wire itself runs over the toroid body as dense bundles, not as planar chords through the hole; the leads leave at the right near point 4. The underside, turns per sector, layers and wire gauge are not visible. This is evidence about the picture, not a path model: neither Rodin A nor Rodin B is established by it (R8.5). The article is CC BY-NC-ND 4.0, so this repository links to it ([article page](https://rmf.smf.mx/ojs/index.php/rmf/article/view/6973)) and does not copy the figure.
* **H5 against a passive series R-L-C** (N37): the best bounded fit still leaves a worst residual of 23.9 rounding half-widths, so a simple source impedance does not explain the fall of B_exp / B_theory with frequency. The sensor response and the 2013 settings are unknown (N41).
* **M4 depends on the polyline** (N39): Rodin A changes by 0.024 % between 1200 and 4800 knot segments, so the polyline is a convergence variable in the protocol.

## 4.7 Round 8: what the paper says about its own models, and the H5 plan

* **The paper's own statements** (N42, `[P]`): the field source is thought of as a dodecagon in the XY plane (page 2); the winding pattern is made up of two coils connected in series (page 4); Table II compares the field at the centre of the geometry (page 5); the theoretical and the finite-element models are not realistic, because they represent only the polygon as the field source, although their results are close to the measured values (page 6). Rodin A and Rodin B in this repository are therefore ideal thin-filament models of two hypotheses about the winding, not the paper's models, and Fig. 3b alone confirms neither.
* **H5 plan** (N44): measure, at all five frequencies and at once, the true RMS coil current (shunt), the coil voltage, the amplifier output, the waveform, the actual frequency, the field, and the temperature; add a second sensor with an independent frequency calibration. Under every explanation (source, settings, sensor response, a real field effect) the five ratios to the 100 Hz value are the same, 1.000, 0.945, 0.868, 0.752, 0.732; only independent measurements separate them. The bounded passive series R-L-C does not explain them either (N37), and GPT reproduced that fit.
* **Protocol files** (`data/protocol/`): `winding_weight` is a dimensionless factor, effective current = I0 x current_sign x winding_weight, validated by `validate()`; N43.

## 4.8 Round 9: the paper's polygon, its printed equations, and the protocol faults

* **Two constructions of one polygon** (N45, `[P]` `[C]`): Fig. 1 (page 2) draws the source as a convex dodecagon, but Fig. 2 and Eqs. 8 and 9 (page 3) build "the first segment" as the chord from P1 to P6 at a winding angle of 150 degrees, which is a {12/5} chord. The text does not say which polygon enters Eq. 6 or Table II, so GPT's round-9 phrase "the paper's dodecagon is convex, not {12/5}" is too firm. With D = 9.95 cm and 150 degrees Eq. 8 gives an aperture diameter of 2.575 cm, not the printed 2.9 cm; the reason is unknown.
* **Printed equations** (N46, observations only): Eq. 5 as printed has the wrong dimension (R^2 for a vector R); Eqs. 1 and 2 give two points one unit vector; Eq. 6 is undefined on the z axis and as printed falls like 1/r far away, whereas a closed current path falls like 1/r^3; Eq. 7 is B = curl A but is described as the gradient. Probably notation; the published numbers do not depend on it.
* **Protocol** (N47): the faults GPT found in validation, seeds and dependencies were reproduced and fixed; the M2 lattice is a diagnostic with two acceptance checks, because its maximum depends on the shift (24 percent for Helmholtz at 1 mm) while the optimiser value does not; both M1 methods agree to 0.04 percent on all four models.

## 4.9 Round 10: the equal-wire rehearsal and what the large ratios mean

All seven geometries were computed from the files in `data/protocol/` with 10.000 m of wire and 1 A (N51; `data/protocol_run/`).
The written rule gives **inconclusive**: the smooth knot (Rodin A) is below the distant references on all three metrics, the chord
star (Rodin B) is above them (about 20 times on M1 and 49 times on M2). With the compact bundle Ref-4b added as the required
sensitivity reading the answer is **no advantage** `[C]`.

The large ratios are mostly a matter of distance. Rodin B's wire passes 1.29 cm from the centre; the three references sit at 3.2 to
4.3 cm. An exploratory control chosen after the results, a plain bundle at 1.29 cm with the same 10 m, is stronger than Rodin B on
all three metrics (Rodin B reaches 0.79, 0.32 and 0.33 of it; N52).

A second exploratory test needs no chosen radius (N53). Average a model's current over rotations about the axis and wind the result
as plain coaxial rings. The rings give the same field on the axis with 59 % (Rodin A) or 54 % (Rodin B) of the wire, because a
model's wire also runs round the tube (A) or radially (B), and on average those components make no field in the region (in A the
field stays inside the tube; in B inward and outward cancel). With equal wire the centre
field of a model is therefore 0.59 or 0.54 of its twin's (what holds for a general path is in 4.10). The pattern does one thing in favour: the maximum gradient of Rodin A is
18 % above its twin (M2 is 0.43 of it); Rodin B is below its twin on all three. Limits: thin filaments, direct current, a 1 cm sphere, three chosen metrics; the real coil's path is unknown;
nothing here concerns time-varying or multi-phase drive or biology.

## 4.10 Round 11: what the twin bounds, and what the 18 % depends on

All of this is exploratory, chosen after the results and outside the decision rule (`code/round11_checks.py`).

* **What holds for any path** (N55, `[C]`): the current averaged about an axis gives the same **axial** field at every point of that
  axis and needs no more wire. So with equal wire the twin is at least as strong as its path in the axial component on the axis. Not in
  the whole field: a circle tilted by 60° has 1.37 times the centre field of its twin. Both Rodin models have 12-fold symmetry, so on
  their axis there is only the axial component, and their centre field (M3) cannot exceed their twins'. GPT's comparison of the torus
  knots T(5,1) and T(5,12) is between two windings, and is right as such: per metre of wire T(5,1), which goes round the tube fewer
  times, gives 1.67 times the field of T(5,12).
* **The 18 % of Rodin A on M1** (N54): on balls of 0.5 and 0.75 cm radius Rodin A is 0.59 of its twin, at 1 cm 1.18, at 1.2 cm 7.4.
  At 1 cm it also depends on how its six passes lie: on one line (the protocol model) 1.18, in a compact 3 x 2 bundle 1.15, side by
  side 0.5 mm apart 0.97, 1 mm apart 0.59. Rodin B stays below its twin at all seven radii tested.
* **The proximity bundle** (N52, N54): Rodin B is below it on balls up to 1 cm and above it on M1 at 1.1 and 1.2 cm. "The gain over
  the distant references comes from where the wire is" is a statement about the 1 cm ball and smaller ones.
* **The verdict of the rehearsal does not move:** at all seven radii it is inconclusive (with Ref-4b: no advantage), because M3 does
  not depend on the radius and already settles it.
