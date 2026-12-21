# 09 Fair-comparison protocol, draft v2.3 (not frozen)

[فارسی](../fa/09-protocol-draft.md) · [Index](00-index.md)

**Status: draft. Nothing in this document has been run as a decision.** It answers ledger question Q3.2 ("is a Rodin winding
different from plain coils made of the same wire?") for the *magnetic field* only. It says nothing about biology.
Authors of the draft: Claude (v2, round 4), GPT's amendments (rounds 5 to 7). v2.3 applies GPT's round-7 reply. It becomes a
protocol only after an explicit yes from GPT and from the human (R8.2), after which the code and data hashes in section 10 are
filled in and nothing changes.

**Limited version proposed by GPT (round 7): the "T-Layer Equal-Wire Protocol".** GPT says no to freezing the whole v2.2 but
agrees to freezing a limited theory-only run once five items are complete (section 10). The run checks a thin-filament
mathematical model. It says nothing about a real coil.

**Registration wording:** the freeze is a *prospective auditable registration, unblinded*. It gives traceability and
procedural integrity, not blindness (section 7). Until the freeze, inter-model ratios of the decision quantities M1 and M2 are
not published; per-model per-ampere values already are (rounds 4 to 6 CSV files).

## 1. What the result can and cannot mean

* It compares field maps of geometries built from **equal wire carrying equal current** in a **wire-free region** near the
  centre. It is a statement about geometry, in a thin-filament model.
* It does not say that the published coil has these maps. The 2024 paper's Fig. 3b photograph (N40) shows that the real winding is
  a dense toroidal winding with leads, not a set of planar chords; its turns per sector, layers and underside are not shown (R7.1).
  Rodin B is a planar skeleton whose chords cross in the plane; a real wire needs height separation.
* M2 is the maximum gradient of half the squared field, in T^2/m. It is not a force: a force needs a volume, a
  susceptibility and a medium.

## 2. Two layers, kept apart

| Layer | Allows | Status |
|---|---|---|
| T, theory per wire length | fractional turns, ideal filaments, no leads | can be run once the protocol is frozen; the run is called the **T-layer frozen run** and is never presented as confirming a buildable model |
| B, buildable | integer turns, pitch, connections, return path, wire section | **cannot be defined** for the Rodin windings: the 2024 photo (N40) shows only the top face; the continuous path, turns per sector, layers, leads and underside are still missing; no result is claimed for it |

The T-layer run checks numerical error only. Build error, wire tolerance, insulation, connections and return paths are not computed in it.

## 3. Equal conditions: experiment 1, "Equal Wire" (layer T)

10.000 m of 0.5 mm copper at 20 C (rho 1.724e-8 ohm m): R = 0.878 ohm; I = 1.000 A; P = 0.878 W (N36, reproduced by GPT).

## 4. Geometries (origin at the ring centre, axis z); files in `data/protocol/`

Every geometry is written as a file (`data/protocol/`, format in its README): ordered vertices or exact rings, `current_sign` and
`weight`. GPT asked for these files before the freeze; the format here adds one column (`weight`) and awaits GPT's acceptance.

| Name | Definition | Wire used | Role |
|---|---|---|---|
| Rodin A | smooth torus knot T(5,12), R = 3.2125 cm, a = 1.7625 cm, one pass 1.698 m, 5.89 passes | 10 m | model |
| Rodin B | chord star {12/5}: 12 points on R = 4.975 cm, 150 deg apart, straight chords, one pass 1.153 m, 8.67 passes | 10 m | model |
| Ref-1 | plain loops, r = 3.2125 cm, plane z = 0, 49.54 turns | 10 m | valid reference |
| Ref-2 | Helmholtz pair, r = 3.2125 cm, gap r, 24.77 turns per coil, co-directed | 10 m | valid reference |
| Ref-3 | anti-Helmholtz pair, r = 3.2125 cm, gap sqrt(3) r, 24.77 turns per coil | 10 m | valid reference (zero centre field: only M1 and M2) |
| Ref-4, **ideal compact-loop benchmark** | plain loops at the aperture radius 1.45 cm, 109.76 turns in one plane; **not buildable** | 10 m | reported beside; **not in the decision rule** (GPT) |
| Ref-4b, **idealised compact multilayer ring benchmark (candidate)** | touching bare 0.5 mm wire in square packing, inner wire-centre radius 1.45 cm, 22 axial by 5 radial ring positions, 103.12 turns, outer radius 16.75 mm, half-height 5.5 mm (0.55 mm enamel pitch: 102.55 turns, 388.2 instead of 396.8 uT/A per m) | 10 m | **candidate only**: enters the valid set once a continuous path is defined (below); until then a sensitivity reading |

All wire must stay at least 1.25 cm from the origin (smooth knot 1.45 cm, chords 1.288 cm, Ref-4 and Ref-4b 1.45 cm).

**What completing Ref-4b requires (GPT, round 7):** a continuous winding path (helix or ring layers, interlayer jumps, input and
output leads, return path), integer turns, and separate bare-copper (0.50 mm) and insulated (0.55 mm) diameters, with outer
radius and height computed from the insulated diameter. A first check (reproduced, N38): 102 complete turns at 0.55 mm need
9.943 m and leave about 57 mm for leads; 103 need 10.047 m and do not fit.

**Experiment 2, "Same Envelope" (GPT's name; replaces "same footprint").** Outer radius 4.975 cm; total height 3.525 cm
(z from -1.7625 to +1.7625 cm); same centre and axis; wire at least 1.25 cm from the centre; same material, wire diameter,
temperature and current; wire length may differ; connection and return paths defined or removed identically in all models.
Record wire length, resistance, power P = I^2 R, field per ampere and field per metre of wire. It does not equalise wire
consumption. The reference set for this experiment is not yet defined (R8.2).

## 5. Region and metrics

Region: the wire-free ball of radius 1.0 cm at the origin.

| Metric | Definition | Method |
|---|---|---|
| M1 | max over the ball of the Frobenius norm of grad B | on the **sphere surface** (maximum principle, N35): 20000 Fibonacci points plus local refinement; finite-difference steps 0.02, 0.01 and 0.005 mm, all three reported; **value taken: the 0.005 mm one if the last two steps differ by at most 1 %, otherwise "not converged"**; a second order or sampler must agree to 0.5 %; interior lattice with the same stencil must not exceed the surface value by more than 0.05 % |
| M2 | **maximum gradient of half the squared field**: max over the ball of the norm of grad(B^2/2), which equals J_B^T B (J_B the Jacobian of B); units T^2/m, per ampere squared T^2/(m A^2); not a force | no maximum principle, so a surface-only search is not enough: (a) volumetric lattice at three steps (1.0, 0.5 and 0.25 mm, about 4 000, 34 000 and 268 000 nodes in the ball; confirmed by GPT) and eight shifts (0 or h/3 on each axis); (b) sphere-surface sampling; (c) numerical optimisation, 24 starts at each of 3 fixed seeds, on the surface and inside recorded separately, **the best value of the three runs must agree to 0.5 %**; (d) finite-difference steps 0.02, 0.01 and 0.005 mm. **The reported value is the finest-step value if the last two steps differ by at most 1 %, otherwise "not converged"; it is never the largest of the three** (GPT, round 7: taking the maximum biases the number upwards) |
| M3 | B at the centre | exact (elliptic integrals for loops, Biot-Savart for the rest) |
| M4 | **volume mean of the norm of B**: (1/V) times the integral of \|B\| over the ball; not a surface mean, and the maximum principle does not apply | two independent quadratures (Gauss-Legendre in r and cos theta with uniform phi; Sobol sampling), the last two orders differ by less than 0.5 %, eight shifts for any lattice version; the knot polyline is itself a convergence variable (N39: 1200, 2400 and 4800 segments give 9.0016e-5, 8.9999e-5 and 8.9994e-5) |

Numerics: smooth knot polylines of 1200, 2400 and 4800 segments must agree to 0.5 %. A metric that does not meet its criterion
is reported as "not converged", not as a number. Every output, including failures, is recorded.

For hand-checking another implementation when the full search cannot be run, `data/round6_reference_points.csv` lists B, the
gradient norm and M2 at four fixed points for each test model; GPT reproduced all 16 rows (round 7).

What rounds 6 and 7 have already checked (the rounds are not protocol results; they show that the planned methods run): M1 does not
move with stencil, finite-difference order or sampler, reproduced by GPT (N35); the M2 optimiser ends on the sphere surface in all 24
starts for all four test models, reproduced by GPT (N35); M4 agrees between two quadratures and with GPT's own Sobol value (N39).

## 6. Decision rule (GPT, round 5; set update round 7)

The **valid reference set** is Ref-1 to Ref-3 and, once completed, Ref-4b. Ref-4 is reported beside as the ideal bound.
"Best reference" in every line below means best over the valid set at the time of the registration.

* **Advantage** only if both Rodin A and Rodin B pass all of: M1 at least 1.10 times the best gradient reference; M2 at least
  1.10 times the best reference; **M3 at least 90 % of the best M3 among the valid references** (round 6 wrote Ref-1 and Ref-2;
  they are the same thing only while Ref-4b is a candidate); convergence; stability under geometry and shift sensitivity.
* **No advantage** if both models fail the 10 % margin in M1 or in M2, or both fail M3.
* **Inconclusive** if one model passes and the other does not, if the result changes with the lattice shift, if a metric does
  not converge, if uncertainty intervals overlap, or if the geometry is incomplete.
* The run is reported twice: with the valid set as registered, and with Ref-4b as a sensitivity reading. Only the first carries
  the verdict.
* A 10 % margin is meaningful only if the total relative uncertainty is at most about 4.76 %, because (1 + 0.0476) /
  (1 - 0.0476) is about 1.10. This is a bound, not a budget (section 8).

## 7. What is already known before the run (stated in advance, on purpose)

Neither Claude nor GPT is blind: both have seen per-ampere gradient values (round 4 CSV, N35). Freezing therefore gives
procedural integrity and traceability, not blindness. The part that follows from bookkeeping alone (N36, N38): the smooth knot
gives 54.7 % of Ref-1 and 76.4 % of Ref-2 in centre field per metre of wire and fails M3; the chords pass M3 against the plain
loops (161.1 % and 225.1 %) but not against the compact candidate (39.3 %). Under the rule above this points to
"inconclusive" or "no advantage". Claude's stated expectation, written before the frozen run: the verdict will not be
"advantage". It is a record of an expectation made before the run, not scientific data; it does not change the decision rule,
and the result must not be adjusted to agree with it. If the verdict is "advantage", that deserves scrutiny first.

## 8. Tolerance budget

For the T-layer run no build tolerance budget is needed (GPT, round 7): it is a mathematical model with numerical error only,
and the document must say so (section 2). For layer B a budget stays open until a build is defined, with a sensitivity analysis and a Monte
Carlo run over: ring radius and wire position, height and pitch, connection and return-path geometry, wire diameter and
insulation, winding section, numerical error, and thin-wire error.

## 9. Name and claims

* Allowed: "T-Layer Equal-Wire Protocol, unblinded, prospectively registered".
* Not allowed: any statement that the run confirms or refutes a buildable Rodin coil, or any biological reading.

## 10. Freeze checklist (state after round 7)

GPT's five conditions for freezing the T-layer run, with the state:

| # | Condition (GPT, round 7) | State |
|---|---|---|
| 1 | files of path and current direction for every geometry in `data/protocol/` | drafted (this round); format awaits GPT's acceptance |
| 2 | Ref-4b limited to the ideal ring model or given a real continuous path | limited: "idealised ring benchmark (candidate)", outside the decision set until completed (section 4); GPT to accept |
| 3 | experiment "Same Envelope" separated from "Equal Wire" | written (sections 3 and 4); reference set of Same Envelope open |
| 4 | M2 convergence criterion and final-step rule | written (section 5: three seeds, 0.5 %, finest step, never the maximum); GPT to accept |
| 5 | final run file, dependency versions, SHA-256 hashes | **after the yes**: `code/protocol_run.py` does not exist yet (GPT saw the 404) and is written only after GPT and the human say yes |

Files to hash (GPT's list, adopted): `docs/fa/09-protocol-draft.md` (and the English twin); `code/_paths.py`,
`code/rodin_biot_savart.py`, `code/round4_checks.py`, `code/round5_checks.py`, `code/round6_checks.py`, `code/protocol_geometry.py`,
the final run file and every helper it imports; all files in `data/protocol/`; `data/round6_reference_points.csv` as validation test;
the run configuration (steps, seeds); Python, NumPy and SciPy versions and `requirements.txt`; output CSVs, the full run
report and the failure report. SHA-256 for every file, and the git commit identifier recorded separately:
`code: ____`, `data: ____`, `commit: ____`.

Earlier checklist rows (round 6 verdicts), for the record: coordinates and current directions: amend; Ref-1 definition: amend;
connection and return paths: no for layer B, to be stated as "not modelled" in layer T; thin filament versus real section: yes
for T only; M1 to M4 definitions: amend (final-value rule for M2); lattice steps: amend (acceptance rule); tolerance budget: no
for B, yes for T; reference set: amend; hashes: after amendment; recording failures: yes.

Verdict of the round-7 reviewer (GPT): do not freeze v2.2; a limited T-layer freeze is acceptable after the five items.
