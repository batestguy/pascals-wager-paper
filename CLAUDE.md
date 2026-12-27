# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

A philosophy paper on Pascal's Wager ("PW"), written from a statistician's angle for a Scopus-listed journal with no fee. The only code is one checking script.

- `Pascal.txt`: the original draft. **Never edit it.** The redraft goes in `paper.md` (not started).
- `formal_core.md`: definitions, results, proofs. The authority on what the paper may claim.
- `checks/symmetry_check.py`: run `python checks/symmetry_check.py` from the root. Standard library only, exact arithmetic, about 2 seconds, exits non-zero on failure, rewrites `checks/results.json`. **Every number in the paper must come from it.**
- `literature_matrix.md`: what others have published, how each source was read, and the go/no-go gate.
- `sources/README.md`: papers the user still has to download. The PDFs are copyrighted and ignored by git; never commit them.

## Gate: no full redraft yet

The redraft waits until the user has downloaded the first five papers in `sources/README.md`, they have been read, and the user has settled the thesis. As of 2026-12-27 the gate is open (not passed).

## The argument

- **Target:** the expectation form of the Wager, not Pascal's pastoral remarks.
- **Planned thesis:** Wang (2026) says there is no neutral calculator; we show what one would have to conclude, and how little it takes to push it either way.
- **Proposed change of emphasis, not yet approved by the user:** symmetry and fragility are largely anticipated (Martin 1983; Chen & Rubio; Hiller & Hasan). Lead instead with the likelihood ratio `λ` in Prop. 1b, including the *missing* label for rewarded non-belief.
- **Scope limits:** conditional conclusion (wagering may be rational given `p_i > p_0` for good reasons); does not rest on infinite utility being incoherent.

## Two claims in `Pascal.txt` are false; do not carry them over

- "A label-neutral prior leaves the acts symmetric": only if the swaps include non-belief. Neutrality among religions alone leaves belief ahead (-600 against -1000 with 5 gods).
- "A prior can break the tie": not with infinite reward, where any positive probability gives the same infinite value. An extra rule is needed (Schlesinger, Bartha).

## Citation hazards

- **Wang 2026:** several phrases in `Pascal.txt` nearly match Wang's abstract (listed in `literature_matrix.md`). Do not reuse the speech-act, category-mistake or pastoral-counsel passages as our own.
- **"Formal but not substantive"** is unverified. The Stanford Encyclopedia quotes Jackson & Rogers (p. 61) as "structural, but not substantive", about mixed strategies rather than many gods.
- Sources marked abstract-only or second-hand in `literature_matrix.md` may not be cited for details until the text is checked.
- **The math in `Pascal.txt` was damaged by copy-paste:** each symbol appears twice, split over lines with zero-width characters. Read each cluster as one symbol; retype, do not copy.
