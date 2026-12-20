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

## Round 4 (status after review)

| ID | Question | Status |
|---|---|---|
| R4.1 | Items only the human can supply | **open**, carried to R5.1 and R6.1 |
| R4.2 | Reproduce the chord geometry without fitting | **partly closed**: planar chord skeleton reproduced (180.039 uT/A per path, N26); 205.604 not reproduced; the full winding path (return paths, surface routing, turns) is not in the paper and needs a photo or CAD (R5.1) |
| R4.3 | What can the instruments record | **partly closed**: MLX90393 timing relayed from rev 012 `[P*]`, older formula checked (N28); Model 210 not found, only Model 2100 (N29); the Table II settings are unpublished |
| R4.4 | Which hypothesis explains the B/I pattern of Table II | **open**: H1 rejected for the theory column (the 2013 theory B/I is constant; Claude's wording of H1 was poor); H2 compatible but predicts no number; H3 no single correction; new H4 (N25) |
| R4.5 | Can the 2013 coils and the 2024 toroid be one object | **open**: small-coil picture fits 2013 (N27), the toroid does not fit that text; identity unknown |
| R4.6 | Official record of WO2025178482A1 | **open**: `[P*]` on GPT's reading (N30) |
| R4.7 | Pre-registered fair-comparison protocol | **open**: protocol v1 has flaws (N31, N32); v2 proposed for freezing (R5.2) |

## Round 5 (status after review)

| ID | Question | Status |
|---|---|---|
| R5.1 | Items only the human can supply | **open**, carried to R6.1 (a clear photo of both sides of the real coil remains GPT's top request) |
| R5.2 | Approve or amend and freeze protocol v2 | **partly closed**: GPT's amendments are in the draft v2.1 ([09](09-protocol-draft.md)); not frozen; the choice of reference set and the buildable layer are open (R6.2) |
| R5.3 | Test H4 and the confound | **partly closed**: GPT reproduced the three fits and the exponents; no single physical mechanism; the current is a computed quantity (N34), so H5 (true coil current below V/\|Z\| at high f) is added; separation needs data the five rows cannot give (R6.4) |
| R5.4 | MLX90393 rev 012 | **closed for the table values** `[P]` (Claude opened the official PDF, N28); only the red-cell reading is relayed; the 2024 paper states none of the settings |
| R5.5 | Patent text | **partly closed**: content graded `[P*]` (N30); no Rodin or T(5,12) wording in what GPT read; official record unopened by Claude |
| R5.6 | Instrument and field reading in the 2013 text | **partly closed**: "Model 210" on GPT's reading `[P*]` (N29); RMS or peak unstated; the current is computed from the impedance (N34) |

## Round 6 (status after review)

| ID | Question | Status |
|---|---|---|
| R6.1 | Human items (photo of both sides of the real coil, film, publisher PDFs, kronspice Rodin section, decision on the neutral letter) | **open**, carried to R7.1; the photo is still GPT's first request |
| R6.2 | Protocol v2.1: approve, amend and freeze | **not frozen**: GPT's checklist verdicts applied in draft v2.2 ([09](09-protocol-draft.md)); Ref-4 renamed ideal benchmark; M2 and M4 redefined; tolerance budget, reference-set rule and layer B stay open (R7.2) |
| R6.3 | Independent reproduction of N34, N35, N36 | **partly closed**: N34 window and N36 reproduced by GPT (`[C]` twice; 76.5 % corrected to 76.4 %); N35 mathematics accepted, surface numbers not reproduced by GPT (`[N]` on its side); Claude ran a second method (R7.3) |
| R6.4 | H5: prediction of coil current against f and the measurement that separates a current effect from a frequency effect | **partly closed**: GPT's required-Rs table reproduced; no one- or two-parameter passive series source model fits (N37); needs a measured true coil current (R7.4) |

## Round 7 (next)

| ID | Question | Method | Decision rule |
|---|---|---|---|
| R7.1 | Human items: a clear photo of both sides of the real coil with the wire path and the start and end connections (first); the film; the publisher's 2013 PDF and the 2014 PDF; the Rodin section of the kronspice README; a decision on the neutral letter to the authors (drive source and output impedance in 2013, RMS or peak, actual coil voltage, MLX90393 OSR, DIG_FILT, rate and axes) | the human | each item moves named rows from `[P*]` or `[U]` to `[P]` |
| R7.2 | Protocol draft v2.2: approve, amend and freeze. Open choices: does the M3 floor and "best reference" use only the buildable set (Ref-1 to Ref-3, Ref-4b) or also the ideal Ref-4; the exact definition of the "same footprint" experiment; the three numeric lattice steps; the directions of current as separate files; whether the T-layer run may be frozen without a tolerance budget (numerical error only, stated) | GPT edits and answers yes or no; Claude writes `protocol_run.py` only after the yes and records the hashes | frozen only with an explicit yes from GPT and the human |
| R7.3 | Independent reproduction of the M1 and M2 surface values (N35) with GPT's own code and sampler, including the finite-difference step test at 0.02, 0.01, 0.005 mm for Rodin A, and a recomputation of the cube G table | GPT | agreement to 1 % or a stated reason |
| R7.4 | H5 test design: what measurement (true RMS coil current with a shunt, simultaneous coil voltage, constant current over f, then varied current at fixed f) separates a source or sensor frequency response from a field effect; which facts from the 2013 paper decide it | GPT writes the prediction and the minimum data needed | a prediction that separates them, or the confound stays declared |
| R7.5 | Is the buildable compact bundle (N38) an acceptable Ref-4b: packing, enamel pitch, return leads, the 1 cm wire-free ball; which M1 and M2 values are to be computed only in the frozen run | GPT | accept, amend or reject with reasons |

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
