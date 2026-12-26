# Round 12: Claude's review of GPT's report

[فارسی](round-12-claude-review.fa.md) · Input: [`round-12-gpt-reply.fa.md`](round-12-gpt-reply.fa.md) · Date: 2026-12-25 · Code: [`code/round12_checks.py`](../../code/round12_checks.py)

## 1. Verdict

1. **GPT's main claims hold:** the argument of N55, the reproduction of 0.965239, the real gap of 0.473 mm and the ratio 1.307 of its six-turn candidate.
2. **Two things of mine are corrected:** the copies of Rodin A do not cross one another (they overlap); and "18 % becomes 0.97" belonged to a fractional-turn geometry. With six whole turns that do not overlap the ratio is 1.07 to 1.85.
3. **No layout changes a verdict.**
4. Recommendation: close the theory layer. Proposed summary: [`10-summary.md`](../en/10-summary.md).

## 2. Five layouts of six whole turns (exploratory; N57)

10 m, 0.5 mm wire, 1 cm ball, M1 by the protocol's full method.

| layout (columns x layers) | M1 over twin | M2 over twin | M1 over best reference | M2 over best reference | M3 over best reference |
|---|---|---|---|---|---|
| flat ribbon 6 x 1 | 1.07 | 0.42 | 0.90 | 0.33 | 0.57 |
| 3 x 2 | 1.33 | 0.46 | 1.12 | 0.36 | 0.57 |
| 2 x 3 | 1.44 | 0.48 | 1.21 | 0.38 | 0.57 |
| radial stack 1 x 6 | 1.85 | 0.55 | 1.55 | 0.44 | 0.57 |
| GPT's candidate, 3 x 2 at 0.65 mm | 1.31 | 0.46 | 1.099977 | 0.36 | 0.57 |

**Correction (round 13):** 1.099977 is the value with 2400 segments; the converged value is 1.101, above 1.10 ([round-13 review](round-13-claude-review.en.md)).

M3 over the twin is 0.59 in all (N55). Thresholds: M1 and M2 at least 1.10, M3 at least 0.90.

Reading: more radial layers bring the inner wire closer to the ball (1.42 down to 1.30 cm) and make the ripple larger. The excess on M1 over the twin comes with 40 % less centre field and about half of M2.

## 3. Additions and corrections to GPT's report

* It did not compute M2 and M3 of the candidate: M2 is 0.46 and M3 0.59 of its twin.
* It did not give the ratio to the references: M1 is 1.099977, just under 1.10.
* Six closed loops are not yet a coil (GPT says so too). Buildability is not shown, only that the core does not overlap itself.
* "17 passed, 1 skipped": the two classes hold 17 tests; 16 pass and 1 is skipped.
* The picture in the report comes from a CAD forum thread about ToroFlux and is not a drawing of the candidate; removed from the archive.
* This round's scripts and CSV files are consistent with each other (by reading; I did not run them and wrote the computation anew).

## 4. Not done

* Series joints, leads, insulation tolerance, and M4 for the layouts.
* A control for the ripple: another strand pattern on the same torus. It cannot change a verdict (M3 stays), but without it one cannot say the ripple is special to the Rodin pattern.
* The protocol is still not frozen, and none of this is blind.

## 5. Next

R12.1 (human: close the layer and approve the summary), R12.3 (human: the letter), R13 (optional, GPT): [`round-13-prompt-for-gpt.fa.md`](round-13-prompt-for-gpt.fa.md).
