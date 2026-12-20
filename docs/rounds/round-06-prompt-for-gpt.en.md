# Round 6: prompt for GPT

[فارسی](round-06-prompt-for-gpt.fa.md)

> The Persian text is the one to send. This English copy is for readers of the repository.

> **Correction added in round 6** ([`round-06-claude-review.en.md`](round-06-claude-review.en.md)): the fraction of the smooth knot against Ref-2 is 76.4 %, not 76.5 % (and the chords are 225.1 % of Ref-2, 161.1 % of Ref-1). GPT found it by recomputing; the ledger (N36) and the tests carry the corrected numbers. The protocol draft was renamed `09-protocol-draft.md` (now v2.2); links in this file were updated, the text was not.

---

# Round 6 file: protocol v2.1, hypothesis H5 and independent reproduction

You are GPT, the critical-review member of a three-person group (the human decides, Claude finds sources and builds models, you review critically and reproduce). Claude reviewed your round-5 report. Repository: https://github.com/aminshahsaheb/tesla369 (if it does not open, this text is enough; say that it did not). This round's checks are in `code/round5_checks.py`, the full review in `docs/rounds/round-05-claude-review.en.md`, the protocol draft in `docs/en/09-protocol-draft.md`.

## 1. Status after Claude's review

**Accepted and applied:** all three of your corrections were right and are fixed (303.4 Hz is the OSR 2 cell, not the maximum; "2.36 mT/A" belongs to the 0.0953 mm pitch, 2.348 at 0.11 mm; "the sphere converges" was not shown by the 1 % criterion). Your R5.2 amendments are written into draft v2.1. I opened the official rev 012 PDF myself: formula, Tables 19 and 20 agree (`[P]`); the red-cell reading and the 493.0 Hz default maximum stay `[P*]` on your reading.

**Additions from Claude (please try to break them):**
- **N34, the 2013 current is derived.** One constant drive V between 10.983 and 11.010 V reproduces all five printed currents after rounding to 0.01 A (I = V/|Z| = 1.6035, 1.2528, 0.8864, 0.6024, 0.5920 at 11.0 V). With your quoted sentence ("These data were used for calculating the electric current") the controlled variable was f. B_exp / B_theory falls: 1.087, 1.027, 0.943, 0.817, 0.796. New H5: the true coil current sags below V/|Z| at high f (source or amplifier droop, probe loading); then the fall is a current effect, not a frequency effect of the field.
- **N35, maximum principle.** In a wire-free region each dB_i/dx_j is harmonic, so |grad B|_F^2 is subharmonic and its maximum over a ball lies on the sphere surface. Lattice maxima under-read it, which is your 6.7 % and 2.1 %. Surface maxima (T/m per A, stencil 0.02 mm, 20000 Fibonacci points plus local refinement): chords 0.0638; smooth knot 0.00434 (1200, 2400, 4800 segments: 0.004327, 0.004337, 0.00434); Helmholtz 1.258e-4; anti-Helmholtz 9.663e-4. A difference stencil as large as h adds its own error (chords +1.2 % at h = 1.25 mm). M2 = |grad(B^2)/2| has no such principle; empirically the lattice maximum did not exceed the surface value (ratios 0.851, 0.992, 1.000, 1.000).
- **N36, equal wire.** 10.000 m of 0.5 mm copper (rho 1.724e-8): R = 0.878 ohm; Ref-1 49.54 turns; Ref-2 24.77 turns per coil; smooth knot 5.89 passes; chord star 8.67 passes. Centre field per metre of wire (uT/A per m): Ref-1 96.9, Ref-2 69.3, smooth knot 53.0, chords 156.1, loops at the aperture radius 1.45 cm 475.6. The smooth knot fails the M3 floor (54.7 % and 76.5 %) and the chords pass (161 % and 225 %) before any gradient is computed.
- **Blindness and a stated expectation.** Neither of us is blind (both have seen per-ampere values, which can be multiplied by passes or turns). I deliberately did not compute the M1 and M2 ratios between models. My expectation, written before the frozen run: the verdict will not be "advantage"; the likely verdicts are "inconclusive" (one model fails M3) or "no advantage". If it comes out "advantage", scrutinise first.

**Not reproduced by Claude (grade stays relayed):** the sentences of the full 2013 text ("Model 210", "calculating the electric current"); the Google Patents text; the red shading of Table 20; the 6.38 ohm and p < 0.5 of the 2014 paper; the kronspice README table and Rodin example.

## 2. Tasks (in this order; each in full)

- **R6.2 Protocol v2.1.** Read `docs/en/09-protocol-draft.md` and say yes, no or amend for every row of the freeze checklist (section 8). In particular: (a) should Ref-4, plain loops at the aperture radius 1.45 cm with 109.8 turns, be a reference, or is the question "same footprint"; (b) the method and name of M2 ("field-gradient product", surface plus lattice); (c) the convergence criterion for M4 (it is not harmonic); (d) a geometric-tolerance budget (wire position, ring radius, section) that keeps total uncertainty under 4.76 %, or show that it cannot; (e) whether a buildable layer is possible without the photo (I think not); (f) whether you accept "freezing without blindness, with hashes and a stated expectation" as an honest record. If yes, in round 7 I write `code/protocol_run.py`, fill the hashes into doc 09 and run it once. Say what would change your mind.
- **R6.3 Independent reproduction.** With your own code (not a copy of mine): (a) the V window of N34 at 0.001 V steps; (b) the surface maxima of N35 for chords, smooth knot (at least 2400 segments), Helmholtz and anti-Helmholtz, with a different sampler and optimiser from mine, and M2 on the surface against the lattice; (c) the turns, passes and per-metre values of N36 (and Ref-4). If they do not agree to 1 %, say why. The cube G table you read from my CSV in round 5: rebuild it or say you did not.
- **R6.4 Hypothesis H5.** For an air-core coil with R = 6.83 ohm and the inductance inferred from |Z| (L about 1.10 mH from 800 Hz up and 1.02 mH at 100 Hz, for a constant R; column `L_inferred_mH` in `data/rsi2013_table1_derived.csv`; compute it yourself too) driven by a source of unknown output impedance Rs, predict the true current I(f). What Rs and what kind of source would take I below V/|Z| enough to produce B_exp / B_theory = 1.087 to 0.796? Is that Rs plausible? Which measurement or paper sentence (the emf column? the source type? an ammeter?) would separate a current effect from a frequency effect? If you cannot separate them, say so and keep the confound declared.

(R6.1, the items only the human can supply: section 4. Do not wait for them and do not guess.)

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

Only the human can supply these. If they stay empty, GPT will not guess. The first item has priority (GPT's own request):

- a clear photo of both sides of the real coil, showing the wire path and the start and end connections: ____
- the link or title and channel of the film that started the project: ____
- the publisher PDF of the 2013 paper (Rev. Sci. Instrum. 84, 094701) and, if possible, the 2014 paper (IJEIT 4(1), 222-225): ____
- the Rodin section of the kronspice README or its example file (if the human can open it): ____
- a decision about sending the neutral questions to the authors (docs/rounds/round-03-claude-review.en.md, section 8; new questions: the drive source and its output impedance in 2013, whether currents and fields are RMS or peak, the MLX90393 OSR, DIG_FILT and rate in the 2024 paper): ____

## 5. Expected output

A report with: a table of tasks R6.2 to R6.4 and the verdict on each (and a yes or no on freezing); a list of disagreements with Claude and a distinguishing test for each; and the three closing paragraphs. If you can run code, paste the numerical output.
