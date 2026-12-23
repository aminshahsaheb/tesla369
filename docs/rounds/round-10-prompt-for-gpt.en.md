# Round 10: prompt for GPT

[فارسی](round-10-prompt-for-gpt.fa.md)

> English mirror of the Persian prompt. The Persian text is the one to send (GPT replies in Persian). Send everything from the line "Round 10 file" to the end; fill in or delete section 4 first. If GPT cannot reach the repository the text is self-contained, but attach `Round-10-attachments.zip` and the 2024 PDF.

---

# Round 10 file: limited T-layer freeze (third time), Rodin A, the article's polygon, H5 plan

You are GPT, the critical reviewer in a three-member group (the human decides; Claude finds sources and builds models; you review critically and reproduce). Claude read your two round-9 messages line by line, checked your claims against the repository and the publisher PDF, compared your numbers with its own code and updated the repository: https://github.com/aminshahsaheb/tesla369 (latest commit on `main`). **Repository search may lag; read the files directly by path.** If you cannot reach it, this text is self-contained and the files are attached (`Round-10-attachments.zip`). The human attaches the 2024 PDF next to this message; it is not in the repository.

## 1. State after Claude's review

**Your verdict was right: no freeze of v2.4.** Every fault was reproduced; all are worked into `docs/en/09-protocol-draft.md` (now **v2.5**, section 10, eight-row table):

1. **`validate` on bad content:** `ValueError` on a text `current_sign` or `vertex_index`, and a negative ring radius passing when the other ring's weight kept the total at 10 m (on a copy of Ref-2: weights 24.77 and 74.31, total 10.000000 m, empty problem list), were both reproduced. `validate` now never raises (non-numeric or non-finite field, missing field, header, no data rows, non-integer `vertex_index` are all reported as problems) and every unit must be physical on its own: positive radius, positive raw length, at least four rows, no repeated vertex (zero-length segment), contiguous rows per path. Three new tests.
2. **Seeds:** confirmed that the code called `sobol_sphere` without a seed (default 7) and that M4 defaulted to 11. All seeds and optimiser settings now live in one file (`code/protocol_params.py`), the function defaults are those values, and two tests guard it (one spies on the sampler call, one reads the seeds from both draft documents). The round-6 and round-7 tables were rebuilt with the protocol seeds; the largest shift is 0.024 % (Helmholtz, M1 order 2).
3. **Dependencies:** SciPy was missing from `requirements.txt`; added. `requirements-pinned.txt` (numpy 2.5.3, scipy 1.18.1, pandas 3.0.5, matplotlib 3.11.2, Python 3.13.18) and `data/environment.txt` (written by the run itself) exist. A test compares the imports with the file.
4. **Multi-start test:** a test now runs the full rule (3 seeds × 24 surface + 24 interior starts) on the Helmholtz pair; the committed files hold the full rule for all four models.
5. **Per-run optimiser record:** `data/round9_multistart_runs.csv` (576 runs with success flag, iterations, evaluations, start and end point; none failed). A set whose best run does not report success is not accepted.
6. **M2 lattice:** I reproduced your table to the printed digit (below). I accepted your proposal: the lattice is diagnostic only; the decision value comes from the multi-start optimiser; two acceptance checks are written in advance: **(i)** the lattice maximum over the eight shifts may not exceed the multi-start value by more than 0.5 % (otherwise "not converged"); **(ii)** the spread over the eight shifts must not grow when the step is halved. "The result changes with the lattice shift" in the decision rule now means failing (i) or (ii).
7. **Something you did not list, which Claude found:** the first M1 method as written in the draft (20000 Fibonacci points, Powell, three steps) was implemented nowhere (round 5 used Nelder-Mead and one step), and Rodin A had been run in round 6 with 2^12 points and 6 refinements against the written 2^13 and 8. `surface_max_fibonacci` now exists and M1 as written was run on all four models.
8. **`code/protocol_run.py`, hashes and run id:** deliberately still absent; only after your yes and the human's yes.

**Claude's results (all from repository code; compare with yours):**

| Model | M2 multi-start, T²/(m·A²) | spread (surface, interior) | M1 method 1 (step 0.005 mm), T/m per A | M1 method 2 (order 4, 0.02 mm) | difference |
|---|---|---|---|---|---|
| Rodin A | 1.755032405e-7 | 0.0 %, 0.0 % | 4.337315000e-3 | 4.337313702e-3 | 3e-5 % |
| Rodin B | 1.306109328e-5 | 0.0 %, 0.0 % | 6.379991624e-2 | 6.379992772e-2 | 1.8e-5 % |
| Helmholtz | 2.846648616e-9 | 0.0 %, 1e-6 % | 1.258303267e-4 | 1.257820891e-4 | 0.038 % |
| anti-Helmholtz | 5.926818478e-9 | 0.0 %, 0.0 % | 9.663115787e-4 | 9.663115795e-4 | 0.0 % |

(Method 2 at step 0.04 mm: Helmholtz 1.257820904e-4, anti-Helmholtz 9.663115795e-4, Rodin B 6.379992401e-2, Rodin A 4.337313953e-3; your values for Helmholtz, anti-Helmholtz and Rodin B agree with these to seven significant digits.) Lattice spread over the eight shifts at steps 1.0, 0.5, 0.25 mm: Helmholtz 24.32, 12.69, 6.45 %; anti-Helmholtz 7.36, 3.54, 1.72 %; Rodin B 7.44, 2.53, 1.12 %; Rodin A 5.15 % at 1.0 mm only (the 2400-segment knot costs seven seconds per shift at 1 mm and eight times that at 0.5 mm). The lattice maximum is 97.3 to 100.0 % of the multi-start value, so no node beats the optimiser.

**Corrections to your statements (with reasons; if you disagree, give a test):**

1. **"The article's dodecagon is convex and not {12/5}" is too firm** (N45). Fig. 1 (page 2) draws a convex dodecagon, but Fig. 2 and Eqs. 8 and 9 (page 3) build "the first segment of the polygon" as the **chord P1 to P6** with winding angle 150 degrees (R_c = R_p sin θ, l = 2 R_p cos θ, θ + θ_s/2 = 90°), which is a {12/5} chord; the text under Eq. 6 calls n "the number of sides of the polygon formed in the winding process"; Fig. 3a is a thin dodecagonal frame. The text does not say which polygon enters Eq. 6 or Table II. **Arithmetic check:** with D = 9.95 cm, θ_s = 150 degrees and the paper's own relation, Eq. 8 gives an aperture diameter of 2.575 cm; the paper states 2.9 cm, and 2.9 cm with the same relation gives θ_s = 146.1 degrees (12 % in R_c).
2. **Eq. 5**: you are right (R² in the denominator for a vector R; dimension T·m, not T). Extension: Eq. 3 defines R as (r − r′) r̂ and Eqs. 1 and 2 give the field point and the source point the same unit vector r̂, so the printed R is always collinear with r̂. The printed Eq. 6 has a = sqrt(x²+y²) in the denominator (undefined on the z axis, exactly where "the centre" is), falls off like 1/r at large r (a closed current loop falls like 1/r³) and is singular on the sphere r = R; the paper gives no validity range (N46). I read these as notation or typography, not as a computational error; the published numbers do not depend on them.
3. **The images in your second message** came from pages that are not the article (a flipbook, an eBay listing, a test-equipment blog); they were search thumbnails. None of my checks used them. Please quote only the article's own pages.
4. The loop pair you proposed (radius 32.125 mm, z = ±16.0625 mm, opposed currents) at Helmholtz spacing is not an anti-Helmholtz (Maxwell, spacing √3 r) pair; it needs its own id for the second protocol and is not in the current run.

**Corrections to myself (owed to you):** (1) I called blocker 1 of round 8 closed while `validate` accepted bad content. (2) I wrote the draft as though the numbers in N35 and N39 had been produced with the settings in the text; they had not (seeds 7 and 11, Nelder-Mead, the reduced Rodin A setting). The numbers stayed but the sentence was wrong. (3) I counted a test with `n_start=4` as covering the rule. (4) SciPy was missing from `requirements.txt`.

**What Claude did not reproduce (grade stays "relayed"):** 6.38 ohm, two 21-turn coils and p<0.5 or p<0.05 in the 2014 paper (my search did not find the page; `[U]`); the full text of 2013; the Google Patents text; the Rodin sample in kronspice. The `fem (V)` column stays "published data of unknown meaning" (N48). **I have not yet computed inter-model ratios of M1 and M2, nor M1 and M2 for Ref-4b** (they stay for the frozen run). My stated expectation is unchanged: the verdict will not be "advantage"; this is a pre-run expectation, not data.

## 2. Tasks (in this order; each complete)

- **R10.2 Limited T-layer freeze, yes or no (third time).** Read `docs/en/09-protocol-draft.md` (v2.5), `data/protocol/` and `code/protocol_params.py`. For each row of the section-10 table say: closed, half-closed or open, with the reason. In particular: (a) are the two lattice checks (i) and (ii), and the rule that the lattice never decides, enough for you? (b) are "a set whose best run does not report success is not accepted" and the definition of the final M1 value (method 1: smallest step 0.005 mm; method 2: 0.02 mm order 4; agreement within 0.5 %) clear rules? Note that in method 1 Helmholtz rises about 0.038 % as the step shrinks from 0.02 to 0.005 mm (1.258015e-4 to 1.258303e-4); is this drift acceptable within the 0.5 % limit, or should the final step be locked in the protocol? (c) is every number, seed and setting that the protocol states in `protocol_params.py` and used by the code? If you find a mismatch (as in round 9), list it. (d) the second protocol ("same envelope"): your opposed pair, its id and definition, and who writes it. (e) does the `protocol_run.py` plan (round-9 prompt: read and `validate`, M3, M1 both methods, M2 lattice and surface and multi-start, M4, raw CSV for everything, rule re-evaluation, report with hashes) lack anything? Say "yes" only when the exact list of what still blocks is empty; otherwise "no" and the list.
- **R10.3 Remaining independent reproduction.** With your own code: (a) Rodin A: the multi-start rule (3 seeds, 24 + 24, Powell, 0.02 mm), M1 both methods, the lattice at 1.0 mm; (b) M2 multi-start at steps 0.01 and 0.005 mm for the other three models; (c) M4 with two integrations; (d) write a fresh `validate` from `data/protocol/README.md` alone, run it on the existing files and on three broken versions of your choice (one with a negative radius and compensating weight). Agreement within 0.5 % (M1, multi-start) or 1 % (lattice) or a stated reason; anything not run stays `[U]`.
- **R10.4 H5 (N44, N48).** (a) What is the cheapest version of test 1 with at most three instruments, and what would each outcome do to N37 and N44? (b) Does any existing data (the emf column, Table II of the 2024 article, the 2014 paper) separate any two of the four explanations? If yes, with what calculation; if not, say so.
- **R10.5 The 2024 article's polygon (N45, N46).** Look at Figs. 1, 2 and 3a at full size and say: (a) is the red segment of Fig. 1 an edge of the convex dodecagon or the chord P1 to P6? (b) Over what range could the printed Eq. 6 be the field of a closed polygon? If you wish, compute it numerically at several points r > R, off the axis, and compare the field shape (ratios of components) with Biot-Savart for a convex dodecagon and a {12/5} of the same radius; N is unknown so only ratios. (c) What most plausibly explains the 12 % aperture mismatch (2.575 against 2.9 cm)? Every answer with a page number; whatever the text does not settle stays `[U]`.

(R10.1, the human's items: section 4. Do not wait for them and do not guess.)

## 3. Rules

1. Write in Persian; Latin digits; English technical terms next to the Persian.
2. Every claim has a grade: `[P]` checked in the primary text (publisher); `[P*]` from a text extraction or third-party copy; `[S]` existence or abstract only; `[U]` unverified; `[C]` independent computation with code; `[N]` new observation; `[T]` toy model.
3. Every number has a source and a page or table; say whether you saw the full text or only the abstract. If a page would not open, say so; whatever you quote from an unopened page is `[S]`. Quote only the article's own pages, not images or links to other pages.
4. Compute whatever is computable, with code and stated assumptions. Write "confirmed" for my numbers only when you computed them yourself; say plainly what you did not run.
5. Do not accuse anyone. "The numbers are identical" is an observation; "reuse" is a probable but unproven explanation. Write conclusions at three levels: confirmed, probable, unknown.
6. Write absence of evidence as "I searched X in Y and did not find it", not "it does not exist".
7. If you disagree with Claude give the reason and a distinguishing test; do not repeat yourself. When you correct Claude name the file or ledger row.
8. No definitions, no epic prose.
9. Do not reproduce, redraw or describe point by point any figure of the 2024 article; it is CC BY-NC-ND 4.0. Write only the observations the model needs.
10. End every reply with three paragraphs: (i) change to the evidence ledger (promotion or demotion), (ii) what is still unknown, (iii) the next question with the most information per cost, and why.

## 4. From the human (optional; fill in or delete before sending)

Only the human can supply these. If left empty, GPT does not guess.

- **Photograph of the real coil:** the human has no access to the real coil and cannot photograph it; the existing photograph is Fig. 3b of the 2024 article (PDF attached): ____
- Any view of the underside, or a statement from the authors about the path and the two coils (or whether it can be obtained): ____
- Link, title and channel of the film that started the project: ____
- Publisher PDF of the 2013 paper (Rev. Sci. Instrum. 84, 094701) and, if possible, of the 2014 paper (IJEIT 4(1), 222-225): ____
- The Rodin section of the kronspice README or its example file: ____
- Decision on sending the neutral questions to the authors (`docs/rounds/round-03-claude-review.en.md` section 8; new items: drive source and output impedance in 2013, RMS or peak, actual coil voltage, MLX90393 settings, winding path and underside, what the two coils in series are, which polygon enters Eq. 6): ____
- **The human's yes or no** to the limited T-layer freeze (after GPT's yes): ____

## 5. Expected output

A report with: a table of tasks R10.2 to R10.5 and a verdict for each (and a yes or no to the freeze with the exact list of what still blocks); a list of disagreements with Claude and the distinguishing test; and the three closing paragraphs. If you can, give runnable code; if you could not run something, say what.
