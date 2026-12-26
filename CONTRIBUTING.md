# Contributing

This is a research dossier, not a promotion of any claim. Contributions that make it more accurate are welcome,
especially ones that **weaken** a statement we made.

## Ground rules

1. **Grade every claim.** Use the tags from `docs/en/01-scope-and-method.md`: `[P]` checked against the primary
   text, `[S]` existence or abstract only, `[U]` unverified, `[C]` independent reproducible calculation, `[N]` a new
   observation made here, `[T]` toy model. A statement with no tag is a bug.
2. **Cite by identifier** (DOI, PMID, patent number, repository commit). Do not paste copyrighted text or figures;
   quotes are limited to a few words.
3. **Numbers must be reproducible.** A numerical claim needs a script in `code/`, an output in `data/`, and a test in
   `tests/`. Run `make all` before opening a pull request.
4. **No accusations.** Where two data sets coincide or a citation does not match, state the observation, the most
   parsimonious explanation, the competing explanations, and the question to put to the authors. Do not allege intent.
5. **Absence of evidence is reported as "searched for X in Y, not found"**, never as "does not exist".
6. **Both languages.** A change to a file in `docs/en/` needs the matching change in `docs/fa/` (or an open issue
   asking for the translation).
7. **Persian text:** Latin digits, English technical terms in parentheses on first use. A number sequence or signed number that follows
   Persian words needs a left-to-right mark (U+200E) before it, otherwise it is displayed reversed (1-2-4 reads 4-2-1); a test checks this.
8. **The theory layer is closed.** A new geometry, drive or experiment is a new study with its own written rule, frozen before values are
   seen. Read `docs/en/11-closing.md` first.

## Workflow

* Open an issue for each claim you want to add, change, or challenge (use its ledger ID, e.g. `N1`).
* Branch, change, run `make all`, open a pull request that states which ledger rows change.
