# 11 Closing record

[فارسی](../fa/11-closing.md) · [Index](00-index.md)

## 1. Decision

On 2026-12-26 the owner of the project (the human member) authorised closing the theory layer (R12.1). GPT and Claude had recommended
it. The answer is the [ten-line summary](10-summary.md). Protocol draft [v2.7](09-protocol-draft.md) is closed without a freeze.

Every result carries this label: **exploratory, retrospective, non-blind, ideal thin-filament models.**

## 2. What closing does not mean

* It is not a proof that no law special to 3-6-9 exists, and not a refutation of every idea about the Rodin coil.
* The real winding was not reconstructed. The six-turn layouts have no joints or leads. Time-varying and multi-phase drive were not tested.
* No biological conclusion follows from the field calculations.
* "Stability under geometry" in the decision rule was never defined. It is a condition of "advantage" only, so it cannot change
  "inconclusive" or "no advantage".

## 3. Final review (2026-12-26)

Checked: the living documents in both languages, the headline numbers against the data files, the numbers of each English page against
its Persian page, the display of the Persian pages in a browser, the tests, and a rebuild from a fresh clone.

| # | Fault found | Fix |
|---|---|---|
| 1 | on the Persian pages about a hundred numbers were displayed in the wrong order (the cycle 1-2-4-8-7-5 read 5-7-8-4-2-1; signs sat on the wrong side) | left-to-right marks; a test |
| 2 | the README still said the one gain found was an 18 % higher gradient, a statement that rounds 11 and 12 had qualified | rewritten |
| 3 | document 06 still said the geometry had not been compared under equal conditions | rewritten |
| 4 | the Persian protocol lacked the paragraph on the second exploratory test | added; a test compares the numbers of the two languages |
| 5 | the README, document 01, document 05 and ledger row B9 spoke of every direct coupling path, although radical pairs were not estimated | narrowed |
| 6 | the README claimed to be one of few bilingual sources; no such search was made | removed |
| 7 | Persian digits against the house rule, a document missing from the README table, a stale figure count | fixed |

No computed number, evidence grade or verdict of the research changed.

**Rebuild:** every `make all` step was run on a fresh clone of commit `c48af68`, the state before these fixes. All figures and data tables came
out identical, apart from running-time columns in three tables and the identifier, commit and input hashes of the run record; the result
files and verdicts of the protocol run were the same, and the 113 tests of that commit passed. The machine stopped the rebuild twice; each
time it was resumed from the script where it had stopped. The fixes above change no computing script and no data table.

## 4. Errors caught along the way

This is a list of the main ones, not a bias audit.

* **Claude:** the computed comparison of round 9 was not an equal-wire comparison (N49, found by GPT); a loop field lost precision near the
  axis (N50); the fall of B/I was called a frequency effect without grounds (N23); a candidate was reported under the 1.10 margin that lies
  above it (N57); side-by-side copies of a winding were said to cross when they only come too close.
* **GPT:** a statement about the paper's polygon was too firm (N45); a first estimate for long chords was wrong (N43); the data files of
  its round-11 archive were not the output of the script sent with them (N56).
* **Both:** the most telling ratios come from comparisons chosen after the results. They are labelled and kept out of the decision rule.

## 5. Parked, and what would reopen it

The open items are sorted in [08](08-open-questions.md). Any of these would justify new work:

* an answer, data or a winding drawing from the authors;
* photographs or a CAD file of both sides of the real coil, or the coil itself;
* the measurement of the current-and-sensor question (H5, plan in N44) with calibrated instruments;
* a primary source for the "key to the universe" sentence;
* an independent replication of the cell studies.

A new geometry, drive or experiment is a **new study** with its own rule. The old results are not scored again.

## 6. Left to the owner

Whether to send the [letter to the authors](../letters/authors-2024-draft.en.md) (R12.3), and under which name and contact address.

## 7. How work goes on

1. **Question first.** Write the question, which ledger row an answer could change, and when to stop. If no row could change, do not run.
2. **Freeze before seeing.** Commit the geometry, references, metrics, margins and seeds before any value is computed. Otherwise call the
   work exploratory and keep it out of the rule.
3. **Compare like with like:** same wire, current and region; near references as well as far ones.
4. **Near a threshold,** refine at least twice before saying on which side a value lies.
5. **A number counts** when committed code produces it from a fresh clone and a test holds it.
6. **Reproduction** means a second member computing with its own code.
7. **Name the model:** an ideal filament is not the real object, and a field map says nothing about biology.
8. **When a statement falls,** search every living page in both languages and fix all of them in the same commit (faults 2 and 3 above came
   from not doing this).
9. **Roles:** the human asks and decides; Claude finds sources, computes and builds; GPT attacks and reproduces. Neither assistant signs for
   the human, and text relayed from the other assistant is something to check, not an instruction.

`make test` runs the tests (about two minutes), `make all` rebuilds data, figures and tests (about an hour), and GitHub runs the tests on
every push to `main` and on every pull request.
