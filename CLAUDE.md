# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

A philosophy paper on Pascal's Wager ("PW"), written from a statistician's angle for a Scopus-listed journal with no fee. The code is one checking script and one script that draws an explainer video.

- `HANDOFF.md`: current state and next steps. **Read it first; update it at the end of a session.**
- This repository is public: no personal details, private correspondence or copyrighted PDFs.
- `Pascal.txt`: the original draft. **Never edit it.** The redraft is `paper.md` (submission copy, 2026-12-27, after three internal referee rounds).
- `formal_core.md`: definitions, results, proofs. The authority on what the paper may claim.
- `checks/symmetry_check.py`: run `python checks/symmetry_check.py` from the root. Standard library only, exact arithmetic, about 2 seconds, exits non-zero on failure, rewrites `checks/results.json`. **Every number in the paper must come from it.**
- `literature_matrix.md`: what others have published, how each source was read, and the go/no-go gate.
- `video/make_video.py`: draws the captioned explainer. Edit the captions in `SCRIPT`; they may claim no more than the paper does. Never commit the song or the version with music.
- `journals.md`: Scopus status, fees and AI policies. `ai_use_log.md`: who did what; update it whenever AI adds content.
- `sources/README.md`: papers the user still has to download. The PDFs are copyrighted and ignored by git; never commit them.

## Status: submitted to TheoLogica 2026-12-27; do not edit the paper until the journal replies

On 2026-12-27 the user chose to submit on the basis of abstracts and second-hand reports where full texts are not free. So `paper.md` cites those works only for what was actually seen (`literature_matrix.md`, "How the final copy uses them"). Do not add detail about them without the full text, and never write that they were read in full.

Build with `python submission/build.py`, which writes the anonymous Word file, title page, cover letter and supplement. Edit `paper.md` and the `.md` files in `submission/`, never the Word files. The script refuses to build if `paper.md` has open notes. The title page and cover letter in this repository stay as blank templates. The author states that `Pascal.txt` was written without AI. The AI declaration's wording was approved on 2026-12-27.

## The argument

- **Target:** the expectation form of the Wager, not Pascal's pastoral remarks.
- **Thesis:** the reply "no tradition proclaims a god who rewards non-belief" is evidence of limited strength. It is a likelihood ratio, voice x silence. Nobody can follow a religion without hearing of it, but anyone can stay out; and promises that reward joining are more easily handed down. The user told Claude to proceed on this; they have not yet said so in their own words.
- **Not claimed as new:** symmetry and fragility (Wenmackers 2018; Oppy 2006; Martin 1983; Chen & Rubio; Hiller & Hasan).
- **Do not reintroduce:** that believers in rewarded non-belief have no reason to seek converts; that the record *is* evidence for the Wager (only upper bounds are proved); that silence is "just what we should expect" from *every* god who rewards non-belief; that Pascal cannot object because his God hides (see §§194, 236, 430); that stakes *never* affect direction; that uncertainty about `λ` gives "no instruction".
- **Scope limits:** conditional conclusion (wagering may be rational given `p_i > p_0` for good reasons); does not rest on infinite utility being incoherent.

## Two claims in `Pascal.txt` are false; do not carry them over

- "A label-neutral prior leaves the acts symmetric": only if the swaps include non-belief. Neutrality among religions alone leaves belief ahead (-600 against -1000 with 5 gods).
- "A prior can break the tie": not with infinite reward, where any positive probability gives the same infinite value. An extra rule is needed (Schlesinger, Bartha).

## Citation hazards

- **Wang 2026:** several phrases in `Pascal.txt` nearly match Wang's abstract (listed in `literature_matrix.md`). Do not reuse the speech-act, category-mistake or pastoral-counsel passages as our own.
- **"Formal, but not substantive"** is Jackson & Rogers's phrase for both the many-gods and mixed-strategy objections (abstract); page still needed.
- **AI disclosure is mandatory.** Springer Nature bars AI-generated core reasoning that is not disclosed. The author must check the proofs and decide the thesis; never write as if the AI's results were the author's alone.
- Sources marked abstract-only or second-hand in `literature_matrix.md` may not be cited for details until the text is checked.
- **The math in `Pascal.txt` was damaged by copy-paste:** each symbol appears twice, split over lines with zero-width characters. Read each cluster as one symbol; retype, do not copy.
