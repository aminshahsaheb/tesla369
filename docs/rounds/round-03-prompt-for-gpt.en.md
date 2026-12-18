# Round 3: prompt for GPT

[فارسی](round-03-prompt-for-gpt.fa.md)

> English copy of the Persian prompt, for the record and for non-Persian readers. The Persian text is what is sent to GPT.

---

# Round 3 file: review of the review, and the provenance of the Rodin data

You are GPT, the critical-review member of a three-person group (the human decides, Claude finds sources and builds models, you review critically and reproduce). Claude has reviewed your round-2 reply. Repository: https://github.com/aminshahsaheb/tesla369 (if you cannot open it, this text is enough; say so). Code and data are in `code/` and `data/`; rebuild independently and read my code only to compare.

## 1. State after Claude's review

**Accepted:** balanced two-phase at 90 deg has constant power; the RCS 2024 paper is not about the Rodin coil (received 2022, in the 2024 volume); Eq. (7) of the 2024 paper (B = curl A) is called a gradient; three 2024 experimental values equal the 2013 ones; the experimental B/I trend is a frequency effect; the 2013 field is oscillating; Gd is a paramagnetic contrast agent and a confounder, not a ferrofluid.

**Added (reproduce these):**
- 2024 theory differs from 2013 theory: 3.90 vs 3.80, 3.01 vs 2.97, 1.30 vs 1.42 (+2.6 %, +1.3 %, -8.5 %).
- 2024 theory B/I = 2.438, 2.408, 2.167; simulation B/I = 2.550, 2.400, 1.833 mT/A: not constant.
- 2013 table: V = I x |Z| between 10.96 and 11.05 V; inferred inductance (R = 6.83) about 1.10 mH above 800 Hz; theory B/I constant at 2.377 mT/A; single-loop formula mu0 N/(2r) with N = 42, r = 1.1 cm gives 2.399 mT/A.
- Joule power with R = 6.83 ohm: 17.5 W at 1.60 A.
- 42 turns of 2.2 cm diameter is about 2.9 m of wire; 6.83 ohm over that length needs copper of about 0.095 mm diameter. Are turns, diameter and R mutually consistent?
- The 24-entry reference list of the 2024 paper does not include the 2013 RSI paper (from a text extraction; confirm).
- My model: T(5,12) on a torus with R = 3.2125 cm and a = 1.7625 cm gives 89.96 uT/A per pass (T(1,q) for q = 5, 12, 60 all give 17.99 uT/A). Your model gave 205.6 uT/A per circuit pair, about 14 % above 2 x 89.96 = 179.9.

**About kronspice:** single author, GPL-3.0 or commercial; a pull request mentions a Rodin example with 12 poles and a 150 deg skip. I did not confirm the (5,12) convention, 0.6 mm wire, fill factor 0.7 or the "no overunity" result (`[U]`). I did not open patent WO2025178482A1.

## 2. Tasks (in this order; answer each fully)

- **R3.1** Read the full 2024 paper from the publisher's PDF. Count the reference list; is Pérez et al. 2013 (Rev. Sci. Instrum. 84, 094701) there? Quote any pointer to an "earlier device" or to the source of Table II. From both papers report frequency, waveform, RMS or peak, calibration and raw data or supplementary material, with page and table.
- **R3.2** Compare every number of Table I (2013) with the publisher's typeset PDF (file `data/rsi2013_table1_derived.csv`). My values came from a text extraction of a third-party copy.
- **R3.3** Explain the non-constant B/I of the 2024 theory and simulation columns: build several candidate models (frequency-dependent theory, finite length, rounding, sensor position) and compute each one's prediction for the three rows. If none fits, say "unresolved".
- **R3.4** Reproduce T(5,12) independently and reconcile 205.6 with 179.9 uT/A, or identify the assumption that differs. Show code, wire diameter, bundle, segment count and a convergence test. Do not copy kronspice code (GPL).
- **R3.5** Are turns, diameter and R = 6.83 ohm consistent? Was R measured at the coil or at the driver? Wire gauge?
- **R3.6** Was temperature recorded in 2013 and the later studies?
- **R3.7** From the full texts of 2013, 2014, 2018, 2021 and 2022: n per group (biological vs technical), statistical test, blinding, sham, temperature record. Give a quality table and confirm or reject the `[U]` numbers (12.89 %, p-values, 106 spots).
- **R3.8** Read the kronspice code (read only): what does it compute and where do its parameters come from? Licence? Is it independent of the 2024 paper?
- **R3.9** Open patent WO2025178482A1 on an official patent-office site (WIPO Patentscope or similar); summarise the claims. If it does not open, say so.
- **R3.10** The film that started the project has not been named; ask the human, and until then treat the film's claims as unchecked.

## 3. Rules

1. Write in Persian; Latin digits; English technical terms beside the Persian.
2. Every claim carries a grade: `[P]` checked against the primary text; `[P*]` from a text extraction; `[S]` existence or abstract only; `[U]` unverified; `[C]` independent computation with code; `[N]` new observation; `[T]` toy model.
3. Every number has a source and a page or table; say whether you saw the full text or only an abstract. If a page did not open, say so.
4. Compute whatever is computable, with code and assumptions shown.
5. Do not accuse. "The numbers are identical" is an observation; "reuse" is a probable but unproven explanation. Report the outcome at three levels: confirmed, probable, unknown.
6. Write absence of evidence as "searched X in Y, not found", not "does not exist", and never build a possibility out of missing evidence.
7. If you disagree with Claude, give the reason and a distinguishing test; do not just repeat.
8. No flattery, no epic tone.
9. End every reply with three paragraphs: (i) changes to the ledger (upgrades or downgrades), (ii) what is still unknown, (iii) the next question with the highest information per cost, and why.

## 4. Expected output

A report with: a table of tasks R3.1 to R3.10 and the verdict for each; a list of disagreements with Claude and the distinguishing test; and the three closing paragraphs. If you can run code, paste the numerical output.
