# Threshold summary — similarity analysis 1

Comparison target: Final/DCS_PathIMS_IHC_13.docx (v13, 2026-12-13). Calculated by `gen_analysis.py` from the scored records.

- References in inventory: **100**
- References with a valid overall similarity score: **99** (R060 has metadata only and could not be scored)
- Percentages below use 99 as the denominator.

## Cumulative thresholds

These counts **overlap** (a paper at 0.72 is counted in ≥ 0.50, ≥ 0.60 and ≥ 0.70). Do not add them together.

| Threshold (cumulative) | Number of papers | Percentage of assessed papers |
|---|---:|---:|
| Similarity ≥ 0.50 | 8 | 8.1% |
| Similarity ≥ 0.60 | 4 | 4.0% |
| Similarity ≥ 0.70 | 1 | 1.0% |
| Similarity ≥ 0.80 | 0 | 0.0% |
| Similarity ≥ 1.00 | 0 | 0.0% |
| Similarity < 0.80 | 99 | 100.0% |
| Similarity < 0.70 | 98 | 99.0% |
| Similarity < 0.60 | 95 | 96.0% |
| Similarity < 0.50 | 91 | 91.9% |

Papers scored exactly 1.00: **0**.

## Exclusive categories

Each paper is in exactly one category. These counts add up to the number of scored papers.

| Category (exclusive) | Score range | Number of papers | Percentage |
|---|---|---:|---:|
| C1 — Near-complete overlap | 0.80–1.00 | 0 | 0.0% |
| C2 — High overlap | 0.70–0.79 | 1 | 1.0% |
| C3 — Moderate-to-high overlap | 0.60–0.69 | 3 | 3.0% |
| C4 — Moderate overlap | 0.50–0.59 | 4 | 4.0% |
| C5 — Low overlap | 0.00–0.49 | 91 | 91.9% |
| **Total** | | **99** | **100.0%** |

## Decisions

| Decision | Analysis decision | Final decision (after author-approved v13 citations) | Final % of 100 |
|---|---:|---:|---:|
| Keep | 54 | 55 | 55% |
| Conditional | 24 | 23 | 23% |
| Exclude | 22 | 22 | 22% |
| **Total** | **100** | **100** | **100%** |

## Reconciliation checks (all passed)

1. Inventory has 100 unique IDs, R001–R100, and the CSV has 100 rows.
2. Exclusive categories sum to 99 = number of scored papers.
3. For each threshold t, count(≥ t) + count(< t) = 99.
4. For every paper with six assessable dimensions, the stated overall score equals Σ(score × weight) rounded to 2 dp.
5. For the 4 papers with a Not Assessable dimension (R022, R056, R080, R096), the stated score equals the weighted mean over the assessable dimensions; these are flagged as provisional.
6. Keep + Conditional + Exclude = 100 (analysis and final).
7. All 54 corpus papers cited in v13 have final decision Keep.

## Sensitivity check

Leaving out the 4 renormalised scores (95 papers) gives cumulative counts ≥ 0.50: 7, ≥ 0.60: 4, ≥ 0.70: 1, ≥ 0.80: 0. R022 (0.57, renormalised) is the only one of them at or above 0.50, so the ≥ 0.50 count drops by one; no other threshold changes.
