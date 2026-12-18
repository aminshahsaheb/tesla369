# 08 Open questions

Ordered by information gained per unit cost. "Decision rule" says what result would change the ledger.

## Round 3 (status after review)

| ID | Question | Status |
|---|---|---|
| R3.1 | Does the 2024 paper cite the 2013 paper, and is the coil the same device? | **closed**: no 2013 entry in the 24 references, no pointer to an earlier device (N7 `[P]`); whether it is the same device stays open (N20, R4.5) |
| R3.2 | Do the 2013 values in `data/` match the publisher's typeset Table I? | **open**: two readings of non-publisher copies agree (`[P*]`); needs the publisher's PDF (R4.1) |
| R3.3 | What explains the non-constant B/I of the 2024 theory and simulation columns? | **open**: rounding, finite length, frequency, sensor position and offset do not explain it (N12, N13); new lead N14 (R4.4) |
| R3.4 | Reproduce T(5,12) and reconcile 205.6 vs 179.9 uT/A | **closed** (N15): 89.956 reproduced by two codes; 205.6 is the kronspice chord geometry, not a smooth T(5,12) |
| R3.5 | Are turns, diameter and R = 6.83 ohm consistent? | **open**: wire about 0.0953 mm reproduced; where R was measured is unknown; the 2014 paper is relayed to give 6.38 ohm (N17); needs a four-wire measurement or the authors |
| R3.6 | Was temperature measured? | **closed as "not documented"** (N18) |
| R3.7 | n, tests, blinding, sham for 2013 to 2022 | **partly closed**: quality table (B10); the 2018 source was not located; 2021 and 2022 from abstracts only |
| R3.8 | What does kronspice compute? | **partly closed**: parameters and fit relayed (N16), not independent validation; Claude has not seen the Rodin example |
| R3.9 | Patent WO2025178482A1 | **open**: aggregator summary only `[S]`; official record not opened (R4.6) |
| R3.10 | The film that started the project | **open**: asked of the human (R4.1) |

## Round 4 (next)

| ID | Question | Method | Decision rule |
|---|---|---|---|
| R4.1 | Items only the human can supply: the film; the publisher's 2013 PDF (and the 2014 PDF); a photo or specification of the real coil; the Rodin section of the kronspice README; a decision on the neutral letter to the authors (round-3 review, section 8) | the human attaches or pastes | the 2013 PDF settles R3.2 and upgrades N1; a coil specification settles N6, N20 and R4.2; the film starts the claim-by-claim check |
| R4.2 | Reproduce the chord geometry (12 poles, 30 deg, 150 deg skip) without fitting and without kronspice code; what N gives 2.377 mT/A; what does 21 turns per coil (2013 text) predict | independent code, convergence test, no tuning | 205.604 reproduced: N15 confirmed; the prediction from 21 turns within 5 % of 2.377 or 2.44: N16 weakens; otherwise list the assumption that differs |
| R4.3 | What can a stepped MLX90393 record for a 100 to 2450 Hz field; what is the "Gaussmeter model 210"; realistic accuracy of each; does the 2.5 kHz corner match either bandwidth | datasheets | N19 and N22 become better-founded or are retired; Table II is possible or impossible as stated |
| R4.4 | Which hypothesis explains the B/I pattern of Table II: H1 frequencies as in 2013, H2 columns not from one linear run, H3 transcription error | numerical predictions for the ratios relative to the 1.60 A row | a model reproducing all six numbers within rounding wins; otherwise "unresolved" |
| R4.5 | Can the 2013 coils (2 x 21 turns, 2.2 cm) and the 2024 toroid (9.95 cm, 12 poles) be one object | code: which two-coil arrangements give 2.377 mT/A at the centre | confirmed, probable or unknown, stated at three levels |
| R4.6 | Official record of WO2025178482A1 | other patent offices and direct links | `[P]` only after seeing the official text |
| R4.7 | Pre-registered fair-comparison protocol (Q3.2): Rodin T(5,12) vs plain toroid vs Helmholtz at equal wire length and resistance | GPT writes the protocol and the threshold; Claude runs it in round 5 without changing the threshold | "Rodin has no advantage" or "advantage of X in quantity Y" |

## Standing questions (from round 1)

| ID | Question | Why it matters |
|---|---|---|
| Q1.3 | How many Rodin-map designs are allowed, and does any choice follow from mod 9? | interface A to B |
| Q1.4 | Pre-registered coincidence rate for "cosmic constants" | base rate 1/3 |
| Q2.1 | Systematic search of Tesla primary sources (archive.org, Colorado Springs notes, 1888-1893 lectures, museum catalogue) for a 3-6-9 statement | history |
| Q2.2 | Genealogy of the "key to the universe" quotation before 2009 | history |
| Q3.2 | Fair comparison: Rodin vs plain toroid vs Helmholtz at equal ampere-turns, wire length and resistance; B and grad B maps | the central engineering question |
| Q3.4 | Frequency, waveform, inductance, resistance, heating for each gauge | needed for any biological interpretation |
| Q3.5 | Energy audit: protocol for independent input/output power measurement | rejects or confirms overunity claims |
| Q4.3 | Reconcile the contradictory cell results (hypotheses with distinguishing experiments) | interface D to E |
| Q4.5 | Independent replication outside the originating network | missing evidence |
| Q5.1 | Physics-only test: three coils, calibrated gaussmeter, 3D map, pre-registered decision threshold | cheapest decisive test of B to C |
| Q5.2 | Pre-registerable biological protocol: Rodin, equal-power toroid, Helmholtz, bifilar sham, no coil; randomised, blinded; temperature and plate map | decisive test of D to E |
| Q5.3 | A numerical prediction that follows from the Rodin map but not from standard electromagnetism, or a statement that none exists | interface X |
| Q6.1 | Self-experiment: 3-6-9 vs 2-4-8 vs plain if-then, with a measurable outcome | the only interface with positive evidence |
| Q6.2 | Bias audit of this project (apophenia, selective evidence, no base rates) | keeps the audit honest |
| Q7.1 | Claim-evidence-test matrix ranked by information per cost | synthesis |
| Q7.2 | "Nature of 3-6-9 and the miracle": at most ten lines, each citing a ledger row | final answer |
