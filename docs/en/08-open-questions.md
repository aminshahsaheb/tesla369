# 08 Open questions

Ordered by information gained per unit cost. "Decision rule" says what result would change the ledger.

## Closing status (2026-12-26)

The sections below record each round as it stood then. The final state is this one.

* **R12.1 closed:** the owner closed the theory layer. [10](10-summary.md) is the answer to Q7.2.
* **R12.3 open:** whether to send the letter to the authors is the owner's decision.
* Everything else that reads "open" below is **parked, not answered**:

| What it needs | Parked questions |
|---|---|
| an answer from the authors | R3.3 and R4.4 (theory and simulation columns), R4.5 (one device or two), R10.5 (which polygon, which aperture) |
| the real coil or instruments | R3.5, R5.3, R6.4 and R9.4 (H5), R8.5, Q3.2 for a buildable coil, Q3.4, Q3.5, Q5.1 |
| a biological laboratory | Q4.3, Q4.5, Q5.2 |
| sources not obtained | R3.2 (publisher PDF of the 2013 paper), R3.8 (kronspice Rodin example), R3.9 and R4.6 (patent record), R3.10 (the film), Q2.1, Q2.2 |
| work not done | Q1.3, Q1.4, Q5.3, Q6.1, Q6.2 (no separate bias audit; [11](11-closing.md) lists the errors found), Q7.1 (no separate ranked matrix; the ledger stands in its place) |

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

## Round 9 (status after review)

| ID | Question | Status |
|---|---|---|
| R9.1 | Human items (underside, authors' statement on the path, film, 2013 and 2014 PDFs, kronspice, neutral letter, yes or no to the freeze) | **open (human)**: nothing new arrived; the human has no access to the real coil (recorded). GPT again names the most useful outside datum: photographs or a drawing of both sides of the real winding with the continuous path and the start and end connections; R10.1 |
| R9.2 | Protocol draft v2.4: yes or no to the limited T-layer freeze | **GPT: no, not yet.** Of the six round-8 items GPT found some half closed and named faults in the implementation: validation of bad content, seeds in code against seeds in the draft, a missing dependency, the multi-start test, run records, the lattice. Claude reproduced every one; all are worked into v2.5 ([09](09-protocol-draft.md), section 10; N47); not frozen; R10.2 |
| R9.3 | Remaining independent reproduction | **partly closed**: GPT reproduced with its own code the multi-start rule (3 models), the lattice sensitivity and the fourth-order M1 (3 models) (`[C]`, N47). Not run by GPT: Rodin A in all of it, M2 at the steps 0.01 and 0.005 mm, the final M4, a re-implementation of `validate`; R10.3 |
| R9.4 | H5 plan review | **partly closed**: GPT keeps the plan; no existing datum separates the four explanations; keep the raw q and q/q100; the `fem` column is not to be read as a voltage (N48); R10.4 |
| R9.5 | Two coils in series; which polygon is the paper's source | **partly closed**: page 4 says two coils in series and gives no position, spacing or relative direction. The paper builds its polygon two ways: Fig. 1 a convex dodecagon, Fig. 2 with Eqs. 8 and 9 the chord P1 to P6 at 150 degrees; GPT's "convex, not {12/5}" is too firm; the printed forms of Eqs. 1 to 7 and the aperture arithmetic are noted (N45, N46); R10.5 |

## Round 10 (status after review)

| ID | Question | Status |
|---|---|---|
| R10.1 | Human items (underside or a statement on the path, film, 2013 and 2014 publisher PDFs, kronspice, neutral letter, yes or no to the freeze) | **open (human)**: nothing new arrived; R11.1 |
| R10.2 | Protocol draft v2.5: yes or no to the limited T-layer freeze | **GPT: no.** Computed models carried no `winding_weight` and Ref-1 was missing (N49); settings still hard-coded; lattice and interior checks incomplete; no runner. All worked into v2.6, with a rehearsal run; Claude also found a near-axis error in its own loop field (N50); not frozen; R11.3 |
| R10.3 | Remaining independent reproduction | **mostly closed**: GPT recomputed M1 to M4 of Rodin A, Rodin B and Ref-1 to Ref-3 with its own kernel and wrote its own validator; Claude's run agrees to 0.00003 % (N51). Not computed by GPT: Ref-4, Ref-4b, the lattice beyond Rodin A at 1 mm |
| R10.4 | H5: cheapest test; does existing data separate two explanations | **closed as a question, open as a measurement**: no existing datum separates the four explanations; three instruments named (multichannel oscilloscope with differential probes, calibrated non-inductive shunt, independent wideband magnetometer), two stages (N44, N48). GPT's 2014 reading checks out in search extracts, 6.38 ohm included (N48) |
| R10.5 | The paper's polygon and Eq. 6 | **mostly closed**: both agree the paper builds the polygon two ways and does not say which enters Eq. 6 (N45); Eq. 6 as printed fails the zero-divergence and far-field tests (N46). Open: which polygon and what aperture the authors used (needs the authors) |

## Round 11 (status after review)

| ID | Question | Status |
|---|---|---|
| R11.1 | Human decision: close the theory layer as it stands, or a post-hoc v3 | **open (human)**: no answer yet. GPT does not sign for the human and recommends keeping N52 and N53 outside the rule; R12.1 |
| R11.2 | Red-team the two exploratory tests | **mostly closed**: GPT reproduced both with its own code; Rodin A's 18 % does not survive other radii (0.59 at 0.5 and 0.75 cm, 7.4 at 1.2 cm); no buildable control with Rodin B at 1.10 or more. Claude added that it also depends on how the passes lie (N54) and narrowed what the twin bounds (N55); R12.2 |
| R11.3 | Code review and the two wording gaps | **closed**: three integrity faults, all true and fixed (N56); no fault found in the loop-field series or the kernel; GPT ran 11 tests, not the suite. "No advantage" reading settled; "stability under geometry" still undefined (R12.1) |
| R11.4 | The next question with the most information per cost | **GPT: a neutral letter to the authors.** Claude agrees; a draft with checked premises is in [`docs/letters/`](../letters/authors-2024-draft.en.md); sending it is the human's act (R12.3) |

## Round 12 (status after review)

| ID | Question | Status |
|---|---|---|
| R12.1 | Human decision: close the theory layer | **open (human)**: GPT and Claude both recommend closing it as a retrospective, exploratory, non-blind study; a ten-line summary is drafted in [10](10-summary.md) |
| R12.2 | Break N55 and the spacing test | **closed**: GPT found no counterexample and reproduced 0.97; it showed that the copies overlap, and offered a six-turn candidate at 1.31. Claude confirmed both and ran four more layouts (N57): 1.07 to 1.85 over the twin, no verdict changes |
| R12.3 | Send the letter to the authors | **open (human)** |

## Round 13 (status after review)

| ID | Question | Status |
|---|---|---|
| R13.1 | Independent check of the whole-turn layouts (N57) | **closed**: GPT reproduced the ribbon and the radial stack within 0.013 % |
| R13.2 | Does each line of the summary follow from the rows it cites | **closed**: GPT asked for tighter wording; taken up in [10](10-summary.md) except where its own wording was wrong |
| R12.1 | Human decision: close the theory layer and approve the summary | **closed (2026-12-26)**: the owner closed it |
| R12.3 | Send the letter to the authors | **open (human)** |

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
