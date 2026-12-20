# 09 Fair-comparison protocol v2.1 (DRAFT, not frozen)

[فارسی](../fa/09-protocol-v2.1-draft.md) · [Index](00-index.md)

**Status: draft. Nothing in this document has been run as a decision.** It answers ledger question Q3.2 ("is a Rodin winding
different from plain coils made of the same wire?") for the *magnetic field* only. It says nothing about biology.
Authors of the draft: Claude (v2, round 4) with GPT's amendments (round 5). It becomes a protocol only after an explicit
yes from GPT and from the human (R6.2), after which the code and data hashes below are filled in and nothing changes.

## 1. What the result can and cannot mean

* It compares field maps of geometries built from **equal wire carrying equal current** in a **wire-free region** near the
  centre. It is a statement about geometry, in a thin-filament model.
* It does not say that the published coil has these maps: the real winding path (turns, return paths, surface routing,
  connections) is not in the papers (R4.2, R6.1). Rodin B is a planar skeleton whose chords cross in the plane; a real wire
  needs height separation.
* M2 is a field-gradient product in T^2/m. It is not a force: a force needs a volume, a susceptibility and a medium.

## 2. Two layers, kept apart

| Layer | Allows | Status |
|---|---|---|
| T, theory per wire length | fractional turns, filaments | can be run once the protocol is frozen |
| B, buildable | integer turns, pitch, connections, return path, wire section | **cannot be defined** without a photo or CAD of the real winding; no result is claimed for it |

## 3. Equal conditions (layer T)

10.000 m of 0.5 mm copper at 20 C (rho 1.724e-8 ohm m): R = 0.878 ohm; I = 1.000 A; P = 0.878 W (N36).

## 4. Geometries (origin at the ring centre, axis z)

| Name | Definition | Wire used |
|---|---|---|
| Rodin A | smooth torus knot T(5,12), R = 3.2125 cm, a = 1.7625 cm, one pass 1.698 m, 5.89 passes | 10 m |
| Rodin B | chord star {12/5}: 12 points on R = 4.975 cm, 150 deg apart, straight chords, one pass 1.153 m, 8.67 passes | 10 m |
| Ref-1 | plain loops, r = 3.2125 cm, plane z = 0, 49.54 turns | 10 m |
| Ref-2 | Helmholtz pair, r = 3.2125 cm, gap r, 24.77 turns per coil, co-directed | 10 m |
| Ref-3 | anti-Helmholtz pair, r = 3.2125 cm, gap sqrt(3) r, 24.77 turns per coil | 10 m |
| Ref-4 (proposed, open) | plain loops at the aperture radius 1.45 cm, 109.8 turns: the best simple compact coil that keeps the wire outside the region | 10 m |

All wire must stay at least 1.25 cm from the origin (smooth knot 1.45 cm, chords 1.288 cm, Ref-4 1.45 cm).

## 5. Region and metrics

Region: the wire-free ball of radius 1.0 cm at the origin.

| Metric | Definition | Method |
|---|---|---|
| M1 | max over the ball of the Frobenius norm of grad B | on the **sphere surface** (maximum principle, N35): 20000 Fibonacci points plus local refinement, stencil 0.02 mm; the interior lattice with the same stencil must not exceed it by more than 0.05 % |
| M2 | max over the ball of the norm of grad(B^2)/2 | no maximum principle: surface sampling and an interior lattice, the larger value, at three lattice steps with convergence reported; named "field-gradient product", never "force" |
| M3 | B at the centre | exact |
| M4 | mean of the norm of B over the ball | own convergence study (it is not harmonic) |

Numerics: smooth knot polylines of 1200, 2400 and 4800 segments must agree to 0.5 %; for lattice quantities (M2, M4) eight
lattice shifts (0 and h/3 on three axes) and the maximum is reported; the criterion is a change below 1 % between the two
finest steps. A metric that does not meet it is reported as "not converged", not as a number.

## 6. Decision rule (GPT's, round 5)

* **Advantage** only if both Rodin A and Rodin B pass all of: M1 at least 1.10 times the best gradient reference (Ref-1 to
  Ref-3, plus Ref-4 if adopted); M2 at least 1.10 times the best reference; M3 at least 90 % of Ref-1 and Ref-2; convergence;
  stability under geometry and shift sensitivity.
* **No advantage** if both models fail the 10 % margin in M1 or in M2, or both fail M3.
* **Inconclusive** if one model passes and the other does not, if the result changes with the lattice shift, if a metric does
  not converge, if uncertainty intervals overlap, or if the geometry is incomplete.
* A 10 % margin is meaningful only if the total relative uncertainty is at most about 4.76 %, because (1 + 0.0476) /
  (1 - 0.0476) is about 1.10. The geometric-tolerance budget (wire position, ring radius, section) must be stated and
  propagated before freezing.

## 7. What is already known before the run (stated in advance, on purpose)

Neither Claude nor GPT is blind: both have seen per-ampere gradient values (round 4 CSV, N35). Freezing therefore gives
procedural integrity and traceability, not blindness. The part that follows from bookkeeping alone (N36): the smooth knot
gives 54.7 % of Ref-1 and 76.5 % of Ref-2 in centre field per metre of wire and fails M3; the chords pass M3. Under the rule
above this points to "inconclusive" or "no advantage". Claude's stated expectation, written before the frozen run: the
verdict will not be "advantage". If it is, that deserves scrutiny first.

## 8. Freeze checklist (GPT's list)

| Item | State |
|---|---|
| coordinates and current directions of every geometry | drafted in section 4; directions to be written as files |
| definition of Ref-1 (turns, pitch, position, connection) | layer T drafted; layer B impossible without the photo |
| connection and return paths | not defined (Rodin B skeleton only) |
| thin filament versus real section | thin filament; section effect to be bounded |
| metric methods (M1 to M4) | drafted in section 5 |
| lattice, shifts, convergence, thresholds | drafted in sections 5 and 6 |
| geometric tolerance budget | **open** |
| reference set | **open** (Ref-4) |
| SHA-256 of `code/protocol_run.py` and its inputs | to be filled at freeze: `code: ____`, `data: ____` |
| record of every output, including failures | to be committed with the run |

Verdict of the round-5 reviewer (GPT): not yet frozen.
