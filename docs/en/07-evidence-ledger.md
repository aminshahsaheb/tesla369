# 07 Evidence ledger

Status after round 5. Grades: see [01](01-scope-and-method.md). IDs are stable; reference them in issues and pull requests.
Rows marked **(r5)** were added or changed in round 5, **(r4)** in round 4, **(r3)** in round 3; other marks date from round 2. Raw AI replies are archived in `docs/rounds/`; what they relay but this repository has not reproduced is graded as relayed.

## Tesla and sources

| ID | Claim | Grade | Status |
|---|---|---|---|
| T1 | *My Inventions* ch. 1: Tesla counted steps and needed repeated acts divisible by 3 (compulsion, self-reported) | `[P]` | confirmed |
| T2 | rooms divisible by 3, 27 laps, circling a building three times | `[U]` | unverified |
| T3 | mental simulation of inventions (self-report, not an independent ability test) | `[P]` | confirmed |
| T4 | rotating-field motor conceived while reading *Faust* in a park | `[P]` | confirmed |
| T5 | the "key to the universe" quotation has no primary source; oldest dated trace 2009 blog post | `[S]` | open |
| T6 | museum archive of 163,911 items never fully searched | `[U]` | unverified |
| T7 | patents and lectures on polyphase currents; patent 511,560 | `[U]` | unverified |

## Mathematics

| ID | Claim | Grade | Status |
|---|---|---|---|
| M1 | 1-2-4-8-7-5 circuit; 3 and 6 swap; 9 fixed | `[C]` | confirmed (code, tests) |
| M2 | (Z/9Z)* cyclic of order 6; orders 1, 6, 3, 6, 3, 2; x4 or x7 give 3-cycles, x8 a 2-cycle | `[C]` | confirmed |
| M3 | {0,3,6} is an ideal; swap depends on the multiplier mod 3 | `[C]` | confirmed |
| M4 | digital root = residue mod (b-1); special trio needs composite b-1; base 12 has none | `[C]` | confirmed |
| M5 | a random integer has digital root in {3,6,9} with probability 1/3 | `[C]` | confirmed |
| M6 | crystallographic restriction (no 9-fold lattice symmetry) | `[S]` | standard; not directly checked |
| M7 | Rodin-Volk 2010: no measurements; authors did not confirm the reported phenomena; winding "12 around cross-section, 5 around circumference" | `[P]` | confirmed |
| M8 | step 5 on 12 stations visits all; (Z/12)* is the Klein group, unrelated to the cyclic group mod 9 | `[P]` `[N]` | confirmed |
| M9 | 2^(5/12) = 1.33484, close to 4/3; 5/12 counts semitones | `[P]` | confirmed |

## Engineering and data

| ID | Claim | Grade | Status |
|---|---|---|---|
| E1 | balanced two-phase (90 deg) also gives constant instantaneous power | `[C]` | corrected (earlier claim was wrong) |
| E2 | 2024 RMF paper: Ramírez-Galindo et al., *Rev. Mex. Fis.* 70, 030901 | `[P]` | confirmed |
| E3 | geometry: outer diameter 9.95 cm, aperture 2.9 cm, 12 of 36 poles, 30 deg spacing, 150 deg winding angle, MLX90393 on XYZ table | `[P]` | confirmed in the publisher PDF (r3); rest of the methods in N11 |
| E4 | Table II values (3.90/4.08/4.13; 3.01/3.00/3.05; 1.30/1.10/1.16 mT) | `[P]` | confirmed |
| E5 | not reported in 2024: turns, wire, frequency or waveform, uncertainties | `[P]` | confirmed |
| E6 | "up to 60 %" cites an electric-field amyloid paper (Saikia 2019), not a coil comparison | `[P]` | confirmed |
| E7 | the gradient hypothesis is untested; no gradient is measured | `[P]` | confirmed |
| E8 | RCS 153(1) 2024 compares single coil, Helmholtz and figure-eight; not Rodin; received 2022 | `[P]` | **corrected (round 2)** |
| E9 | B/I non-constancy in Table II | `[N]` | **revised (r4)**: the 2013 experimental column falls down the table, but f and I are confounded (N23), so "frequency effect" is one reading, not a finding; 2024 theory and simulation anomaly stays open |
| E10 | "no free energy" in the kronspice study | `[U]` `[N]` | **(r3)** relayed by GPT: the model closes its energy ledger in simulation, which is a computational consistency check, not an experiment; not independent validation (N16); Claude has not opened the Rodin example |
| E11 | toy model: centre field set by p; T(5,12) 89.96 uT/A per pass | `[T]` `[C]` | **(r3)** the number 89.956 is reproduced by two independent codes; the model stays a toy; 205.6 explained (N15); earlier N_eff of about 121 superseded |
| N1 | 2024 experimental column equals 2013 Table I at 3 of 3 matched rows | `[P]` (2024) `[P*]` (2013) `[C]` | **(r3)** 2024 side read in the publisher PDF; 2013 side read twice from non-publisher copies; provenance unexplained |
| N2 | 2024 theory differs from 2013 theory (+2.6 %, +1.3 %, -8.5 %) | `[N]` `[C]` | **new** |
| N3 | 2013 Table I: V constant (10.96 to 11.05 V), L about 1.10 mH, theory B/I constant | `[C]` | **new** |
| N4 | single-loop formula with N = 42, r = 1.1 cm gives 2.399 mT/A | `[C]` | **new** |
| N5 | Joule power 17.5 W at 1.60 A (R = 6.83 ohm) | `[C]` | **new**, confounder |
| N6 | stated turns, diameter and R imply an unusually thin wire (about 0.0953 mm for 6.83 ohm over 2.9 m of copper) | `[C]` | **(r3)** reproduced by GPT; not a contradiction but an unmeasured quantity; the 2014 paper is relayed to give 6.38 ohm (N17); open |
| N7 | 2024 reference list (24 entries) does not include the 2013 RSI paper | `[P]` | **(r3)** checked in the publisher PDF; GPT read the SciELO PDF; no pointer to an earlier device either |
| N8 | 2013 device is driven by one signal: an oscillating, not rotating, field | `[P*]` | **new** |
| N9 | 2024 Eq. (7) B = curl A is labelled "gradient" | `[P]` | **new** |
| N10 | 2013 biology: 12 donors, 2 h exposure, no n or p-values in the extraction | `[P*]` | **new** |
| N11 | 2024 methods: Table II gives no frequency, waveform or RMS/peak; amplifier module from a 12 V supply; MLX90393 "range 5-50 mT, resolution up to 0.161 uT", 0.5 cm steps; scanned volume "16 x 16 x 8 cm" and "21 cm3"; steady-state simulation; the cited biology used 1 to 2 mT and 50 to 75 Hz | `[P]` | **new (r3)** |
| N12 | rounding (+-0.005 mT, +-0.005 A) cannot make B/I equal across the rows of any 2024 column | `[C]` | **new (r3)**, GPT and Claude agree; fig09 |
| N13 | offset model B = kI + b: (k, b) = (2.604, -0.258) theory, (2.973, -0.692) simulation, (2.962, -0.626) experiment; one degree of freedom; b < 0 has no physical reading for a formula or a linear steady-state FEM | `[C]` | **new (r3)**, a re-description, not an explanation |
| N14 | B/I relative to the 1.60 A row: simulation (0.941, 0.719) tracks experiment (0.945, 0.749) more than theory (0.988, 0.889); within rounding they agree in row 2, not in row 3 | `[C]` `[N]` | **new (r3)**, open lead for R4.4 |
| N15 | 205.6 uT/A per pair is the round-2 reconstruction of the kronspice chord geometry (paths 1.60074 and 1.85294 m, 12 circuits, 2.467 mT/A equal to the README slope), not a smooth T(5,12) (89.956 per path, 179.911 per pair); the smooth knot cannot be tuned to 102.8 per path (tube radius +-2 mm changes it 2 to 4 %; thin-ring limit 97.8; needs R = 2.70 cm) | `[C]` | **new (r3)**; R3.4 closed; Claude's round-2 wording ("independent model") corrected |
| N16 | kronspice fits the circuit count (12) to Table II and assumes wire 0.6 mm and fill factor 0.7, so its agreement with Table II is not validation; the least-squares slope through the origin of the experiment column is 2.480 mT/A, 0.5 % from 2.467 | `[N]` (relayed) `[C]` (arithmetic) | **new (r3)**; Claude has not opened the Rodin example (README copy seen is older) |
| N17 | the 2014 paper (relayed by GPT): coil resistance 6.38 ohm (2013: 6.83 ohm); abstract "p<0.5" vs figure caption "p<0.05" | `[U]` | **new (r3)**, not opened by Claude |
| N18 | temperature of coil or sample during exposure is not documented in the 2013 and 2014 texts examined; 2024 reports none | `[P*]` | **new (r3)**, absence graded as "not found" |
| N19 | instruments: Gaussmeter (model 210, relayed; see N29) in 2013, MLX90393 in 2024; toy: independent instruments with 0.5, 1, 2 % error would print identical numbers in 3 of 3 rows with probability about 1e-2, 1.5e-3, 2e-4 | `[T]` | **new (r3)**: how surprising independent re-measurement would be; nothing about intent |
| N20 | 2013 theory slope 2.377 mT/A equals one 42-turn loop of radius 1.1 cm (2.399); two coaxial 21-turn coils at Helmholtz spacing (assumed) give 1.717; the 2013 "two coils of 2.2 cm" and the 2024 toroid of 9.95 cm are not shown to be one object | `[C]` | **new (r3)**, open |
| N21 | 2024 reference [12] (F. P. Perez 2008, Exp. Gerontol. 43:307) is cited for "human lymphocytes"; PubMed lists lymphocytes and electromagnetic fields, the patent family describes RF exposure: a different field type; no mis-citation is claimed | `[S]` | **new (r3)**, earlier suspicion withdrawn |
| N22 | 2013 experiment B/I relative to the 100 Hz row, read as a first-order low-pass: corners 2.32, 2.55, 2.77, 2.77 kHz | `[C]` | **revised (r4)**: a re-description, one reading among three (N24); origin unidentified |
| N23 | in 2013 Table I the drive is close to a fixed voltage (V = I x \|Z\| = 10.96 to 11.05 V), so I falls as f rises: rank correlation of I and f is -1.000 and the five rows cannot separate a frequency effect from a current effect. This **retracts** the statement of rounds 2 and 3 that the falling B/I "is a frequency effect, not nonlinearity in current" | `[C]` | **new (r4)**, correction of Claude's earlier wording (doc 04 4.2, E9, fig04, fig05) |
| N24 | three 2-parameter descriptions of the five 2013 experiment values fit within a few printed digits (0.01 mT): offset B = 2.961 I - 0.63 mT (rms 0.020 mT), low-pass with corner 2.71 kHz (0.022), power law B ~ I^1.30 (0.029). Two of them depend on I only. Discriminating test: B against f at fixed I, and against I at fixed f | `[C]` | **new (r4)**, open (fig10) |
| N25 | power-law exponents of B against I (0.60 to 1.60 A): 2024 theory 1.12, simulation 1.34, experiment 1.30; 2013 theory 0.99, experiment 1.30. Theory and simulation of a steady-state model have no frequency, yet two of them rise faster than linearly. Candidate H4 (nonlinear element: magnetic or conductive material near coil or sensor, offset, or instrument range or mode) | `[C]` `[U]` | **new (r4)**, hypothesis only, no model |
| N26 | star polygon {12/5} (12 points on R = 4.975 cm, 150 deg apart, straight chords at 1.2876 cm from the centre, inside the 1.45 cm aperture): 180.039 uT/A per path, 360.077 per co-directed pair; GPT's midpoint-rule table reproduced to the printed digit. 205.604 is not reproduced, but the model is a planar skeleton without return paths or surface routing, so this is inconclusive and N15 stands. Numerology traps: star/smooth T(5,12) per path = 2.0014; 360.077/205.604 = 1.7513 close to 21/12 = 1.75; both are coincidences between unrelated geometries | `[C]` | **new (r4)**, GPT and Claude agree; reproduced (`round4_checks.py`) |
| N27 | small-coil picture of the 2013 device `[T]`: 0.0953 mm wire makes a 21-turn single layer about 2.0 to 2.4 mm long. Touching coaxial coils give 2.348 mT/A at the centre for the 0.11 mm pitch (centre separation 2.31 mm) and 2.360 for the bare-wire pitch 0.0953 mm (separation 2.0 mm); ideal rings at 1.728 mm: 2.377; coincident bound 2.399. The 2013 experiment rows at 100 and 800 Hz (2.581, 2.440) exceed that bound by 7.6 and 1.7 %; sampling off the centre, a smaller radius, or instrument error would be needed. Consistent with two small coils, not with the 9.95 cm toroid; device identity stays unknown | `[C]` `[T]` | **new (r4), corrected (r5)**: the round-4 wording gave 2.36 for the 0.11 mm pitch; GPT found the mismatch; open (R4.5 carried to R6) |
| N28 | MLX90393 datasheet rev 012 (18 Nov 2025), the official Melexis PDF opened by Claude, agrees with GPT's tables: TCONVM = 67 + 64 x 2^OSR x (2 + 2^DIG_FILT) us per axis (259 us shortest, 66627 us longest); Table 19, XYZ conversion time 1.27 to 200.37 ms; Table 20, maximum output rate 716.9 Hz (OSR 0, DIG_FILT 0) down to 4.5 Hz; resolution XY 0.161 to 3.220 and Z 0.294 to 5.872 uT/LSB; saturation onset 50 mT; no analog bandwidth, no RMS or peak mode `[P]`. Which cells of Table 20 are barred with the default HALLCONF = 0xC (so that 493.0 Hz, not 716.9 or 303.4, is the default maximum) rests on red shading that Claude's text extraction did not show: relayed by GPT `[P*]`. Consequences: XYZ Nyquist 246.5 Hz (default) or 358.45 Hz (HALLCONF = 0x0); the raw single-axis rate 3861 Hz is not a guaranteed output rate; the 2024 paper states none of OSR, DIG_FILT, rate, axes or RMS/peak. A one-constant reconstruction TXYZ = 3 x TCONVM + 0.493 ms matches all eight printed Table 19 cells of rows 0 and 7 to 0.006 ms `[C]`. Claude's round-4 numbers from rev 002 (cycle 0.776 ms, 1.29 kHz, Nyquist 644 Hz) are superseded and must not be quoted; "303.4 Hz is the maximum" was GPT's earlier wording and is wrong (303.4 is the OSR 2 cell) | `[P]` `[P*]` `[C]` | **revised (r5)**, table values closed; only the red-cell reading is relayed |
| N29 | 2013 gaussmeter: GPT quotes the 2013 text (page 094701-3, device characterization, third-party host): the field was also measured at the sample position with a scientific gauss meter from Magnetic Instrumentation Inc, Model 210 `[P*]`. Manufacturer listings that Claude found show a Model 2100 (12 ranges 300 mG to 300 kG; static, AC or pulsed) `[S]`; the two names are not assumed equivalent. GPT cites the 2100 manual (AC accuracy declared for 20 to 1000 Hz at ranges of 300 G and above, not at 1 to 7 kHz); not opened by Claude. Whether the tabulated B is RMS or peak is not stated in what GPT quoted | `[P*]` `[S]` `[U]` | **revised (r5)**: name confirmed on GPT's reading, instrument mode and bandwidth unresolved |
| N30 | patent WO2025178482A1 (application PCT/MX2025/050008; priority 2024-02-22, filed 2025-02-18, published 2025-08-28; inventors Perez Olivas, Basurto Islas, Cordova Fraga): GPT read the Google Patents text (an English translation of the Spanish). Claim 1 describes a magnetic coil oriented at an incline to a plane; a dependent claim gives an inclination range of 15 to 75 degrees; other content: ferromagnetic core, modular array, series, parallel or independent connection, per-coil intensity and frequency control, cooling, head and hippocampus use, a citation of the 2013 lymphocyte paper. GPT's searches of the text for Rodin, T(5,12), 36 poles, 12 poles, 150 degrees, measured and experimental found nothing. So the patent as read is not a Rodin-toroid disclosure and contains no measurements. Claude could not open it (fetch refused, two searches did not surface it) | `[P*]` relayed | **revised (r5)**, GPT's reading only; official record still unopened by Claude |
| N31 | pre-registered protocol (GPT, Q3.2) cannot be frozen as written: G_max over a 5 cm cube that contains wire scales as 1/h^2 (chord skeleton: 1.01, 3.32, 16.4 T/m per A at h = 5, 2.5, 1.25 mm) and changes by a factor of 20 to 30 when the grid origin moves by h/3; the Helmholtz reference diverges too (0.03 to 0.5). The 1 % convergence criterion cannot be met. A wire-free 1 cm sphere is bounded, but round 4 was wrong to say that it converges: lattice runs from h = 1.25 to 0.625 mm change the smooth knot by 6.7 %, the chords by 2.1 %, Helmholtz and anti-Helmholtz by under 1 % (GPT's check). Cause and fix: N35 | `[C]` | **new (r4), corrected (r5)**; fig11, fig12 |
| N32 | gradient metric and references: a Helmholtz pair has zero gradient at the centre by design (1.3e-4 T/m per A in the sphere), so G favours any non-uniform source; an ideal poloidal toroid has B = 0 in the aperture; the two Rodin skeletons differ by 16 times in the sphere (chords 0.063, smooth knot 0.0038 T/m per A), so the outcome depends on the unpublished winding path more than on Rodin versus reference | `[C]` | **new (r4)**, open |
| N33 | centre field per metre of wire: smooth T(5,12) 53.0 uT/A per m; plain loops at the ring radius 3.2125 cm 96.9; loops at the aperture radius 1.45 cm 475.6; star chords 156.1. At equal wire and current the knot gives about 55 % of a plain coil at the same radius. Equal-wire bookkeeping and the M3 consequence: N36 | `[C]` | **new (r4)** |
| N34 | 2013 Table I: the current column is derived. GPT quotes the paper's sentence that these data were used to calculate the electric current `[P*]` (third-party host; Claude could not open the full text). Claude's check: one constant drive V between 10.983 and 11.010 V reproduces all five printed currents after rounding to 0.01 A (I = V/\|Z\| = 1.6035, 1.2528, 0.8864, 0.6024, 0.5920 for V = 11.0). The printed I therefore carries no information beyond \|Z\| and a constant V; the controlled variable was f. B_exp / B_theory falls with f: 1.087, 1.027, 0.943, 0.817, 0.796. If the true coil current sags below V/\|Z\| at high f (H5: source or amplifier droop, probe loading) the ratio is a current effect, otherwise a frequency effect; five rows cannot separate them. Whether the printed currents are RMS or peak is not stated | `[C]` `[P*]` `[U]` | **new (r5)**, H5 open; fig13 |
| N35 | maximum principle for the gradient metric. In a wire-free region every component of B is harmonic, so every dB_i/dx_j is harmonic and \|grad B\|_F^2 is subharmonic: its maximum over a ball lies on the sphere surface, and the grid is not needed. Round-4 lattice maxima therefore under-read it (smooth knot 84.1 % and 89.5 % of the surface value at h = 1.25 and 0.625 mm; chords 99.3 % at 0.625), and a difference stencil as large as h adds its own error (chords +1.2 % at h = 1.25 mm). Surface maxima, T/m per A, stencil 0.02 mm, 20000 Fibonacci points plus local refinement: chords 0.0638, smooth knot 0.00434, Helmholtz 1.258e-4, anti-Helmholtz 9.663e-4. Polyline length matters little: 1200, 2400, 4800 segments give 0.004327, 0.004337, 0.00434. M2 = \|grad(B^2)/2\| has no such principle (the Laplacian of its components is not sign-definite); empirically its maximum is also on the surface (lattice over surface 0.851, 0.992, 1.000, 1.000 for knot, chords, Helmholtz, anti-Helmholtz), which is an observation, not a proof. M1 is an upper envelope of a thin-filament model; a real wire has a section | `[C]` | **new (r5)**, GPT's convergence finding confirmed and explained; fig12 |
| N36 | equal-wire bookkeeping at 10.000 m of 0.5 mm copper (rho 1.724e-8) and 1.000 A: R = 0.878 ohm, P = 0.878 W; Ref-1 plain loops at r = 3.2125 cm: 49.54 turns; Ref-2 Helmholtz: 24.77 turns per coil; smooth knot: 5.89 passes (path 1.698 m); chord star: 8.67 passes (1.153 m); fractional turns belong to the per-length model only. Centre field per metre of wire (uT/A per m): Ref-1 96.9, Ref-2 69.3, smooth knot 53.0, chords 156.1. The draft M3 rule (at least 90 % of Ref-1 and Ref-2) is failed by the smooth knot (54.7 % and 76.5 %) and passed by the chords (161 % and 225 %) before any gradient is computed, so under GPT's decision rule the likely verdict is "inconclusive". The outcome depends on the reference set: loops at the aperture radius 1.45 cm give 475.6 and beat both. Neither Claude nor GPT is blind to this: both have seen per-ampere values | `[C]` | **new (r5)**; protocol draft in doc 09 |

## Biology

| ID | Claim | Grade | Status |
|---|---|---|---|
| B1 | 2013 lymphocyte study (PMID 24089844) | `[P*]` | read in round 2 (N10) |
| B2 | 2014 HEK-293T: 12.89 % survival increase, p-values | `[S]` `[U]` | **(r3)** the paper exists (IJEIT 4(1), 222-225); 12.89 % and the p-value inconsistency are relayed by GPT (N17); not opened by Claude |
| B3 | 2018 ICBEM report: caspase-3 values | `[U]` | **(r3)** downgraded: GPT found no 2018 Rodin paper; the item came from the original chat export without a title |
| B4 | 2021: amyloid-beta fibrils about 86 % lower at 24 h | `[S]` | confirmed from abstract |
| B5 | 2022: apoptosis in neuroblastoma line; 106 protein spots | `[S]` | **(r3)** confirmed from the abstract: 106 spots (40 down, 66 up); these are spots, not sample size |
| B6 | all studies are from one network; no independent replication | `[S]` | open |
| B7 | reviews on magnetobiology and spin chemistry | `[U]` | unverified |
| B8 | no human clinical trial found | `[U]` | search not exhaustive |
| B9 | every direct coupling path is far below thermal noise at 1-4 mT | `[C]` | confirmed as estimate (doc 05) |
| B10 | quality of the cell studies: 2013 has 12 healthy donors (24 to 35 y), control and test from the same donor, Gd in both arms, no named test, no blinding, sham or temperature record; 2014 has 3 independent experiments in triplicate with flow cytometry; 2021 and 2022 known from abstracts only; no raw data for any | `[P*]` `[S]` | **new (r3)**; 2014 details relayed by GPT |

## Psychology and metaphysics

| ID | Claim | Grade | Status |
|---|---|---|---|
| P1 | goal setting: d = 0.34 (Epton et al. 2017) | `[S]` | confirmed |
| P2 | implementation intentions: 642 tests, d 0.27 to 0.66 (Sheeran et al. 2024) | `[S]` | confirmed |
| P3 | manifestation belief correlates with risky investing (Dixon et al. 2025) | `[S]` | confirmed (correlation) |
| P4 | a study comparing 3-6-9 with 2-4-8 | `[U]` | none found |
| X1 | ODTOE write-up (Pankratov 2026) | `[U]` | existence unconfirmed; objections stand on their own |

## Outside the dossier so far

* Patent WO2025178482A1: now `[P*]` on GPT's reading of the Google Patents text (N30); WIPO and Espacenet did not open for GPT and Claude has opened none; not graded `[P]`.
* kronspice Rodin example (parameters: 0.6 mm wire, fill factor 0.7, 12 fitted circuits, README table): relayed by GPT `[N]`; Claude `[U]`. Licence GPL-3.0 or commercial `[S]`.
* The film that started the project: not named; none of its claims checked. Asked of the human in rounds 3 and 4 (R3.10, R4.1); carried to round 5 (R5.1).

![Chain](../../figures/fig08_evidence_chain.png)
