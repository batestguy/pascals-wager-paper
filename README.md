# Who Writes the Envelopes? Pascal's Wager and the Evidence of Silence

A philosophy paper that uses likelihood ratios to ask how much is shown by the fact that no tradition proclaims a god who rewards non-belief.

**Status (2026-12-27):** submission copy prepared. Not yet submitted or peer reviewed.

| File | What it is |
|---|---|
| `paper.md` | The paper (source text) |
| `submission/` | Word and PDF copies, title page, cover letter, supplement, and the script that builds them |
| `formal_core.md` | Definitions, results and proofs |
| `checks/symmetry_check.py` | Exact-arithmetic checks behind every number; writes `checks/results.json` |
| `literature_matrix.md` | What each source was used for, and how far it was read |
| `ai_use_log.md` | What the AI did and what the author did |
| `journals.md` | Notes on candidate journals |
| `Pascal.txt` | The original draft, kept unchanged. Two of its claims are false (see `CLAUDE.md`) |

Run the checks (Python 3.9+, no packages needed):

    python checks/symmetry_check.py

Rebuild the submission files (needs pandoc, python-docx and LibreOffice):

    python submission/build.py

**Limits.** Several recent papers were available only as abstracts, so the paper's novelty has not been checked against their full texts. A large language model (Claude Opus 5.6) was used extensively; the paper contains a declaration. The source PDFs are copyrighted and are not included.

No licence has been chosen yet, so all rights are reserved.
