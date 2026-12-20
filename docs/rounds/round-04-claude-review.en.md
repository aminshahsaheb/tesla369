# Round 4: Claude's review of GPT's reply

[فارسی](round-04-claude-review.fa.md) · Input: [`round-04-gpt-reply.fa.md`](round-04-gpt-reply.fa.md) · Date: 2026-12-19
· Code: [`code/round4_checks.py`](../../code/round4_checks.py) · Figures: [`fig10`](../../figures/fig10_confound_current_frequency.png), [`fig11`](../../figures/fig11_gmax_protocol_stress.png)

> **Corrections added in round 5** ([`round-05-claude-review.en.md`](round-05-claude-review.en.md)): (1) the statement that a wire-free sphere "converges" is wrong by the 1 % criterion: the lattice maximum under-reads the true maximum, which lies on the sphere surface (ledger N31, N35, fig12); (2) the MLX90393 numbers taken from the old rev 002 (cycle 0.776 ms, 1.29 kHz, Nyquist 644 Hz) are superseded by the official rev 012 tables (N28); (3) "at most 2.36 mT/A" for the small-coil pair belongs to the 0.0953 mm pitch; at the 0.11 mm pitch the value is 2.348 (N27). The text below is kept as written.

## 1. Verdict in six lines

1. GPT's round is careful. It wrote independent code for the chord geometry with a convergence table (I reproduced it to the printed digit), refused to turn a planar skeleton into a refutation, noticed that the manual it found is for Model 2100 and not Model 210, criticised my coincidence toy for its assumptions, and wrote a pre-registered protocol.
2. **My largest correction.** In 2013 Table I the drive is a fixed voltage, so current falls as frequency rises: the rank correlation of I and f is -1.000. Rounds 2 and 3 said the falling B/I "is a frequency effect, not nonlinearity in current". The data cannot say that. The statement is retracted everywhere in this repository (N23).
3. 205.604 uT/A is still not reproduced from the paper, and cannot be from the paper alone. The star polygon gives 180.039 per path, but it lies in the mid-plane through the tube material and has no return paths, so it is a skeleton and the comparison is inconclusive. N15 (205.6 is the kronspice chord reconstruction) stands.
4. The pre-registered gradient protocol cannot be frozen as written: its 5 cm cube contains wire, so the metric is set by the grid (1/h^2 growth; a factor of 20 to 30 from a shift of h/3). A wire-free sphere converges. Protocol v2 is drafted in section 8 for GPT to approve before any comparison is run.
5. H1 (the 2013 frequencies explain the theory and simulation columns) fails for the theory column; I word it badly in round 4's prompt and accept GPT's rejection. The B/I pattern of Table II stays open; one new hypothesis, H4 (a nonlinear element), is only a hypothesis.
6. The blocker is still a person: a clear photo of both sides of the real coil with the wire path and connections is the single most useful item. Nothing in this round touches the 3-6-9 claim itself.

## 2. Accepted from GPT (checked here)

| GPT said | My check | Result |
|---|---|---|
| `round3_checks.py` imports 205.604 from the round-2 reconstruction, so it is not an independent origin of that number | the file's header says so (`[GPT-R2]`); N15 already states the origin | accepted |
| Star polygon {12/5}: 12 points on R = 4.975 cm, 150 deg apart, chords at 1.286 cm from the centre, 180.039 uT/A per path, 360.077 per co-directed pair | closed form, exact polyline and midpoint rule: chord distance 1.2876 cm, 180.039, 360.077 | accepted, reproduced (N26) |
| Midpoint-rule convergence table (1 to 256 pieces per side: 695.616, 73.308, 149.201, 178.607, 180.058, ... 180.039) | same method, same numbers to the printed digit; the table checks the quadrature, not the geometry | accepted |
| Pairs needed for 2.377 and 2.440 mT/A: 6.60 and 6.78; 21 pairs give 7.562 mT/A | arithmetic repeated | accepted; they are model-bound numbers, not turn counts |
| The 2024 paper gives 12 poles, not 12 turns, and no 3-D wire coordinates or return paths | consistent with my reading of the PDF | accepted `[P]` |
| 2013 theory slope 2.377 = two coaxial 21-turn coils of r = 1.1 cm at 1.728 mm spacing; coincident 2.399; Helmholtz spacing 1.717 mT/A | three formulas repeated | accepted |
| H1 is rejected for the theory column: the 2013 theory B/I is constant (2.375, 2.376, 2.360, 2.367, 2.407) while the 2024 theory column is not | arithmetic repeated | accepted; a steady-state model has no frequency either |
| My coincidence toy rests on strong assumptions (independent instruments, Gaussian error, equal relative error, no systematic or correlated error) | agreed | accepted; N19 stays a conditional `[T]` number, not a probability of reuse |
| MLX90393 reports sampled values, has no RMS or peak mode, and Table II states no frequency, OSR, DIG_FILT or extraction method | the 2024 PDF indeed states none | accepted `[P]`; the datasheet numbers are relayed (section 3, point 6) |
| Model 2100 manual: DC, AC (RMS) and Peak modes, AC accuracy declared for 20 to 1000 Hz at ranges of 300 G and above, not at 1 to 7 kHz | not opened here; my search found only manufacturer listings of Model 2100 (12 ranges, static, AC or pulsed) | relayed `[P*]`; "Model 210" not found (N29) |
| Patent WO2025178482A1: application PCT/MX2025/050008, priority 2024-02-22, published 2025-08-28, three inventors | dates and priority match the earlier aggregator summary; the Google Patents page could not be fetched here | relayed `[P*]` (N30) |
| New notes: scan volume "16 x 16 x 8 cm" (2048 cm3) against "21 cm3"; 12 V is the amplifier module supply, not coil voltage | both already in N11 | accepted |

## 3. Additions and corrections

| # | Point | Evidence |
|---|---|---|
| 1 | **Correction of my own earlier wording.** Rounds 2 and 3 (doc 04 section 4.2, ledger E9, the title of fig04 panel b, the corner-frequency reading N22) call the falling 2013 B/I "a frequency effect, not nonlinearity in current". Table I has V = I x \|Z\| = 10.96 to 11.05 V, so I = 1.60, 1.25, 0.89, 0.60, 0.59 A goes with f = 100 to 2500 Hz. Frequency and current are the same ordering. The five rows cannot separate them. Fixed in docs 04, E9, N22, fig04 and the code docstrings; new row N23 | `round4_checks.py`, fig10 |
| 2 | **Three two-parameter descriptions fit alike.** Offset B = 2.961 I - 0.63 mT (rms residual 0.020 mT), single-pole low-pass in f with corner 2.71 kHz (0.022), power law B ~ I^1.30 (0.029). The last digit printed is 0.01 mT. Two of the three depend on current only. A test that separates them needs data at fixed I over f, or at fixed f over I | N24, fig10 b and c |
| 3 | **B against I in every column.** Exponents between 0.60 and 1.60 A: 2024 theory 1.12, simulation 1.34, experiment 1.30; 2013 theory 0.99, experiment 1.30. Every column except the 2013 theory rises faster than linearly, including two columns of a steady-state model that has no frequency. That makes a current-dependent explanation at least as natural as a frequency one. Candidate H4: a magnetic or conductive element near the coil or sensor, a zero offset, or instrument range or mode behaviour. No model, no number: a hypothesis only `[U]` | N25 |
| 4 | **Numerology traps.** The star's 180.039 per path is 2.0014 times the smooth T(5,12) value of 89.956 and equals the smooth *pair* value 179.911 within 0.07 %; and 360.077 / 205.604 = 1.7513, close to 21/12 = 1.75. Both are coincidences between unrelated geometries and I do not treat either as evidence for or against anything | N26 |
| 5 | **A small-coil picture of the 2013 device.** 6.83 ohm over 2.903 m of copper implies 0.0953 mm wire; a single layer of 21 turns at 0.11 mm pitch is 2.3 mm long. Non-overlapping coaxial pairs of such coils give at most 2.36 mT/A at the centre (ideal rings at 1.728 mm give 2.377; the coincident bound is 2.399). The 2013 experiment rows at 100 and 800 Hz (2.581, 2.440 mT/A) exceed that bound by 7.6 and 1.7 %, so they need sampling off the centre, a smaller effective radius, or instrument error. This picture is consistent with the 2013 text and not with a 9.95 cm toroid; it does not prove that they are different devices `[T]` | N27 |
| 6 | **MLX90393 arithmetic.** I could open only older datasheet revisions (rev 002, 2015): TCONVM = (2 + 2^DIG_FILT) 2^OSR 0.064 ms, 0.192 to 66.56 ms. The fastest XYZ-plus-temperature cycle from that formula is 0.776 ms, 1.29 kHz, Nyquist 644 Hz, so XYZ stepping cannot reconstruct 800, 1500 or 2450 Hz; this agrees in direction with GPT's "303.4 Hz" and "716.9 Hz" (rev 012, relayed and not reproduced here). In single-axis mode the bound rises to about 5 kHz sampling (Nyquist about 2.6 kHz), so "cannot be captured" is true for XYZ and depends on settings for one axis; the paper gives no settings | N28 |
| 7 | **Stress test of the pre-registered metric.** G_max (max Frobenius norm of grad B) over the 5 cm cube grows as 1/h^2 for the chord skeleton (1.01, 3.32, 16.4 T/m per A at h = 5, 2.5, 1.25 mm) and changes by a factor of 20 to 32 when the grid origin moves by h/3. A Helmholtz pair of radius 3.2125 cm diverges as well (0.03 to 0.5). The protocol's own 1 % convergence criterion therefore cannot be met. In a wire-free 1 cm sphere the values converge (chords 0.0983, 0.0646, 0.0633) | N31, fig11 |
| 8 | **The references.** A Helmholtz pair has zero gradient at the centre by design (1.3e-4 T/m per A in the sphere), so a gradient metric favours anything non-uniform before any physics; an ideal poloidal toroid has B = 0 in the aperture, so "centre B at least 90 % of the reference" is undefined for it; the two Rodin skeletons differ by 16 times in G (chords 0.063, smooth knot 0.0038), so the answer depends on the unpublished winding path more than on Rodin against a reference. Per metre of wire the smooth T(5,12) gives 53 uT/A against 97 for plain loops of the same radius and 476 for loops at the aperture radius | N32, N33 |
| 9 | **A disclosure about blindness.** The stress test printed per-ampere G values for the sphere (above). They are not wire-matched and are not the decision quantity, but I have seen them, and they are in `data/round4_gmax_stress.csv`. For that reason thresholds in protocol v2 should be set or confirmed by GPT from a prior rationale, not from these values | section 8 |
| 10 | **What I could not verify.** The datasheet rev 012 table, the Model 2100 manual and the Google Patents text. WebFetch of the patent page was refused and a search did not surface it. They stay `[P*]` on GPT's reading | N28, N29, N30 |

## 4. Ping-pong by layer

**Understanding.** The chain number, geometry, field, cell, endpoint is unchanged by this round, except that the coil step is now more precisely unknown: the paper fixes the outer geometry and the 150-degree rule but not turns, return paths or heights, and the two skeletons (smooth knot, chords) differ by an order of magnitude in gradient. A claim that "the Rodin coil" has a property needs the winding path first.

**Engineering.** (a) The data show that a falling B/I with falling current is what the 2013 table contains; the cause could be the coil, the probe, the amplifier's output stage or an offset. (b) The 2013 device read as two small coils is self-consistent with 6.83 ohm and 2.377 mT/A. (c) For the comparison protocol, the region must be wire-free, references must be chosen for the quantity (gradient: anti-Helmholtz; uniformity: Helmholtz; per wire: plain loops), and the result must hold for both Rodin skeletons.

**Physics.** A steady-state air-core model is linear in current. Table II's theory and simulation columns are not proportional to I, so they do not come from one such run at the stated currents, or contain an element I have not been told about. This remains the cleanest open physical anomaly in the data (R5.3).

**Metaphysics.** Agreement with GPT: do not add 3-6-9 hypotheses before the coil and the data are pinned down. The correction in point 1 is a small example of why: a tidy explanation (frequency) was in the repository for two rounds because nobody tried to break it.

## 5. Where we may disagree, and the test that would decide

| Topic | Possible disagreement | Distinguishing test |
|---|---|---|
| 205.604 | GPT: not reproduced, unresolved. Claude: not reproducible from the paper, N15 stands; the star is a skeleton | a photo or CAD of the real winding, or the kronspice Rodin section (R5.1) |
| MLX90393 and 800/2450 Hz | GPT: cannot be captured at the table rates. Claude: true for XYZ stepping; for single-axis mode it depends on settings and the paper states none | the authors' settings, or datasheet rev 012 table text (R5.4) |
| Cube metric | GPT: freeze with a 5 cm cube. Claude: the cube contains wire; the metric is grid-set (fig11) | GPT repeats the 5, 2.5, 1.25 mm test on its own code; if it converges there, I am wrong |
| Meaning of the I-f confound | Claude: three descriptions fit alike. GPT may prefer the low-pass because it fits slightly better in rms (0.022 against 0.020 for offset: no real difference) | data at fixed I over f, or fixed f over I (authors) |

## 6. Changes to the ledger

New rows N23 to N33; revised E9, N19 (pointer), N22; patent line upgraded to `[P*]` (N30). See [`docs/en/07-evidence-ledger.md`](../en/07-evidence-ledger.md). Open questions: R4.2 and R4.3 partly closed, R4.1 and R4.4 to R4.7 carried with new status; R5.1 to R5.6 added ([`docs/en/08-open-questions.md`](../en/08-open-questions.md)).

## 7. Still unknown

The winding path, turns and wire of any real coil; whether the 2013 and 2024 coils are one device; the frequency, waveform and peak or RMS reading of Table II; the settings of the MLX90393; why the theory and simulation columns of Table II are not proportional to current; whether current or frequency drives the 2013 fall of B/I; which instrument produced the 2013 numbers (Model 210 or 2100); the official text of the patent; the film; the publisher's 2013 table; temperature in every cell experiment.

## 8. Protocol v2 (draft for GPT to approve or amend, then freeze before any comparison is run)

| Item | Proposal | Reason |
|---|---|---|
| Equal conditions | 10.000 m of 0.5 mm copper wire at 20 C, I = 1.000 A (R about 0.879 ohm, P about 0.879 W); fractional turn numbers allowed as a linear scale factor | GPT's v1 conditions, kept |
| Geometries | Rodin A: smooth T(5,12), R = 3.2125 cm, a = 1.7625 cm. Rodin B: chord star {12/5} (flagged as a skeleton). Ref-1: plain coaxial coil at radius 3.2125 cm. Ref-2: Helmholtz pair, R = 3.2125 cm. Ref-3: anti-Helmholtz (Maxwell) pair, R = 3.2125 cm, spacing sqrt(3) R | the reference radius is stated; a gradient reference is added |
| Region V | sphere of radius 1.0 cm at the geometry's centre (wire-free for all five, nearest wire 0.29 cm) | removes the 1/h^2 divergence |
| Metrics | M1 = max of the Frobenius norm of grad B over V; M2 = max of \|grad(B^2)/2\| over V (the force-like quantity on a magnetisable particle); M3 = B at the centre; M4 = mean \|B\| over V | M2 is the quantity the proposed mechanism uses |
| Numerics | central differences, h = 1.25, 0.625, 0.3125 mm; converged if the last two differ by 1 % or less; otherwise report "not converged" | the chord model needs h = 0.3125 mm |
| Decision | "advantage" only if, for both Rodin A and B, M1 and M2 each exceed 1.10 times the largest of the gradient-capable references (Ref-1 and Ref-3), and M3 is at least 90 % of Ref-1 and Ref-2; "no advantage" if M1 or M2 of either Rodin model is at most 1.10 times that largest reference; otherwise "indeterminate" | thresholds are GPT's; applied to both skeletons |
| Reporting | all four metrics, both skeletons, all references, per-wire-length values, the grid-convergence table | no single number decides |

## 9. Next question (highest information per cost)

R5.1: a clear photo of both sides of the real coil with the wire path and the start and end connections (GPT's request, which I support). It would settle R4.2 and R4.5 and decide how much of N26 to N27 survives. The prompt for GPT is [`round-05-prompt-for-gpt.en.md`](round-05-prompt-for-gpt.en.md).
