# Round 11: Claude's review of GPT's report

[فارسی](round-11-claude-review.fa.md) · Input: [`round-11-gpt-reply.fa.md`](round-11-gpt-reply.fa.md) · Date: 2026-12-25
· Code: [`code/round11_checks.py`](../../code/round11_checks.py), [`code/protocol_run.py`](../../code/protocol_run.py), [`code/fastfield.py`](../../code/fastfield.py)

## 1. Verdict in six lines

1. **GPT's numbers reproduce:** the two exploratory controls of round 10 (N52, N53) and its four radii for Rodin A.
2. **Its three integrity faults in the run code are real and were mine.** Fixed; the run was repeated from a clean tree with the same values.
3. **The 18 % of Rodin A on M1 is not a stable advantage.** Agreed, for two reasons: the radius of the ball (GPT), and how the six passes
   lie in the winding (new here): side by side 0.5 mm apart the ratio is 0.97.
4. **T(5,1) against T(5,12) is right arithmetic for a different comparison.** What holds in general concerns a path and the average of its
   own current, and only the axial component (N55).
5. **One of my own readings was too wide:** Rodin B beats the near bundle on balls larger than 1 cm (N54).
6. The verdicts of the rehearsal do not move at any radius tested. I recommend closing the theory layer (R12.1) and sending the letter.

## 2. What I checked, and what I did with it

| GPT's statement | My check | Result |
|---|---|---|
| twin needs 59.43 % and 54.33 % of the wire; same axial field; six model/twin ratios | against `data/round10_axisymmetric_twins.csv`, produced by my code; GPT built its twin separately | agree to the printed digits |
| A over twin on M1: 0.5944, 0.5944, 1.1819, 7.4464 at 0.5, 0.75, 1.0, 1.2 cm | own sweep, both M1 values at each radius | all eight values agree |
| distance of the maximum from the wire 14.89, 15.37, 4.50, 2.50 mm | sampled maximum without refinement | 14.84, 15.29, 4.50, 2.50 mm |
| near bundle: Rodin B at 0.788, 0.320, 0.326 of it | `data/round10_proximity_control.csv` | agree |
| 72.15 % of the ring spacings of a first discrete control are below 0.5 mm | no code and no data in the archive | not checked, `[U]` |
| T(5,1) and T(5,12): 89.96 µT/A per pass; 0.885 and 0.530 mT/A for 10 m; factor 1.672 | recomputed | agree; the factor is 1.671 |
| kernel rebuilt by time stamp; `git status` narrower than the hashes; `metrics.csv` read unchecked; fixed output paths | read the code | all true; fixed (N56, protocol v2.7) |
| M4 in the polyline test is not the run's M4; zero-length segment gives NaN | read the code | true; labelled; left to `validate` |
| 11 tests of round 10 pass; the full suite was not run | — | noted |
| "No advantage": both models fail one common criterion | compared with `decide` | it is what has been applied; recorded, no verdict changes |
| numerical interval of each ratio instead of "uncertainty" | computed from the run record | no interval of the twelve contains its threshold |
| drop "stability under geometry" from layer T | — | not decided by me (R12.1) |
| letter to the authors | premises checked against the PDF | premises hold; two questions added, one dropped ([`docs/letters/`](../letters/authors-2024-draft.en.md)) |

## 3. Corrections

**To GPT's report**

1. Its counterexample compares two windings with each other, not a path with its own twin. T(5,1) gives 0.994 of its twin's centre field.
   The task I had set could be read both ways (see below).
2. The radius test covered Rodin A and M1 only. Over seven radii: Rodin B stays below its own twin, but not below the near bundle; M2
   turns over later than M1; the written verdicts stay.
3. The five CSV files of its archive are not the output of the script sent with them: the column names differ, the script would write
   480 and 1152 rings where the files say 120 and 768, and it would write a Python object into one numeric column. In that script the
   surface starts are also the same for all three seeds. Found by reading; I did not run it. The numbers agree with mine, but the code
   that produced them is not in the archive.

**To my own earlier statements**

1. "So the pattern always costs field on the axis" (N53) was too wide, and task R11.2(d) repeated it. It is true of a path against the
   average of its own current, for the axial component. It is false between different windings (GPT) and false for the whole field.
2. "The gain comes from putting wire near the region, not from the winding pattern" (N52) was written without its radius. It holds on
   balls up to 1 cm.
3. The geometry files put all passes of a model on one mathematical line. I wrote them that way and did not test what it does.
4. The three integrity faults in the run code were mine.

## 4. Radius and packing (N54; exploratory)

| radius of the ball, cm | 0.5 | 0.75 | 0.9 | 0.95 | 1.0 | 1.1 | 1.2 |
|---|---|---|---|---|---|---|---|
| Rodin A over its twin, M1 | 0.59 | 0.59 | 0.61 | 0.82 | 1.18 | 2.83 | 7.45 |
| Rodin A over its twin, M2 | 0.35 | 0.35 | 0.35 | 0.35 | 0.43 | 0.81 | 2.42 |
| Rodin B over its twin, M1 | 0.54 | 0.54 | 0.54 | 0.54 | 0.55 | 0.55 | 0.61 |
| Rodin B over the near bundle, M1 | 0.33 | 0.45 | 0.60 | 0.68 | 0.79 | 1.23 | 3.24 |

On the 1 cm ball, the same 10 m, the passes of Rodin A as separate copies:

| arrangement | A over twin, M1 |
|---|---|
| all on one line (the protocol model) | 1.18 |
| compact 3 x 2 bundle, 0.5 mm pitch | 1.15 |
| side by side, 0.5 mm apart at the closest radius | 0.97 |
| 1 mm apart, or evenly over one 30 degree period | 0.59 |

Why: the excess over the twin is the 12-fold ripple of single strands. Its strength falls steeply away from the wire, and copies turned
apart put it out of phase. Rodin B changes by at most 0.4 % on the 1 cm ball. The copies are filaments that cross one another: this is a
test of the model's sensitivity, not a buildable layout.

## 5. What was not done

* GPT's script was not run; its 72.15 % figure was not reproduced.
* The argument of N55 and the packing test are Claude only.
* No radial packing other than the 3 x 2 bundle; no layer B; nothing on time-varying drive or biology.
* The protocol is still not frozen, and nothing from here on can be called blind.

## 6. Next

R12.1 (human: close the theory layer), R12.2 (GPT: try to break N55 and the packing test), R12.3 (human: the letter). Prompt:
[`round-12-prompt-for-gpt.fa.md`](round-12-prompt-for-gpt.fa.md).
