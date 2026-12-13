# Audit log — similarity analysis 1

| Item | Value |
|---|---|
| Analysis version | 1 (first run; no earlier analysis exists in `paper/analysis/`) |
| Analysis date | 2026-12-13 |
| Comparison target | `Final/DCS_PathIMS_IHC_13.docx` (v13), profile in `target_research_profile_1.md` |
| Brief | `DOC/prompt.txt`, run as item B7 of `prompt.txt.txt` |
| Corpus | R001–R100 (`DOC/100_REFERENCES.md`; sources in `documents/reference_sources_1/`) |
| Papers processed | 100 of 100; 99 scored; 1 unscored (R060, metadata only) |
| Status | Complete |

## Process

1. Built the v13 target profile from the brief and the v13 text.
2. Mapped R-ids to DOIs, v12 reference numbers and access status (`_source/r_map.json`).
3. Assessed the papers in five parallel batches of 20 against the same profile and rubric (`_source/sim_*.json`).
   - Access was downgraded where the Markdown held only an abstract: R009, R086, R095.
   - R096's score was recomputed over its assessable dimensions and flagged.
4. Mapped R-ids to v13 reference numbers by DOI, with a title match as fallback (`_source/v13_refmap.json`). 54 corpus papers are cited in v13: the 47 cited in v12, plus R019 and R084–R089 added by the brief.
5. Generated all tables with `_source/gen_analysis.py`.

## Validation checks (all passed; asserted in the script)

- 100 unique IDs, R001–R100, with no duplicate DOIs or titles. The CSV has 100 rows.
- For each of the 95 papers with six assessable dimensions, the stated overall score equals Σ(score × weight) to 2 dp.
- For each of the 4 partly assessable papers (R022, R056, R080, R096), the stated score equals the renormalised weighted mean, and each is flagged.
- The exclusive categories C1–C5 sum to 99.
- For each threshold, count(≥ t) + count(< t) = 99.
- Keep + Conditional + Exclude = 100, for both the analysis and the final decisions.
- Every corpus paper cited in v13 has final decision Keep.

## Changes to outputs

- R019: analysis decision Conditional, final decision Keep. The authors' v13 brief cites it in §2.1, Table 1 and §5.2. The analysis notes that R020 benchmarks it on the same 37-WSI cohort.

## Unresolved issues

- R060: full text not available; no score.
- 24 provisional scores, mostly abstract-only papers. The decisions for those papers should be re-checked if the full text becomes available.
- URLs were not re-checked in this run.
- R084–R087 overlap one another. Whether v13 needs all five foundation-model citations is left to the authors.
- R071 is a Keep but is not cited in v13.
