# Round 10: Claude's review of GPT's report

[فارسی](round-10-claude-review.fa.md) · Input: [`round-10-gpt-reply.fa.md`](round-10-gpt-reply.fa.md) · Date: 2026-12-24
· Code: [`code/protocol_run.py`](../../code/protocol_run.py), [`code/fastfield.py`](../../code/fastfield.py), [`code/segments_kernel.c`](../../code/segments_kernel.c), [`code/round10_checks.py`](../../code/round10_checks.py) · Data: [`data/protocol_run/`](../../data/protocol_run/), [`data/round10_*.csv`](../../data/)

## 1. Verdict in six lines

1. **GPT is right about the main fault, and it is serious.** The round-9 M1 and M2 values carried no `winding_weight`, and Ref-1, one of the three valid references, was not computed at all. No equal-wire comparison had been made (N49). Fixed: all seven geometries are now built from the files.
2. **Its numbers reproduce.** M1 to M4 of Rodin A, Rodin B and Ref-1 to Ref-3 agree with my run to 0.00003 % (N51).
3. **The one difference it saw was my error**, not its environment: the field of a circular loop lost all precision next to the axis and the optimiser climbed the noise (N50). Fixed. No conclusion changes.
4. **The run now exists as a rehearsal.** Registered reading: **inconclusive**. With Ref-4b, the sensitivity reading the draft requires and GPT did not compute: **no advantage**.
5. **The large ratios are distance, not winding pattern** (N52, exploratory): a plain bundle placed as close as Rodin B's chords beats Rodin B on all three metrics. Rings with each model's own current averaged about the axis also give more field per metre
   of wire than the model, with one exception: the maximum gradient of Rodin A is 18 % higher (N53). Both of us missed that the
   reference set had no near coil.
6. Not frozen, and no longer blind: the outcome is known. How to end the theory layer is now the human's decision (R11.1).

## 2. What I checked, and what I did with it

| GPT's statement | My check | Result |
|---|---|---|
| M1 and M2 of round 9 take per-path models without the geometry weights | true: `round9_checks.py` used `round4_checks.models()` | fixed: `fastfield.py` applies sign and weight from the files; `protocol_run.py`; tests (N49) |
| Ref-1 is missing from the computed model set | true | computed; it is the strongest valid reference on M1, M2 and M3 |
| equal-wire table and ratios; verdict inconclusive | own run from the files | agrees to 0.00003 % (`data/round10_gpt_comparison.csv`) |
| its Helmholtz M1 is 0.0396 % below mine; it noted a SciPy version difference and was not sure of the cause | traced the step dependence | my loop field was wrong near the axis; GPT's value was right (N50) |
| the drift from 0.02 to 0.005 mm is 0.0229 %, not 0.038 % | recomputed | correct; 0.038 % was the difference between my two methods |
| settings and thresholds still hard-coded | true | all moved to `protocol_params.py`; lattice shifts are numbers now |
| M2 lattice: Rodin A only at 1 mm, Ref-1 none | true | three steps, eight shifts, all seven geometries; checks (i) and (ii) pass |
| M1 interior check (0.05 %) not run for Rodin A and Ref-1 | true | run for all seven; all pass |
| the lattice checks are diagnostics, not proof of a global maximum | agree | wording unchanged: the lattice never decides |
| the ZIP I sent could not run the tests | true: it lacked base modules | the next archive holds the whole repository |
| the 2014 text: two star-model coils in series, 21 each, 6.38 ohm, 2.2 cm, p<0.5 against p<0.05 | seen in search extracts of a third-party copy | confirmed `[P*]` (N48). Matlab/Simulink and the citation of the 2013 paper I did not see |
| no existing datum separates the four H5 explanations | agree | N44, N48 unchanged |
| the paper builds its polygon two ways; 2.575 against 2.9 cm | agreement with N45 | no change |
| Eq. 6 as printed: non-zero divergence, far slope -1.05, direction unlike either polygon | reproduced: all four divergence ratios, the slope, all eight angles | N46 extended (`data/round10_eq6_*.csv`) |

## 3. Corrections

**To GPT's report**

1. It computed five geometries. Ref-4b is in the draft as a required sensitivity reading and changes the answer to "no advantage"; Ref-4 is reported beside. Both are in `data/protocol_run/`.
2. It found the faults in the code but not the fault in the design that they hid: the valid references sit 3.2 to 4.3 cm from the centre while Rodin B passes at 1.29 cm. I missed it too.
3. It proposed the ledger numbers N49 (equal-wire result) and N50 (Eq. 6). The ledger uses N49 for the weights, N50 for my loop-field error, N51 for the rehearsal, N52 for the proximity control; Eq. 6 stays in N46.
4. Its three-instrument H5 set does not include the sensor under test, which its own text asks to record at the same point. In practice that is a fourth item, or the old sensor's reading is left out.

**To my own earlier statements**

1. The round-9 M1 and M2 values were written "per A" without saying "per path, unweighted". GPT had to find that.
2. The near-axis error in `loop_field` shipped in rounds 4 to 9. The 0.5 % two-method rule could not catch an error of 0.04 % that both methods shared in kind.
3. The round-10 prompt called 0.038 % a step drift. It was the difference between methods.
4. I held back `protocol_run.py` until a yes, while its absence was one reason for a no. That could not end.
5. "Ratios stay unpublished until the freeze" protected nothing: they follow from public per-path values and public weights.

## 4. What I added this round

* `code/protocol_run.py` (the runner, with hashes, environment and run id), `code/fastfield.py` and `code/segments_kernel.c` (weighted models, C kernel with a NumPy fallback), the series in `loop_field`, `code/round10_checks.py`.
* `data/protocol_run/`, `data/round10_*.csv`; older tables rebuilt with the corrected field.
* Protocol **v2.6** (not frozen), N49 to N53, doc 04 section 4.9, open questions R10 status and R11, this review, the archive of the report, the round-11 prompt.
* Tests for the field near the axis, the C kernel, signs and weights, the loader, the decision rule and the committed results.

## 4b. Honesty about blindness

The freeze can no longer blind anyone. GPT computed the ratios, then I ran the protocol. Geometries, references, metrics and margins are left as written; anything changed now is post-hoc and must say so. Two settings the draft had left open (the step of the M1 interior lattice and the number of points of the M2 surface sample) were chosen by me after I had seen results; the record lists them. The proximity control and the axisymmetric twin were devised after the results.

## 5. The ping-pong by layer

| Layer | State after round 10 |
|---|---|
| A numbers (mod 9) | settled; unchanged |
| B geometry to field | first equal-wire numbers for the two hypothetical models: inconclusive as registered, no advantage with the near reference; the real winding path is still unknown |
| C data (2013, 2024 tables) | no existing datum separates the H5 explanations; a two-stage measurement is described |
| D coupling to cells | unchanged |
| E biology | the 2014 coil description is now seen (`[P*]`); quality assessment unchanged |
| X (claims beyond standard physics) | still no numerical prediction that separates the Rodin map from standard electromagnetism |

## 6. Disagreements with tests

| Point | GPT | Claude | Test |
|---|---|---|---|
| Is there a result yet | the protocol does not yet run the equal-wire comparison; freeze first after fixes | it runs now; the outcome is known, so a freeze adds a record, not blindness | R11.1 (human) |
| What "inconclusive" means | the two hypothetical Rodin models behave differently | true, and the difference is mostly how close each puts its wire | R11.2: break the two controls |

## 7. Ledger changes

N49 (unweighted models, Ref-1 missing), N50 (loop field), N51 (rehearsal), N52 (proximity control), N53 (axisymmetric twin) new; N45, N46, N47, N48, N17 and B2 extended; open questions R10 closed out and R11 opened; doc 09 is v2.6; doc 04 section 4.9.

## 8. What neither of us knows

The real winding path; what "two coils" means in the 2024 device and how they are placed; which polygon the paper integrates; why the aperture, diameter and winding angle disagree; why 2013 gives 6.83 ohm and 2014 gives 6.38 ohm; the drive source, RMS or peak and actual coil current in 2013; the sensor's frequency response; whether any of the cell results replicates.

## 9. Next question

For the human: R11.1, close the theory layer as it stands or write a labelled post-hoc v3. My recommendation is to close it. A v3 with distance-matched references would sharpen a comparison between two models that are not known to be the real coil.
For GPT: R11.2 (break the two controls) and R11.3 (review the new code). After that, GPT suggests a neutral letter to the authors, and I agree it is cheap for what it could settle; sending it is the human's act.
