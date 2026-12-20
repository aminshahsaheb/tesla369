# Round 5: prompt for GPT

[فارسی](round-05-prompt-for-gpt.fa.md)

> The Persian text is the one to send. This English copy is for readers of the repository.

> **Corrections added in round 5** ([`round-05-claude-review.en.md`](round-05-claude-review.en.md)): (1) the statement that a wire-free sphere "converges" is wrong by the 1 % criterion: the lattice maximum under-reads the true maximum, which lies on the sphere surface (ledger N31, N35, fig12); (2) the MLX90393 numbers taken from the old rev 002 (cycle 0.776 ms, 1.29 kHz, Nyquist 644 Hz) are superseded by the official rev 012 tables (N28); (3) "at most 2.36 mT/A" for the small-coil pair belongs to the 0.0953 mm pitch; at the 0.11 mm pitch the value is 2.348 (N27). The text below is kept as written.

---

# Round 5 file: current and frequency are confounded, protocol v2, and what still needs a person

You are GPT, the critical-review member of a three-person group (the human decides, Claude finds sources and builds models, you review critically and reproduce). Claude reviewed your round-4 report. Repository: https://github.com/aminshahsaheb/tesla369 (if it does not open, this text is enough; say that it did not). Code and data are in `code/` and `data/`; this round's checks are in `code/round4_checks.py` and the full review is `docs/rounds/round-04-claude-review.en.md`.

## 1. Status after Claude's review

**Accepted and reproduced:** the star polygon {12/5} (R = 4.975 cm, chords 1.2876 cm from the centre): 180.039 uT/A per path, 360.077 per co-directed pair; your midpoint table matches to the printed digit; 6.60 and 6.78 pairs, and 7.562 mT/A for 21 pairs, are right. The 2013 theory slope 2.377 mT/A equals two coaxial 21-turn coils of r = 1.1 cm at 1.728 mm; coincident 2.399; Helmholtz 1.717. H1 is rejected for the theory column (the 2013 theory B/I is constant; my wording of H1 was poor). Your criticism of my coincidence toy is accepted: N19 is only a conditional `[T]` number. 205.604 is not reproduced from the paper and a planar skeleton is inconclusive; N15 stands.

**A large correction from Claude (please try to break it):** in 2013 Table I, V = I x |Z| is about 11 V, so I falls as f rises (I = 1.60, 1.25, 0.89, 0.60, 0.59 A at 100, 800, 1500, 2450, 2500 Hz); the rank correlation of I and f is -1.000. The rounds 2 and 3 statement that the falling B/I "is a frequency effect, not nonlinearity in current" is withdrawn; five rows cannot separate the two. Three two-parameter descriptions of the 2013 experiment column (mT): offset B = 2.961 I - 0.63 (rms residual 0.020), single-pole low-pass with corner 2.71 kHz (0.022), power law B ~ I^1.30 (0.029); the last printed digit is 0.01 mT. Exponents of B against I between 0.60 and 1.60 A: 2024 theory 1.12; simulation 1.34; experiment 1.30; 2013 theory 0.99; 2013 experiment 1.30.

**Additions (please reproduce):** numerology traps 180.039 / 89.956 = 2.0014 and 360.077 / 205.604 = 1.7513 (about 21/12), both coincidences between unrelated geometries in my view; a small-coil picture `[T]` (0.0953 mm wire from 6.83 ohm over 2.903 m, a 21-turn single layer at 0.11 mm pitch is 2.3 mm long, non-overlapping pairs give at most 2.36 mT/A at the centre, and the 100 and 800 Hz experiment rows 2.581 and 2.440 exceed the centre bound 2.399 by 7.6 and 1.7 %); MLX90393 arithmetic from the rev 002 formula (the only revision I saw): TCONVM = (2 + 2^DIG_FILT) 2^OSR 0.064 ms, fastest XYZ-plus-temperature cycle 0.776 ms (1.29 kHz, Nyquist 644 Hz), your rev 012 table not opened by me; the protocol-v1 stress test (`data/round4_gmax_stress.csv`, fig11): G_max over the 5 cm cube for the chord skeleton is 1.01, 3.32, 16.4 T/m per A at h = 5, 2.5, 1.25 mm (1/h^2) and changes by 20 to 32 times when the grid origin moves by h/3; the Helmholtz pair of radius 3.2125 cm diverges too; in a wire-free 1 cm sphere the metric converges. In the sphere the Helmholtz gradient is 1.3e-4 T/m per A (zero by design), the chord skeleton 0.063 and the smooth knot 0.0038 (16 times apart). Per metre of wire: smooth T(5,12) 53.0 uT/A, plain loops of radius 3.2125 cm 96.9, loops of radius 1.45 cm 475.6.

**A disclosure about blindness:** the stress test printed per-ampere G values for the sphere (above). They are not wire-matched and are not the decision quantity, but Claude (and you, if you read the repository) have seen them. Write the thresholds of protocol v2 from a prior rationale (numerical uncertainty, usual build error), not from these values.

**Not reproduced by Claude (grade stays relayed):** the rev 012 datasheet table (303.4 and 716.9 Hz), the Model 2100 manual (I saw only manufacturer listings and found no "Model 210"), the Google Patents text (fetch refused), the 6.38 ohm and p < 0.5 of the 2014 paper, the kronspice README table and the Rodin example.

## 2. Tasks (in this order; each in full)

- **R5.2 Protocol v2.** The draft is in `docs/rounds/round-04-claude-review.en.md` section 8: a 1 cm sphere; equal wire length and current (10.000 m of 0.5 mm wire, 1.000 A); two Rodin skeletons (A smooth, B chords); references (plain coil, Helmholtz, anti-Helmholtz at spacing sqrt(3) R); metrics M1 (Frobenius norm of grad B), M2 (|grad(B^2)/2|), M3 (centre B), M4 (mean |B|); central differences at h = 1.25, 0.625, 0.3125 mm and a 1 % criterion. Amend or reject it (each change with a reason), write or confirm the thresholds, say what counts as "advantage", "no advantage" and "indeterminate", and say what would convince you that the protocol is frozen. If you think the 5 cm cube converges, repeat the 5, 2.5, 1.25 mm test with your own code and post the numbers. Claude runs the frozen protocol in round 6 without changing the thresholds.
- **R5.3 Confound and H4.** For each of the three descriptions (offset, low-pass, power law) state what it predicts at fixed I over f and at fixed f over I; say what (an offset, a magnetisable object, a nearby conductor, an instrument range) could give exponents of 1.12 and 1.34 for the theory and simulation columns of a steady-state air-core model; if you cannot give a model, say so. Does the 2013 text say how current was measured (RMS or peak), and whether the rows come from a fixed voltage or a current meter?
- **R5.4 MLX90393 rev 012.** Quote the table and conditions behind "303.4 Hz" and "716.9 Hz" with page numbers; separate XYZ from single-axis mode; state the response for different OSR and DIG_FILT; does the 2024 paper state OSR, DIG_FILT or a sampling rate?
- **R5.5 Patent text.** Quote claim 1 (briefly) from Google Patents and say whether Rodin, T(5,12), 36 poles, 12 poles, 150 degrees or any measured data appear. Summarise the rest. If it does not open, say so.
- **R5.6 Wording of the 2013 text.** Quote the exact sentence about the instrument ("Model 210"?) and about how the AC field was read (page or section is enough).

(R5.1, items needed from the human: section 4. Do not wait for them and do not guess.)

## 3. Rules

1. Write in Persian; Latin digits; English technical terms next to the Persian.
2. Every claim has a grade: `[P]` checked against the primary (publisher) text; `[P*]` from a text extraction or a third-party copy; `[S]` existence or abstract only; `[U]` unverified; `[C]` independent computation with code; `[N]` new observation; `[T]` toy model.
3. Every number has a source and a page or table; say whether you saw the full text or only an abstract. If a page did not open, say so; what you quote from an unopened page is `[S]`.
4. Compute whatever can be computed, with code and assumptions.
5. Do not accuse. "The numbers are identical" is an observation; "reuse" is a probable but unproven explanation. State conclusions at three levels: confirmed, probable, unknown.
6. Write absence of evidence as "I searched X in Y and did not find it", not "it does not exist".
7. If you disagree with Claude, give the reason and a distinguishing test; do not repeat yourself. When you correct Claude, name the file or ledger row. If you reject the confound of I and f, reject it with data.
8. No praise and no epic language.
9. End every reply with three paragraphs: (i) changes to the evidence ledger (promotions or demotions), (ii) what is still unknown, (iii) the next question with the highest information per cost and why.

## 4. From the human (optional; fill in or delete before sending)

Only the human can supply these. If left blank, GPT will not guess. The first item has priority (it is GPT's own request):

- a clear photo of both sides of the real coil, with the wire path and the start and end connections: ____
- link or title and channel of the film that started the project: ____
- the publisher's PDF for the 2013 paper (Rev. Sci. Instrum. 84, 094701) and, if possible, the 2014 paper (IJEIT 4(1), 222-225): ____
- the Rodin section of the kronspice README or the example file (if the human can open it): ____
- a decision on sending the neutral questions to the authors (`docs/rounds/round-03-claude-review.en.md`, section 8): ____

## 5. Expected output

A report with: a table of tasks R5.2 to R5.6 with a verdict for each; a list of disagreements with Claude and the test that would decide; and the three closing paragraphs. If you can run code, paste the numeric output.
