# Author Verification and Finalization Notes

AI-Based Allred Scoring for Breast Cancer

The manuscript is complete as a formatted author-review draft. This document records the confirmed author decisions and the experimental and administrative information still needed for submission. No missing values, approvals, authorship details, or validation results have been invented.

Confirmed decisions and remaining checks

| Item | Evidence / status | Current manuscript treatment |

| --- | --- | --- |

| ER/PR model — resolved | The author confirmed YOLOv8 produced the reported mAP of 0.98. | YOLOv8 used throughout. Supersedes YOLOv5 wording in the earlier draft. |

| PR dataset — resolved | The author confirmed 5,902 → 23,608. | Confirmed counts used throughout; supersede 592 → 2,380 in the study-notes table. |

| ER/PR tiles — resolved | The author confirmed 512 × 512 pixels for YOLOv8 training. | 512 × 512 used throughout ER/PR methods. The 500 × 500 HER2 source patches are unchanged. |

| Intensity score — resolved | The author confirmed the strongest positive class as the final rule. | Strongest-positive rule used in methods, results and Figure 3. Modal-class images retained as historical variants. |

| mAP definition | 0.98 supplied without IoU range, class averaging, or separate ER/PR values. | Reported mAP kept without an invented threshold or per-marker result. |

| Data partitions | Image counts supplied; patient/slide split and augmentation order absent. | Counts reported as images only; no independent validation claim. |

| HER2 labels/results | Four classes and 94% accuracy; no confusion matrix or WSI aggregation. | Class IDs retained; no validated clinical HER2 status claimed. |

## Minimum experimental records needed

Final model configuration and checkpoint; per-marker slide and patient inventory; split lists; augmentation procedure; raw test predictions and labels; mAP settings; class-level metrics; pathologist reference Allred scores; score aggregation code; tumor-nucleus inclusion criteria; and any external validation results.

## Authorship and administrative details

The six supplied authors are included in the confirmed order: Shashi Tej Reddy Singa Reddy, Harinath Reddy, Surya Narayana, Vishnu Dath, Devikarubi Rajasekaran, Rajasekaran Subramanian. Capitalization has been standardized. Affiliations and corresponding-author details are intentionally left blank at the author’s request. Still required: contributions, acknowledgement names, funding, competing interests, and the ethics/consent determination. The reference paper’s affiliations, ethics wording, funding statements, DOI, publication status, and copyright have not been transferred.

## Scoring implementation

The final rule selects the strongest positive class, not the most frequent class. The main figure uses 14,553 weak, 22,239 moderate, 20,058 strong, and 47,071 negative detections: N = 103,921; positive = 56,850; P ≈ 54.7050%; PS = 4; IS = 3; total = 7. The older modal calculation would give 6 for these counts. Another historical screenshot shows a modal total of 3 from 2,246 weak, 485 moderate, 336 strong, and 141,024 negative detections; applying the final strongest-positive rule to those counts would instead give PS = 2, IS = 3, and total = 5. Historical images are preserved unchanged, not presented as final-rule results.

The confirmed intensity rule still requires review against the intended clinical assessment and pathologist reference scores. Specify handling of zero detections, staining heterogeneity, rare strong-class predictions, non-tumor nuclei, and percentage boundaries. A computed score should not be labeled a validated diagnosis without an appropriate reference comparison.

## Reference handling

The main manuscript uses numbered references from the supplied bibliography. DOI titles, authors, journal details, and dates were checked against Crossref; primary publisher and institutional pages were used for selected corrections. Preprints and conference abstracts remain explicitly identifiable. The complete resolved catalogue and four incomplete entries are retained in the supplement.

## Image handling

Main figures use only the author-supplied images, plus a newly drawn workflow schematic based on the supplied implementation. All 41 extracted image assets are retained in the supplement and originals remain in sources/extracted. Scientific tissue content and predicted boxes were not edited. Panel labels and proportional resizing were added; Figure 3 isolates the original calculation panel by cropping surrounding interface elements. The full screenshot remains in the supplement.

## Layout reference

Shaistha Aara’s coauthored DCS_PathIMS article informed the abstract-first opening, two-column body, placement of methods/results figures, numbered references, and closing declarations. None of its scientific results or images was used as evidence for this manuscript. Layout reference: https://doi.org/10.18103/mra.v13i4.6481

## Files and revision workflow

Edit the Word document directly, or revise tools/manuscript_content.py and regenerate both outputs with tools/build_documents.py. The paired PDF and Word files are generated from the same content model. The PDF is the visually checked print edition; Word pagination can vary with fonts and the editor. The Markdown copy provides an additional text-editing version.