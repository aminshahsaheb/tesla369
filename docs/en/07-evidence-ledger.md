# 07 Evidence ledger

Status after round 2. Grades: see [01](01-scope-and-method.md). IDs are stable; reference them in issues and pull requests.
Rows marked **new** were added or changed in round 2.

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
| E3 | geometry: outer diameter 9.95 cm, aperture 2.9 cm, 12 of 36 poles, 30 deg spacing, 150 deg winding angle, MLX90393 on XYZ table | `[P]` | confirmed |
| E4 | Table II values (3.90/4.08/4.13; 3.01/3.00/3.05; 1.30/1.10/1.16 mT) | `[P]` | confirmed |
| E5 | not reported in 2024: turns, wire, frequency or waveform, uncertainties | `[P]` | confirmed |
| E6 | "up to 60 %" cites an electric-field amyloid paper (Saikia 2019), not a coil comparison | `[P]` | confirmed |
| E7 | the gradient hypothesis is untested; no gradient is measured | `[P]` | confirmed |
| E8 | RCS 153(1) 2024 compares single coil, Helmholtz and figure-eight; not Rodin; received 2022 | `[P]` | **corrected (round 2)** |
| E9 | B/I non-constancy in Table II | `[N]` | **revised**: experimental column is a frequency effect (N1); 2024 theory and simulation anomaly stays open |
| E10 | "no free energy" in the kronspice study | `[U]` | unverified; kronspice is a single-author simulator, not independent validation |
| E11 | toy model: centre field set by p; T(5,12) 89.96 uT/A per pass | `[T]` | **updated**: earlier N_eff of about 121 superseded |
| N1 | 2024 experimental column equals 2013 Table I at 3 of 3 matched rows | `[N]` `[C]` | **new**, provenance unexplained |
| N2 | 2024 theory differs from 2013 theory (+2.6 %, +1.3 %, -8.5 %) | `[N]` `[C]` | **new** |
| N3 | 2013 Table I: V constant (10.96 to 11.05 V), L about 1.10 mH, theory B/I constant | `[C]` | **new** |
| N4 | single-loop formula with N = 42, r = 1.1 cm gives 2.399 mT/A | `[C]` | **new** |
| N5 | Joule power 17.5 W at 1.60 A (R = 6.83 ohm) | `[C]` | **new**, confounder |
| N6 | stated turns, diameter and R imply an unusually thin wire | `[T]` | **new**, open |
| N7 | 2024 reference list (24 entries) does not include the 2013 RSI paper | `[P*]` | **new** |
| N8 | 2013 device is driven by one signal: an oscillating, not rotating, field | `[P*]` | **new** |
| N9 | 2024 Eq. (7) B = curl A is labelled "gradient" | `[P]` | **new** |
| N10 | 2013 biology: 12 donors, 2 h exposure, no n or p-values in the extraction | `[P*]` | **new** |

## Biology

| ID | Claim | Grade | Status |
|---|---|---|---|
| B1 | 2013 lymphocyte study (PMID 24089844) | `[P*]` | read in round 2 (N10) |
| B2 | 2014 HEK-293T: 12.89 % survival increase, p-values | `[S]` `[U]` | exists; numbers unverified |
| B3 | 2018 ICBEM report: caspase-3 values | `[S]` `[U]` | exists; numbers unverified |
| B4 | 2021: amyloid-beta fibrils about 86 % lower at 24 h | `[S]` | confirmed from abstract |
| B5 | 2022: apoptosis in neuroblastoma line; 106 protein spots | `[S]` `[U]` | exists; number unverified |
| B6 | all studies are from one network; no independent replication | `[S]` | open |
| B7 | reviews on magnetobiology and spin chemistry | `[U]` | unverified |
| B8 | no human clinical trial found | `[U]` | search not exhaustive |
| B9 | every direct coupling path is far below thermal noise at 1-4 mT | `[C]` | confirmed as estimate (doc 05) |

## Psychology and metaphysics

| ID | Claim | Grade | Status |
|---|---|---|---|
| P1 | goal setting: d = 0.34 (Epton et al. 2017) | `[S]` | confirmed |
| P2 | implementation intentions: 642 tests, d 0.27 to 0.66 (Sheeran et al. 2024) | `[S]` | confirmed |
| P3 | manifestation belief correlates with risky investing (Dixon et al. 2025) | `[S]` | confirmed (correlation) |
| P4 | a study comparing 3-6-9 with 2-4-8 | `[U]` | none found |
| X1 | ODTOE write-up (Pankratov 2026) | `[U]` | existence unconfirmed; objections stand on their own |

## Outside the dossier so far

* Patent WO2025178482A1 (cited by GPT): not found by search or fetch. `[U]`
* kronspice parameters (T(5,12) convention, wire 0.6 mm, fill factor 0.7): not confirmed; code not read. `[U]`
* The film that started the project: not named; none of its claims checked.

![Chain](../../figures/fig08_evidence_chain.png)
