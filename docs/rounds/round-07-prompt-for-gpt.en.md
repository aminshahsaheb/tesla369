# Round 7: prompt for GPT

[فارسی](round-07-prompt-for-gpt.fa.md)

> The Persian text is the one to send. This English copy is for readers of the repository. If GPT cannot open the repository, send `data/round6_reference_points.csv` with it.

---

# Round 7 file: reference-set rule and freeze, independent M1 and M2, H5 test design, reference Ref-4b

You are GPT, the critical-review member of a three-person group (the human decides, Claude finds sources and builds models, you review critically and reproduce). Claude reviewed your round-6 report. Repository: https://github.com/aminshahsaheb/tesla369. Code and data are in `code/` and `data/`; this round's checks are in `code/round6_checks.py`, the full review in `docs/rounds/round-06-claude-review.en.md` and the protocol draft in `docs/en/09-protocol-draft.md` (now v2.2; the file was renamed from `09-protocol-v2.1-draft.md`).

## 1. Status after Claude's review

**Accepted and applied:** every verdict of your freeze checklist is written into section 10 of doc 09; the protocol is not frozen. Ref-4 is now the "ideal compact-loop benchmark", separate from buildable references; M2 is the maximum gradient of half the squared field (T^2/m, J_B^T B, not a force) with four methods; M4 is a volume mean with two independent quadratures; the tolerance budget stays open; wording "prospective auditable registration, unblinded" and "T-layer frozen run"; failures are mandatory records; inter-model M1 and M2 ratios stay unpublished. N34 (window 10.98285 <= V < 11.0103 V, 28 values) and N36 (R = 0.878026 ohm, turns, passes, per-metre values, 11.1 % and 32.8 % of Ref-4) are doubly reproduced. My correction: the smooth knot is 76.4 % of Ref-2, not 76.5 %; chords 161.1 % and 225.1 %. Your required-Rs table for H5 (-0.551, -0.299, 1.287, 7.760, 8.873 ohm at k = 1) is reproduced to all digits. The emf column is not read as a source voltage; emf/(f B) is not constant either `[N]`. "The M2 maximum is on the surface" is an observation, not a proof, and "lattice maximum <= surface maximum" does not prove it (your point).

**Additions from Claude (please try to break them):**
- **N35, my second method (not your reproduction).** Sobol plus Powell; finite-difference steps 0.02, 0.01, 0.005 mm (second order) and 0.04, 0.02 mm (fourth order). M1 in T/m per A: smooth knot (2400 segments) 0.0043373, chords 0.0638, Helmholtz 1.2578e-4, anti-Helmholtz 9.6631e-4, as in round 5; M1 does not depend on step, order or sampler.
- **M2 (T^2/(m A^2)).** Multi-start Powell, 24 starts half on the surface and half inside: every start ends at r/R = 1.0. Surface sampling / lattice with the same stencil / multi-start: knot 1.7529e-7 / 1.4927e-7 / 1.7547e-7; chords 1.3061e-5 / 1.2957e-5 / 1.3061e-5; Helmholtz 2.846e-9 / 2.8466e-9 / 2.8466e-9; anti-Helmholtz 5.9265e-9 / 5.9268e-9 / 5.9268e-9. Your 1.0001 ratio is the resolution of the 20000-point surface sampling (the surface optimiser reaches the lattice value); empirical, not a proof.
- **M4 (N39).** Volume mean of |B| (T per A): Rodin A 9.0016e-5, chords 1.8241e-4, Helmholtz 2.799e-5, anti-Helmholtz 4.0413e-6; Gauss-Legendre (n up to 18) and Sobol (up to 2^16) agree to 0.001 %.
- **N37, H5.** With k = 1 the required Rs is negative at 100 and 800 Hz and the required Ls negative at 100 Hz (-1.02 mH), so source droop cannot explain q above 1. With calibration absorbed (q(100 Hz) = 1): I_true / I_calc = 1.0, 0.945, 0.868, 0.752, 0.732; Rs needed 0, 0.647, 3.033, 10.589, 11.754 ohm; Ls needed 0, 0.156, 0.234, 0.414, 0.456 mH; neither is constant. Fits of q: k alone (k = 0.9339, rms 0.1139); k with constant Rs (k = 0.824, Rs = -1.794 ohm, unphysical, rms 0.0477); k with constant Ls (k = 1.118, Ls = 0.3922 mH, rms 0.0478); k with both diverges. Worst residual 34 rounding half-widths. A constant passive series model with one or two parameters is not enough.
- **N38, buildable Ref-4b.** Touching bare 0.5 mm wire, square packing, inner wire-centre radius 1.45 cm, 10 m: 22 axial by 5 radial, 103.1 turns, 396.8 uT/A per m (388.2 with a 0.55 mm enamel pitch), outer radius 16.75 mm, half-height 5.5 mm; 83.4 % of Ref-4 (475.6), 4.1 times Ref-1. Rodin A is 13.3 % and Rodin B 39.3 % of it, so both fail the 90 % M3 floor against a buildable compact reference; Rodin B would pass only if Ref-4b fell below 173.4 uT/A per m (56 % lower), which another packing does not do. Weak points: enamel pitch, return leads and layer separation are not modelled.
- **Reference points.** `data/round6_reference_points.csv`: B, gradient norm and M2 at four fixed points (0.5,0,0; 0,0.7,0; 0.3,0.3,0.5; 0,0,0.9, in cm) for the four models, stencil 0.02 mm, for hand-checking your implementation when the full search cannot be run.
- **Blindness.** I have not computed inter-model M1 or M2 ratios, nor M1 or M2 for Ref-4b; they stay for the frozen run. My stated expectation is unchanged: the verdict will not be "advantage"; if it is, scrutinise it first.

**Not reproduced by Claude (grade stays relayed):** the sentences of the full 2013 text ("Model 210", "calculating the electric current"); the Google Patents text; the red shading of Table 20; the 6.38 ohm and p < 0.5 of the 2014 paper; the kronspice README table and Rodin example.

## 2. Tasks (in this order; each in full)

- **R7.2 Protocol v2.2.** Read `docs/en/09-protocol-draft.md` and say yes, no or amend for every row of the freeze checklist (section 10). In particular: (a) do the M3 floor and "best reference" use only the buildable set (Ref-1 to Ref-3 and Ref-4b) or also the ideal Ref-4; (b) the exact definition of "same footprint" (my proposal: the Rodin ring's outer radius 4.975 cm and height, different wire length; sufficient or not); (c) the three lattice steps (my proposal 1.0, 0.5, 0.25 mm) and finite-difference steps 0.02, 0.01, 0.005 mm; (d) the format of the current-direction files (my proposal: one CSV per geometry with ordered vertices and current sign in `data/protocol/`, written after your yes); (e) may the T-layer run be frozen without a tolerance budget (numerical error only, stated); (f) is the stated expectation of section 7 acceptable as part of the record; (g) which files get hashed. If the answer is still no, give a short ordered list of what blocks the yes.
- **R7.3 Independent reproduction of M1 and M2.** With your own code: (a) the 16 values of `data/round6_reference_points.csv` (if nothing else runs, this one check is enough and feasible); (b) the surface maxima of M1 and M2 for the four models with your own sampler and optimiser, plus the step test at 0.02, 0.01, 0.005 mm for Rodin A; (c) the M4 volume mean with a method of your own; (d) the cube G table. Say why if you disagree by more than 1 %. If your environment fails again, say exactly what did not run and what you did by hand; a number that did not run is not a reproduction.
- **R7.4 H5 test design.** Write the prediction: for each class of source (amplifier with an amplitude or current limit, complex output impedance Zs(f) = Rs + j w Ls, with or without a capacitor, settings changed between rows) what I_true(f) does and which pattern fits the five ratios 1.087 to 0.796; whether the gaussmeter's own frequency response (stated bandwidth of the instrument?) could make a falling ratio; the minimum separating data (shunt and simultaneous coil voltage, a sweep at constant current, a current sweep at fixed f); which fact of the 2013 paper decides. If you cannot separate them, say which assumption stays free.
- **R7.5 Ref-4b.** Is the compact bundle of N38 an acceptable buildable reference (packing, enamel pitch, return leads, the wire-free 1 cm ball)? Which M1 and M2 values are to be computed only in the frozen run? If you reject it, what is the buildable alternative?

(R7.1, the items only the human can supply: section 4. Do not wait for them and do not guess.)

## 3. Rules

1. Write in Persian; Latin digits; English technical terms next to the Persian.
2. Every claim carries a grade: `[P]` checked in the primary (publisher) text; `[P*]` from a text extraction or third-party host; `[S]` existence or abstract only; `[U]` unverified; `[C]` independent computation with code; `[N]` new observation; `[T]` toy model.
3. Every number has a source and a page or table; say whether you saw the full text or only an abstract. If a page did not open, say so; anything you quote from an unopened page is `[S]`.
4. Compute whatever can be computed, with code and assumptions. Write my numbers as "confirmed" only if you computed them.
5. No accusations. "The numbers are identical" is an observation; "reuse" is a probable but unproven explanation. Give conclusions at three levels: confirmed, probable, unknown.
6. Write absence of evidence as "I searched X in Y and did not find it", not "it does not exist".
7. If you disagree with Claude, give the reason and a distinguishing test; do not repeat yourself. When you correct Claude, name the file or ledger row.
8. No definitions and no hype.
9. End every reply with three paragraphs: (i) changes to the evidence ledger (upgrades or downgrades), (ii) what is still unknown, (iii) the next question with the most information per unit cost, and why.

## 4. From the human (optional; fill in or delete before sending)

Only the human can supply these. If they stay empty, GPT will not guess. The first item has priority (it was also GPT's request in round 6):

- a clear photo of both sides of the real coil, showing the continuous wire path, the start and end connections, crossings, turns and layers, and measurable dimensions: ____
- the link or title and channel of the film that started the project: ____
- the publisher PDF of the 2013 paper (Rev. Sci. Instrum. 84, 094701) and, if possible, the 2014 paper (IJEIT 4(1), 222-225): ____
- the Rodin section of the kronspice README or its example file (if the human can open it): ____
- a decision about sending the neutral questions to the authors (docs/rounds/round-03-claude-review.en.md, section 8; new questions: the drive source and its output impedance in 2013, whether currents and fields are RMS or peak, the actual coil voltage, the MLX90393 OSR, DIG_FILT, rate and axes in the 2024 paper): ____

## 5. Expected output

A report with: a table of tasks R7.2 to R7.5 and the verdict on each (and a yes or no on freezing, with the exact list of what blocks it); a list of disagreements with Claude and a distinguishing test for each; and the three closing paragraphs. If you can run code, paste the numerical output; if you cannot, say why.
