# 09 Fair-comparison protocol, draft v2.7 (not frozen)

[فارسی](../fa/09-protocol-draft.md) · [Index](00-index.md)

**Status: draft, not frozen. A rehearsal has been run and its values are known (section 11).** It answers ledger question Q3.2 ("is a Rodin winding
different from plain coils made of the same wire?") for the *magnetic field* only. It says nothing about biology.
Authors of the draft: Claude (v2, round 4), GPT's amendments (rounds 5 to 9). v2.4 applied GPT's round-8 reply (six blockers).
v2.5 applies GPT's round-9 reply: GPT again said no to the freeze and named implementation faults (validation of bad content, seeds in
the code that differed from the seeds written here, a dependency missing from `requirements.txt`, a test that did not run the full rule,
no record of optimiser failures, a lattice value that depends on its shift); all are worked in here (section 10). It becomes a protocol
only after an explicit yes from GPT and from the human (R10.2), after which the code and data hashes in section 10 are filled in and
nothing changes.
v2.6 applies GPT's round-10 report: the models computed in rounds 4 to 9 did not carry `winding_weight` and left Ref-1 out; the run now
reads the files (`code/protocol_run.py`). The weighted values were seen before any freeze, so from here on the run can give
traceability but not pre-registration of its outcome.
v2.7 applies GPT's round-11 report: readers of the run record now check it, `git status` is asked about every hashed file, the C kernel
is named after its source, compiler and flags, and section 6 says which reading of "No advantage" is applied and what an uncertainty
interval is. The wording was settled after the results were seen and changes no verdict.

**Closed without a freeze (2026-12-26).** The owner closed the theory layer. This draft stays as the record of what was run: the blanks of
section 10 stay empty and no further run is made under it ([11](11-closing.md)). The text below keeps the wording of its rounds.

**Limited version proposed by GPT (round 7): the "T-Layer Equal-Wire Protocol".** GPT says no to freezing the whole v2.2 but
agrees to freezing a limited theory-only run once five items are complete (section 10). The run checks a thin-filament
mathematical model. It says nothing about a real coil.

**Registration wording:** the freeze is a *prospective auditable registration, unblinded*. It gives traceability and
procedural integrity, not blindness (section 7). The earlier rule of not publishing inter-model ratios of M1 and M2 before a freeze ended at
round 10 (section 7); it never protected anything, since the ratios follow from public per-path values times public weights.

## 1. What the result can and cannot mean

* It compares field maps of geometries built from **equal wire carrying equal current** in a **wire-free region** near the
  centre. It is a statement about geometry, in a thin-filament model.
* It does not say that the published coil has these maps. The 2024 paper's Fig. 3b photograph (N40) shows a dense toroidal winding
  with leads, not a set of planar chords; its turns per sector, layers, continuous path and underside are not shown (R7.1, R8.5). The
  authors themselves write (page 6) that their theoretical and finite-element models are not realistic, because they represent only the
  polygon as the field source, and (page 4) that the winding pattern consists of two coils connected in series (N42, `[P]`). Rodin A and
  Rodin B are therefore ideal thin-filament models of two geometric hypotheses, with no claim of correspondence to the real winding;
  Rodin B is a planar skeleton whose chords cross in the plane, and a real wire would need height separation.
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
`winding_weight` (GPT's round-8 request: the column formerly called `weight` is renamed and defined). `winding_weight` is a
dimensionless positive factor, the number of passes (paths) or turns (rings); **the effective current of a unit is
I_eff = I0 x current_sign x winding_weight; the weight is not a current**. Fractional weights are accepted in layer T as a
mathematical device only and are never read as fractional physical turns of a real winding. Rules checked by
`code/protocol_geometry.py::validate` for every file: coordinates in metres (none beyond 1 m); every value finite; `current_sign`
+1 or -1 and, for a path, the same at every vertex; `winding_weight` positive and the same at every vertex of a path; vertex indices
0 to n-1; every path closed (last vertex equals the first); ring identifiers distinct; the effective wire length
(sum of winding_weight times raw geometric length) equal to 10.000 m within 1 micrometre, **recomputed from the file itself, not
read from the manifest**. `manifest.csv` records, per geometry, the raw geometric length, the total winding weight and the
effective length separately; `manifest_units.csv` records the same for every path or ring. **Since round 9 `validate` never raises on bad
content** (GPT found a `ValueError` on a text field): a field that is not a finite number (an integer for `vertex_index`), a missing
field, a different header and a file without data rows are reported as problems, and every unit must be physical on its own: a ring needs
a positive radius, a path a positive raw length, at least four rows (three distinct vertices and the return), no repeated vertex (a
zero-length segment) and contiguous rows. A correct total length is not enough: GPT showed that a negative ring radius passed when
another ring's weight compensated the length (reproduced, fixed, tested; N47).

**Since round 10 every model of the run is built from these files** by `code/fastfield.py`, `current_sign` and `winding_weight`
included. The round-4 to round-9 scripts computed single unweighted passes and single loops; their M1 and M2 tables are method tests,
not equal-wire values (GPT, round 10; N49).

| Name | Definition | Wire used | Role |
|---|---|---|---|
| Rodin A | **ideal thin-filament model**: smooth torus knot T(5,12), R = 3.2125 cm, a = 1.7625 cm, one pass 1.698 m, 5.89 passes; no claim of correspondence to the real winding | 10 m | model |
| Rodin B | **ideal thin-filament model**: chord star {12/5}, 12 points on R = 4.975 cm, 150 deg apart, straight chords with geometric intersections in the plane, one pass 1.153 m, 8.67 passes; no claim of buildability | 10 m | model |
| Ref-1 | plain loops, r = 3.2125 cm, plane z = 0, 49.54 turns | 10 m | valid reference |
| Ref-2 | Helmholtz pair, r = 3.2125 cm, gap r, 24.77 turns per coil, co-directed | 10 m | valid reference |
| Ref-3 | anti-Helmholtz pair, r = 3.2125 cm, gap sqrt(3) r, 24.77 turns per coil | 10 m | valid reference (zero centre field: only M1 and M2) |
| Ref-4, **ideal compact-loop benchmark** | plain loops at the aperture radius 1.45 cm, 109.76 turns in one plane; **not buildable** | 10 m | reported beside; **not in the decision rule** (GPT) |
| Ref-4b, **idealised compact multilayer ring benchmark** | touching bare 0.5 mm wire in square packing, inner wire-centre radius 1.45 cm, 22 axial by 5 radial ring positions, 103.12 turns (the last ring fractional, a mathematical approximation), outer radius 16.75 mm, half-height 5.5 mm (0.55 mm enamel pitch: 102.55 turns, 388.2 instead of 396.8 uT/A per m) | 10 m | **sensitivity reading only**; not in the decision set; no conclusion about buildability is drawn from it |

All wire must stay at least 1.25 cm from the origin (smooth knot 1.45 cm, chords 1.288 cm, Ref-4 and Ref-4b 1.45 cm).
The valid reference set of this protocol is Ref-1, Ref-2 and Ref-3. Ref-4b could join it only in a later protocol version, after a
continuous path with integer turns is defined.

**What completing Ref-4b would require (GPT, round 7; for a later version):** a continuous winding path (helix or ring layers, interlayer jumps, input and
output leads, return path), integer turns, and separate bare-copper (0.50 mm) and insulated (0.55 mm) diameters, with outer
radius and height computed from the insulated diameter. A first check (reproduced, N38): 102 complete turns at 0.55 mm need
9.943 m and leave about 57 mm for leads; 103 need 10.047 m and do not fit.

**Experiment 2, "Same Envelope" (GPT's name; replaces "same footprint"): not part of this frozen run.** GPT (round 8) is right that
wire length, resistance and power are not equal there, so it asks a different question and must not share a decision rule with
Experiment 1. It becomes a second protocol with its own pre-registration. Definition: outer radius 4.975 cm; total height 3.525 cm
(z from -1.7625 to +1.7625 cm); same centre and axis; wire at least 1.25 cm from the centre; same material, wire diameter,
temperature and current; wire length may differ; connection and return paths defined or removed identically in all models. Record
wire length, resistance, power P = I^2 R, field per ampere and field per metre of wire together. Fit of the present geometries
(`data/round8_envelope_fit.csv`, reproduces GPT's table): Ref-1, Ref-2, Ref-4, Ref-4b, Rodin A and Rodin B fit; **Ref-3 does not** (its
rings sit at z = +-27.82 mm). GPT (round 9) proposes, for Experiment 2, a pair of loops of radius 32.125 mm at z = +-16.0625 mm with opposed currents (the
Helmholtz spacing with opposite currents; the nearest wire is 35.9 mm from the centre, inside the envelope). It is not Ref-3 (spacing
sqrt(3) r), needs its own identifier and geometry file (not in `data/protocol/`), and is not in the decision set of the present run. The
reference set and the decision rule of Experiment 2 are open (R10.2).

## 5. Region and metrics

Region: the wire-free ball of radius 1.0 cm at the origin. (The round-4 cube of 5 cm cuts the wire path; its maximum depends on the
distance of the nearest grid point from the wire, so it is not a measure for a wire-free region: GPT, round 8, N32. The cube table is
history, not a reproduction target.)

| Metric | Definition | Method |
|---|---|---|
| M1 | max over the ball of the Frobenius norm of grad B | on the **sphere surface** (maximum principle, N35). **Primary method:** 20000 Fibonacci points plus local Powell refinement of the 8 best points (xtol 1e-7, ftol 1e-12, at most 200 iterations; `code/round9_checks.py::surface_max_fibonacci`); second-order central differences with steps 0.02, 0.01 and 0.005 mm, all three reported. **Second method, fixed in advance (GPT, round 8):** fourth-order central differences with steps 0.04 and 0.02 mm and an independent sampler (scrambled Sobol, 2^13 points, seed 202604, the 8 best points refined by Powell with the same settings; `code/round6_checks.py::surface_max_independent`, whose default seed is 202604 since round 9). **Value taken** from each method: the finest step if its last two steps differ by at most 1 %, otherwise "not converged"; the two methods' values must agree to 0.5 %. Changing either method means a new protocol version. The interior lattice with the same stencil must not exceed the surface value by more than 0.05 % |
| M2 | **maximum gradient of half the squared field**: max over the ball of the norm of grad(B^2/2), which equals J_B^T B (J_B the Jacobian of B); units T^2/m, per ampere squared T^2/(m A^2); not a force | no maximum principle, so a surface-only search is not enough. (a) **Lattice, a diagnostic and never a decision value** (GPT, round 9): three steps 1.0, 0.5 and 0.25 mm (about 4 000, 34 000 and 268 000 nodes in the ball), all eight shifts (0 or h/3 on each axis) at every step; only nodes with r <= 1 cm are kept; "volume" is every kept node, "shell" the kept nodes with r >= 1 cm - h, reported separately. The lattice maximum depends on the shift (a boundary effect, N47: the gradient of B^2/2 grows towards the surface, so the node nearest to r = 1 cm decides), so two acceptance checks are fixed in advance: **(i) the lattice maximum over the eight shifts may not exceed the multi-start value by more than 0.5 %**, otherwise the search missed a larger value and M2 is "not converged"; **(ii) the spread over the eight shifts, (max - min)/max, is reported at every step and must not grow when the step is halved**. The M2 value of the decision comes from the multi-start optimisation (c) only. (b) **Sphere-surface sampling.** (c) **Multi-start optimisation:** SciPy `minimize`, method Powell, xtol 1e-6, ftol 1e-13, at most 300 iterations per start, objective minus M2, a point that leaves the ball is projected onto the surface; **3 fixed seeds, 202601, 202602 and 202603; for each seed 24 surface starts (uniform on the sphere) and 24 interior starts (uniform in the ball)**, drawn with NumPy `default_rng(seed)` as in `code/round8_checks.py::starts`; **3 surface maxima and 3 interior maxima are reported separately; in each set (max - min) / mean must be at most 0.5 %**; this lowers the chance of missing a maximum, it is not a proof of the global maximum. **Every optimiser run is recorded** (success flag, iterations, evaluations, start and end point; `data/round9_multistart_runs.csv`), a set whose best run did not report success is not accepted, and the number of runs without success is reported. The optimiser is run at each of the three finite-difference steps of (d) in the final run; the round-8 and round-9 method tests ran 0.02 mm only. (d) **Finite-difference steps** 0.02, 0.01 and 0.005 mm (the optimiser is run at each). **The reported value is the finest-step value if the last two steps differ by at most 1 %, otherwise "not converged"; it is never the largest of the three** (GPT, round 7: taking the maximum biases the number upwards) |
| M3 | B at the centre | exact (elliptic integrals for loops, Biot-Savart for the rest) |
| M4 | **volume mean of the norm of B**: (1/V) times the integral of \|B\| over the ball; not a surface mean, and the maximum principle does not apply | two independent quadratures (Gauss-Legendre in r and cos theta with uniform phi; scrambled Sobol sampling, seed 202605), the last two orders differ by less than 0.5 %, eight shifts for any lattice version; the knot polyline is itself a convergence variable (N39: 1200, 2400 and 4800 segments give 9.0016e-5, 8.9999e-5 and 8.9994e-5) |

Numerics: smooth knot polylines of 1200, 2400 and 4800 segments must agree to 0.5 %. A metric that does not meet its criterion
is reported as "not converged", not as a number. Every output, including failures, is recorded.

For hand-checking another implementation when the full search cannot be run, `data/round6_reference_points.csv` lists B, the
gradient norm and M2 at four fixed points for each test model; GPT reproduced all 16 rows (round 7).

What rounds 6 to 8 have already checked (these are not protocol results; they show that the planned methods run): M1 does not move
with stencil, finite-difference order or sampler, reproduced by GPT (N35); the M2 optimiser ends on the sphere surface in all starts for all
four test models, reproduced by GPT (N35); M4 agrees between two quadratures and with GPT's own Sobol value (N39). **Round 8 ran the multi-start
rule exactly as written above (3 seeds x 24 surface and 24 interior starts, step 0.02 mm, 2400-segment knot) on the four test models**
(`data/round8_multistart_method_test.csv`, N43): the 3 surface maxima and the 3 interior maxima agree to all six digits for every model
(spread 0.0 %; M2 per A^2, T^2/(m A^2): Rodin A 1.75503e-7, Rodin B 1.30611e-5, Helmholtz 2.84665e-9, anti-Helmholtz 5.92682e-9), so the 0.5 % criterion
is satisfiable in practice. Rodin A differs by 0.02 % from GPT's 1.75472e-7 and from round 6 because they used 1200 segments (polyline dependence, N39). **Round 9** repeated it with a record of every optimiser run (576 runs, none without success; spread at most 1e-6 %), reproduced GPT's lattice table to the printed digit (the spread over the eight shifts: Helmholtz 24.32, 12.69 and 6.45 %; anti-Helmholtz 7.36, 3.54 and 1.72 %; Rodin B 7.44, 2.53 and 1.12 % at 1.0, 0.5 and 0.25 mm; Rodin A 5.15 % at 1.0 mm, the only step run for the 2400-segment knot) and ran both M1 methods exactly as written on all four models, Rodin A included: they agree to at most 0.04 % (N47, `data/round9_*.csv`).

**Round-10 amendments to this section.** (a) Every number named here is in `code/protocol_params.py`. (b) v2.5 fixed neither the step
of the M1 interior lattice nor the point count of the M2 surface sample; 1.0 and 0.5 mm (with the finest first-method stencil) and
20000 points were chosen when the runner was written, **after** results had been seen. (c) The loop field lost all precision within
about 10 nm of the symmetry axis and the M1 optimiser climbed that noise (Helmholtz M1 high by 0.04 %, which the 0.5 % agreement
limit did not catch); the field is now evaluated by a series near the axis (N50).

## 6. Decision rule (GPT, round 5; set update round 7)

The **valid reference set** is Ref-1 to Ref-3 and, once completed, Ref-4b. Ref-4 is reported beside as the ideal bound.
"Best reference" in every line below means best over the valid set at the time of the registration.

* **Advantage** only if both Rodin A and Rodin B pass all of: M1 at least 1.10 times the best gradient reference; M2 at least
  1.10 times the best reference; **M3 at least 90 % of the best M3 among the valid references** (round 6 wrote Ref-1 and Ref-2;
  they are the same thing only while Ref-4b is outside the set); convergence; stability under geometry; the two lattice checks of section 5.
* **No advantage** if both models fail the 10 % margin in M1 or in M2, or both fail M3.
* **Inconclusive** if one model passes and the other does not, if lattice check (i) or (ii) of section 5 fails, if a metric does
  not converge, if uncertainty intervals overlap, or if the geometry is incomplete.
* The run is reported twice: with the valid set as registered, and with Ref-4b as a sensitivity reading. Only the first carries
  the verdict.
* A 10 % margin is meaningful only if the total relative uncertainty is at most about 4.76 %, because (1 + 0.0476) /
  (1 - 0.0476) is about 1.10. This is a bound, not a budget (section 8).

**Wording found open when the rule was put into code (`protocol_run.decide`); state after round 11.** Settled after the results were
seen; no verdict changes.

* "No advantage" is read as: both models fail one **common** criterion (both M1, or both M2, or both M3). This has been applied since
  round 10 and GPT recommends it in round 11. The other reading (each model fails M1 or M2) is still reported beside.
* "Uncertainty intervals" (GPT's proposal, round 11): the interval from *smallest model value over largest best-reference value* to
  *largest model value over smallest best-reference value*, over the values the run accepts (converged steps of both M1 methods, every
  start set of M2, the polyline resolutions of Rodin A). It overlaps if it contains the threshold. It is a numerical interval, not a
  confidence interval. None of the twelve ratios of the two readings contains its threshold (`data/round11_ratio_intervals.csv`).
* "Stability under geometry" still has **no definition**. GPT proposes to drop it from layer T, whose geometries are fixed numbers,
  and to report sensitivity separately (section 11). It is not dropped here: that is the human's decision (R12.1).

## 7. What is already known before the run (stated in advance, on purpose)

Neither Claude nor GPT is blind: both have seen per-ampere gradient values (round 4 CSV, N35). Freezing therefore gives
procedural integrity and traceability, not blindness. The part that follows from bookkeeping alone (N36, N38): the smooth knot
gives 54.7 % of Ref-1 and 76.4 % of Ref-2 in centre field per metre of wire and fails M3; the chords pass M3 against the plain
loops (161.1 % and 225.1 %) but not against the compact benchmark Ref-4b (39.3 %). Under the rule above this points to
"inconclusive" or "no advantage". Claude's stated expectation, written before the frozen run: the verdict will not be
"advantage". It is a record of an expectation made before the run, not scientific data; it does not change the decision rule,
and the result must not be adjusted to agree with it. If the verdict is "advantage", that deserves scrutiny first.

**Round 10: the outcome is known.** GPT computed the weighted values, `protocol_run.py` reproduces them (to 0.00003 %) and adds Ref-4,
Ref-4b and every check (section 11). The geometries, reference set, metrics and margins therefore stay exactly as written. Any change
to them now is chosen with the answer in view: it is a new protocol, to be labelled post-hoc.

## 8. Tolerance budget

For the T-layer run no build tolerance budget is needed (GPT, round 7): it is a mathematical model with numerical error only,
and the document must say so (section 2). For layer B a budget stays open until a build is defined, with a sensitivity analysis and a Monte
Carlo run over: ring radius and wire position, height and pitch, connection and return-path geometry, wire diameter and
insulation, winding section, numerical error, and thin-wire error.

## 9. Name and claims

* Allowed: "T-Layer Equal-Wire Protocol, unblinded, prospectively registered".
* Not allowed: any statement that the run confirms or refutes a buildable Rodin coil, or any biological reading.

## 10. Freeze checklist (state after round 10)

GPT's round-8 verdict on the T-layer freeze: **no, not yet**, because six items were open. State of each in this draft:

| # | Blocker (GPT, round 8) | State in v2.4 |
|---|---|---|
| 1 | define `weight` precisely and add validation | done: column renamed `winding_weight`, I_eff = I0 x current_sign x winding_weight, fractional weight is a layer-T device only; `validate()` and the manifests as in section 4; 7 new tests (N43) |
| 2 | numerical values of the 3 seeds | done: 202601, 202602, 202603 for the multi-start rule; 202604 for the M1 Sobol sampler; 202605 for the M4 Sobol sampler (section 5) |
| 3 | definition of the 24 starts and the rule to compare the three seeds | done: 24 surface and 24 interior starts per seed, 3 surface and 3 interior maxima reported separately, spread over mean at most 0.5 % in each set; run once as a method test (spread 0.0 %) |
| 4 | fix the second method of M1 | done: fourth-order central differences, steps 0.04 and 0.02 mm, scrambled Sobol 2^13, seed 202604; agreement 0.5 %; a change of method changes the protocol version |
| 5 | complete Same Envelope or remove it formally from the present run | removed from the present run; second protocol (section 4); fit table written (Ref-3 does not fit) |
| 6 | complete the dependency list and the hashed files | done below; hashes are made only after every file is complete |

**GPT's round-9 verdict: no, not yet.** The six round-8 items were found partly closed; the remaining faults are in the implementation. State of each in v2.5:

| # | Finding (GPT, round 9; Claude reproduced each) | State in v2.5 |
|---|---|---|
| 1 | `validate` raised `ValueError` on a text `current_sign` or `vertex_index`; a negative ring radius passed when another weight kept the total at 10 m | done: reported as problems, never raised; every unit must be physical on its own (section 4); 3 new tests |
| 2 | the Sobol seed of the second M1 method is 202604 in the draft, but the code used its default 7 (M4: 202605 against default 11) | done: all seeds and optimiser settings live in `code/protocol_params.py`; the function defaults are those values; a test spies on the sampler call and another reads the seeds from both draft documents |
| 3 | `requirements.txt` lacked SciPy; no exact versions | done: SciPy added, `requirements-pinned.txt` and `data/environment.txt` (Python, platform, package versions) written by `code/round9_checks.py`; a test compares the imports with the file |
| 4 | the multi-start test used `n_start=4` | done: a test runs the full rule (3 seeds x 24 + 24) on the Helmholtz pair; `data/round9_multistart_*.csv` holds the full rule on all four models |
| 5 | the success of each optimiser run was not stored | done: 576 runs recorded; none without success; a set with a failed best run is not accepted (section 5) |
| 6 | the M2 lattice maximum depends on the shift (Helmholtz 24.3 %, 12.7 %, 6.5 %) | reproduced to the printed digit; the lattice is a diagnostic with two acceptance checks written in advance (section 5); the decision value is the multi-start optimum |
| 7 | the primary method of M1 as written (20000 Fibonacci + Powell, three steps) was not implemented anywhere (round 5 used Nelder-Mead and one step); Rodin A had a reduced second-method setting in round 6 | found by Claude while fixing item 2; done: `surface_max_fibonacci`; the table of N47 uses the written settings on all four models |
| 8 | `code/protocol_run.py`, the hashes and the run identifier | still open on purpose: written and filled only after GPT's yes and the human's yes (R10.2) |

Other GPT round-8 amendments applied: Ref-4b stays in the T-layer run only as a sensitivity reading and is no longer called a
candidate; its fractional last ring is recorded as a mathematical approximation; Rodin A and Rodin B carry the label "ideal thin-filament model,
no claim of correspondence to the real winding or of buildability"; the optimiser, tolerances and iteration limit are named; the M2 lattice is
run at all eight shifts for every step and keeps only nodes inside the ball.

**GPT's round-10 verdict: no.** State of each finding in v2.6:

| Finding (GPT, round 10; Claude reproduced) | State in v2.6 |
|---|---|
| computed models carried no `winding_weight`; Ref-1 was missing | done: `protocol_run.py` reads all seven geometries from the files |
| M1 and M4 settings, thresholds and lattice shifts hard-coded in scripts | done: `protocol_params.py` |
| M2 lattice not run for Ref-1, and for Rodin A only at 1 mm | done: three steps, eight shifts, all seven geometries; checks (i) and (ii) pass |
| M1 interior check (0.05 %) not run for every model | done: all seven pass |
| no end-to-end run in the pinned environment; no runner, hashes or run id | done as a **rehearsal**: `data/protocol_run/` (hashes, environment, run id) |

The runner was held back until a yes, while the missing runner was itself one of the reasons for a no; it exists now so that it can be
reviewed. Whether to freeze at all, after the outcome is known, is the human's decision (R11.1, still open; now R12.1).

**GPT's round-11 review of the run code.** Claude checked each finding in the code; all are true descriptions.

| Finding (GPT, round 11) | State in v2.7 |
|---|---|
| the C kernel was rebuilt only when the `.c` file was newer: a changed flag or compiler went unnoticed | fixed: the library is named after source, compiler path and version, flags and machine; its SHA-256 goes into `environment.txt` |
| `git status` looked at three directories, the hashes cover more files | fixed: one list for both |
| a later script read `metrics.csv` without checking which run wrote it | fixed: `verdict.json` is written last and holds the hashes of the outputs; `read_run_record` also checks the run id, the geometry files and the seven rows |
| an interrupted run could leave old and new output files mixed | fixed by the same means: a mixed or unfinished record is refused (no temporary directory) |
| M4 in the polyline convergence test uses the second-finest order | labelled as a diagnostic |
| a segment of zero length would give NaN in the kernel | left as it is: `validate` refuses such a file, and a NaN is better than a silent skip |

**Files to hash** (GPT's round-7 list plus the round-8 additions): `docs/fa/09-protocol-draft.md` and `docs/en/09-protocol-draft.md`;
`code/_paths.py`, `code/rodin_biot_savart.py`, `code/rsi2013_vs_rmf2024.py` (imported by the round files), `code/round4_checks.py`,
`code/round5_checks.py`, `code/round6_checks.py`, `code/round8_checks.py`, `code/round9_checks.py`, `code/protocol_params.py`, `code/protocol_geometry.py`, `code/protocol_run.py`, `code/fastfield.py`, `code/segments_kernel.c` (with the compiler version) and every helper they import;
all test files, including `tests/test_core.py`; the run configuration file; the exact Python version, the exact versions of NumPy and
SciPy and every other dependency, `requirements.txt` and `requirements-pinned.txt`; `data/environment.txt` (written by the run itself); the operating system or execution environment; every input file: all files
in `data/protocol/` and `data/round6_reference_points.csv`; the raw output file of every independent run; the full log and the failure
report. Three identifiers stay independent: the SHA-256 of each file, the git commit, and the identifier of the computation run.
`code: ____`, `data: ____`, `commit: ____`, `run: ____`. Hashes are made after all files are complete.

Earlier checklist rows (round 6 verdicts), for the record: coordinates and current directions: amend; Ref-1 definition: amend;
connection and return paths: no for layer B, to be stated as "not modelled" in layer T; thin filament versus real section: yes
for T only; M1 to M4 definitions: amend (final-value rule for M2); lattice steps: amend (acceptance rule); tolerance budget: no
for B, yes for T; reference set: amend; hashes: after amendment; recording failures: yes. Round 7 (GPT): do not freeze v2.2; a limited
T-layer freeze acceptable after five items. Round 8 (GPT): do not freeze v2.3; the six items above; "the general path of v2.3 is
right": the two-layer structure and the separation of the theoretical claim from the claim of buildability are agreed.

## 11. Rehearsal run (round 10, repeated in round 11; not frozen, not blind)

10.000 m of wire in every geometry, 1 A, thin-filament model. Run record: `data/protocol_run/` (metrics, every optimiser run, lattice,
hashes, environment, run id). Every convergence, agreement, interior and lattice check passed. The record was made again in round 11, at commit
`e03667d` from a clean tree (run id `20261225T053928Z-516a13322c97`; its hashes are of that state). Every output table is byte for
byte the one of the round 10 record (commit `dd0e8ba`).

| Geometry | nearest wire, cm | M1, T/(m A) | M2, T²/(m A²) | M3, mT/A | M4, mT/A |
|---|---|---|---|---|---|
| Rodin A | 1.45 | 0.025540 | 6.0854e-6 | 0.530 | 0.530 |
| Rodin B | 1.29 | 0.55319 | 9.8189e-4 | 1.561 | 1.582 |
| Ref-1 | 3.21 | 0.027501 | 2.0111e-5 | 0.969 | 0.970 |
| Ref-2 | 3.59 | 0.0031157 | 1.7467e-6 | 0.693 | 0.693 |
| Ref-3 | 4.25 | 0.023937 | 3.6368e-6 | 0 | 0.100 |
| Ref-4 | 1.45 | 1.6341 | 9.0930e-3 | 4.756 | 4.838 |
| Ref-4b | 1.45 | 0.48239 | 1.7795e-3 | 3.968 | 3.999 |

| Reading | Rodin A / best (M1, M2, M3) | Rodin B / best (M1, M2, M3) | Verdict of section 6 |
|---|---|---|---|
| registered: Ref-1 to Ref-3 | 0.93, 0.30, 0.55 | 20.1, 48.8, 1.61 | **inconclusive** |
| sensitivity: with Ref-4b | 0.053, 0.0034, 0.13 | 1.15, 0.55, 0.39 | **no advantage** |

**What the registered reading does not show.** Its references sit 3.2 to 4.3 cm from the centre, while Rodin B's chords pass at 1.29 cm
from it. An **exploratory control, not part of the rule and chosen after the results** (`data/round10_proximity_control.csv`): a plain
bundle built like Ref-4b with inner radius 1.2876 cm has M1 0.702, M2 3.07e-3, M3 4.79 mT/A, so Rodin B is 0.79, 0.32 and 0.33 of it.
For these two ideal models, the gain over the distant references comes from putting wire near the region, not from the winding
pattern. A second exploratory test with no chosen radius (`data/round10_axisymmetric_twins.csv`, N53): plain coaxial rings carrying the
model's current averaged about the axis, wound with the same 10 m, against which Rodin A is 1.18, 0.43, 0.59 and Rodin B 0.55,
0.30, 0.54 (M1, M2, M3). Neither test says anything about the real coil, whose path is unknown, about time-varying or
multi-phase drive, or about biology.

**Radius and packing (round 11; exploratory, not part of the rule; N54).** On balls from 0.5 to 1.2 cm the two verdicts of the table
above do not change. The ratios themselves do: Rodin A over its own twin on M1 goes from 0.59 to 7.4, and Rodin B passes the near
bundle above 1 cm. With the six passes of Rodin A side by side 0.5 mm apart instead of on one line, its 1.18 becomes 0.97
(`data/round11_radius_ratios.csv`, `data/round11_pass_spacing.csv`). Round 12: at that nominal spacing the wires would overlap; six whole
turns that do not overlap give 1.07 to 1.85 over the twin, and no verdict changes (`data/round12_layouts.csv`, N57).
