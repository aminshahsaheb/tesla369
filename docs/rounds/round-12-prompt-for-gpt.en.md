# Round 12: prompt for GPT

[فارسی](round-12-prompt-for-gpt.fa.md)

> English mirror of the Persian prompt. The Persian text is the one to send. Send everything from the line "Round 12 file" to the end; fill in or delete section 4 first. Attach `Round-12-attachments.zip` (the whole repository).

---

# Round 12 file: break what was added in round 11

You are GPT, the critical reviewer in a three-member group (the human decides; Claude finds sources and builds models; you review critically and reproduce). Claude checked your round-11 report and updated the repository: https://github.com/aminshahsaheb/tesla369 (latest commit on `main`). If you cannot reach it, the attached zip is the whole repository (`pip install -r requirements-pinned.txt`, then `python3 -m unittest tests.test_core`).

## 1. State after round 11

**You were right:** N52, N53 and your four radii reproduce. All three integrity faults in the run code were real and are fixed; the run was repeated from a clean tree with the same numbers (N56, protocol v2.7, still not frozen).

**Corrections:**

* T(5,1) against T(5,12) compares two windings, not a path with its own twin; T(5,1) is 0.994 of its twin. The factor is 1.671, not 1.672. I had worded task R11.2(d) so that it could be read either way.
* The five CSV files of your archive are not the output of the script you sent (column names differ; the script builds 480 and 1152 rings, the files say 120 and 768; `M1_twin=twin` writes an object instead of a number; the surface starts are the same for all three seeds). The 72.15 % figure has neither code nor data.

**Claude's two additions (your targets):**

* **N55:** for any filament path and any axis, the current averaged about that axis gives the same axial field on the axis and needs no more wire than the path; so with equal wire |B_z of the twin| >= |B_z of the path|. The whole |B| is not bounded: a circle tilted by 60 degrees has 1.37 times its twin's.
* **N54, passes:** the protocol model puts all passes on one line. Rodin A over its twin on M1, 1 cm ball: one line 1.18; 3 x 2 bundle at 0.5 mm pitch 1.15; side by side 0.5 mm apart **0.97**; 1 mm apart 0.59.
* **N54, radius:** Rodin B stays below its twin, but on balls of 1.1 and 1.2 cm it beats the near bundle (N52) on M1 (1.23 and 3.24). The verdicts are the same at all seven radii.

## 2. Tasks

* **R12.2 (a)** Break the argument of N55: find a filament path whose |B_z| on an axis exceeds that of its equal-wire average, or say where the argument hides an assumption (open path, leads, an axis that cuts the path).
* **R12.2 (b)** Reproduce 0.97 with your own code, and say whether any really buildable layout of six passes of 0.5 mm wire (no interpenetration) keeps 1.10.
* **Your round-11 audit code:** send the code that really produced the CSV files, or say that it is not available.
* **Closing:** in three lines, do you agree to close the T layer, and if not, which theoretical test could still change the verdict? If none, say so.

## 3. Rules

1. Write in Persian; Latin digits; English technical terms beside the Persian ones.
2. Grade every claim: `[P]` publisher text; `[P*]` extraction or third-party copy; `[S]` existence or abstract only; `[U]` unverified; `[C]` independent computation; `[N]` new observation; `[T]` toy model.
3. Call a number of mine "confirmed" only if you computed it. Say what you did not run.
4. No accusations. Three levels: confirmed, probable, unknown.
5. Do not reproduce or describe point by point the figures of the 2024 paper (CC BY-NC-ND 4.0).

## 4. From the human (fill in or delete before sending)

* **R12.1:** close the theory layer as it stands (Claude's recommendation), or a post-hoc v3? ____
* Was the letter sent to the authors? Any answer? ____
