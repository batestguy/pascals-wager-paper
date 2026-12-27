# Handoff

Updated 2026-12-27. Read this first, then `CLAUDE.md`.

## Where things stand

- `paper.md` is the final submission copy for **TheoLogica** (Scopus-listed, no fee). It is **not submitted**.
- About 7,500 words in all, abstract 197 words, 13 pages. `checks/symmetry_check.py`: 32/32 passed. Pascal quotations matched to the Gutenberg text.
- Three rounds by an AI referee; the last found nothing blocking. The final edits after it (Section 2 wording, Table 1, the reply to Pasternack, the AI declaration, references) were checked only by the AI that wrote them.
- `submission/` holds the anonymous Word and PDF copies, title page, cover letter and supplement. Rebuild with `python submission/build.py`; never edit the Word files directly.

## Decisions the user has made

- AI declaration: the author's own wording plus one sentence on the AI's part in Sections 5–7, the proofs and the text. The cover letter, title page and README agree with it.
- Draft from free sources, and accept abstracts where full texts are not free. The paper therefore cites those works for their main point only. Do not say they were read in full.
- Make this repository public.

## Waiting on the user

1. Read the paper and the proofs, and say whether they stand behind them.
2. Confirm how `Pascal.txt` was written. The author approved the AI declaration's wording on 2026-12-27, including the sentence on Sections 5–7, the proofs and the text; do not shorten it again without asking. The declaration calls `Pascal.txt` the author's own earlier draft; if AI helped write that draft, the declaration must say so.
3. Fill in `submission/title_page.md` and `submission/cover_letter.md`. Do this in a private copy: this repository is public.
4. Submit through TheoLogica's own site: https://ojs.uclouvain.be/index.php/theologica/about/submissions

## Open risks

- **Novelty.** Wang 2026, Neiva 2026, Pasternack 2012 and 2018, Saka 2001 and Mougin & Sober 1994 are unread in full. Any could contain the voice/silence idea. Free copies of some are listed in `sources/README.md`, but a person must open them (human check).
- **AI use.** No AI policy was found in TheoLogica's guidelines; they ask for original research. Keep the disclosure in the paper and the cover letter.
- **Blind review.** This public repository links the paper's title to the owner's account.
- **Review time.** TheoLogica's pages give 3 months in one place and 5 in another.
- Springer's sites returned errors on 2026-12-27, so fees and rules for IJPR and Erkenntnis are unconfirmed.

## Good next steps

1. If the user has saved any of the unread papers in `sources/`, read them, compare with Sections 5 and 6, and correct the draft.
2. Make whatever changes the user wants after reading; rerun the checks; rebuild.
3. After submission: record the date here, and later post a free copy on PhilPapers as the journal allows.
