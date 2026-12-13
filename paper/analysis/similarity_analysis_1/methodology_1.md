# Methodology — similarity analysis 1

Comparison target: `Final/DCS_PathIMS_IHC_13.docx` (v13, 2026-12-13). Brief: `DOC/prompt.txt`, run as item B7 of the authors' v13 brief (`prompt.txt.txt`).

## 1. Inputs

- **Target profile:** `target_research_profile_1.md`, extracted from v13. All 100 comparisons used this profile and no other manuscript version.
- **Corpus:** R001–R100, as listed in `DOC/100_REFERENCES.md`. Each paper was read from its Markdown extraction in `documents/reference_sources_1/Rxxx.md`. Reference folders were opened read-only and not modified.
- **Assessment:** five parallel passes of 20 papers each (R001–R020, …, R081–R100). Each pass used the same rubric and the same profile. The raw records are in `_source/sim_*.json`.

## 2. Similarity rubric

| Dimension | CSV column | Weight |
|---|---|---:|
| Research problem and objectives | `problem_similarity` | 0.20 |
| Scope, concepts and theoretical framework | `conceptual_similarity` | 0.15 |
| Methodology, algorithms and models | `methodological_similarity` | 0.20 |
| Dataset, variables and experimental setup | `experimental_similarity` | 0.10 |
| Results, findings and evaluation | `findings_similarity` | 0.15 |
| Contributions and novelty overlap | `contribution_similarity` | 0.20 |
| **Total** | | **1.00** |

`Overall similarity = Σ (dimension score × weight)`, rounded half-up to two decimals.

Scale anchors: 0.00 none; 0.25 limited; 0.50 moderate; 0.75 substantial; 1.00 near-identical across all major dimensions. Scores measure substantive research overlap. They do not measure shared wording, and they are not a plagiarism percentage.

## 3. Missing data

- A dimension without enough evidence is marked **Not Assessable** (`NA` in the CSV). It is never scored as zero.
- If one to three dimensions are Not Assessable, the overall score is the weighted mean over the assessable dimensions, Σ(score × weight) / Σ(assessable weights). These cases are **flagged explicitly** in every output: `weights_renormalised = true` in the CSV, and the note in `master_comparison_1.md` shows the weight actually assessed. This applies to four papers: R022, R056, R080 and R096. `threshold_summary_1.md` reports the counts with and without them.
- If no dimension can be assessed (R060, metadata only), no overall score is given. The paper is excluded from the threshold denominators (99) but stays in the inventory and in the decision counts (100).
- A score is marked **provisional** when the source was abstract-only or metadata-only, or when any dimension was Not Assessable. There are 24 provisional scores.

## 4. Separate scores

- **Research relevance (0–1):** how useful the paper is for supporting, positioning or validating the manuscript, whatever its similarity.
- **Unique research value (0–1):** whether the paper adds a distinct method, dataset, finding, limitation or benchmark beyond the manuscript and the other corpus papers.

## 5. Categories and thresholds

Exclusive categories, using the score as rounded to two decimals:

| Category | Range |
|---|---|
| C1 Near-complete overlap | 0.80–1.00 |
| C2 High overlap | 0.70–0.79 |
| C3 Moderate-to-high overlap | 0.60–0.69 |
| C4 Moderate overlap | 0.50–0.59 |
| C5 Low overlap | 0.00–0.49 |

Cumulative counts (≥ 0.50, ≥ 0.60, ≥ 0.70, ≥ 0.80, ≥ 1.00, and < 0.80, < 0.70, < 0.60, < 0.50) are reported separately and labelled as overlapping.

## 6. Decision rules

Similarity alone does not decide retention.

- **Keep:** the paper is cited in the manuscript and supports a stated claim, or it is relevant (≥ 0.55) and adds distinct evidence, a method, a dataset, a benchmark or contradicting evidence. Foundational guidelines and competing work are kept even when their similarity is low.
- **Conditional:** the paper is useful only if the manuscript adds a specific point, or its full text still has to be checked. The condition is written out for each paper.
- **Exclude:** the paper is not cited and is either off-scope, or its point is already made by a stronger paper in the corpus.
- **Author override:** where the authors' v13 brief decided to cite a paper, the final decision is Keep, and the analysis decision is kept alongside it (`analysis_decision` vs `final_decision`). This applies to one paper: R019.

## 7. Validation

`_source/gen_analysis.py` rebuilds every generated table from the raw records. It asserts:

- the 100 unique IDs;
- the weighted-sum arithmetic;
- the threshold complements;
- that the category counts add up;
- that the decision counts total 100;
- that there are no duplicate DOIs or titles;
- that every corpus paper cited in v13 is a Keep.

To re-run: `python3 paper/analysis/similarity_analysis_1/_source/gen_analysis.py .` from the repo root.
