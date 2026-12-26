# 01 Scope and method

## The question

Popular material around Tesla, "3-6-9", Vortex Math and the Rodin coil mixes several different kinds of claim.
This dossier separates them and asks of each: **what is the claim, how strong is the evidence, what would change
our mind?** Four questions define the result:

1. What are the numbers 3, 6, 9 structurally (mathematics)?
2. What documented relationship did Tesla have with them (history)?
3. From the chain *number, geometry, field, biology*, what is testable, and what do the tests say?
4. If there is a "miracle", in which layer does it live?

## The inference chain

![Evidence chain](../../figures/fig08_evidence_chain.png)

Each arrow is a separate claim with its own test. Credibility earned in one layer does not transfer to the next:
a true theorem about arithmetic says nothing about magnetic fields, and a measured field says nothing about biology.
The shortcut "the numbers themselves change the physics" has no proposed pathway, no prediction and no test.

| Interface | Claim | Status at closing |
|---|---|---|
| A to B | the winding geometry follows from mod-9 structure | open and a-posteriori: station count, pitch angle and (p,q) are design choices, not derived |
| B to C | geometry determines the field | solid (Biot-Savart; 89.956 uT/A per smooth T(5,12) path reproduced by two codes); inputs (turns, wire, path) are unpublished in the 2024 paper, and the 2024 theory and simulation columns are not proportional to current (N12 to N14) |
| C to D | the field acts on a cell | each direct coupling path estimated here is far below thermal noise at 1-4 mT (doc 05) |
| D to E | the stimulus changes biology | mixed results from one research network, no independent replication |
| A to C (shortcut) | "the numbers 3-6-9 change the physics" | no mechanism proposed |

## Evidence grades

| Tag | Meaning |
|---|---|
| `[P]` | checked against the primary text (paper, book, page) |
| `[S]` | existence, abstract or bibliographic record confirmed; detailed numbers not seen in the full text |
| `[U]` | unverified: only asserted in an earlier conversation or secondary source |
| `[C]` | an independent, reproducible calculation or a correction made here |
| `[N]` | a new observation made in this project |
| `[T]` | toy model with explicit assumptions; must be reproduced, not trusted |
| `[P*]` | read from a text extraction of the primary source; confirm against the typeset original |

Claims also carry a status: **confirmed**, **corrected**, **open**, **unverified**, **rejected**.

## Working protocol (three-member research group)

| Member | Role |
|---|---|
| Human (repository owner) | sets the question, judges meaning and importance, makes final decisions |
| Claude | finds and reads sources, runs independent checks, builds computational models |
| GPT | critical review, reproduction of calculations, finding errors in arguments |

Rounds alternate. Each round has a *prompt* (what is asked and which rules apply), a *reply*, and a *review* of that
reply by the other assistant. The log is in [`docs/rounds/`](../rounds/README.md). Rules for every reply:

* every claim carries an evidence grade; every number carries its source and whether it was seen in full text;
* anything computable is computed, with code and assumptions shown;
* "no evidence found" is never written as "impossible", and a possibility is never built out of missing evidence;
* disagreement must come with a distinguishing test, not repetition;
* each reply ends with (i) changes to the ledger, (ii) what is still unknown, (iii) the next question with the highest information per cost.

## Limits of this dossier

* Several primary sources were read through text extraction, not as typeset pages (tag `[P*]`).
* Full texts of the 2014 to 2022 cell studies have not been read; their numbers are `[U]` or `[S]`.
* The film that started the project has not been named; none of its specific claims has been checked.
* AI assistants make mistakes. The first handoff contained unverifiable details that were removed before it was sent;
  later rounds found further corrections. Treat this repository as a worked audit trail, not an authority.
* Third-party papers are cited, never stored (`LICENSE-DOCS.md`).
