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
| R4.1 | Items only the human can supply | **open**, carried to R5.1 |
| R4.2 | Reproduce the chord geometry without fitting | **partly closed**: planar chord skeleton reproduced (180.039 uT/A per path, N26); 205.604 not reproduced; the full winding path (return paths, surface routing, turns) is not in the paper and needs a photo or CAD (R5.1) |
| R4.3 | What can the instruments record | **partly closed**: MLX90393 timing relayed from rev 012 `[P*]`, older formula checked (N28); Model 210 not found, only Model 2100 (N29); the Table II settings are unpublished |
| R4.4 | Which hypothesis explains the B/I pattern of Table II | **open**: H1 rejected for the theory column (the 2013 theory B/I is constant; Claude's wording of H1 was poor); H2 compatible but predicts no number; H3 no single correction; new H4 (N25) |
| R4.5 | Can the 2013 coils and the 2024 toroid be one object | **open**: small-coil picture fits 2013 (N27), the toroid does not fit that text; identity unknown |
| R4.6 | Official record of WO2025178482A1 | **open**: `[P*]` on GPT's reading (N30) |
| R4.7 | Pre-registered fair-comparison protocol | **open**: protocol v1 has flaws (N31, N32); v2 proposed for freezing (R5.2) |

## Round 5 (next)

| ID | Question | Method | Decision rule |
|---|---|---|---|
| R5.1 | Human items: a clear photo of both sides of the real coil showing the wire path and the start and end connections (GPT's top request); the film; the publisher's 2013 PDF and the 2014 PDF; the Rodin section of the kronspice README; a decision on the neutral letter to the authors | the human | each item moves named rows from `[P*]` or `[U]` to `[P]` |
| R5.2 | Approve or amend and then freeze protocol v2 before any result exists: wire-free region, equal wire length, both Rodin skeletons, gradient-appropriate references, B grad B as well as G | GPT edits; Claude runs in round 6 without changing the thresholds | the verdict must hold for both Rodin models, else "indeterminate" |
| R5.3 | Test H4 and the confound: what would each of the three descriptions (N24) predict at fixed I over f, and at fixed f over I; is a nonlinear element plausible for an air-core coil | GPT writes predictions; no new data unless the authors supply some | a prediction that separates them, or the confound stays declared |
| R5.4 | MLX90393 rev 012: exact table, conditions and numbers behind 303.4 and 716.9 Hz, single-axis versus XYZ; does the paper state OSR or DIG_FILT | GPT quotes table and page | N28 to `[P]` or stays relayed |
| R5.5 | Patent text: claim 1 elements, any mention of Rodin, T(5,12), 36 poles, 12 poles, 150 deg, any measured data | GPT quotes claim text | N30 content graded, still `[P*]` until an official record is seen |
| R5.6 | The words of the 2013 text for the instrument ("Model 210") and for how the AC field was read (RMS, peak, frequency of reading) | GPT quotes the sentence and its page | N29 closed or kept |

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
