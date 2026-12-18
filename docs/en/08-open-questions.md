# 08 Open questions

Ordered by information gained per unit cost. "Decision rule" says what result would change the ledger.

## Round 3 (next)

| ID | Question | Method | Decision rule |
|---|---|---|---|
| R3.1 | Does the 2024 paper cite the 2013 paper, and is the coil the same device? | read the full 2024 text and reference list from the publisher's PDF; look for any pointer to the earlier device | confirm or retire N7; if a pointer exists, N1 becomes "same device re-reported" |
| R3.2 | Do the 2013 values in `data/` match the publisher's typeset Table I? | compare every number with the publisher's PDF | mismatch: fix data, rerun, update N1-N5 |
| R3.3 | What explains the non-constant B/I of the 2024 theory and simulation columns? | candidate models: frequency-dependent theory, finite-length effects, rounding, different sensor position; compute each model's prediction for the three rows | a model that reproduces all six numbers within rounding wins; otherwise keep the anomaly open |
| R3.4 | Reproduce T(5,12) independently and reconcile 205.6 vs 179.9 uT/A | share code and parameters (wire diameter, bundle, discretisation); run convergence tests | agreement within 5 % retires the discrepancy; otherwise list the assumption that differs |
| R3.5 | Are turns, diameter and R=6.83 ohm mutually consistent? | read the 2013 text: is R measured at the coil or at the driver; wire gauge; leads | consistent: close N6; inconsistent: report neutrally |
| R3.6 | Was temperature measured in the 2013 and later experiments? | read Methods | none: heat is an uncontrolled confounder |
| R3.7 | Get n per group, tests, blinding and sham from the full texts of 2013, 2014, 2018, 2021, 2022 | full-text reading, table of quality | upgrade or downgrade B1-B5 |
| R3.8 | What does kronspice actually compute? | read its code and licence (GPL-3.0 or commercial); do not copy code | confirm or retire E10; kronspice is never treated as independent validation |
| R3.9 | Patent WO2025178482A1: what does it claim? | open it on a patent office site; summarise claims | upgrade from `[U]` or retire |
| R3.10 | Name or link of the film that started the project | ask the repository owner | without it, film claims stay unchecked |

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
