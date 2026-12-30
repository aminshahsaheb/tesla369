# Round 15: closing summary (a simulation study of a physical test)

[فارسی](round-15-claude-review.fa.md) · Date: 2026-12-30 · Rounds 15 to 15.4 · closed by the project owner

**Status.** Simulation only: nothing was built or measured. The theory layer (closed 2026-12-26) is unchanged.
No law about 3-6-9 was proved or tested.

**What these numbers are worth.** Under rule 5 of section 7 of the [closing record](../en/11-closing.md) they do not count as
results of the dossier: the code and outputs are not committed and no test holds them (the owner keeps them as
`tesla369-round-15-4.zip`). The work was exploratory, not frozen before it was run. The prompts and GPT's replies of this
round are not archived here.

## Question

If a hypothetical T(5,12) winding (R = 31.528 mm, a = 17.298 mm, six passes of one wire) were built, could a field
measurement tell it from its axisymmetric twin despite build and sensor errors? The path of the real coil is unknown.

Design: a three-axis sensor fixed 32 mm from the axis and 5 mm above the winding, the coil turned in 72 steps, and A12,
the size of the twelve-fold component of the measured field relative to the model's. The rule A12 ≥ 0.25 was fixed before
the round 15.3 run.

## Results

The error levels are assumptions. L1 includes: former 0.25 mm, groove and wire seating 0.02 mm each, each position error
0.25 mm, sensor and jig axes 0.5°, gain 1 %, noise 0.5 %. L2 is twice and L3 four times L1.

Probability that wires touch (300 samples):

| Centreline spacing, wire outer diameter | L1 | L2 | Verdict |
|---|---|---|---|
| 0.65 mm, 0.352 mm | 0 | 2.3 % | conditional on L1 build accuracy |
| 0.65 mm, 0.544 to 0.569 mm | 30 to 64 % | 95 to 98 % | rejected |
| 0.80 mm, 0.544 to 0.569 mm | 0 | 11 to 18 % | conditional, L1 only |

With 0.3 mm wire the resistance is about 2.5 Ω and the power 0.63 W at 0.5 A; heating was not assessed.

Detection with A12 ≥ 0.25, 2000 repetitions (missed / false alarms):

| Design | L1 | L2 | L3 |
|---|---|---|---|
| 0.65 mm, h = 5 mm | 0 / 0 | 1 / 0 | 109 / 0 |
| 0.80 mm, h = 5 mm | 0 / 0 | 1 / 0 | 101 / 40 |

* 0 of 2000 means below 0.184 % (95 %), not zero.
* The threshold has not been validated on real data.
* A12 shows a period of twelve, not that a winding is Rodin's.
* L3 is a stress test: in 661 of 2000 samples (0.65 mm) the sensor comes within 1 mm of the wire axis. Among the others,
  109 of 1339 are missed.
* A height of 3 mm was dropped: at L2, 627 of 2000 layouts bring the sensor within 1 mm of the wire.

## What was checked

* Sensor frame: the code's own measurement lines agree with a rotating-wire reference to 2.8e-15. GPT first objected,
  then by its own report ran the test and withdrew the objection.
* Field function: agrees with an independent Biot-Savart to about 1e-15 (nominal path, one L1 path, one L3 path).
* Convergence (0.65 mm and h = 5 mm only): 800 against 4800 segments per pass, A12 changes by at most 0.009 where the
  clearance is at least 1 mm, and no decision changes (0 of 1000 at each level).
* **Not done:** no second member has rebuilt the whole Monte Carlo with its own code, so under rule 6 these results are
  not reproduced.

## Errors found on the way

| Round | Error | Fixed |
|---|---|---|
| 15.1 | the "no leads" case used an open path (the leads' effect is in fact 0.020 %); the decision statistic was weak | 15.2 |
| 15.2 | every wire error was drawn independently, which made contact certain | 15.3: a wire resting on the former |
| 15.3 | the reference, nominal path and twin stayed at 800 segments in the convergence test; the sensor offset did not tilt with the coil; 0.80 mm was advised for 0.5 mm wire without saying "L1 only" | 15.4 |

## The sample piece: optional, later

Only if a full coil is to be built. Print the inner sector of the torus with six grooves, with the same printer, material and
orientation; lay the wire at least five times, print more than once, and measure wire centres to about 0.02 mm. Accept if no
two centres are as close as one wire diameter, every wire stays within ±0.149 mm of its line (0.65 mm spacing, 0.352 mm wire)
or ±0.128 mm (0.80 mm, 0.544 mm wire), and the spread is at most about 0.028 mm (level L1). This tests the printer and the
seating of the wire, nothing else.

[Inference] Even a full build could at best show that the field of the built coil agrees with ordinary electromagnetic
calculation.

## The owner's decision

2026-12-30: round 15 is closed and the sample piece is not printed for now. A physical test is not ruled out; if a definite
purpose appears, work resumes at the sample-piece test.
