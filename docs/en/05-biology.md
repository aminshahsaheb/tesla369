# 05 Biology (layers C to D to E)

## 5.1 Coupling budget: can a 1-4 mT field act directly on a cell? `[C]`

![Coupling budget](../../figures/fig07_coupling_budget.png)

Operating points from the 2013 table (100 to 2500 Hz, 1.1 to 4.1 mT, temperature 310 K). "1" would mean comparable
with thermal noise. Computed by `code/biophysics_estimates.py` (assumptions in the output CSV).

| Path | Estimate | Relative to thermal reference |
|---|---|---|
| Faraday induction, peak E = (r/2) dB/dt (tube radius 5 mm: 6.5 mV/m at 100 Hz; 0.04 to 0.05 V/m at 800 to 2500 Hz) | voltage across a 10 um cell about 6.5e-8 V at 100 Hz | 2.4e-6 to 3.5e-5 of kT/q |
| Zeeman energy | mu_B B / kT at 4.13 mT | 8.9e-6 |
| Lorentz force on Na+ (cyclotron rate) | about 1.7e4 rad/s against a collision rate of about 1e12 /s (order-of-magnitude assumption) | 1.7e-8 |
| Gradient force on a Gd3+ ion | 4e-24 to 3e-22 N for gradients 0.057 to 4 T/m | 1e-12 to 7e-11 |
| Gradient force on a 10 nm magnetite particle | 1.4e-20 N at 0.057 T/m (toy-model gradient) | 3.3e-8 |
| Radical-pair (spin) chemistry | possible in principle for spin-selective reactions; small and cell-type dependent | not estimated here `[S]` |
| Joule heating in the coil | 17.5 W at 1.60 A, 10.7 W at 1.25 A, 5.4 W at 0.89 A, 2.5 W at 0.60 A (R = 6.83 ohm) | a real confounder, not a field effect |
| Vibration and sound (Lorentz force on the wire, magnetostriction) | unknown | sham controls needed |
| Chemistry of the contrast agent (Gd) | in a 2018 report Gd alone raised caspase-3 `[U]` | a confounder in its own right |

Conclusion: none of the direct paths estimated here has a plausible size at the cell (radical-pair chemistry was not estimated). Faraday induction (the only path that scales with frequency)
is the least negligible and is still roughly five orders of magnitude below thermal voltage. Therefore any biological effect observed must
be explained by *controls* (heat, vibration, Gd, plate position) or by a mechanism that these estimates do not cover; the burden of proof
sits with the experimental design.

## 5.2 What the cell studies are `[S]` unless stated

All of these come from one research network (the group around Córdova-Fraga and Basurto-Islas, Universidad de Guanajuato), so
they are not independent replications.

| Year | Study | What we can say |
|---|---|---|
| 2013 | *Rev. Sci. Instrum.* 84, 094701: lymphocytes (PBMC from 12 donors), portable two-coil device, Gd contrast agent added to samples | `[P*]` 6 min per frequency in four cycles (2 h) at 100 to 2500 Hz; 72 h data "not shown"; a 7-day increase with ConA reported; higher 20-day survival with field + ConA; no n per group or p-values in the extraction; text says 5 days where methods say 7 |
| 2014 | HEK-293T survival in "magnetic field vortices" and nano-fluid (IJEIT, 2014) | exists `[S]`; the "12.89 %" figure, p-values and Methods details are `[U]` |
| 2018 | ICBEM conference report, HEK-293T with gadolinium | exists `[S]`; reported caspase-3 changes are `[U]` |
| 2021 | Maldonado-Moreles et al., *Electromagn. Biol. Med.* 40(1):191-200 (PMID 33043710) | abstract `[S]`: fibril formation of amyloid-beta about 86 % lower than control after 24 h; the abstract gives no intensity, frequency or p-value |
| 2022 | Aparicio-Bautista et al., *Bioelectromagnetics* 43:225-244 | exists `[S]`; apoptosis in a neuroblastoma line with a "modified Rodin coil"; the "106 protein spots" figure is `[U]` |
| 2024 | RMF paper (doc 04) | **no new biological experiment** |

No human clinical trial with a Rodin coil was found (search not exhaustive) `[U]`. No independent replication was found.

## 5.3 Methodological weaknesses to resolve before believing any effect

* Field is not separated from Gd chemistry (no field-only control with and without Gd).
* Pseudo-replication risk: technical repeats counted as independent.
* Inconsistent significance thresholds in a 2014 abstract (`p<0.5` versus `p<0.05`) `[U]`.
* Several endpoints without multiplicity correction; no blinding or pre-registration; no equal-power Helmholtz or plain-toroid arm.
* No sham that matches heat and sound (for example a bifilar coil that cancels the field but keeps the heating).
* No documented temperature control.

## 5.4 What would be informative

A pre-registered, blinded experiment with arms: Rodin coil, plain toroid at equal ampere-turns and wire length, Helmholtz pair,
bifilar sham, no coil; recorded temperature and plate position; Gd and no-Gd variants. See `08-open-questions.md` (Q5.2).
