RESEARCH ARTICLE  |  AUTHOR REVIEW MANUSCRIPT

# AI-Based Allred Scoring for Breast Cancer

An integrated platform for ER/PR quantification and HER2 classification in whole-slide images

Shashi Tej Reddy Singa Reddy, Harinath Reddy, Surya Narayana, Vishnu Dath, Devikarubi Rajasekaran, Rajasekaran Subramanian



## Study focus

ER and PR quantification
Prototype Allred scoring
HER2 tile classification

## Study material

75 breast cancer WSIs described in the study records.
40× digitization.
Hyderabad, India.

## Platform

Upload · Annotation
Detection · Scoring
Interactive reporting

## Version

Prepared 10 September 2026.
Final experimental details pending.

## Keywords

Allred score; breast cancer; immunohistochemistry; estrogen receptor; progesterone receptor; HER2; whole-slide imaging; YOLOv8; DenseNet.

## Abstract

Background. Manual assessment of estrogen receptor (ER) and progesterone receptor (PR) immunohistochemistry requires the evaluation of staining proportion and intensity over large tissue areas. A digital workflow that links cell detection to interpretable scores may support consistent review. This study presents an integrated platform for automated ER/PR quantification and Allred scoring, with an accompanying HER2 classification module.

Methods. The study material comprises 75 breast cancer whole-slide images obtained from Basavatarakam Indo-American Hospital, Hyderabad, and digitized at 40× using a Morphle scanner at Tapadia Diagnostic Center. The workflow comprises tiling, tissue filtering, Reinhard normalization, expert annotation, augmentation, model inference, and interactive reporting. YOLOv8 was trained on 512 × 512-pixel ER/PR tiles to assign nuclei to negative, weak, moderate, and strong classes. Class counts determine the proportion score, while the strongest positive class determines the prototype intensity score. DenseNet-121 classifies HER2 image tiles into four dataset categories.

Results. The reported development performance was ER/PR mean average precision of 0.98 after 800 epochs and approximately 16 hours of training, and HER2 classification accuracy of 94%. Each ER/PR dataset comprised 5,902 tiles before augmentation and 23,608 afterward. The implemented interface displays cell annotations, whole-slide overlays, and score calculations. Independent slide-level agreement was not reported. The mAP evaluation convention and patient-level partitioning remain unspecified.

Conclusion. The platform connects whole-slide handling, expert annotation, biomarker inference, and score reporting in a single workflow. The findings support technical feasibility. Clinical reliability requires validation of the scoring implementation, patient-separated evaluation, and comparison with pathologist reference scores.

## Introduction

Breast cancer assessment combines tissue morphology with biomarkers that provide information relevant to prognosis and treatment selection. In a systematic review of studies from 1995 to 2022, Rahman and colleagues examined breast cancer-specific survival across 1,386,663 cases from 30 countries, illustrating the importance of clinicopathological factors in understanding outcomes [1]. Immunohistochemical assessment of ER, PR, and HER2 supplies information that complements routine histological examination [2]. The present study addresses the practical task of quantifying these biomarkers in digitized breast cancer tissue.

ER and PR are evaluated through nuclear staining, whereas HER2 assessment concerns membrane staining. The location of the signal makes the computational tasks different: nuclear-marker analysis requires reliable identification and classification of relevant nuclei; HER2 analysis must preserve information about membrane expression and tissue context. The clinical significance of PR expression has also been examined in luminal breast cancer [3]. Histological grade remains a separate morphological measure and retains prognostic value in studies of neoadjuvant-treated disease [4]. Consequently, an automated biomarker score should not be presented as a complete substitute for histological grading.

Manual IHC evaluation can require review of many cells and multiple fields of a whole-slide image (WSI). Differences in region selection, staining interpretation, and the treatment of heterogeneous areas can affect reproducibility. Digital pathology makes high-resolution tissue images available for storage, transfer, annotation, and computational analysis [5, 6]. However, digitization alone does not establish a validated score. The transition from a model prediction to a report requires explicit class definitions, interpretable aggregation, and comparison with an appropriate reference assessment.

## Study objective

This work develops a web-based workflow for ER/PR detection and Allred scoring and incorporates a companion HER2 classifier. The contribution is the integration of WSI upload, tiled viewing, pathologist annotation, model inference, count aggregation, and visual reporting. The study addresses technical development and preliminary performance. Patient outcomes, prospective clinical effectiveness, and reductions in reporting time are not evaluated here.

## Related work

Reviews of deep learning in cancer diagnosis and breast pathology describe a broad range of applications, from image classification to biomarker quantification [7, 8, 9]. Within ER-IHC, Fauzi and colleagues investigated Allred scoring on WSIs, and Ahmad and colleagues evaluated DenseNet configurations for the classification of staining intensity [10, 11]. These studies are relevant because errors at the cell-classification stage can propagate into a slide-level score.

Cell detection and instance segmentation have been studied as alternative ways to obtain biomarker measurements [12, 13]. Trahearn and colleagues linked hormone-receptor scoring with co-registration in tumor regions [14]. Feng and colleagues addressed ER, PR, HER2, and Ki-67 through an automated image-analysis model [15]. Jha and colleagues described a modular system for automated IHC reporting [16]. The present work applies the same general need for quantitative analysis to an integrated annotation-and-reporting workflow using the authors’ breast IHC material.

Clinical workflow studies provide a distinct form of evidence. Shafi and colleagues examined automated ER image analysis within a digital workflow; Salama and colleagues assessed digital breast-biomarker interpretation across scanners [17, 18]. Jung and colleagues evaluated AI-assisted interpretation of ER, PR, and HER2 in a reader study of 201 cases [19]. Jeon and colleagues compared automated immunohistochemical assessment with a molecular assay [20]. Such evaluations test reporting agreement or clinical interpretation, whereas an object-detection mAP describes a different endpoint.

A separate literature attempts to infer receptor status directly from H&E morphology. Naik and colleagues examined hormonal-receptor prediction from H&E; Akbarnejad and colleagues developed a registered H&E/IHC dataset for receptor-status prediction [21, 22]. ACROBAT provides multi-stain breast WSIs for computational pathology [23]. These resources motivate further evaluation but do not constitute training or validation data for the current study unless explicitly stated.

Virtual staining and representation learning extend these directions. Jia and colleagues investigated H&E–IHC feature fusion, while VIMs introduced prompt-conditioned virtual multiplex staining [24, 25]. PathoDuet and BioX-CPath explore multi-stain representation learning and explainable analysis, respectively [26, 27]. The current platform instead measures the authors’ acquired IHC images. No virtual-staining or foundation-model experiments are claimed here.

## Methods

## 1. Study material and digitization

The study material comprises 75 breast cancer WSIs from Basavatarakam Indo-American Hospital, Hyderabad. IHC-stained slides were digitized at Tapadia Diagnostic Center using a Morphle scanner at 40× magnification. File sizes were approximately 8–12 GB per WSI. ER and PR formed the nuclear-biomarker analysis tasks, and HER2 formed the accompanying four-class image-classification task.

The supplied records do not provide the number of patients, per-marker WSI totals, collection dates, antibody clones, staining platform, scanner pixel spacing, or the allocation of slides to training and testing. These details are necessary for complete reproduction of the dataset and for identifying the independent unit of evaluation. The total of 75 WSIs must therefore not be interpreted as 75 independent patients or as 75 WSIs for each marker.

## 2. Tile preparation and augmentation

The ER/PR YOLOv8 model was trained using 512 × 512-pixel tiles. Preprocessing included tissue/background filtering and Reinhard color normalization [28]. The tile dimensions define the image unit used for ER/PR training; tile counts should not be interpreted as counts of independent slides or patients.

Horizontal flipping, vertical flipping, and right-angle rotation were used for augmentation. Each ER and PR dataset contains 5,902 original tiles and 23,608 images after augmentation, consistent with four images per original tile. The HER2 dataset contains 11,500 images before augmentation and 46,000 afterward. Table 1 summarizes these datasets without treating augmented copies as additional independent cases.

Table 1. Dataset and image-partition counts recorded in the supplied study material.

| Dataset | Before augmentation | After augmentation | Recorded training / test images | Classes |

| --- | --- | --- | --- | --- |

| ER | 5,902 | 23,608 | 20,066 / 3,542 | 4 |

| PR | 5,902 | 23,608 | 20,066 / 3,542 | 4 |

| HER2 | 11,500 | 46,000 | 40,000 / 6,000 | 4 |

The listed partitions are image counts, not documented patient- or slide-level splits. HER2 counts correspond to 10,000 training and 1,500 test images per class. Augmented images are not additional independent patients or slides.

## 3. Expert annotation

Three pathologists annotated the preprocessed tiles. ER/PR nuclei were assigned to four classes: negative, weak, moderate, and strong. The annotation platform exported tile images and corresponding JSON records containing bounding-box coordinates. These records were converted into YOLO-compatible text files. Figure 1 illustrates the resulting expert annotations and model predictions.

For a tile of width W and height H, a box defined by its corners was converted to a normalized center, width, and height. Each output row contained a numerical class identifier followed by x-center, y-center, width, and height. The numerical class mapping must be tied to the final model configuration; the class order must not be inferred from screenshot colors.

## 4. Reference assessment and partitioning

The annotation records do not specify independent double reading, a consensus procedure, adjudication rules, or interobserver agreement. They also do not establish that each annotated nucleus was an invasive tumor nucleus. Because the scoring denominator depends on this distinction, tumor-region selection and exclusion of benign or stromal nuclei require explicit documentation.

The recorded train/test image counts do not show whether source slides were separated before tiling and augmentation. Patient- or slide-level separation is needed to prevent related tissue regions and transformed copies from appearing in both partitions. Accordingly, the reported development results cannot yet establish performance on independent patients.

## Annotation and prediction examples

Paired expert annotations and model predictions illustrate the detection task in ER- and PR-stained tissue. The panels retain the original labels and overlays and show how localized nuclei are assigned staining-intensity classes. Quantitative scoring agreement requires evaluation across an independently defined set of slides.

![Figure 1. Expert annotation and model prediction examples. (A) ER-stained tissue. (B) PR-stained tissue. In each panel, the left image shows annotation and the right image shows model output with class labels and confidence values. These selected visual examples illustrate localization and intensity classification; their independent-test-set membership is not documented.](../figures/fig01_annotation_prediction.jpg)

## 5. Integrated platform and prediction pipeline

![Figure 2. Processing workflow reconstructed from the authors’ platform descriptions. Training annotations and inference outputs remain associated with their source tiles. HER2 is a companion classification branch; Allred scoring is applied to the ER/PR branch.](../figures/fig02_workflow.png)

## WSI upload and interactive viewing

The React-based dashboard accepts individual TIFF files or ZIP archives containing multiple slides. The frontend passes the selected file and topic information to a Flask upload service. The implementation notes describe a subsequent metadata request to a separate image service. Image name, topic, dimensions, and type support retrieval and organization in the viewing interface.

VIPS converts slide images to the Deep Zoom Image (DZI) format. OpenSeadragon displays the resulting image pyramid with zoom and pan controls. The workflow is consistent with the practical need to process gigapixel WSIs through smaller regions [29]. Images and annotations are retained in structured topic and image folders.

## Tile-wise inference and aggregation

The implementation notes describe inference over high-resolution DZI tiles, with a minimum compressed-file size of 15 KB used as a filter. Detections at a confidence threshold of approximately 0.5 are retained. Images are submitted in groups of 500 for processing; this is a dispatch-group size and is not a confirmed training batch size or GPU minibatch setting.

Class counts and detection coordinates are saved as JSON and CSV outputs. Annotated tiles are assembled into row-wise TIFF images, combined into a full-resolution image, and converted back into DZI for viewing. This reconstruction produces a visual report, while the stored coordinates and count summaries support further inspection.

## ER/PR detection model

YOLOv8 was used for ER/PR nucleus detection and staining-intensity classification, as confirmed by the authors. The implementation notes describe loading the detector through the Ultralytics interface. YOLO originates from a single-stage object-detection framework [30]; the cited foundational paper is not a specification of the YOLOv8 architecture. The present task uses bounding boxes and four intensity classes. Pixel-accurate nuclear segmentation is not demonstrated by the supplied labels.

The training summary reports 800 epochs, approximately 16 hours, and an ER/PR mAP of 0.98, which the authors attribute to YOLOv8. The final checkpoint, Ultralytics package version, model-size variant, optimizer, learning rate, hardware, seed, and validation protocol remain to be supplied. Consequently, the recorded development result is retained without inferring undocumented training settings.

## HER2 classification model

DenseNet-121 is specified for HER2 tile classification. Dense connectivity combines features from preceding layers, and transition layers reduce spatial resolution between dense blocks. The study draft reports fine-tuning on the KMIT_HER2 dataset and a four-class accuracy of 94%. Training duration, epoch count, optimizer, and class-level metrics are not available.

The image folders are labeled 0, 1, 2, and 3. These labels are retained as dataset classes. Their final mapping to clinical 0/1+/2+/3+ interpretation must be confirmed with the annotation protocol. No validated whole-slide HER2 aggregation rule or confirmatory in situ hybridization result is reported.

## 6. Allred score calculation and reporting

For an analyzed region or slide, let n0, n1, n2, and n3 be the retained counts of negative, weak, moderate, and strong detections. The detected positive-cell percentage is computed as below. Calling this a tumor-cell percentage additionally requires a validated tumor-cell denominator. Slides with no eligible detections require an explicit unscorable state.

N = n0 + n1 + n2 + n3;   P = 100 × (n1 + n2 + n3) / N

Table 2. Proportion score (PS) used in the documented scoring workflow.

| Positive detections, P (%) | PS |

| --- | --- |

| 0 | 0 |

| 0 < P < 1 | 1 |

| 1 ≤ P ≤ 10 | 2 |

| 10 < P ≤ 33 | 3 |

| 33 < P ≤ 66 | 4 |

| P > 66 | 5 |

The continuous intervals make explicit the intended boundaries of the source’s rounded percentage bins. Final implementation must be checked at each boundary. The CAP breast-biomarker template is the scoring reference supplied by the authors [31].

The final implementation uses the strongest positive class to assign IS: 3 if strong detections are present, otherwise 2 if moderate detections are present, otherwise 1 if weak detections are present. IS is 0 when no positive detections are present but N > 0. Allred-style reporting combines PS and IS. This prototype rule requires comparison with pathologist-assessed intensity; equivalence to a clinically validated intensity assessment has not been established.

Prototype combined score = PS + IS

![Figure 3. Author-supplied calculation panel for the final strongest-positive rule, cropped from the interface for legibility. Counts are 14,553 weak, 22,239 moderate, 20,058 strong, and 47,071 negative detections (N = 103,921). The 56,850 positive detections give P ≈ 54.71% and PS = 4. Strong detections are present, so IS = 3 and the prototype combined score is 7. This is an implementation example, not an independently verified diagnosis.](../figures/fig03_allred_reporting.jpg)

Earlier modal-class screenshots are retained in the supplement as historical interface variants, not as the final scoring rule. No agreement statistic for the final Allred score is supplied.

## Results

The development evaluation is summarized in Table 3. ER/PR detection and HER2 classification produced the reported metrics, and the platform rendered predictions alongside tissue images and converted detections into structured counts. The accompanying visual examples demonstrate the implemented workflow. A systematic error analysis and independent score-level validation are not available.

Table 3. Development results recorded in the supplied manuscript.

| Task | Model / method | Reported metric | Training record |

| --- | --- | --- | --- |

| ER/PR detection | YOLOv8 | mAP = 0.98 | 800 epochs; ≈16 h |

| HER2 tile classification | DenseNet-121 | Accuracy = 94% | Fine-tuning; details not supplied |

| ER/PR score reporting | Count aggregation + PS/IS | No score-agreement metric supplied | Interface examples available |

The reported mAP is not identified as mAP@0.5 or mAP@0.5:0.95, and separate ER and PR results are not provided. Accuracy and mAP are different metrics; these values do not support a direct numerical comparison.

## ER/PR detection and WSI visualization

Figure 4 shows the ER and PR viewing interfaces with detection overlays. The original material also contains tile galleries, enlarged local fields, and interactive scoring panels. These views connect spatial evidence with the aggregate output, allowing the user to revisit the tissue associated with a prediction.

![Figure 4. Whole-slide prediction interfaces from the authors’ study notes. (A) ER. (B) PR. Original class colors and predicted boxes are retained. The displayed panels demonstrate implementation of spatial overlays but do not establish sensitivity, specificity, or pathologist agreement.](../figures/fig04_wsi_predictions.jpg)

The example in Figure 3 demonstrates an internally traceable count-to-score calculation under the strongest-positive rule. No raw slide-level result table is available to estimate exact-score agreement, weighted kappa, positive/negative agreement, or performance near a decision boundary. Therefore, the recorded mAP of 0.98 is reported only as a detector-development result.

## HER2 classification and visual output

The HER2 training record contains 10,000 training images and 1,500 test images for each of four classes, totaling 40,000 training and 6,000 test images. The reported overall classification accuracy is 94%. The class sample images in Figure 5 and prediction overlays in Figure 6 are reproduced from the supplied study material.

![Figure 5. HER2 dataset examples labeled in the authors’ material. (A–D) Test examples for classes 0–3. (E–H) Training examples for classes 0–3. Labels are transcribed from the source; no independent reclassification or inference of diagnostic status has been performed. Original patches are 500 × 500 pixels.](../figures/fig05_her2_samples.jpg)

The overlay marks tile-level category predictions in their tissue context. Because the source does not supply a slide-level aggregation rule, these tile outputs are not reported as validated final HER2 status. An overall accuracy also does not reveal which classes are confused or whether performance is consistent between slides.

![Figure 6. Two author-supplied HER2 overlay fields. Colored tile boundaries show the source classifier output. The original visualization convention is retained. The study records contain no class-wise confusion matrix or independent slide-level HER2 concordance analysis.](../figures/fig06_her2_overlay.jpg)

## Discussion

## Integration and interpretability

The central contribution is a connected digital workflow: tissue images are uploaded and tiled; pathologists create spatial annotations; models generate detections or tile classes; and the platform returns counts, scores, and overlays for review. The contribution is practical because it makes intermediate results visible. A final score can be inspected in relation to the corresponding nuclei, class counts, and tissue region rather than being displayed without supporting evidence.

This approach complements earlier work on ER-IHC Allred scoring, intensity classification, and instance segmentation [10, 11, 13]. The present detector uses bounding-box annotations and a four-class output, whereas other systems may segment nuclei or combine tissue and cell models. These differences affect both annotation burden and the types of errors that propagate into the final percentage. They also prevent a simple ranking of models from headline metrics.

The recorded results support continued development, but the 0.98 mAP and 94% HER2 accuracy measure different tasks. Neither establishes the reliability of the Allred score. A reader study such as Jung and colleagues’ work evaluates a separate endpoint, and digital clinical-workflow validation such as that of Shafi and colleagues cannot be inferred from visual similarity alone [19, 17]. Conference abstracts on automated nuclear-marker scoring and receptor prediction provide additional context but should be distinguished from full validation reports [32, 33, 34].

## Sources of measurement error

The selection of the counting denominator is especially important. Detection of non-neoplastic nuclei may change the estimated positive fraction even when staining intensity is classified correctly. Missed nuclei, overlapping boxes, and repeated detections along tile boundaries may similarly affect counts. The supplied notes do not describe a tumor-cell eligibility model, boundary deduplication, or a slide-level adjudication process.

Compressed-file size is a practical filtering heuristic but does not directly measure tissue content. A fixed 15 KB rule depends on image compression and texture, and could remove informative sparse regions. Reinhard normalization can reduce color differences, but its effect on IHC intensity classes requires assessment rather than assumption. Work on staining quality assurance and scanner validation illustrates why image-quality control matters to quantitative analysis [35, 18].

## Validation and reproducibility limits

The principal limitations concern incomplete experimental records. The current material lacks patient-level splits, the number of slides per marker, a final checkpoint identifier, class-wise performance, confidence intervals, and raw predictions. It does not establish the order of dataset splitting relative to augmentation. These omissions prevent estimation of generalization to independent patients and reproducibility of the reported training values.

The strongest-positive intensity rule is an additional source of uncertainty. By construction, a retained strong detection determines IS even when weaker classes are more numerous; a false strong-class prediction could therefore change the score. The effect of rare detections, confidence thresholds, and staining heterogeneity requires measurement against pathologist reference scores. The older modal-class interface is not the final implementation.

For HER2, confirmation is needed that the dataset labels correspond to the intended clinical interpretation and that membrane-related criteria were reflected in labeling. Cases with equivocal or heterogeneous staining require appropriate reference assessment. The available image-level accuracy does not establish performance for those cases or replace the complete biomarker-testing workflow described in the authors’ CAP reference [31].

## Relationship to broader research

The supplied literature includes H&E-based subtype and survival analysis [36, 37, 38] and computational pathology in triple-negative breast cancer [39]. These studies motivate future extensions but are not experiments performed in this project. Similarly, caption-assisted annotation, virtual staining, and multi-stain representation learning remain potential research directions [40, 24, 25, 26, 27].

Guidance for multiplex IHC/IF emphasizes documentation, image analysis, and data sharing [41]. Although the current study is not a multiplex-staining investigation, a similarly explicit record of slide provenance, annotation definitions, model versions, and output variables would improve the ability to audit and reproduce this platform. The complete original image set is retained in the accompanying supplement to preserve the available visual record.

## Conclusion

This study presents an integrated digital pathology platform for ER/PR cell detection, prototype Allred scoring, and companion HER2 tile classification. The platform combines WSI handling, expert annotation, tiled inference, structured count aggregation, and interactive visualization. The supplied development record reports an ER/PR mAP of 0.98 and HER2 classification accuracy of 94%, supported by qualitative examples of the implemented workflow.

The findings demonstrate technical feasibility within the recorded study material. They do not yet establish independent slide-level scoring accuracy, clinical benefit, or improved patient outcomes. Complete documentation of preprocessing and evaluation settings, validation of the strongest-positive intensity rule, and comparison with pathologist reference scores are needed to determine the reliability of the complete reporting pipeline.

## Future directions

The immediate priority is a reproducible evaluation with patients or slides separated before tiling and augmentation. This evaluation should retain the original slide identifier for every tile, report the number of independent cases in each partition, and include an untouched external or otherwise independent test set.

ER/PR evaluation should report per-class detection results together with percentage-positive agreement and exact and weighted agreement for the final score. Borderline and heterogeneous cases need deliberate representation. The effects of tissue filtering, color normalization, threshold selection, non-tumor nuclei, and tile-edge duplication should be measured separately.

HER2 evaluation should establish the class-label definition and compare tile-level and slide-level results with an appropriate pathology reference. A confusion matrix, class-wise precision and recall, and uncertainty estimates would clarify the meaning of the recorded overall accuracy. Evaluation across scanners and staining batches would address robustness.

Further platform development may incorporate annotation adjudication, explicit quality-control flags, and versioned reports. Multi-stain alignment and representation-learning methods in the supplied references offer possible extensions once the present IHC scoring workflow has been validated.

## Acknowledgements

The study records identify Basavatarakam Indo-American Hospital, Hyderabad, as the source of tissue material and Tapadia Diagnostic Center as the scanning site. Three pathologists contributed annotations. Individual names, roles, and acknowledgement wording require confirmation by the authors.

## Author contributions

[To be completed by the authors: conceptualization; data curation; clinical annotation; software; model development; validation; manuscript preparation; supervision.]

## Ethics and consent

[To be completed by the authors: institutional review approval or waiver, approval identifier, consent or consent-waiver determination, and handling of patient information.] These details are not present in the supplied research documents.

## Funding

[Funding sources and grant identifiers to be confirmed by the authors.]

## Competing interests

[Competing-interest declaration to be supplied by each author.]

## Data and code availability

The supplied resources contain manuscript text, dataset summaries, implementation descriptions, and selected images. They do not include a public dataset release, training code repository, or downloadable model checkpoint. The final availability statement should specify any access conditions and the location of releasable code or derived annotations.

## Supplementary material

The accompanying supplementary document preserves all 41 extracted image assets, identifies their source documents, and contains a catalogue of the supplied bibliography. It includes alternate interface versions and additional tile examples that are not used as independent validation evidence.

## Manuscript status

Prepared from the authors’ supplied material for author review. Bracketed administrative fields and the experimental reporting gaps listed in the separate author-verification document require resolution before submission.

## References

1. Abdul Rahman H, Zaim SNN, Suhaimei US, Jamain AA. Prognostic Factors Associated with Breast Cancer-Specific Survival from 1995 to 2022: A Systematic Review and Meta-Analysis of 1,386,663 Cases from 30 Countries. Diseases. 2024;12(6):111.
https://doi.org/10.3390/diseases12060111

2. Sun H, Ding Q, Sahin AA. Immunohistochemistry in the Diagnosis and Classification of Breast Tumors. Archives of Pathology & Laboratory Medicine. 2023;147(10):1119-1132.
https://doi.org/10.5858/arpa.2022-0464-RA

3. Lehrer S, Rheinstein PH. Increased survival of women with luminal breast cancer and progesterone receptor immunohistochemical expression of greater than 10%. Cancer. 2023;129(13):2103-2104.
https://doi.org/10.1002/cncr.34828

4. Steen S, Boissin C, Rantalainen M, Acs B, Hartman J. Histological Grade Has Clinical Validity in Neoadjuvant-Treated Breast Cancer: A Multicenter Study. Modern Pathology. 2025;38(11):100850.
https://doi.org/10.1016/j.modpat.2025.100850

5. Zadvornyi T. Digital Pathology as an Innovative Tool for Improving Cancer Diagnosis and Treatment. Experimental Oncology. 2025;46(4):289-294.
https://doi.org/10.15407/exp-oncology.2024.04.289

6. Rakha EA, Vougas K, Tan PH. Digital Technology in Diagnostic Breast Pathology and Immunohistochemistry. Pathobiology. 2021;89(5):334-342.
https://doi.org/10.1159/000521149

7. Munir K, Elahi H, Ayub A, Frezza F, Rizzi A. Cancer Diagnosis Using Deep Learning: A Bibliographic Review. Cancers. 2019;11(9):1235.
https://doi.org/10.3390/cancers11091235

8. Uchikov P, Khalid U, Dedaj-Salad GH, Ghale D, Rajadurai H, Kraeva M, et al. Artificial Intelligence in Breast Cancer Diagnosis and Treatment: Advances in Imaging, Pathology, and Personalized Care. Life. 2024;14(11):1451.
https://doi.org/10.3390/life14111451

9. Datwani S, Khan H, Niazi MKK, Parwani AV, Li Z. Artificial intelligence in breast pathology: Overview and recent updates. Human Pathology. 2025;162:105819.
https://doi.org/10.1016/j.humpath.2025.105819

10. Ahmad Fauzi MF, Wan Ahmad WSHM, Jamaluddin MF, Lee JTH, Khor SY, Looi LM, et al. Allred Scoring of ER-IHC Stained Whole-Slide Images for Hormone Receptor Status in Breast Carcinoma. Diagnostics. 2022;12(12):3093.
https://doi.org/10.3390/diagnostics12123093

11. Ahmad WSHMW, Ahmad Fauzi MF, Hasan MJ, Rehman ZU, Lee JTH, Khor SY, et al. Multi-Configuration Analysis of DenseNet Architecture for Whole Slide Image Scoring of ER-IHC. IEEE Access. 2023;11:79911-79928.
https://doi.org/10.1109/ACCESS.2023.3296848

12. Jamaluddin MF, Fauzi MFA, Abas FS, Lee JTH, Khor SY, Teoh KH, et al. Cells Detection and Segmentation in ER-IHC Stained Breast Histopathology Images. 2020 IEEE REGION 10 CONFERENCE (TENCON). 2020:73-76.
https://doi.org/10.1109/TENCON50793.2020.9293726

13. Priego-Torres BM, Lobato-Delgado B, Atienza-Cuevas L, Sanchez-Morillo D. Deep learning-based instance segmentation for the precise automated quantification of digital breast cancer immunohistochemistry images. Expert Systems with Applications. 2022;193:116471.
https://doi.org/10.1016/j.eswa.2021.116471

14. Trahearn N, Tsang YW, Cree IA, Snead D, Epstein D, Rajpoot N. Simultaneous automatic scoring and co‐registration of hormone receptors in tumor areas in whole slide images of breast cancer tissue slides. Cytometry Part A. 2016;91(6):585-594.
https://doi.org/10.1002/cyto.a.23035

15. Feng M, Chen J, Xiang X, Deng Y, Zhou Y, Zhang Z, et al. An Advanced Automated Image Analysis Model for Scoring of ER, PR, HER-2 and Ki-67 in Breast Carcinoma. IEEE Access. 2021;9:108441-108451.
https://doi.org/10.1109/ACCESS.2020.3011294

16. Jha SK, Mishra P, Mathur S, Singh G, Kumar R, Aatre K, Rengarajan S. Development and validation of fully automatic deep learning-based algorithms for immunohistochemistry reporting of invasive breast ductal carcinoma. arXiv. 2024;2406.10893. Preprint.
https://arxiv.org/abs/2406.10893

17. Shafi S, Kellough DA, Lujan G, Satturwar S, Parwani AV, Li Z. Integrating and validating automated digital imaging analysis of estrogen receptor immunohistochemistry in a fully digital workflow for clinical use. Journal of Pathology Informatics. 2022;13:100122.
https://doi.org/10.1016/j.jpi.2022.100122

18. Salama AM, Hanna MG, Giri D, Kezlarian B, Jean MH, Lin O, et al. Digital validation of breast biomarkers (ER, PR, AR, and HER2) in cytology specimens using three different scanners. Modern Pathology. 2022;35(1):52-59.
https://doi.org/10.1038/s41379-021-00908-5

19. Jung M, Song SG, Cho SI, Shin S, Lee T, Jung W, et al. Augmented interpretation of HER2, ER, and PR in breast cancer by artificial intelligence analyzer: enhancing interobserver agreement through a reader study of 201 cases. Breast Cancer Research. 2024;26(1):31.
https://doi.org/10.1186/s13058-024-01784-y

20. Jeon T, Kim A, Kim C. Automated immunohistochemical assessment ability to evaluate estrogen and progesterone receptor status compared with quantitative reverse transcription-polymerase chain reaction in breast carcinoma patients. Journal of Pathology and Translational Medicine. 2021;55(1):33-42.
https://doi.org/10.4132/jptm.2020.09.29

21. Naik N, Madani A, Esteva A, Keskar NS, Press MF, Ruderman D, et al. Deep learning-enabled breast cancer hormonal receptor status determination from base-level H&E stains. Nature Communications. 2020;11(1):5727.
https://doi.org/10.1038/s41467-020-19334-3

## References

22. Akbarnejad A, Ray N, Barnes PJ, Bigras G. Predicting Ki67, ER, PR, and HER2 statuses from H&E-stained breast cancer images. arXiv. 2023;2308.01982. Preprint.
https://arxiv.org/abs/2308.01982

23. Weitz P, Valkonen M, Solorzano L, et al. ACROBAT—a multi-stain breast cancer histological whole-slide-image data set from routine diagnostics for computational pathology. arXiv. 2022;2211.13621. Preprint version supplied by the authors.
https://arxiv.org/abs/2211.13621

24. Jia Y, Yu X, Ji Z, Lai S, Yue Y. Adaptive H&E-IHC information fusion staining framework based on feature extra. arXiv. 2025;2502.20156. Preprint; title as registered.
https://arxiv.org/abs/2502.20156

25. Dubey S, Chong Y, Knudsen B, Elhabian SY. VIMs: Virtual Immunohistochemistry Multiplex staining via Text-to-Stain Diffusion Trained on Uniplex Stains. arXiv. 2024;2407.19113.
https://arxiv.org/abs/2407.19113

26. Hua S, Yan F, Shen T, Ma L, Zhang X. PathoDuet: Foundation models for pathological slide analysis of H&E and IHC stains. Medical Image Analysis. 2024;97:103289.
https://doi.org/10.1016/j.media.2024.103289

27. Gallagher-Syed A, Senior H, Alwazzan O, et al. BioX-CPath: Biologically-driven explainable diagnostics for multistain IHC computational pathology. arXiv. 2025;2503.20880. Preprint.
https://arxiv.org/abs/2503.20880

28. Reinhard E, Adhikhmin M, Gooch B, Shirley P. Color transfer between images. IEEE Computer Graphics and Applications. 2001;21(4):34-41.
https://doi.org/10.1109/38.946629

29. Dimitriou N, Arandjelović O, Caie PD. Deep Learning for Whole Slide Image Analysis: An Overview. Frontiers in Medicine. 2019;6:264.
https://doi.org/10.3389/fmed.2019.00264

30. Redmon J, Divvala S, Girshick R, Farhadi A. You Only Look Once: Unified, real-time object detection. Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition. 2016:779–788.
https://openaccess.thecvf.com/content_cvpr_2016/html/Redmon_You_Only_Look_CVPR_2016_paper.html

31. College of American Pathologists. Template for Reporting Results of Biomarker Testing of Specimens from Patients with Carcinoma of the Breast. Version 1.5.0.1. Version cited in the study records.
https://documents.cap.org/documents/Breast.Bmk_1.5.0.1.REL_CAPCP.pdf

32. Kapadia M, Khojasteh M, Kouzova M, Jones C, Xu XM, Olson MT, et al. Abstract P1-02-17: Artificial intelligence-based whole slide scoring of nuclear breast cancer IHC markers Ki67, ER, and PR matches performance of manual clinical scoring. Cancer Research. 2022;82(4_Supplement):P1-02-17-P1-02-17.
https://doi.org/10.1158/1538-7445.sabcs21-p1-02-17

33. Lee G, Kim C, Kwak TY, Kim SW, Chang H. Abstract 5404: Predicting protein receptor status from H&E-stained images in breast cancer. Cancer Research. 2023;83(7_Supplement):5404-5404.
https://doi.org/10.1158/1538-7445.am2023-5404

34. Srinivas AA, Jaroensri R, Wulczyn E, Wren JH, Thompson EE, Olson N, et al. Abstract 5357: Estrogen receptor gene expression prediction from H&E-stained whole slide images. Cancer Research. 2023;83(7_Supplement):5357-5357.
https://doi.org/10.1158/1538-7445.am2023-5357

35. Baba O. Qualitopix: Artificial intelligence-based quantitative quality assurance of immunohistochemistry staining-The Henry Ford Health experience. American Journal of Clinical Pathology. 2023;160(Supplement_1):S101-S102.
https://doi.org/10.1093/ajcp/aqad150.223

36. Tafavvoghi M, Sildnes A, Rakaee M, Shvetsov N, Bongo LA, Busund LTR, Møllersen K. Deep learning-based classification of breast cancer molecular subtypes from H&E whole-slide images. arXiv. 2024;2409.09053. Preprint version supplied by the authors.
https://arxiv.org/abs/2409.09053

37. Wetstein SC, de Jong VMT, Stathonikos N, Opdam M, Dackus GMHE, Pluim JPW, et al. Deep learning-based breast cancer grading and survival analysis on whole-slide histopathology images. Scientific Reports. 2022;12(1):15102.
https://doi.org/10.1038/s41598-022-19112-9

38. Liu H, Kurc T. Deep learning for survival analysis in breast cancer with whole slide image data. Bioinformatics. 2022;38(14):3629-3637.
https://doi.org/10.1093/bioinformatics/btac381

39. Corredor G, Bharadwaj S, Pathak T, Viswanathan VS, Toro P, Madabhushi A. A Review of AI-Based Radiomics and Computational Pathology Approaches in Triple-Negative Breast Cancer: Current Applications and Perspectives. Clinical Breast Cancer. 2023;23(8):800-812.
https://doi.org/10.1016/j.clbc.2023.06.004

40. Qiu J, Aubreville M, Wilm F, Öttl M, Utz J, Schlereth M, Breininger K. Leveraging image captions for selective whole slide image annotation. arXiv. 2024;2407.06363. Preprint.
https://arxiv.org/abs/2407.06363

41. Taube JM, Sunshine JC, Angelo M, Akturk G, Eminizer M, Engle LL, et al. Society for Immunotherapy of Cancer: updates and best practices for multiplex immunohistochemistry (IHC) and immunofluorescence (IF) image analysis and data sharing. Journal for ImmunoTherapy of Cancer. 2025;13(1):e008875.
https://doi.org/10.1136/jitc-2024-008875