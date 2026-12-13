# Similarity analysis 1 — reference corpus vs DCS_PathIMS_IHC v13

**Purpose.** Compare each of the 100 corpus references (R001–R100) with the manuscript's research content, then decide which references to keep, review conditionally or exclude. This is the analysis requested in `DOC/prompt.txt`, run as item B7 of the authors' v13 brief.

**Comparison target.** `Final/DCS_PathIMS_IHC_13.docx` (v13, 2026-12-13). The profile used is in `target_research_profile_1.md`.

**Score interpretation.** Similarity (0–1) is an evidence-based estimate of *research* overlap across six weighted dimensions (`methodology_1.md`). It does not measure text overlap or plagiarism. Relevance and unique value are scored separately, and retention depends on all three.

## Files

| File | Contents |
|---|---|
| `methodology_1.md` | Rubric, weights, thresholds, missing-data and rounding rules, decision criteria |
| `target_research_profile_1.md` | v13 research profile used for every comparison |
| `master_inventory_1.md` | All 100 references: DOI, source file, access status, v12 and v13 reference numbers |
| `master_comparison_1.md` | Summary score table plus a detailed comparison of every reference |
| `similarity_scores_1.csv` | Machine-readable scores, category and decisions (100 rows) |
| `threshold_summary_1.md` | Cumulative and exclusive counts, percentages, reconciliation and sensitivity checks |
| `category_lists_1.md` | Lists A–H, including every paper below 0.50 |
| `keep_conditional_exclude_1.md` | Every decision and its rationale |
| `retained_papers_1.md` | Ranked shortlist of the 55 retained references, with intended use |
| `research_gaps_1.md` | Coverage, gaps, contradicting findings, claims needing citations |
| `inaccessible_and_unverified_1.md` | Abstract-only, metadata-only and renormalised assessments |
| `audit_log_1.md` | Run record, validation checks, unresolved issues |
| `_source/` | Raw per-paper records (`sim_*.json`), ID maps and `gen_analysis.py`, which rebuilds all generated tables |

## Executive report

1. **References identified:** 100. Assessed: 100. Given a valid overall score: 99 (R060 is metadata only).
2. **Access:** 76 full text, 23 abstract only, 1 metadata only. 24 scores are provisional.
3. **Cumulative thresholds** (overlapping counts; denominator 99):

   | Threshold | Papers | % |
   |---|---:|---:|
   | ≥ 0.50 | 8 | 8.1% |
   | ≥ 0.60 | 4 | 4.0% |
   | ≥ 0.70 | 1 | 1.0% |
   | ≥ 0.80 | 0 | 0.0% |
   | < 0.80 | 99 | 100.0% |
   | < 0.70 | 98 | 99.0% |
   | < 0.60 | 95 | 96.0% |
   | < 0.50 | 91 | 91.9% |

4. **Papers scored exactly 1.00:** 0.
5. **Exclusive categories** (they add up to 99):

   | Category | Range | Papers |
   |---|---|---:|
   | C1 | 0.80–1.00 | 0 |
   | C2 | 0.70–0.79 | 1 (R021) |
   | C3 | 0.60–0.69 | 3 (R017, R020, R023) |
   | C4 | 0.50–0.59 | 4 (R018, R022, R014, R019) |
   | C5 | 0.00–0.49 | 91 |

6. **Below 0.50:** 91 papers. The full numbered list is List E in `category_lists_1.md`.
7. **Decisions** (out of 100):
   - Keep: 55 (55%)
   - Conditional: 23 (23%)
   - Exclude: 22 (22%)

   The analysis itself rated R019 (Lin 2024, ISCAS-Net) Conditional. The authors' brief adds it to v13, so its final decision is Keep.
8. **Most important overlapping references.** These are benchmarks, not redundancies: they report slide-level Allred agreement, which v13 lacks.
   - R021 (0.70; PR Allred, 70% exact)
   - R017 (0.64)
   - R020 (0.63)
   - R023 (0.63)
   - R018, R022 and R014 (0.56–0.57)
   - R019 (0.54)
9. **Most valuable unique references:**
   - R015 (multi-marker reader study; ER-low concordance 30% → 83%)
   - R022 (public PR dataset with a patient-wise split)
   - R013 (clinical ER image-analysis validation)
   - R024 and R030 (AI-assisted agreement)
   - R062 and R064 (stain-normalisation evidence against Reinhard)
   - R089 (universal IHC analyzer)
   - R016 (the authors' own platform paper)
10. **Most likely redundant references:**
    - The HER2-low variability cluster: R008, R011, R012, overlapping R006 and R007.
    - The HER2-AI cluster: R028, R031, R032 and R039, overlapping R030.
    - The virtual-IHC cluster: R079, R080 and R082.
    - The foundation-model papers newly cited in v13: R084–R087 overlap one another (unique value 0.30–0.35). One or two of them would make the same point.

    Full list: List G in `category_lists_1.md`.
11. **Key gaps and coverage issues:**
    - v13 has no slide-level agreement, yet every close competitor reports it.
    - Low-positive and ER-low cases are the known failure mode.
    - No classical DAB-threshold baseline is cited.
    - No end-to-end time per WSI is given.
    - The concordance study, which is now future work, will need STARD-AI reporting (already cited, R098) applied at slide level.

    Details: `research_gaps_1.md`.
12. **Final recommended retained count:** 55 of 100.
    - 54 of these are already cited in v13.
    - One more is recommended for citation: R071, LIS-integrated decision support, for §3.8 / §5.4.
    - The 23 conditional references each carry a stated condition.
13. **Limitations:**
    - 24 scores are provisional.
    - 4 scores are renormalised over the dimensions that could be assessed (R022, R056, R080, R096). Without them, the ≥ 0.50 count is 7 instead of 8.
    - R060 could not be scored.
    - Scores are analytical estimates made in five parallel passes against one fixed profile.
    - URLs were not re-checked in this run.
14. **Paths:** all files are in `paper/analysis/similarity_analysis_1/`; the index is `paper/analysis/analysis_index.md`.

## Final Recommendation: Which Papers Should We Keep?

**Selection logic.** Keep a paper if v13 cites it for a claim, or if it is relevant and adds something no other corpus paper adds: a benchmark, dataset, contradicting result, guideline or method. Similarity alone was never the cut-off: most kept guidelines and clinical-context papers score below 0.30, and some higher-similarity papers are kept as benchmarks precisely because they do what v13 does not yet do.

**Keep (55).**

- **Allred / IHC-scoring benchmarks:** R013, R014, R015, R017, R018, R019, R020, R021, R022, R023, R024, R025, R026.
- **HER2 scoring and evidence:** R030, R034, R035, R036, R041, R047, and the clinical and guideline set R001–R007 and R009.
- **Platform and tooling:** R016, R058, R067, R068, R071.
- **Normalisation and quality control:** R059, R062, R064, R065.
- **Foundation models and generalisation:** R084–R089.
- **Datasets, cell models and other context:** R046, R049, R052, R054, R070, R072, R077, R078, R083, R092, R095.
- **Reporting guidelines:** R096 (CLAIM 2024) and R098 (STARD-AI).

The full ranked table with intended uses is in `retained_papers_1.md`.

**Review conditionally (23):** each paper and its condition are listed in `keep_conditional_exclude_1.md`. The most worthwhile, if the matching discussion is added:

- R033 (pathologist–AI interaction): for the §5.6 review loop.
- R037 (an external HER2 benchmark).
- R097 (TRIPOD+AI) and R099 (DECIDE-AI): if the concordance study or a live in-workflow evaluation is designed.

**Exclude (22):** papers that are off-scope (H&E grading, virtual staining, SISH, crowdsourcing) or whose point a stronger kept paper already makes. None of them is cited in v13.

**Action for v13 → v14:**

- Consider citing R071.
- Decide whether to trim the foundation-model citations to two or three.
- Do not add any excluded reference.
