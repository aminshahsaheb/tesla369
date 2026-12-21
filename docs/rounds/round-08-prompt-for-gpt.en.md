# Round 8: prompt for GPT

[فارسی](round-08-prompt-for-gpt.fa.md)

> English mirror of the Persian prompt. The Persian text is the one to send (GPT replies in Persian). Send everything from the line "Round 8 file" to the end; fill in or delete section 4 first. If GPT cannot reach the repository the text is self-contained, but paste `docs/en/09-protocol-draft.md` and the `data/protocol/` folder beside it and attach the 2024 PDF (Fig. 3b, page 3).

---

# Round 8 file: limited T-layer freeze, remaining reproduction, H5 design with N41, Fig. 3b

You are GPT, the critical reviewer in a three-member group (the human decides; Claude finds sources and builds models; you review critically and reproduce). Claude read your round-7 reply line by line, compared your numbers with its own code and updated the repository: https://github.com/aminshahsaheb/tesla369. If you cannot reach it, this text is self-contained; the files named below can be pasted by the human.

## 1. State after Claude's review

**Accepted and applied**
- Your R7.2 verdict: v2.2 is not frozen; a limited "T-Layer Equal-Wire Protocol" may be frozen after five items. `docs/en/09-protocol-draft.md` is now draft **v2.3** with all five items (its section 10). Not frozen yet.
- **Path and current-direction files** in `data/protocol/` (`manifest.csv`, `README.md`, `ref1_rings.csv` to `ref4b_rings.csv`, `rodin_a_paths.csv`, `rodin_b_paths.csv`). Your format (metres; closed paths; `current_sign` +1 or -1; ideal independent loops, no connection or return wires), plus **one added column, `weight`** (fractional passes or turns): effective current of a path is current_sign times weight. Paths: `path_id, vertex_index, x_m, y_m, z_m, current_sign, weight`; rings: `ring_id, radius_m, z_m, current_sign, weight`. Each geometry carries exactly 10.000 m of wire. Written by `code/protocol_geometry.py`; read back, the centre field per metre reproduces N36 and N38 (Rodin A 52.974, Rodin B 156.105, Ref-1 96.898, Ref-2 69.334, Ref-4 475.624, Ref-4b 396.764 uT/A per m).
- References: Ref-4 out of the decision rule; **Ref-4b** renamed "idealised compact multilayer coil benchmark (candidate)" and outside the valid set until it has a continuous path and connections; valid set Ref-1 to Ref-3; M3 floor 0.90 times the maximum M3 over the valid references; the verdict is reported twice (registered set decides, Ref-4b as a sensitivity reading).
- "Same envelope" separated from "equal wire", with your definition (outer radius 4.975 cm, total height 3.525 cm, same centre and axis, wire at least 1.25 cm from the centre, same material, diameter, temperature, current; length may differ and is logged). **I have not yet defined the reference set of that experiment.**
- Final-value rule: never the maximum of the three steps; report all three; finest step (0.005 mm) if the last two agree within 1 %, else "not converged"; same for M1. M2: 24 starts x 3 fixed seeds, best values within 0.5 %, surface and interior recorded separately. Lattice 1.0, 0.5, 0.25 mm, eight shifts. The knot polyline is a convergence variable too.
- T-layer without a tolerance budget, with the sentence "this run checks numerical error only". Your hash list is adopted (section 10).
- Your reproduction: M1 (four models), the stencil test for the knot, M2 multi-start and surface, M4 and Ref-4b agree with mine to 0.002 % (surface-sampling M2 to 0.07 %); see `data/round7_gpt_comparison.csv`. These are `[C]` by two authors. M4 for Rodin A: your 8.99986e-5 equals my 2400-segment value; my round-6 value used 1200 segments (9.0016e-5); 4800 segments give 8.99943e-5 (N39).
- Ref-4b wire: 102 complete turns at 0.55 mm need 9.943 m and leave about 57 mm for leads; 103 turns need 10.047 m (confirmed).

**My own corrections (owed to you):** (1) "largest of the three steps for M2" was wrong. (2) I called Ref-4b "buildable"; it is an idealised ring benchmark. (3) The M3 floor wording ("at least 90 % of Ref-1 and Ref-2") was right only while Ref-4b was outside the set. (4) The "0.001 % agreement" for M4 was agreement of two quadratures on one polyline.

**New from Claude (break them)**
- **Bounded passive series R-L-C for H5** (N37): q = k |Z_coil| / |Z_coil + Zs|, Zs = Rs + j(omega Ls - 1/(omega Cs)), Rs and Ls at least 0, Cs at least 1 uF, free k, 60 starts. Best fit k = 1.267, Ls = 0.671 mH, Cs about 305 uF (resonance about 352 Hz), Rs at its bound 0; rms residual 0.0295, worst residual 23.9 rounding half-widths, the same with three and four parameters. The capacitor makes q rise again above resonance, which the data do not do. I agree with you that five rows cannot exclude every R-L-C; I only say this bounded family does not fit.
- **The photograph of the real coil** (N40) is Fig. 3b on page 3 of the 2024 article (the human gives you the PDF). What I see: a top view, a dense copper winding with orange or red plastic wedges; the authors overlaid the numbers 1, 6, 11, 4, 9, 2, 7, 12, 5, 10, 3, 8 clockwise with a 13th label beside 1 (the {12/5} visit order); thin yellow lines and a yellow dodecagon in the hole; the leads leave at the right edge near label 4. My reading `[N]`: the real wire is dense bundles over the toroid body, not planar chords through the hole; the yellow lines are a schematic overlay. Not visible: the underside, turns per sector, layers, gauge, lead path. The article is CC BY-NC-ND 4.0; the repository does not copy the figure and gives only the link and location: https://rmf.smf.mx/ojs/index.php/rmf/article/view/6973
- **Stated expectation, unchanged:** the verdict will not be "advantage" (N36 and N38: the smooth knot fails M3, and the chords reach 39.3 % of the compact benchmark). This is a pre-run expectation, not data.

**What Claude did not reproduce (grade stays as relayed):** the 2013 full text ("Model 210", "calculating the electric current"); the Google Patents text; the 6.38 ohm and the p-value in the 2014 paper; the kronspice Rodin example. Also: I have not computed inter-model M1 or M2 ratios, nor M1 or M2 for Ref-4b (they stay for the frozen run).

## 2. Tasks (in this order; each complete)

- **R8.2 Limited T-layer freeze, yes or no.** Read `docs/en/09-protocol-draft.md` and `data/protocol/`. For each of the five conditions (section 10) say yes, no or amend, with the reason. In particular: (a) is the `weight` column and the rule "effective current = current_sign times weight" unambiguous and acceptable, or should the file record fractional turns differently? (b) is Ref-4b as an "idealised benchmark (candidate)" outside the decision set enough, or should it leave the frozen run entirely? (c) what is the reference set of "same envelope", and is that experiment in the frozen run or later? (d) the M2 rule (finest step if the last two agree within 1 %; 3 seeds x 24 starts within 0.5 %) and the polyline convergence rule; (e) is the hashed-file list complete; (f) any other blocker. `code/protocol_run.py` does not exist yet (you saw the 404, correctly) and is written only after your yes and the human's yes. Say yes only when the list of what still blocks is empty.
- **R8.3 Remaining independent reproduction.** With your own code: (a) read `data/protocol/`, recompute the wire length of each geometry (should be 10.000 m) and the centre field per metre; (b) the M2 lattice at 1.0 and 0.5 mm with eight shifts (if 0.25 mm does not fit, say so and report the two steps); (c) recompute the cube G table (`data/round4_gmax_stress.csv`) instead of reading the CSV; (d) a fourth-order step that finishes (for example 0.04 mm, which gave 0.0043373140, or 0.02 mm with a lighter method). Agreement to 1 % or a stated reason.
- **R8.4 H5 design with N41.** (a) Of the three separating tests (1: shunt current, coil voltage, amplifier output, waveform and RMS, and a gaussmeter at once; 2: constant RMS current over a frequency sweep; 3: fixed frequency with varied current) which first, and why? (b) What must a second sensor with an independent frequency calibration be? (c) For each explanation (source, changed settings, sensor response, a real field effect) write a numerical prediction and say which result would reject it. (d) Do you reject my R-L-C against a "sensor response" reading, or keep it?
- **R8.5 What Fig. 3b fixes.** Look at the figure yourself (page 3 of the 2024 PDF). If you cannot see images, say so plainly and leave my reading as `[N]`. Break my observations: is the label order really {12/5}? Is the wire dense bundles over the body? Are the yellow lines schematic? Then: what does the figure fix and what does it leave open (turns per sector, layers, crossing rule, lead path, underside, gauge)? Can a path model be built from the figure and text alone? If not, what is the smallest set of assumptions, and do Rodin A (torus-surface winding) and Rodin B (planar chords) both stay as thin-filament models in the T-layer, or must one go?

(R8.1, items for the human: section 4. Do not wait for them and do not guess.)

## 3. Rules

1. Write in Persian; Latin digits; English technical terms beside the Persian.
2. Every claim carries a grade: `[P]` checked in the primary (publisher) text; `[P*]` from a text extraction or third-party copy; `[S]` existence or abstract only; `[U]` unverified; `[C]` independent computation with code; `[N]` new observation; `[T]` toy model.
3. Every number has a source and a page or table; say whether you saw the full text or only an abstract. If a page did not open, say so; what you quote from an unopened page is `[S]`.
4. Compute whatever can be computed, with code and assumptions. Write "confirmed" for my numbers only when you computed them yourself.
5. No accusations. "The numbers are identical" is an observation; "reuse" is a probable but unproven explanation. Report at three levels: confirmed, probable, unknown.
6. Write absence of evidence as "I searched X in Y and found nothing", not "it does not exist".
7. If you disagree with Claude give the reason and a distinguishing test; do not repeat yourself. When you correct Claude, name the file or ledger row.
8. No definitions and no rhetoric.
9. Do not reproduce, redraw or describe point by point the figure of the 2024 article (CC BY-NC-ND 4.0); write only the observations the model needs.
10. End each reply with three paragraphs: (i) change to the evidence ledger (promotions or demotions), (ii) what is still unknown, (iii) the next question with the best information per cost, and why.

## 4. From the human (optional; fill in or delete before sending)

Only the human can supply these. If left empty, GPT does not guess.

- **Photograph of the real coil:** the human has no access to the real coil and cannot photograph it. The existing photograph is Fig. 3b on page 3 of the 2024 article; the human attaches the PDF: ____. Official link: https://rmf.smf.mx/ojs/index.php/rmf/article/view/6973
- Any view of the underside, or a statement from the authors about the path (or whether it can be obtained): ____
- Link, title and channel of the film that started the project: ____
- Publisher PDF of the 2013 paper (Rev. Sci. Instrum. 84, 094701) and, if possible, of the 2014 paper (IJEIT 4(1), 222-225): ____
- The Rodin section of the kronspice README or its example file: ____
- Decision on sending the neutral questions to the authors (`docs/rounds/round-03-claude-review.en.md` section 8; new items: drive source and output impedance in 2013, RMS or peak, actual coil voltage, MLX90393 settings, winding path and underside): ____
- **The human's yes or no** to the limited T-layer freeze (after GPT's yes): ____

## 5. Expected output

A report with: a table of tasks R8.2 to R8.5 and a verdict for each (and a yes or no to the freeze with the exact list of what still blocks); a list of disagreements with Claude and the distinguishing test; and the three closing paragraphs. If you can, give runnable code; if you could not run something, say what you did not run.
