# 07 Evidence ledger

Status after round 3. Grades: see [01](01-scope-and-method.md). IDs are stable; reference them in issues and pull requests.
Rows marked **(r3)** were added or changed in round 3; other marks date from round 2. Raw AI replies are archived in `docs/rounds/`; what they relay but this repository has not reproduced is graded as relayed.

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
| E9 | B/I non-constancy in Table II | `[N]` | **revised**: experimental column is a frequency effect (N1); 2024 theory and simulation anomaly stays open |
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
| N19 | instruments: Gaussmeter (model 210, relayed) in 2013, MLX90393 in 2024; toy: independent instruments with 0.5, 1, 2 % error would print identical numbers in 3 of 3 rows with probability about 1e-2, 1.5e-3, 2e-4 | `[T]` | **new (r3)**: how surprising independent re-measurement would be; nothing about intent |
| N20 | 2013 theory slope 2.377 mT/A equals one 42-turn loop of radius 1.1 cm (2.399); two coaxial 21-turn coils at Helmholtz spacing (assumed) give 1.717; the 2013 "two coils of 2.2 cm" and the 2024 toroid of 9.95 cm are not shown to be one object | `[C]` | **new (r3)**, open |
| N21 | 2024 reference [12] (F. P. Perez 2008, Exp. Gerontol. 43:307) is cited for "human lymphocytes"; PubMed lists lymphocytes and electromagnetic fields, the patent family describes RF exposure: a different field type; no mis-citation is claimed | `[S]` | **new (r3)**, earlier suspicion withdrawn |
| N22 | 2013 experiment B/I relative to the 100 Hz row, read as a first-order low-pass: corners 2.32, 2.55, 2.77, 2.77 kHz; origin unidentified (sensor bandwidth, eddy currents, coil capacitance, current measurement) | `[C]` | **new (r3)**, open |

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

* Patent WO2025178482A1: GPT read an aggregator summary (priority 2024-02-22, claims on a modular vortex-field coil array, angle 15 to 75 deg, cooling) `[S]`; no official record has been opened by anyone. A filing does not show that a device works.
* kronspice Rodin example (parameters: 0.6 mm wire, fill factor 0.7, 12 fitted circuits, README table): relayed by GPT `[N]`; Claude `[U]`. Licence GPL-3.0 or commercial `[S]`.
* The film that started the project: not named; none of its claims checked. Asked of the human in round 3 (R3.10) and round 4 (R4.1).

![Chain](../../figures/fig08_evidence_chain.png)
