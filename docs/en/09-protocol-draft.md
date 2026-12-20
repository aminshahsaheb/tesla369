# 09 Fair-comparison protocol, draft v2.2 (not frozen)

[فارسی](../fa/09-protocol-draft.md) · [Index](00-index.md)

**Status: draft. Nothing in this document has been run as a decision.** It answers ledger question Q3.2 ("is a Rodin winding
different from plain coils made of the same wire?") for the *magnetic field* only. It says nothing about biology.
Authors of the draft: Claude (v2, round 4), GPT's amendments (round 5), GPT's round-6 amendments applied here as v2.2.
It becomes a protocol only after an explicit yes from GPT and from the human (R7.2), after which the code and data hashes in
section 10 are filled in and nothing changes. The file was named `09-protocol-v2.1-draft.md` until round 6; the version is
now written inside the document so that links do not break at every revision.

**Registration wording (GPT, round 6):** the freeze is a *prospective auditable registration, unblinded*. It gives
traceability and procedural integrity. It does not give blindness (section 7). Until the freeze, inter-model ratios of the
decision quantities M1 and M2 are not published; per-model per-ampere values already are (rounds 4 to 6 CSV files).

## 1. What the result can and cannot mean

* It compares field maps of geometries built from **equal wire carrying equal current** in a **wire-free region** near the
  centre. It is a statement about geometry, in a thin-filament model.
* It does not say that the published coil has these maps: the real winding path (turns, return paths, surface routing,
  connections) is not in the papers (R4.2, R7.1). Rodin B is a planar skeleton whose chords cross in the plane; a real wire
  needs height separation.
* M2 is the maximum gradient of half the squared field, in T^2/m. It is not a force: a force needs a volume, a
  susceptibility and a medium.

## 2. Two layers, kept apart

| Layer | Allows | Status |
|---|---|---|
| T, theory per wire length | fractional turns, filaments | can be run once the protocol is frozen; the run is called the **T-layer frozen run** and is never presented as confirming a buildable model |
| B, buildable | integer turns, pitch, connections, return path, wire section | **cannot be defined** for the Rodin windings without a clear photo or CAD (both sides, one continuous wire path, start and end connections, crossings, turns and layers, measurable dimensions); no result is claimed for it |

## 3. Equal conditions (layer T)

10.000 m of 0.5 mm copper at 20 C (rho 1.724e-8 ohm m): R = 0.878 ohm; I = 1.000 A; P = 0.878 W (N36, reproduced by GPT).

## 4. Geometries (origin at the ring centre, axis z)

| Name | Definition | Wire used |
|---|---|---|
| Rodin A | smooth torus knot T(5,12), R = 3.2125 cm, a = 1.7625 cm, one pass 1.698 m, 5.89 passes | 10 m |
| Rodin B | chord star {12/5}: 12 points on R = 4.975 cm, 150 deg apart, straight chords, one pass 1.153 m, 8.67 passes | 10 m |
| Ref-1 | plain loops, r = 3.2125 cm, plane z = 0, 49.54 turns | 10 m |
| Ref-2 | Helmholtz pair, r = 3.2125 cm, gap r, 24.77 turns per coil, co-directed | 10 m |
| Ref-3 | anti-Helmholtz pair, r = 3.2125 cm, gap sqrt(3) r, 24.77 turns per coil | 10 m |
| Ref-4, **ideal compact-loop benchmark** | plain loops at the aperture radius 1.45 cm, 109.76 turns in one plane: a mathematical bound on what loops can do with this wire; **not buildable** (the turns do not fit in one plane) | 10 m |
| Ref-4b, **buildable compact bundle** (candidate, N38) | touching bare 0.5 mm wire in square packing, inner wire-centre radius 1.45 cm, 22 axial by 5 radial positions, 103.1 turns, outer radius 16.75 mm, half-height 5.5 mm (with a 0.55 mm enamel pitch: 388.2 instead of 396.8 uT/A per m) | 10 m |

All wire must stay at least 1.25 cm from the origin (smooth knot 1.45 cm, chords 1.288 cm, Ref-4 and Ref-4b 1.45 cm).

Two experiments, kept apart: **same wire** (10 m, all rows above) and **same footprint** (the same outer radius and height as
the Rodin ring, different wire length). Only the first is defined in this draft. Whether the M3 floor of section 6 is also
measured against Ref-4 or only against buildable references is an open decision (R7.2); with Ref-4 or Ref-4b in the set both
Rodin models fail M3 (centre field per metre: Rodin A 53.0, Rodin B 156.1, Ref-4b 396.8, Ref-4 475.6 uT/A per m).

## 5. Region and metrics

Region: the wire-free ball of radius 1.0 cm at the origin.

| Metric | Definition | Method |
|---|---|---|
| M1 | max over the ball of the Frobenius norm of grad B | on the **sphere surface** (maximum principle, N35): 20000 Fibonacci points plus local refinement; finite-difference steps 0.02, 0.01 and 0.005 mm, all three reported; a second order or sampler must agree to 0.5 %; interior lattice with the same stencil must not exceed the surface value by more than 0.05 % |
| M2 | **maximum gradient of half the squared field**: max over the ball of the norm of grad(B^2/2), which equals J_B^T B (J_B the Jacobian of B); units T^2/m, per ampere squared T^2/(m A^2); not a force | no maximum principle, so a surface-only search is not enough: (a) volumetric lattice at three steps (proposed: 1.0, 0.5 and 0.25 mm, about 4 000, 34 000 and 268 000 nodes in the ball; for GPT to confirm or amend) and eight shifts; (b) sphere-surface sampling; (c) numerical optimisation from several starts, both on the surface and inside; (d) finite-difference-step sensitivity at 0.02, 0.01 and 0.005 mm; the reported value is the largest of these; "not converged" if the last two lattice steps differ by more than 1 % |
| M3 | B at the centre | exact (elliptic integrals for loops, Biot-Savart for the rest) |
| M4 | **volume mean of the norm of B**: (1/V) times the integral of \|B\| over the ball; not a surface mean, and the maximum principle does not apply | two independent quadratures (Gauss-Legendre in r and cos theta with uniform phi; Sobol sampling), the last two orders differ by less than 0.5 %, eight shifts for any lattice version |

Numerics: smooth knot polylines of 1200, 2400 and 4800 segments must agree to 0.5 %. A metric that does not meet its criterion
is reported as "not converged", not as a number. Every output, including failures, is recorded.

For hand-checking another implementation when the full search cannot be run, `data/round6_reference_points.csv` lists B, the gradient norm and M2 at four fixed points for each test model.

What round 6 has already checked with Claude's second method (not an independent author, so ledger grade stays `[C]` for the
author and `[N]` for GPT's side): M1 does not move with stencil, finite-difference order or sampler (N35); the M2 optimiser
ends on the sphere surface in all 24 starts for all four test models (N35); M4 agrees between two quadratures to 0.001 % (N39).
These are not protocol results; they show that the planned methods run.

## 6. Decision rule (GPT, round 5)

* **Advantage** only if both Rodin A and Rodin B pass all of: M1 at least 1.10 times the best gradient reference; M2 at least
  1.10 times the best reference; M3 at least 90 % of Ref-1 and Ref-2; convergence; stability under geometry and shift
  sensitivity. "Best reference" is the best over the *buildable* set (Ref-1 to Ref-3 and Ref-4b); Ref-4 is reported beside it
  as the ideal bound, and the rule must say in advance whether it counts (R7.2).
* **No advantage** if both models fail the 10 % margin in M1 or in M2, or both fail M3.
* **Inconclusive** if one model passes and the other does not, if the result changes with the lattice shift, if a metric does
  not converge, if uncertainty intervals overlap, or if the geometry is incomplete.
* A 10 % margin is meaningful only if the total relative uncertainty is at most about 4.76 %, because (1 + 0.0476) /
  (1 - 0.0476) is about 1.10. This is a bound, not a budget (section 8).

## 7. What is already known before the run (stated in advance, on purpose)

Neither Claude nor GPT is blind: both have seen per-ampere gradient values (round 4 CSV, N35). Freezing therefore gives
procedural integrity and traceability, not blindness. The part that follows from bookkeeping alone (N36, N38): the smooth knot
gives 54.7 % of Ref-1 and 76.4 % of Ref-2 in centre field per metre of wire and fails M3; the chords pass M3 against the plain
loops (161.1 % and 225.1 %) but not against the compact references. Under the rule above this points to "inconclusive" or
"no advantage". Claude's stated expectation, written before the frozen run: the verdict will not be "advantage". If it is,
that deserves scrutiny first.

## 8. Tolerance budget (open, deliberately)

No budget can be written before build tolerances exist; the 4.76 % figure is only the bound a budget must meet. When a real
build is defined, the budget needs a sensitivity analysis and a Monte Carlo run over: ring radius and wire position, height
and pitch, connection and return-path geometry, wire diameter and insulation, winding section, numerical error, and
thin-wire error. Until then the T-layer run reports numerical error only and says so.

## 9. Name and claims

* Allowed: "T-layer frozen run, unblinded, prospectively registered".
* Not allowed: any statement that the run confirms or refutes a buildable Rodin coil, or any biological reading.

## 10. Freeze checklist (GPT's list, state after round 6)

| Item | GPT's round-6 verdict | State |
|---|---|---|
| coordinates and current directions of every geometry | amend | section 4 drafted; directions to be written as separate reviewable files |
| definition of Ref-1 (turns, pitch, position, connection) | amend | layer T drafted; layer B impossible without the photo |
| connection and return paths | no | not defined (Rodin B skeleton only) |
| thin filament versus real section | amend | thin filament; section effect to be bounded |
| metric methods (M1 to M4) | amend | M2 and M4 redefined in section 5 |
| lattice steps, shifts, convergence | no | three numeric steps and eight shifts now written in section 5; GPT to confirm |
| geometric tolerance budget | no | **open** (section 8) |
| reference set | no | Ref-4 renamed ideal benchmark, Ref-4b added; the M3 rule for it is **open** |
| SHA-256 of `code/protocol_run.py` and its inputs | after amendment | to be filled at freeze: `code: ____`, `data: ____` |
| record of every output, including failures | yes | failures are mandatory records |

Verdict of the round-6 reviewer (GPT): not yet frozen.
