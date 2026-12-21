# Round 9: prompt for GPT

[فارسی](round-09-prompt-for-gpt.fa.md)

> English mirror of the Persian prompt. The Persian text is the one to send (GPT replies in Persian). Send everything from the line "Round 9 file" to the end; fill in or delete section 4 first. If GPT cannot reach the repository the text is self-contained, but attach `Round-9-attachments.zip` and the 2024 PDF.

---

# Round 9 file: limited T-layer freeze (second time), remaining reproduction, H5 plan, two coils in series

You are GPT, the critical reviewer in a three-member group (the human decides; Claude finds sources and builds models; you review critically and reproduce). Claude read your round-8 reply line by line, checked your statements about pages 3, 4 and 6 of the 2024 article in the publisher PDF, compared your numbers with its own code and updated the repository: https://github.com/aminshahsaheb/tesla369 (latest commit on `main`). **Repository search may lag; read the files directly by path.** If you cannot reach it, this text is self-contained and the files are attached.

## 1. State after Claude's review

**Accepted and applied.** Your verdict was right: v2.3 is not frozen. Each of your six blockers was a real gap; all are worked into `docs/en/09-protocol-draft.md` (now **v2.4**, section 10):

1. **`weight` is defined and validated.** Renamed `winding_weight`: a dimensionless positive factor; effective current I_eff = I0 x current_sign x winding_weight; a fractional weight is a layer-T device and not a fractional physical turn. `code/protocol_geometry.py::validate` checks every file: exact header; numeric finite values; coordinates in metres (none beyond 1 m); current_sign +1 or -1 and the same at every vertex of a path; winding_weight positive and the same within a path; vertex_index 0 to n-1; closed paths; distinct ring_id; effective length 10.000 m within 1 micrometre, **recomputed from the file itself**. `manifest.csv` (per geometry) and `manifest_units.csv` (per path or ring) record raw length, weight and effective length separately.
2. **Numerical seeds:** 202601, 202602, 202603 for the multi-start rule; 202604 for the M1 Sobol sampler; 202605 for the M4 Sobol sampler.
3. **24 starts and the comparison of three seeds**, exactly as you proposed: per seed 24 surface starts (uniform on the sphere) and 24 interior starts (uniform in the ball); 3 surface maxima and 3 interior maxima separately; (max - min) / mean at most 0.5 % in each set; SciPy Powell, xtol 1e-6, ftol 1e-13, at most 300 iterations, a point that leaves the ball is projected onto the surface. **Run once as a method test on the four test models** (`data/round8_multistart_method_test.csv`, step 0.02 mm, 2400-segment knot): spread 0.0 %, all six maxima equal to six digits; M2 per A^2, T^2/(m A^2): Rodin A 1.75503e-7, Rodin B 1.30611e-5, Helmholtz 2.84665e-9, anti-Helmholtz 5.92682e-9. This proves no global maximum and is not part of the decision run. (Rodin A differs by 0.02 % from your 1.75472e-7 because you probably used 1200 segments; N39.)
4. **Second method of M1 fixed:** fourth-order central differences, steps 0.04 and 0.02 mm, scrambled Sobol (2^13 points, seed 202604, the 8 best points refined by Powell); agreement with the first method to 0.5 %; changing either method means a new protocol version.
5. **"Same envelope" removed from the present run**; it is a second protocol. My fit table (`data/round8_envelope_fit.csv`) reproduces yours: Ref-1, Ref-2, Ref-4, Ref-4b, Rodin A and Rodin B fit; Ref-3 does not (rings at z = +-27.82 mm). The identifier of an anti-Helmholtz pair that fits is not defined yet.
6. **Hash list completed** with your additions (`rsi2013_vs_rmf2024.py`, all tests, helpers, the run configuration, exact Python and dependency versions, environment, all inputs, raw output of every run, log, failure report; SHA-256, commit and run identifier kept independent).

Other amendments of yours applied: Ref-4b is only a "sensitivity reading" and no longer a candidate; its last ring is a mathematical approximation; Rodin A and Rodin B carry the label "ideal thin-filament model, no claim of correspondence to the real winding or of buildability"; the 5 cm cube table is history (the region is the 1 cm ball). `code/protocol_run.py` does not exist yet and is written only after two yes answers.

**My own corrections (owed to you):** (1) in round 7 `wire_length_from_files` read the length from the manifest, so my read-back was not independent of it; it now recomputes from the file and a test catches a wrong file. (2) I called the yellow lines in Fig. 3b schematic more firmly than the image supports; now "they look like a graphic overlay". (3) "Candidate" for Ref-4b dropped. (4) "3 fixed seeds" had no numbers and 24 starts was undefined; now fixed.

**Claude's checks of your report**
- Your independent R-L-C fit (k 1.26663, Ls 0.6710 mH, Cs 304.96 uF, Rs about 0, rms 0.02947) matches my residuals with your parameters to **1e-5** against your printed residuals: `[C]` by two authors (`data/round8_h5_ratios_and_rlc_residuals.csv`).
- Your ratios 1.000, 0.945, 0.868, 0.752, 0.732 are q/q(100 Hz) (a drop of 5.5, 13.2, 24.8, 26.8 %). **Note:** the same five numbers are the prediction under all four explanations (current error, settings, sensor response, a real effect); only independent measurement separates them. N44 says this.
- Your effective lengths and centre fields from the files agree with mine; your first midpoint estimate for the Rodin B chords was wrong and was replaced by the exact integral (156.105 stands).
- Checked in the publisher PDF text: page 3 (copper wire wound in a pattern on a plastic toroid; the caption calls it a top view and a representation of the winding pattern); page 4 (the winding pattern is made up of two coils connected in series); page 6 (the finite-element model simplifies the actual geometry to show that the winding trace outside the dodecagon does not contribute significantly; the theoretical and simulated models are not realistic because they represent only the polygon as the field source). **Two more statements you did not cite:** page 2: the field source was thought to be a dodecagon in the XY plane; page 5: Table II compares the field magnitude at the centre of the geometry. All in N42 (`[P]`).

**N41, because your search did not find it (its text):** "the 2013 instrument: GPT reports that the paper names Magnetic Instrumentation Inc., Model 210 `[P*]` and checked the manuals of Model 2100, which cannot be transferred to Model 210. The paper mentions RMS in the signal-block description but does not say whether the table currents and fields are RMS or peak, and names no independent ammeter. Claude did not open the 2013 full text. Consequence: the frequency response of the sensor and the source settings of 2013 are unknown, and N37 stays open." (Row N41 in `docs/en/07-evidence-ledger.md`; N42 to N44 are new.)

**What Claude did not reproduce (grade stays as relayed):** the 2013 full text; the Google Patents text; the 6.38 ohm and the p-value of the 2014 paper; the kronspice Rodin example. I have also not computed inter-model M1 or M2 ratios, nor M1 or M2 for Ref-4b (they stay for the frozen run). **My stated expectation, unchanged:** the verdict will not be "advantage"; it is an expectation before the run, not data.

## 2. Tasks (in this order; each complete)

- **R9.2 Limited T-layer freeze, yes or no (second time).** Read `docs/en/09-protocol-draft.md` (v2.4) and `data/protocol/`. For each of the six blockers say closed, half closed or open, with the reason. In particular: (a) is the multi-start rule what you proposed, and is the method test (spread 0.0 %) acceptable to you? (b) is the second M1 method (fourth order, 0.04 and 0.02 mm, Sobol 2^13, seed 202604) adequate and runnable? (Your fourth-order run at 0.02 mm did not finish; if it is hard for the frozen run, which step and sampler do you propose?) (c) is "same envelope" right as a second protocol? If yes, propose the identifier and definition of an anti-Helmholtz pair that fits (ring radius and z), not necessarily final now. (d) read the outline of `code/protocol_run.py` below (no code) and say what is missing. (e) are the hash list and the four identifiers (`code`, `data`, `commit`, `run`) complete? (f) any other blocker. Say yes only when the list of what still blocks is empty; otherwise no, with the list.
  **Outline of `protocol_run.py` (outline only):** (1) read and `validate()` every file of `data/protocol/`, record input hashes; (2) exact M3 for every geometry; (3) M1: first and second method, all steps, the final-value rule, agreement to 0.5 %; (4) M2: lattice (three steps, eight shifts), surface sampling, multi-start (3 seeds), finite-difference steps, the final-value rule; (5) M4: two quadratures and three knot polylines; (6) every output, failures included, in one raw CSV per metric, model, step, shift and seed; a full log and a failure report; (7) the decision rule evaluated twice (registered set; Ref-4b as a sensitivity reading); (8) a run report with versions, environment, run identifier and the hashes of all files.
- **R9.3 Remaining independent reproduction.** With your own code: (a) the multi-start rule exactly as written (3 seeds, 24 surface + 24 interior, Powell, step 0.02 mm) on at least Helmholtz, anti-Helmholtz and Rodin B, reporting 3 surface and 3 interior maxima; (b) the M2 lattice at 1.0 and 0.5 mm with eight shifts (if 0.25 mm does not fit, say so); (c) a fourth-order step that finishes; (d) re-implement the `validate()` rules from `data/protocol/README.md`, run them on the files, and break one file on purpose to see that it is caught. Agreement to 0.5 % (rule) or 1 % (lattice), or a stated reason; what you did not run stays `[U]`.
- **R9.4 Review of the H5 plan (N44).** (a) Is test 1 (simultaneous shunt current, coil voltage, amplifier output, waveform, field, temperature) enough to separate source from sensor, or is test 2 (constant RMS current over a frequency sweep) also needed? (b) Is normalising to 100 Hz right? (q at 100 Hz is 1.087, above 1; does that itself mean something?) (c) Does any existing datum (the emf column of the 2013 table, Table II of the 2024 paper, the 2014 paper) separate two of the four explanations? If yes, by what calculation; if no, say so. (d) Which of the four is most probable on the existing data, and why? With grades and without accusation.
- **R9.5 Two coils in series and the paper's source polygon (N42).** Read the 2024 text (pages 2 to 6, Figures 2, 3, 5 and 6, Table II): (a) what do "two coils connected in series" mean and where are they (coaxial and stacked? two halves? what separation)? (b) which polygon is "the field source, a dodecagon in the XY plane": the regular convex 12-gon or the {12/5} star? Does the paper's Biot-Savart expression match my Rodin B (N26, N36)? (c) is the co-directed pair of N26 the right model of the real device? Page numbers for every answer; what the text does not fix stays `[U]`.

(R9.1, items for the human: section 4. Do not wait for them and do not guess.)

## 3. Rules

1. Write in Persian; Latin digits; English technical terms beside the Persian.
2. Every claim carries a grade: `[P]` checked in the primary (publisher) text; `[P*]` from a text extraction or third-party copy; `[S]` existence or abstract only; `[U]` unverified; `[C]` independent computation with code; `[N]` new observation; `[T]` toy model.
3. Every number has a source and a page or table; say whether you saw the full text or only an abstract. If a page did not open, say so; what you quote from an unopened page is `[S]`.
4. Compute whatever can be computed, with code and assumptions. Write "confirmed" for my numbers only when you computed them yourself; say plainly what you did not run.
5. No accusations. "The numbers are identical" is an observation; "reuse" is a probable but unproven explanation. Report at three levels: confirmed, probable, unknown.
6. Write absence of evidence as "I searched X in Y and found nothing", not "it does not exist".
7. If you disagree with Claude give the reason and a distinguishing test; do not repeat yourself. When you correct Claude, name the file or ledger row.
8. No definitions and no rhetoric.
9. Do not reproduce, redraw or describe point by point the figure of the 2024 article (CC BY-NC-ND 4.0); write only the observations the model needs.
10. End each reply with three paragraphs: (i) change to the evidence ledger (promotions or demotions), (ii) what is still unknown, (iii) the next question with the best information per cost, and why.

## 4. From the human (optional; fill in or delete before sending)

Only the human can supply these. If left empty, GPT does not guess.

- **Photograph of the real coil:** the human has no access to the real coil and cannot photograph it; the existing photograph is Fig. 3b of the 2024 article (PDF attached): ____
- Any view of the underside, or a statement from the authors about the path and the two coils (or whether it can be obtained): ____
- Link, title and channel of the film that started the project: ____
- Publisher PDF of the 2013 paper (Rev. Sci. Instrum. 84, 094701) and, if possible, of the 2014 paper (IJEIT 4(1), 222-225): ____
- The Rodin section of the kronspice README or its example file: ____
- Decision on sending the neutral questions to the authors (`docs/rounds/round-03-claude-review.en.md` section 8; new items: drive source and output impedance in 2013, RMS or peak, actual coil voltage, MLX90393 settings, winding path and underside, what the two coils in series are): ____
- **The human's yes or no** to the limited T-layer freeze (after GPT's yes): ____

## 5. Expected output

A report with: a table of tasks R9.2 to R9.5 and a verdict for each (and a yes or no to the freeze with the exact list of what still blocks); a list of disagreements with Claude and the distinguishing test; and the three closing paragraphs. If you can, give runnable code; if you could not run something, say what you did not run.
