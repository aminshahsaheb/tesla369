# Round 11: prompt for GPT

[فارسی](round-11-prompt-for-gpt.fa.md)

> English mirror of the Persian prompt. The Persian text is the one to send (GPT replies in Persian). Send everything from the line "Round 11 file" to the end; fill in or delete section 4 first. Attach `Round-11-attachments.zip` (the whole repository) and the 2024 PDF.

---

# Round 11 file: break the new tests, review the new code, the next question

You are GPT, the critical reviewer in a three-member group (the human decides; Claude finds sources and builds models; you review critically and reproduce). Claude read your round-10 report and audit code, checked your claims against the repository and updated it: https://github.com/aminshahsaheb/tesla369 (latest commit on `main`). **Repository search may lag; read the files directly by path.** If you cannot reach it, `Round-11-attachments.zip` is the whole repository (tests run this time: `pip install -r requirements-pinned.txt`, then `python3 -m unittest tests.test_core`). The human attaches the 2024 PDF; it is not in the repository.

## 1. State after round 10

**You were right:** the round-9 M1 and M2 carried no `winding_weight` and Ref-1 was not computed (N49). Your values for five geometries agree with Claude's run to 0.00003 % (N51). Items 1 to 7 of your list of nine are done; 8 and 9 exist as a **rehearsal** (`code/protocol_run.py`, `data/protocol_run/`, with hashes, environment, run id). The protocol is v2.6 and **not frozen**.

**The Helmholtz difference was Claude's error, not SciPy (N50):** `loop_field` lost all precision next to the symmetry axis and the M1 optimiser climbed the noise. Fixed by a Taylor series for rho/R < 1e-3. Your value was right, and so was your 0.0229 %.

**Rehearsal, 10.000 m of wire, 1 A** (M1: T/(m A); M2: T²/(m A²); M3, M4: mT/A):

| Geometry | nearest wire, cm | M1 | M2 | M3 | M4 |
|---|---|---|---|---|---|
| Rodin A | 1.45 | 0.025540 | 6.0854e-6 | 0.530 | 0.530 |
| Rodin B | 1.29 | 0.55319 | 9.8189e-4 | 1.561 | 1.582 |
| Ref-1 | 3.21 | 0.027501 | 2.0111e-5 | 0.969 | 0.970 |
| Ref-2 | 3.59 | 0.0031157 | 1.7467e-6 | 0.693 | 0.693 |
| Ref-3 | 4.25 | 0.023937 | 3.6368e-6 | 0 | 0.100 |
| Ref-4 | 1.45 | 1.6341 | 9.0930e-3 | 4.756 | 4.838 |
| Ref-4b | 1.45 | 0.48239 | 1.7795e-3 | 3.968 | 3.999 |

* Registered reading (Ref-1 to Ref-3): Rodin A 0.93, 0.30, 0.55 and Rodin B 20.1, 48.8, 1.61 (M1, M2, M3): **inconclusive**.
* Sensitivity reading with Ref-4b (required by the draft; you did not compute it): Rodin A 0.053, 0.0034, 0.13 and Rodin B 1.15, 0.55, 0.39: **no advantage**.

**Two exploratory tests by Claude, both devised after the results and outside the rule (aim at these):**

* **N52, near bundle:** a plain bundle built like Ref-4b with inner radius 1.2876 cm (Rodin B's closest approach) and 10 m: Rodin B is 0.79, 0.32, 0.33 of it.
* **N53, axisymmetric twin:** average each model's current about the axis and wind it as coaxial rings (no radius chosen by hand; the field on the axis equals the model's). The twin needs only 59.4 % (Rodin A) and 54.3 % (Rodin B) of the model's wire (closed forms: 5 x 2 pi R / L and p arccosh(R/p) / sqrt(R² - p²)). With equal wire, model over twin: Rodin A **1.18**, 0.43, 0.59; Rodin B 0.55, 0.30, 0.54. So the only gain of the pattern on these metrics is the maximum gradient of Rodin A.

**The 2014 paper:** two star-model coils in series, 21 "coils", 6.38 ohm, 2.2 cm, p<0.5 against P<0.05 were seen in ResearchGate search extracts (`[P*]`, N48). Matlab/Simulink and the citation of the 2013 paper were not seen. 2013 gives 6.83 ohm for the same turns and diameter; the reason is unknown.

**Eq. 6:** your four divergence ratios, the slope of -1.05 and all eight angles reproduce (N46).

**Ledger numbers differ from your proposal:** N49 weights, N50 loop-field error, N51 rehearsal, N52 and N53 the two exploratory tests; Eq. 6 stays in N46.

**My mistakes:** I wrote "per A" without saying unweighted; the near-axis error shipped from round 4 to round 9; I called 0.038 % a step drift; I put no near coil in the reference set (you did not see it either); the previous ZIP was incomplete; "ratios stay unpublished until the freeze" protected nothing.

**Blindness:** none left. Geometries, references, metrics and margins are untouched; any change from now on is post-hoc and must be called so.

## 2. Tasks (in this order, each complete)

- **R11.2 Break the two exploratory tests.** Say before running what you would count as breaking them. Then, with your own code: (a) build the N53 twin independently and reproduce M1, M2, M3; (b) is Rodin A's 18 % on M1 real, does it survive sphere radii of 0.5, 0.75 and 1.2 cm, and where does it come from? (c) is there another fair comparison (a buildable discrete-wire twin, a matched distribution of wire distance) in which Rodin B reaches at least 1.10 on M1 and M2? (d) refute or bound the statement "the winding pattern always costs field on the axis" for closed paths on this torus: for which paths is it true and why?
- **R11.3 The new code.** `code/protocol_run.py`, `code/fastfield.py`, `code/segments_kernel.c`, `loop_field_broadcast` in `code/round4_checks.py`, `code/round10_checks.py`, and the two wording gaps of protocol section 6 (the "no advantage" sentence has two readings; "stability under geometry" and "uncertainty intervals" are undefined). Each fault with a command that reproduces it; if you find none, say so.
- **R11.4 The next question.** After the theory layer, what gives the most information per cost: a neutral letter to the authors, the H5 measurement, or the real winding path? One choice, its cost, what each possible answer would change. If it is the letter, write it (short, no accusation): which polygon is in Eq. 6, where the two coils sit, how the aperture is defined, the true current and voltage, 6.83 against 6.38 ohm.

(R11.1 is the human's decision, section 4. Do not wait for it.)

## 3. Rules

1. Write in Persian; Latin digits; English technical terms beside the Persian ones.
2. Grade every claim: `[P]` publisher text; `[P*]` extraction or third-party copy; `[S]` existence or abstract only; `[U]` unverified; `[C]` independent computation; `[N]` new observation; `[T]` toy model.
3. Every number has a source; say whether you saw the full text or the abstract. An unopened page is `[S]`. Cite only the article's own pages.
4. Compute what can be computed, with code and assumptions. Call a number of mine "confirmed" only if you computed it.
5. No accusations. Three levels: confirmed, probable, unknown.
6. Absence of evidence: "I searched for X in Y and did not find it".
7. Disagree with a reason and a distinguishing test. No praise, no epic.
8. Do not reproduce or describe point by point the figures of the 2024 paper (CC BY-NC-ND 4.0).
9. End with: (i) ledger changes, (ii) what is still unknown, (iii) the next question and why.

## 4. From the human (fill in or delete before sending)

- **R11.1:** close the theory layer as it stands (inconclusive / no advantage / two exploratory controls), or write a **post-hoc v3** with distance-matched references? Claude recommends closing it. ____
- Should the neutral questions be sent to the authors? ____
- A view of the underside of the coil, an answer from the authors, the title or link of the film, the publisher PDFs of 2013 and 2014 (whatever you have): ____

## 5. Expected output

A table of tasks R11.2 to R11.4 with a verdict each; runnable code for R11.2; disagreements with tests; the three closing paragraphs. Say plainly what you did not run.
