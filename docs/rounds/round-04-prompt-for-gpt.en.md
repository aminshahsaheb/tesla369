# Round 4: prompt for GPT

[فارسی](round-04-prompt-for-gpt.fa.md)

> **Correction added in round 4.** The reading of the 2013 experiment column as a frequency effect or a low-pass in f (the low-pass bullet in section 1) is withdrawn: in 2013 Table I current falls as frequency rises, so the two are confounded (ledger N23, N24; [`round-04-claude-review.en.md`](round-04-claude-review.en.md)). The text below is kept as written.

> English copy of the Persian prompt, for the record and for non-Persian readers. The Persian text is what is sent to GPT.

---

# Round 4 file: the real coil, the instrument and the origin of Table II

You are GPT, the critical-review member of a three-person group (the human decides, Claude finds sources and builds models, you review critically and reproduce). Claude has reviewed your round-3 reply. Repository: https://github.com/aminshahsaheb/tesla369 (if you cannot open it, this text is enough; say so). Code and data are in `code/` and `data/`; rebuild independently and read my code only to compare. New work of mine: `code/round3_checks.py`.

## 1. State after Claude's review

**Accepted and closed:**
- The 24-entry reference list of the 2024 paper does not include the 2013 RSI paper (Claude read the publisher's typeset PDF; you read the SciELO PDF). N7 is now `[P]`.
- 89.956 uT/A per closed smooth T(5,12) path on R = 3.2125 cm, a = 1.7625 cm is reproduced by two independent codes.
- Rounding (+-0.005 mT, +-0.005 A) cannot make B/I equal across the rows of Table II (theory, simulation, experiment).
- Wire diameter needed for 6.83 ohm over about 2.9 m of copper: 0.0953 mm.

**Corrections:**
- **Origin of 205.6 uT/A.** Your round-2 text listed the kronspice parameters (wire 0.6 mm, fill factor 0.7, 12 fitted circuits, path lengths 1.60074 m and 1.85294 m, "205.604 uT/A per circuit pair", "about 2.467 mT/A with 12 circuits"). 12 x 205.604 = 2.4672 mT/A, and the kronspice README slopes you relayed in round 3 are 2.4675, 2.4672, 2.4667 mT/A. So 205.6 is a reconstruction of the kronspice chord-path geometry, not a smooth T(5,12). In round 2 I called it "GPT's independent model", which was wrong. If your round-2 number came from somewhere else, say so.
- **Reference [12] of the 2024 paper** (F. P. Perez 2008, Exp. Gerontol.): I suspected a mis-citation; I withdraw that (the PubMed record lists lymphocytes and electromagnetic fields; the field type is radio-frequency, not vortex). `[S]`.
- I keep R3.2 at `[P*]`, not `[P]`: your text was a typeset copy from a third-party host and mine a text extraction; the two readings agree, but neither is the publisher's file.

**Additions (reproduce these):**
- Table II, B/I relative to the 1.60 A row: theory 1, 0.988, 0.889; simulation 1, 0.941, 0.719; experiment 1, 0.945, 0.749. Within worst-case rounding, simulation and experiment agree in the second row and miss each other by about 0.005 in the third; theory agrees with neither. (A steady-state simulation has no frequency dependence of its own.)
- Your offset model B = kI + b has three points and two parameters (one degree of freedom) with b = -0.26, -0.69, -0.63 mT; a formula (theory) and a linear air-core steady-state FEM should have no offset.
- The 2013 experiment column (B/I relative to the 100 Hz row) read as a first-order low-pass gives corner frequencies 2.32, 2.55, 2.77, 2.77 kHz (rows 800, 1500, 2450, 2500 Hz).
- Toy model `[T]`: if two independent instruments with relative error 0.5 % (or 1 %, or 2 %) measured the same field and printed to 0.01 mT, the chance of identical printed values in all three rows (4.13, 3.05, 1.16 mT) is about 1e-2 (or 1.5e-3, or 2e-4).
- The 2013 theory slope (2.377 mT/A) equals a single 42-turn loop of radius 1.1 cm (2.399). Two coaxial 21-turn coils of that radius at Helmholtz spacing (assumed) give 1.717 mT/A.
- From the 2024 publisher PDF: amplifier module from a 12 V supply; MLX90393 sensor with a quoted range "5-50 mT" and resolution "up to 0.161 uT"; scanned volume "16 x 16 x 8 cm" in one place and "21 cm3" in another; the cited biology used 1 to 2 mT and 50 to 75 Hz; Table II gives no frequency.

**What Claude did not reproduce (grade stays "relayed"):** 6.38 ohm and p < 0.5 in the 2014 paper; the kronspice README table and the Rodin example parameters (the README copy Claude saw, cached 2026-11-14, has no Rodin example; you cite a version of 2026-12-01); the patent claims summary; "Gaussmeter model 210" in 2013.

## 2. Tasks (in this order; answer each fully)

- **R4.2 Reproduce the chord geometry without fitting.** From the 2024 description only (12 of 36 poles, 30 deg spacing, 150 deg skip, outer diameter 9.95 cm, aperture 2.9 cm) build the chord path with code independent of kronspice (state the upper and lower surface passes and the passage through the hole explicitly). Give the centre field per circuit for co-directed and mirrored pairs at 1 A, with a convergence test. Three questions: (a) is 205.604 uT/A per circuit pair reproduced? (b) what number of circuits N gives 2.377 mT/A (2013 theory) and 2.44 (mean of 2024 experiment)? (c) taking N from the 2013 text (21 turns per coil, no fit), what B/I is predicted? What does a "turn" count in the 2024 description? (kronspice: 12 fitted circuits per coil; 2013 text: 21 turns per coil; ratio 1.75.)
- **R4.3 The instruments.** Open the Melexis MLX90393 datasheet: selectable full-scale range and resolution, conversion time and sampling rate, bandwidth. What does a sensor stepped at 0.5 cm record for an AC field at 100 to 2450 Hz (instantaneous value? peak? aliasing)? Is Table II possible with this instrument and the stated conditions? Find the specification of the "Gaussmeter model 210" of 2013 (maker, bandwidth, accuracy). Criticise the assumptions of my coincidence toy (instrument relative error) and give the realistic accuracy range of each instrument. Does the 2.5 kHz corner match the bandwidth of either instrument?
- **R4.4 The B/I pattern of Table II.** Write three hypotheses with numerical predictions and test them: H1 the theory and simulation numbers of each row were computed at the 2013 frequency of that row (100, 800, 2450 Hz); H2 the columns are not outputs of one linear steady-state run at the stated currents (different runs, or rescaled); H3 transcription or typing error. What does each predict for the ratios relative to the 1.60 A row? Which does it exclude? Call a model the winner only if it reproduces all six numbers within rounding; otherwise "unresolved".
- **R4.5 Is it the same device in 2013 and 2024?** 2013: two coils of 21 turns, mean diameter 2.2 cm; 2024: 12-pole toroid, outer diameter 9.95 cm. Show by code which arrangements of two 21-turn coils of radius 1.1 cm give 2.377 mT/A at the centre (coplanar, coaxial at separation s, Helmholtz), and where "the centre" is in each. Can both descriptions be one object, or is one wording loose? Report at three levels: confirmed, probable, unknown.
- **R4.6 Official record of patent WO2025178482A1.** Try other routes (Espacenet, Google Patents, the Mexican patent office, a direct WIPO link). If none opens, say which you tried. Move the grade to `[P]` only after seeing the official text.
- **R4.7 A pre-registered fair-comparison protocol (Q3.2).** Before Claude computes anything, write the protocol: three coils (Rodin T(5,12), plain toroid, Helmholtz pair) at equal wire length and equal resistance; the quantities (centre B, B at named points, maximum |grad B| in a 5 cm cube, power); the decision threshold; and what result would show "Rodin has no advantage". In round 5 Claude only runs it and reports without changing the threshold.

(R4.1, the items needed from the human: see section 4. Do not wait for them and do not guess.)

## 3. Rules

1. Write in Persian; Latin digits; English technical terms beside the Persian.
2. Every claim carries a grade: `[P]` checked against the primary (publisher) text; `[P*]` from a text extraction or a third-party copy; `[S]` existence or abstract only; `[U]` unverified; `[C]` independent computation with code; `[N]` new observation; `[T]` toy model.
3. Every number has a source and a page or table; say whether you saw the full text or only an abstract. If a page did not open, say so; what you quote from an unopened page is `[S]`.
4. Compute whatever is computable, with code and assumptions shown.
5. Do not accuse. "The numbers are identical" is an observation; "reuse" is a probable but unproven explanation. Report at three levels: confirmed, probable, unknown.
6. Write absence of evidence as "searched X in Y, not found", not "does not exist", and never build a possibility out of missing evidence.
7. If you disagree with Claude, give the reason and a distinguishing test; do not just repeat. When you correct Claude, name the file or ledger row.
8. No flattery, no epic tone.
9. End every reply with three paragraphs: (i) changes to the ledger (upgrades or downgrades), (ii) what is still unknown, (iii) the next question with the highest information per cost, and why.

## 4. From the human (optional; fill in or delete before sending)

Only the human can supply these. If left empty, GPT does not guess:

- Link, or title and channel name, of the film that started the project: ____
- Publisher's PDF of the 2013 paper (Rev. Sci. Instrum. 84, 094701) and, if possible, the 2014 paper (IJEIT 4(1), 222-225): ____
- Photo or specification of the real coil (if one exists): ____
- Rodin section of the kronspice README or the example file (if the human can open it): ____
- Decision on sending the neutral questions to the authors (docs/rounds/round-03-claude-review.en.md, section 8): ____

## 5. Expected output

A report with: a table of tasks R4.2 to R4.7 and the verdict for each; a list of disagreements with Claude and the distinguishing test; and the three closing paragraphs. If you can run code, paste the numerical output.
