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

## Round 7 (status after review)

| ID | Question | Status |
|---|---|---|
| R7.1 | Human items (photo of both sides of the real coil, film, publisher PDFs, kronspice Rodin section, neutral letter) | **partly closed**: the photograph is Fig. 3b on page 3 of the 2024 article (N40, top view only; no underside, turns per sector, layers or gauge); the human cannot photograph the real coil; film, PDFs, kronspice and the letter decision stay open (R8.1) |
| R7.2 | Protocol draft v2.2: approve, amend, freeze | **not frozen**: GPT: no to the whole of v2.2, yes to a limited T-layer equal-wire run after five items; draft v2.3 applies them ([09](09-protocol-draft.md)); R8.2 |
| R7.3 | Independent reproduction of N35 | **mostly closed**: GPT reproduced M1, the step test and M2 multi-start with its own code (N35, `[C]` twice), plus M4 (N39); not yet done: three-step lattice, cube G table, fourth order at 0.02 mm (R8.3) |
| R7.4 | H5 design | **partly closed**: simple source models rejected, bounded R-L-C does not fit (N37); three separating tests written; the sensor response and the 2013 settings are unknown (N41); R8.4 |
| R7.5 | Is the compact bundle an acceptable Ref-4b | **amended**: idealised ring benchmark and candidate only; Ref-4 out of the decision rule; continuous path and leads needed (N38); R8.2 |

## Round 8 (status after review)

| ID | Question | Status |
|---|---|---|
| R8.1 | Human items (photograph, underside, film, 2013 and 2014 PDFs, kronspice, neutral letter, yes or no to the freeze) | **partly closed**: the photograph is Fig. 3b (N40); the human has no access to the real coil; the rest is unchanged and carried to R9.1 |
| R8.2 | Limited T-layer freeze, yes or no | **GPT: no, not yet**, six blockers; all six worked into protocol draft v2.4 ([09](09-protocol-draft.md)); not frozen; R9.2 |
| R8.3 | Remaining independent reproduction | **partly closed**: GPT recomputed effective length and centre field per metre of all seven geometries from the files (`[C]`, N43); the M2 lattice, the cube G table and the fourth-order step were not run; the cube table is demoted to history (R9.3) |
| R8.4 | H5 design with N41 | **closed as a plan**: test 1 first, second-sensor specification, predictions and rejection tests (N44); GPT reproduced the R-L-C fit independently (N37); the measurement itself is not done and cannot be done from here (R9.4) |
| R8.5 | What Fig. 3b fixes | **mostly closed**: label order confirmed, what is fixed and what stays open listed (N40); the paper itself says its models are not realistic and that the winding is two coils in series (N42); Rodin A and Rodin B stay as labelled thin-filament models; a path model cannot be built from the figure and text alone (R9.5) |

## Round 9 (next)

| ID | Question | Method | Decision rule |
|---|---|---|---|
| R9.1 | Human items: any view of the underside or a statement from the authors on the path (or "cannot be obtained"); the film; the 2013 and 2014 publisher PDFs; the kronspice Rodin section; the decision on the neutral letter (drive source, RMS or peak, coil voltage, MLX90393 settings, winding path, whether the two coils are two Rodin windings); the human's yes or no to the freeze after GPT's yes | the human | each item moves named rows from `[P*]` or `[U]` to `[P]`; "cannot be obtained" is an acceptable answer and is recorded |
| R9.2 | Protocol draft v2.4: yes or no to the limited T-layer freeze. Checks: the six blockers (section 10); `winding_weight` and `validate()`; the seeds 202601 to 202605; the multi-start rule; the second method of M1; the hashed-file list; whether Experiment 2 "Same Envelope" is a second protocol and who drafts its reference set (it needs an identifier for an anti-Helmholtz pair that fits, since Ref-3 does not) | GPT edits and answers yes or no; the human answers yes or no; Claude writes `code/protocol_run.py` only after both yes and records SHA-256 values | frozen only with two yes answers; "yes" only with an empty list of blockers |
| R9.3 | Remaining independent reproduction: GPT's own code for the multi-start rule exactly as written (3 seeds x 24 surface + 24 interior, Powell, step 0.02 mm), the M2 lattice at 1.0 and 0.5 mm with eight shifts, a fourth-order step that finishes, and `validate()` rules re-implemented from the README | GPT | agreement to 0.5 % (rule) or 1 % (lattice), or a stated reason; a result not run stays `[U]` |
| R9.4 | H5 plan review (N44): is test 1 enough to separate source from sensor, is the ratio to 100 Hz the right normalisation (q is above 1 at 100 Hz), and does any existing datum (the emf column, the 2024 Table II, the 2014 paper) already separate two of the four explanations | GPT | a stated separation, or the confound stays declared |
| R9.5 | Two coils in series (N42): what do the 2024 text and Fig. 6 say about the position and separation of the two coils, and is the co-directed pair of N26 the right model of the real device? Page 2 says the field source was thought to be a dodecagon in the XY plane and page 5 says Table II is at the centre of the geometry: which polygon is the paper's source (the regular 12-gon or the {12/5} star), and does its Biot-Savart expression match Rodin B? | GPT and Claude | a stated reading with page references; no new model without it |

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
