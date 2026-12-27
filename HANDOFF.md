# Handoff

Updated 2026-12-27. Read this first, then `CLAUDE.md`.

## Where things stand

- **Submitted to TheoLogica on 2026-12-27**, submission number 94820, section Articles. `paper.md` is the text sent. Files sent: `manuscript_anonymous.docx` and `supplement_symmetry_check.py`; the cover letter went in "Comments for the Editor", with a no-funding sentence added.
- Do not change `paper.md` or the files in `submission/` until the journal replies; put corrections in a list here instead.
- About 7,500 words in all, abstract 197 words, 13 pages. `checks/symmetry_check.py`: 32/32 passed. Pascal quotations matched to the Gutenberg text.
- Three rounds by an AI referee; the last found nothing blocking. The final edits after it (Section 2 wording, Table 1, the reply to Pasternack, the AI declaration, references) were checked only by the AI that wrote them.
- `submission/` holds the anonymous Word and PDF copies, title page, cover letter and supplement. Rebuild with `python submission/build.py`; never edit the Word files directly.

- `video/`: a captioned explainer, 2 min 12 s, 1080p. `explainer_silent.mp4` and `captions.srt` are in git. The version with the author's chosen song is `video/out/explainer_with_music.mp4`, on the author's computer only. Rebuild with `python video/make_video.py --music FILE --credit TEXT` (about 3 minutes); `--preview` gives stills.

## Decisions the user has made

- AI declaration: the author's own wording plus one sentence on the AI's part in Sections 5–7, the proofs and the text. The cover letter, title page and README agree with it. Do not shorten it without asking.
- `Pascal.txt` was written without AI (author's statement, 2026-12-27), so the declaration needs no change on that point.
- Draft from free sources, and accept abstracts where full texts are not free. The paper therefore cites those works for their main point only. Do not say they were read in full.
- Make this repository public.

## Waiting on

1. The journal: first screening is said to take up to two weeks, and the whole review 3 months (5 in its ethics guideline). If there is no word by the end of March 2027, write to the managing editor.
2. The author: be ready to explain every proof unaided. Competing interests were asked about but not answered, so nothing was declared; tell the editors if there are any.

## Open risks

- **Song rights.** The song is a commercial recording. Do not commit it or post the version with music without a licence.
- **Novelty.** Wang 2026, Neiva 2026, Pasternack 2012 and 2018, Saka 2001 and Mougin & Sober 1994 are unread in full. Any could contain the voice/silence idea. Free copies of some are listed in `sources/README.md`, but a person must open them (human check).
- **AI use.** No AI policy was found in TheoLogica's guidelines; they ask for original research. Keep the disclosure in the paper and the cover letter.
- **Blind review.** This public repository links the paper's title to the owner's account. The author was told and chose on 2026-12-27 to keep it public.
- **Review time.** TheoLogica's pages give 3 months in one place and 5 in another.
- Springer's sites returned errors on 2026-12-27, so fees and rules for IJPR and Erkenntnis are unconfirmed.

## Good next steps

1. While waiting, read the unread papers listed above and compare them with Sections 5 and 6. Note any overlap here, ready for a revision.
2. When the reports arrive, answer each point in turn, rerun the checks, and rebuild.
3. If accepted, post the published version on PhilPapers as the journal allows.
