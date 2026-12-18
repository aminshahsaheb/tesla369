# 03 Tesla and the sources (layer: history)

## What Tesla wrote `[P]`

In *My Inventions* (1919), chapter 1, Tesla describes counting his steps and estimating the volume of bowls and mouthfuls
of food; he says that any repeated act had to be divisible by 3, otherwise he felt compelled to repeat it, sometimes for
hours. He describes this as a compulsion, not as a scientific discovery or a law of nature, and nobody should diagnose
him from it. In the same chapter he describes building and running his inventions in imagination (mental simulation).
The moment of conceiving the rotating-field motor while reading *Faust* in a city park is told in a later chapter.

## What cannot be sourced

| Item | Grade | Status |
|---|---|---|
| "If you only knew the magnificence of 3, 6 and 9, you would have the key to the universe" | `[S]` | no primary source found. The oldest dated trace found is a blog post of 1 December 2009 (a time-management article); a wiki-quote talk page lists it as unsourced (2015); wide spread in 2020-2021. 2009 is only the oldest trace found, not the date of origin |
| Rooms numbered divisible by 3, swimming 27 laps, circling a building three times | `[U]` | attributed to a documentary; primary source not seen |
| Tesla "had a 3-6-9 theory" | open | no primary document found; the search was incomplete (see Q2.1) |
| Archive of 163,911 items, never fully searched | `[U]` | figure to be checked against the museum's site |
| Patents and lectures on polyphase currents and the rotating field; patent 511,560 | `[U]` | number and content not opened |

"Not found" here means: searched in the places we could reach, not found. It does not mean "does not exist".

## Polyphase power: a common technical claim that is wrong `[C]`

Claim: "three phases is the minimum number that gives constant instantaneous power". It is false: a balanced
**two-phase system with 90 degrees between phases also delivers constant instantaneous power**; single-phase and two-phase
at 180 degrees do not. Early systems (including Tesla's) were two-phase, four-wire. Three-phase won on conductor economy
(three wires, no neutral current under balanced load), smoother machine torque and an easy rotating field with three
windings. The engineering importance of the number 3 is economic, not "the minimum for constant power".

![Polyphase power](../../figures/fig03_polyphase_power.png)

Reproduce: `code/power_systems.py`; tests in `tests/test_core.py::TestPolyphasePower`.

## Open historical questions

* Genealogy of the quotation: three hypotheses (invented by a modern writer; distilled from Rodin-circle writing;
  a real statement) cannot be separated without pre-2009 sources.
* History of Vortex Math and Rodin: first publication of the map, first attribution to Tesla, first peer-reviewed paper
  on a Rodin coil.
