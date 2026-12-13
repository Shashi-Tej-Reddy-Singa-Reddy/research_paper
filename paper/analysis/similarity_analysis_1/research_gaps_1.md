# Research gaps and literature coverage — similarity analysis 1

Comparison target: `Final/DCS_PathIMS_IHC_13.docx` (v13). Paper IDs refer to `master_inventory_1.md`.

Every gap below is **provisional**. It reflects the 100-paper corpus, not an exhaustive search of the literature.

## 1. Well-studied questions

- **Automated Allred scoring on WSIs with four intensity classes.** ER is covered by a Malaysian line of work (R017–R020) and by R023; PR by R021 and R023:
  - R017: 23/40 exact Allred; 82.5% treatment agreement.
  - R018: 56.8% exact.
  - R019: 59.46% exact; 11 min per WSI.
  - R020: 62.2% exact; 89.2% therapy agreement; 3.5 min per WSI.
  - R021 (PR): 70% exact; 94% treatment concordance.
  - R023: κ 0.91 (ER) and 0.84 (PR).

  All of these report **slide-level Allred agreement with pathologists**, which v13 does not yet have.
- **AI-assisted reading raises inter-observer agreement:** R014, R015, R024 and R030 (HER2 0 vs 1+ agreement 69.8% → 87.4%).
- **HER2-low reproducibility among pathologists:** R006–R012 and R092 (HER2-low κ 0.323).
- **HER2 patch or tile classifiers:** R035–R041 (R041: DenseNet-121 patch macro-AUC 0.910, at patch level only).

## 2. Questions with limited attention

- PR-specific four-class nucleus detection. Only R021, R022 (the PR-IHC-40X dataset) and R023 cover PR; the rest of the Allred literature is ER-only.
- How the intensity rule changes the Allred total (most-frequent class vs average vs strongest). Most papers fix one rule; R017 and R020 use the most-frequent class, as v13 does.
- Linking annotation, inference, pathologist review and the report in one multi-tenant web platform. Most tools are toolkits or plug-ins (R067 TIAToolbox, R068 WSInfer/QuPath, R069 Slideflow), or LIS-integrated decision support (R071).
- Edge handling for nuclei at tile borders in IHC counting.

## 3. Common methods

- Nucleus detection or segmentation followed by intensity classification: CNN regression (R017), Cellpose with DAB thresholds (R021), Mask R-CNN (R023), YOLO (R014, R058), DeepLabV3+ point-label segmentation (R015, R089).
- Tumour-region restriction before counting: R013, R020, R023, R025, R030.
- Colour deconvolution with DAB thresholds as a classical baseline: R021, R025.

## 4. Common datasets and evaluation

- Mostly private single-centre cohorts of 37–300 WSIs. R022 (PR-IHC-40X) is the public exception, released with a patient-wise partition.
- Metrics:
  - Detection: P / R / mAP (R014 YOLOv8 mAP@0.5 0.944, mAP@0.5:0.95 0.790).
  - Slide level: exact Allred, ±1 and treatment-category agreement, κ / ICC.
  - HER2: QWK and accuracy.
- Patient- or WSI-level splits are standard in the stronger papers (R015, R022, R072).

## 5. Findings that support the manuscript's assumptions

- The most-frequent positive class is an accepted intensity rule (R017, R020).
- YOLO-family detectors reach high tile-level mAP on IHC nuclei (R014, R058), in line with v13's 0.970 / 0.987.
- Platform-integrated, explainable scoring helps pathologists (R024, R030, R071).

## 6. Findings that contradict or qualify the manuscript

- **Nucleus-level accuracy does not carry over to slide-level agreement.** R017 had detection P 93% / R 96% and intensity accuracy of 88–90%; R021 had a classification macro-F1 of 0.95. Even so, exact slide-level Allred agreement in R017–R021 is only 57–70%. v13's tile-level mAP of 0.970 / 0.987 should therefore not be read as near-perfect scoring.
- **Low-positive and ER-low cases are the failure mode:**
  - R017 over-scored all 0% ER cases.
  - R021 overcalled low-positivity slides.
  - R023 was only moderate in the Allred 3–5 group.
  - R025 overestimated when tumour was scarce.

  v13's worked example is ER-low (P = 2.13%), so this is directly relevant.
- **Reinhard normalisation** gave the lowest balanced accuracy in R062 (0.841 vs 0.931 without normalisation). R064 found that no normalisation restored cross-batch performance. v13 already says this in §5.5.
- **Partition leakage.** R020 itself acknowledges partial data overlap. R022 released a patient-wise split specifically to avoid leakage, which reinforces v13's limitation 1.

## 7. Novelty claims that need stronger evidence

- "Traceable Allred scoring". R017, R020 and R021 also report each calculation step. The distinct claim is the combination of a multi-tenant platform, the review loop and export for retraining, plus PR and HER2 coverage. It is not traceability alone.
- Contribution 2 (annotated dataset) is now an internal resource. Avoid wording that implies a public dataset, given R022.
- Speed: v13 gives per-tile GPU times (16.0 / 37.6 ms) but no per-WSI time, while R019 (11 min) and R020 (3.5 min) report per-WSI times. Add an end-to-end per-WSI time before comparing.

## 8. Methods, perspectives or baselines missing from the references

- A classical DAB colour-deconvolution baseline (QuPath positive-cell detection). Nothing in the corpus serves directly as a citable baseline for v13.
- Tumour-region segmentation before counting (R023, R025, R030 show how).
- Reporting guidelines: v13 already reports against CLAIM 2024 (R096) and STARD-AI (R098). TRIPOD+AI (R097) and DECIDE-AI (R099) are conditional and become relevant once the concordance study or a live evaluation is designed.
- Tile-overlap / de-duplication at tile borders (R091 uses overlapping tiles, but in H&E).

## 9. Gaps the paper can reasonably address

1. Effect of the intensity rule on ER-low results. v13 §4.3 already does this.
2. Separate PR detection (only R021–R023 in the corpus).
3. An end-to-end, multi-tenant platform with a pathologist review and retraining-export loop.
4. HER2 tile classification on an external dataset within the same platform (tile level only; no slide-level HER2 claim).

## 10. Manuscript claims that need more citations or evidence

| v13 location | Claim | Suggestion |
|---|---|---|
| §5.6 | The review loop (approve/discard, benign/malignant/none) improves curated data | R033 (pathologist–AI interaction; conditional) or R071 |
| §3.8 / §5.4 | Platform compared with existing tools | R071 (Keep, not yet cited) |
| §5.8 | Concordance-study design | R098 (cited) for reporting; R020 / R021 for endpoint definitions |
| §5.4 | YOLOv5m6u vs newer YOLO | R014 already cited ([33]); an Ultralytics software citation is still needed for the "u" models |
