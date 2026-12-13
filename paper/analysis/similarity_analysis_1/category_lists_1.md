# Category lists — similarity analysis 1

Comparison target: Final/DCS_PathIMS_IHC_13.docx (v13, 2026-12-13). Lists A–E are exclusive score ranges and together cover all 99 scored papers. Lists F–H are cross-cutting views.

## List A — Near-complete overlap (0.80–1.00)

No papers in this range. No paper scored exactly 1.00.

## List B — High overlap (0.70–0.79)

1. **R021** — AI-Driven Breast Cancer Nuclei Segmentation, Classification, and Scoring in PR-IHC Images — **0.70**. Overlap: Same problem (manual ER/PR Allred variability), same four intensity classes, nucleus-level counts mapped transparently to PS+IS with a worked example, and an interpretability/audit argument close to the target's traceable report. Differences: Uses segmentation + threshold rules on ROIs rather than YOLO box detection on tiled WSIs; PR-focused with no web platform, no HER2 and no intensity-rule sensitivity analysis or ER-low flag. Value of the differences: Closest methodological peer: provides slide-level Allred agreement against pathologists (which the target lacks) and a low-positive overcalling failure mode relevant to ER-low reporting. Decision: **Keep**.

## List C — Moderate-to-high overlap (0.60–0.69)

1. **R017** — Allred Scoring of ER-IHC Stained Whole-Slide Images for Hormone Receptor Status in Breast Carcinoma — **0.64**. Overlap: Same task and scoring logic: four-class nucleus classification on ER WSIs, Allred = proportion score + most-frequent-positive-class intensity, with web-based pathologist annotation. Differences: Uses a multi-stage CNN plus colour-rule pipeline rather than a YOLO detector, covers ER only (no PR/HER2), annotates nucleus centres rather than boxes, and has slide-level Allred ground truth that the manuscript lacks. What it adds: The first full ER Allred WSI pipeline; its near-zero-ER failure mode directly motivates the manuscript's intensity-rule and ER-low analysis. Decision: **Keep**.
2. **R020** — Automated whole slide Allred score estimation for estrogen receptor assessment in breast cancer — **0.63**. Overlap: Same Allred rule as the manuscript (standard PS bins plus IS from the most frequent positive class) from four-class nucleus predictions on 512x512 ER patches; also a single-centre internal evaluation with acknowledged leakage risk. Differences: Segmentation-based (MOSAIC) rather than YOLO detection; restricted to pathologist tumour regions; ER only; reports slide-level Allred agreement against pathologists; no platform or HER2. What it adds: The most recent state of the art in automated Allred, with a multi-method benchmark on a shared cohort and a tumour-region restriction that addresses the non-tumour-denominator problem the manuscript reports. Decision: **Keep**.
3. **R023** — Leveraging Artificial Intelligence (AI) Based Algorithm for Accurate Estrogen Receptor (ER) and Progesterone Receptor (PR) Analysis in Breast Cancer Diagnostics: Potential to be a Crucial Aid in Routine Workflow — **0.63**. Overlap: Indian WSI-based ER/PR Allred scoring with four-class nucleus detection, a Morphle (Morpholens) 40× scanner and a cloud platform, closely matching the target's setting and its ER-low concern. Differences: Validates a pre-trained proprietary algorithm at slide level against pathologists; no development metrics, annotation tooling, HER2 or intensity-rule analysis. What it adds: Gives real slide-level concordance numbers and documented error sources in low-positive cases that directly motivate the target's ER-low flag and its non-tumour-denominator limitation. Decision: **Keep**.

## List D — Moderate overlap (0.50–0.59)

1. **R018** — Multi-Configuration Analysis of DenseNet Architecture for Whole Slide Image Scoring of ER-IHC — **0.57**. Overlap: Automated four-class ER nucleus classification leading to Allred on WSIs; DenseNet is also the manuscript's HER2 backbone. Differences: Classifies pre-segmented nuclei rather than detecting with YOLO; ER only; reports slide-level Allred concordance, which the manuscript does not. What it adds: Shows how hard exact Allred agreement is (56.8%) even when treatment agreement is high, a useful benchmark for the manuscript's intensity-rule sensitivity point. Decision: **Keep**.
2. **R022** — PR-IHC-40X: Progesterone Receptor Immunohistochemistry Dataset for Breast Cancer Diagnosis — **0.57**. Overlap: Four-class (negative/weak/moderate/strong) pathologist-validated nucleus labels for Allred scoring on 40× IHC WSIs, built with a collaborative annotation platform, mirroring the target's annotated dataset contribution. Differences: Public PR dataset with segmentation masks and a patient-wise split, whereas the target's ER/PR box labels are proprietary and split at tile level with leakage. What it adds: A public four-class PR nucleus dataset with leakage-free split that the target can cite as an external resource and as a contrast to its own tile-level split. Decision: **Keep**.
3. **R014** — Histopathologic Differential Diagnosis and Estrogen Receptor/Progesterone Receptor Immunohistochemical Evaluation of Breast Carcinoma Using a Deep Learning–Based Artificial Intelligence Architecture — **0.56**. Overlap: YOLO-family detectors on ER/PR IHC WSIs evaluated with mAP@0.5 and mAP@0.5:0.95, feeding intensity and proportion scoring, the same design as the manuscript's ER/PR module. Differences: Detection targets include IDC/DCIS regions and it adds a ring study; it is unclear from the abstract whether an Allred total, an intensity-rule analysis or a platform is involved. What it adds: A direct YOLO-version benchmark on ER/PR WSIs with comparable mAP values, plus reader-study evidence that AI assistance improves concordance. Decision: **Keep**.
4. **R019** — New Automatic Allred Scoring for Breast Cancer Nuclei Detection and Scoring from ER-IHC Stained Images — **0.54**. Overlap: Automated Allred scoring from four-class ER nucleus predictions on WSIs, trained from nucleus-level labels without segmentation masks. Differences: Encoder-decoder segmentation and classification rather than YOLO detection; ER only; slide-level Allred evaluation; no platform. What it adds: Shows weak supervision (class labels only) and a large speed-up, but its results are already reported as a baseline in R020. Decision: **Keep**.

## List E — Low overlap (0.00–0.49): all 91 papers

Being in this list does not make a paper unimportant: most guideline, clinical-context and platform references are here by design.

1. **R015** — Augmented interpretation of HER2, ER, and PR in breast cancer by artificial intelligence analyzer: enhancing interobserver agreement through a reader study of 201 cases
   - Similarity: **0.48**
   - Why overlap is limited: Commercial segmentation-based cell model with tissue segmentation (tumour-only denominator), a WSI-level split, external testing and a reader study; no Allred total and no HER2 tile classification.
   - Relevance: 0.85 · Unique value: 0.70 — External reader-study evidence that AI assistance most improves low-positive (ER-low, PR-low, HER2 1+) calls, and a leakage-free WSI-level split design.
   - Recommendation: **Keep** — Currently cited (ref 35); it is the strongest evidence that AI assistance helps exactly the categories the manuscript targets, and a benchmark for the validation the manuscript has not yet done.
2. **R089** — A universal immunohistochemistry analyzer for generalizing AI-driven assessment of immunohistochemistry across immunostains and cancer types
   - Similarity: **0.47**
   - Why overlap is limited: Binary positivity only (no weak/moderate/strong intensity classes, no Allred), membrane/PD-L1 focus, segmentation-based detector, much larger multi-centre data and WSI-level pathologist validation; no annotation/review platform.
   - Relevance: 0.70 · Unique value: 0.60 — Shows that multi-stain, multi-cohort training generalises cell-level IHC quantification to unseen stains and validates at slide level against three pathologists.
   - Recommendation: **Keep** — Being added in v13; it is the closest methodological comparator in this batch (cell-level IHC positivity counting on WSIs) and benchmarks what slide-level validation should look like.
3. **R025** — Fully Automated Stain Quantification Framework for IHC Whole Slide Images in Breast Cancer
   - Similarity: **0.46**
   - Why overlap is limited: H-score on MHC-I/CD73 (membranous markers) rather than ER/PR Allred; segmentation and pixel thresholds rather than nucleus detection; no annotation/review platform.
   - Relevance: 0.70 · Unique value: 0.60 — Explicit tumour–stroma compartment step and WSI aggregation formula address the target's non-tumour denominator limitation; open-source code allows comparison.
   - Recommendation: **Keep** — Currently cited (ref 34); methodological comparator for WSI-level IHC quantification and for tumour-region restriction.
4. **R013** — Integrating and validating automated digital imaging analysis of estrogen receptor immunohistochemistry in a fully digital workflow for clinical use
   - Similarity: **0.44**
   - Why overlap is limited: Uses a closed commercial algorithm with built-in tumour detection and no model training, no Allred total, no PR/HER2 and no annotation/retraining loop.
   - Relevance: 0.80 · Unique value: 0.65 — Clinical-workflow integration evidence plus a catalogue of DIA failure modes (DCIS, benign glands, weak staining), which mirror the manuscript's non-tumour-denominator limitation.
   - Recommendation: **Keep** — Currently cited (ref 22); it is the key precedent for workflow-integrated ER DIA and supports the manuscript's limitation discussion.
5. **R041** — Deep learning based automated HER2 score prediction using immunohistochemistry histopathological images: a dual-center study
   - Similarity: **0.42**
   - Why overlap is limited: No ER/PR, no Allred, no nucleus detection or platform; three classes (no HER2 0) and slide labels propagated to patches rather than tile-level labels.
   - Relevance: 0.75 · Unique value: 0.60 — Head-to-head benchmark of six backbones incl. DenseNet-121 with patient-level splitting, a direct contrast to the target's tile-level split leakage.
   - Recommendation: **Keep** — Currently cited (v12 ref 41) and the closest HER2 tile-classification comparator; supports the DenseNet choice and the leakage/patch-level limitation discussion.
6. **R016** — DCS_PathIMS: AI-powered Digital Pathology Diagnostics Platform for Breast Cancer Histology Imaging Biomarker Discovery for Precision Oncology
   - Similarity: **0.41**
   - Why overlap is limited: Covers H&E histological grading (mitosis, nuclear pleomorphism), not IHC ER/PR Allred or HER2 scoring, and gives no audit or report trail.
   - Relevance: 0.85 · Unique value: 0.70 — The authors' own predecessor describing the platform base that the IHC module extends; essential for showing what is new in this manuscript.
   - Recommendation: **Keep** — Currently cited (ref 54); the manuscript must cite it to credit the platform origin and clearly separate the new IHC scoring contributions from prior work.
7. **R026** — Deep learning for automated scoring of immunohistochemically stained tumour tissue sections – Validation across tumour types based on patient outcomes
   - Similarity: **0.40**
   - Why overlap is limited: Binary positive/negative rather than four intensity classes, multi-cancer and outcome-driven, no Allred computation or platform.
   - Relevance: 0.65 · Unique value: 0.55 — Shows detector-based IHC scores carry the same prognostic value as manual scores, a validation route the target does not attempt.
   - Recommendation: **Keep** — Currently cited (ref 33); supports use of cell detectors (Mask R-CNN/YOLOv5) for IHC scoring and outcome-level validity.
8. **R036** — Transformer-Based HER2 Scoring in Breast Cancer: Comparative Performance of a Foundation and a Lightweight Model
   - Similarity: **0.39**
   - Why overlap is limited: Transformers/foundation model and WSI aggregation; no ER/PR, no annotation platform.
   - Relevance: 0.70 · Unique value: 0.55 — Reports patch-label intra/inter-observer consistency, giving a ceiling for tile-level HER2 accuracy that the target can cite.
   - Recommendation: **Keep** — Currently cited (ref 40); benchmark for patch-level HER2 accuracy, label noise and efficiency trade-offs.
9. **R046** — Using Whole Slide Gray Value Map to Predict HER2 Expression and FISH Status in Breast Cancer
   - Similarity: **0.38**
   - Why overlap is limited: Slide-level HER2/FISH prediction from handcrafted gray-value maps; no ER/PR, nucleus detection, Allred or platform.
   - Relevance: 0.65 · Unique value: 0.55 — Interpretable DAB-intensity map approach with slide-level agreement statistics against pathologists, which the target lacks.
   - Recommendation: **Keep** — Currently cited (v12 ref 88); supports HER2 automation related work and provides a slide-level agreement benchmark.
10. **R035** — Automated HER2 Scoring in Breast Cancer Images Using Deep Learning and Pyramid Sampling
   - Similarity: **0.36**
   - Why overlap is limited: TMA cores rather than WSIs; core-level aggregation; no ER/PR or platform.
   - Relevance: 0.70 · Unique value: 0.55 — Shows multi-scale context improves HER2 scoring over single patches, a point the target's tile-only classifier can discuss.
   - Recommendation: **Keep** — Currently cited (ref 71); direct architectural comparator for the DenseNet HER2 tile classifier.
11. **R024** — AI-Assisted Scoring Improves Interobserver Agreement in Breast Cancer Biomarker Evaluation
   - Similarity: **0.35**
   - Why overlap is limited: Commercial tool in a reader study; no model development, no Allred intensity classes or detection metrics, and percentage/category agreement rather than tile-level evaluation.
   - Relevance: 0.70 · Unique value: 0.55 — Quantifies how much AI assistance tightens interobserver agreement, useful for the target's planned slide-level pathologist study design.
   - Recommendation: **Keep** — Currently cited (ref 36); supports the variability problem statement and the AI-assisted review rationale.
12. **R038** — Immunohistochemical HER2 Recognition and Analysis of Breast Cancer Based on Deep Learning
   - Similarity: **0.35**
   - Why overlap is limited: CNN only finds tumour; HER2 score is derived by rule-based image processing at slide level; no ER/PR or platform.
   - Relevance: 0.45 · Unique value: 0.25 — Hybrid deep-learning plus rule-based HER2 scoring, but little beyond R034/R035/R036.
   - Recommendation: **Exclude** — Not cited and redundant with the cited HER2 tile/cell papers (R034–R036); small single-centre study adds no distinct evidence.
13. **R058** — A Deep Learning Approach for Histology-Based Nucleus Segmentation and Tumor Microenvironment Characterization
   - Similarity: **0.35**
   - Why overlap is limited: H&E cell types and TME/survival features rather than IHC intensity classes and Allred; no web review/report platform.
   - Relevance: 0.70 · Unique value: 0.60 — Direct precedent for YOLO-based nucleus detection at WSI scale with speed benchmarks against segmentation models.
   - Recommendation: **Keep** — Currently cited (v12 ref 77); closest methodological precedent in this batch for using YOLO to detect and classify nuclei on WSIs.
14. **R034** — Precision HER2: a comprehensive AI system for accurate and consistent evaluation of HER2 expression in invasive breast Cancer
   - Similarity: **0.34**
   - Why overlap is limited: HER2-only, uses serial Calponin sections and slide-level scoring; target uses tile classification for HER2 and detection only for ER/PR.
   - Relevance: 0.60 · Unique value: 0.45 — DCIS exclusion via myoepithelial marker registration, a concrete solution to non-invasive tissue contaminating scores.
   - Recommendation: **Keep** — Currently cited (ref 85); supports the cell-level HER2 scoring and DCIS/non-tumour exclusion points.
15. **R037** — Automatic grading of HER2 immunohistochemical whole-slide images based on a multi-scale hierarchical graph neural network
   - Similarity: **0.34**
   - Why overlap is limited: Far more complex pipeline (foundation models, GNN) with multi-scanner external validation and slide-level grading; no ER/PR.
   - Relevance: 0.55 · Unique value: 0.45 — A recent externally validated, cross-scanner benchmark that highlights the target's lack of external testing and slide-level HER2 rule.
   - Recommendation: **Conditional** — Not cited; keep if the manuscript wants a recent externally validated patch-plus-WSI HER2 benchmark beyond R036, otherwise exclude.
16. **R047** — Enhancing HER2 testing in breast cancer: predicting fluorescence in situ hybridization (FISH) scores from immunohistochemistry images via deep learning
   - Similarity: **0.33**
   - Why overlap is limited: Slide-level weak supervision (no tile/nucleus labels), large multi-institution data with external validation; no ER/PR Allred or platform.
   - Relevance: 0.65 · Unique value: 0.60 — Large-scale external validation and direct benchmark against QuPath/Visiopharm/HALO cell-based scoring.
   - Recommendation: **Keep** — Currently cited (v12 ref 42); provides the external-validation and commercial-tool comparison the target lacks.
17. **R030** — Fully Automated Artificial Intelligence Solution for Human Epidermal Growth Factor Receptor 2 Immunohistochemistry Scoring in Breast Cancer: A Multireader Study
   - Similarity: **0.31**
   - Why overlap is limited: HER2 membrane scoring at slide level by a commercial system with reader study; the target only classifies HER2 tiles and does no reader study.
   - Relevance: 0.75 · Unique value: 0.50 — Authoritative multireader evidence on 0 vs 1+ and a model for the target's planned slide-level HER2 rule.
   - Recommendation: **Keep** — Currently cited (ref 39); the strongest HER2 AI validation in this batch and the anchor for the HER2-low argument.
18. **R040** — Lightweight deep models based on domain adaptation and network pruning for breast cancer HER2 scoring: IHC vs. H&E histopathological images
   - Similarity: **0.30**
   - Why overlap is limited: Focus on model compression and H&E-based HER2; no WSI pipeline, ER/PR or platform.
   - Relevance: 0.45 · Unique value: 0.35 — Public-dataset benchmarks (BCI, Warwick) and deployment-oriented lightweight models.
   - Recommendation: **Conditional** — Keep only if the manuscript compares HER2 tile accuracy against public patch datasets or discusses lightweight deployment; otherwise exclude.
19. **R009** — Immunohistochemical assessment of HER2 low breast cancer: interobserver reproducibility and correlation with digital image analysis
   - Similarity: **0.29** (provisional)
   - Why overlap is limited: Uses an unspecified (likely commercial) DIA at slide level with no deep-learning training, no tile classifier, no ER/PR and no platform.
   - Relevance: 0.65 · Unique value: 0.50 — Shows that image analysis can match expert consensus on 0 vs 1+, supporting computational HER2 assessment.
   - Recommendation: **Keep** — Currently cited (ref 14); it is the batch's only HER2-low study linking reader variability to image-analysis concordance.
20. **R039** — Development of a deep-learning model tailored for HER2 detection in breast cancer to aid pathologists in interpreting HER2-low cases
   - Similarity: **0.29**
   - Why overlap is limited: Weakly supervised slide-level labels rather than tile labels; no ER/PR, platform or detection.
   - Relevance: 0.40 · Unique value: 0.30 — Discordance analysis by morphology (fibrosis, TILs, necrosis) and an H&E-to-HER2 comparison.
   - Recommendation: **Exclude** — Not cited; HER2-low argument already carried by R030 and patch-level comparison by R035/R036, so it adds little distinct value.
21. **R067** — TIAToolbox as an end-to-end library for advanced tissue image analytics
   - Similarity: **0.29**
   - Why overlap is limited: General research library without IHC Allred scoring, multi-tenant review workflow, pathologist approval or audit report.
   - Relevance: 0.65 · Unique value: 0.55 — Reference toolkit and feature comparison table that frames the target platform's novelty (review loop and reporting).
   - Recommendation: **Keep** — Currently cited (ref 52); best single comparator for the WSI processing/platform contribution.
22. **R042** — HER2 quantitative continuous scoring for accurate patient selection in HER2 negative trastuzumab deruxtecan treated breast cancer
   - Similarity: **0.28**
   - Why overlap is limited: HER2 membrane segmentation with continuous OD scoring tied to drug outcome; no ER/PR, Allred, YOLO detection or web platform.
   - Relevance: 0.50 · Unique value: 0.55 — Shows cell-level continuous DAB quantification can outperform guideline categories for therapy selection, a forward-looking argument beyond semi-quantitative scores.
   - Recommendation: **Conditional** — Not cited; relevant only as an example of moving beyond categorical IHC scoring and HER2-low selection.
23. **R049** — NuCLS: A scalable crowdsourcing approach and dataset for nucleus classification and segmentation in breast cancer
   - Similarity: **0.28**
   - Why overlap is limited: H&E cell types rather than IHC intensity classes; crowdsourcing and truth inference rather than clinical scoring.
   - Relevance: 0.60 · Unique value: 0.55 — Quantifies inter-rater agreement for nucleus labels and shows web-platform-assisted annotation; a public breast nucleus dataset contrasting with the target's proprietary data.
   - Recommendation: **Keep** — Currently cited (v12 ref 75); supports the annotation-platform and inter-annotator agreement discussion.
24. **R071** — Closing the gap in the clinical adoption of computational pathology: a standardized, open-source framework to integrate deep-learning models into the laboratory information system
   - Similarity: **0.28**
   - Why overlap is limited: H&E classification models with HL7/LIS integration; no IHC scoring, annotation tool, multi-tenant roles or retraining export.
   - Relevance: 0.60 · Unique value: 0.60 — Standards-based (HL7) LIS integration and a pathologist usability study, both missing from the target platform.
   - Recommendation: **Keep** — Not cited but the closest workflow-integration comparator; supports positioning of RQ3 and future LIS/usability work.
25. **R032** — Artificial Intelligence (AI)–Assisted Human Epidermal Growth Factor Receptor 2 (HER2) Scoring in Breast Cancer: Diagnostic Agreement and Understanding Discordance
   - Similarity: **0.26** (provisional)
   - Why overlap is limited: Commercial reader study, no development; target does tile classification only.
   - Relevance: 0.45 · Unique value: 0.35 — Analysis of discordance drivers (cell count, biopsy, heterogeneity) and HER2-ultralow continuum.
   - Recommendation: **Exclude** — Not cited, abstract only and redundant with R030; HER2-ultralow analysis is outside the target's tile-level HER2 scope.
26. **R033** — Examination of Pathologist–Artificial Intelligence Interactions and Their Impact on Pathologist Accuracy Using Artificial Intelligence–Assisted Scoring of Immunohistochemistry for Human Epidermal Growth Factor Receptor 2
   - Similarity: **0.26** (provisional)
   - Why overlap is limited: Commercial slide-level HER2 model in a reader study; no ER/PR, no tile classifier or platform engineering.
   - Relevance: 0.45 · Unique value: 0.40 — Evidence on override behaviour and reference-panel dependence, relevant to designing review and ground-truth in the target's future study.
   - Recommendation: **Conditional** — Keep if the Discussion addresses pathologist approval/override of predictions in the review loop and the full text is checked; otherwise exclude.
27. **R044** — Systematic Analysis of Factors Affecting Human Epidermal Growth Factor Receptor 2 Interpretation Consistency: Staining Protocols, Artificial Intelligence-Based Image Standardization, and Classification Criteria
   - Similarity: **0.26** (provisional)
   - Why overlap is limited: Reader-agreement study on TMAs, not automated scoring; AI is used for image standardisation, not detection or classification.
   - Relevance: 0.50 · Unique value: 0.50 — Evidence that image standardisation changes pathologist HER2 agreement, supporting colour normalisation as more than a model-side fix.
   - Recommendation: **Conditional** — Not cited; potentially useful for the variability and normalisation argument but only the abstract was available.
28. **R068** — Open and reusable deep learning for pathology with WSInfer and QuPath
   - Similarity: **0.26**
   - Why overlap is limited: Patch classification on H&E only, desktop QuPath rather than multi-tenant web platform; no nucleus detection, IHC scoring or review/retraining loop.
   - Relevance: 0.60 · Unique value: 0.45 — Model-sharing/model-card ecosystem and QuPath integration as a contrast to the target's integrated web workflow.
   - Recommendation: **Keep** — Currently cited (ref 53); supports the claim that existing tools separate inference from annotation/reporting and lack nucleus detection.
29. **R069** — Slideflow: deep learning for digital histopathology with real-time whole-slide visualization
   - Similarity: **0.26**
   - Why overlap is limited: Desktop research library centred on H&E slide-level classification; no IHC Allred scoring, multi-tenant roles or audit report.
   - Relevance: 0.50 · Unique value: 0.35 — Speed benchmark for tile extraction and explicit gap in human-in-the-loop refinement that the target addresses.
   - Recommendation: **Conditional** — Relevant platform comparator but largely overlaps with cited R067/R068.
30. **R028** — Determining HER2 Status by Artificial Intelligence: An Investigation of Primary, Metastatic, and HER2 Low Breast Tumors
   - Similarity: **0.25**
   - Why overlap is limited: Commercial ROI-based algorithm with ISH; no model development, tile classifier or platform.
   - Relevance: 0.40 · Unique value: 0.20 — Combined IHC+ISH AI workflow evaluation, which the target explicitly excludes.
   - Recommendation: **Exclude** — Not cited; its 0/1+ discrepancy point is already supported by the cited R030 (and R029 if added), and its ISH focus is out of the target's scope.
31. **R029** — The Role of Artificial Intelligence in Accurate Interpretation of HER2 Immunohistochemical Scores 0 and 1+ in Breast Cancer
   - Similarity: **0.25** (provisional)
   - Why overlap is limited: Reader ring study with microscope AR assistance; no WSI tile classifier, no ER/PR.
   - Relevance: 0.55 · Unique value: 0.40 — Early, widely cited evidence specific to 0 vs 1+ and to heterogeneity.
   - Recommendation: **Conditional** — Keep only if the manuscript needs a dedicated 0/1+ citation beyond R030 and the full text can be checked; otherwise R030 suffices.
32. **R043** — Quantification of HER2-low and ultra-low expression in breast cancer specimens by quantitative IHC and artificial intelligence
   - Similarity: **0.25**
   - Why overlap is limited: Requires a special qIHC assay and serial-section alignment; regression of dot counts, not nucleus intensity classes or Allred; no platform.
   - Relevance: 0.45 · Unique value: 0.45 — Objective ground truth for HER2-low/ultra-low from qIHC, illustrating why visual 0/1+ calls are unreliable.
   - Recommendation: **Conditional** — Not cited; marginal to the target's HER2 tile classifier but speaks to the HER2 0/1+ limitation.
33. **R081** — Virtual immunohistochemistry for ER and PR prediction in breast cancer histopathology: a two-stage conditional generative framework
   - Similarity: **0.25**
   - Why overlap is limited: Works from H&E (no real IHC scoring), predicts patch-level percentage rather than four-class nucleus counts or Allred totals, and has no platform or review workflow.
   - Relevance: 0.40 · Unique value: 0.40 — Explicit patient-level cross-validation with a threshold sensitivity analysis on DAB positivity, a useful contrast to the target study's tile-level split with leakage.
   - Recommendation: **Conditional** — Relevant as an H&E-based alternative to IHC ER/PR scoring, but R083 (cited) already covers virtual staining. Keep only if the Discussion explicitly contrasts patient-level splitting or virtual-IHC ER/PR quantification with the target pipeline; otherwise exclude.
34. **R048** — Computational approach for counting of SISH amplification signals for HER2 status assessment
   - Similarity: **0.24**
   - Why overlap is limited: ISH not IHC (explicitly out of the target's scope); signal counting rather than nucleus intensity classes; no platform.
   - Relevance: 0.35 · Unique value: 0.35 — Guideline-rule scoring built on detected nuclei for HER2 ISH.
   - Recommendation: **Exclude** — Not cited and ISH is outside the target's stated scope; the counts-to-rule analogy is adequately made by IHC references.
35. **R082** — HER2 Score-Aware Virtual Immunohistochemistry via Non-Contrastive Multi-Task Translation
   - Similarity: **0.24**
   - Why overlap is limited: Input is H&E translated to virtual IHC, not real IHC WSIs; no ER/PR, Allred, nucleus detection or platform component.
   - Relevance: 0.30 · Unique value: 0.25 — Shows DenseNet-121 among HER2 patch classifiers and notes the four-tier scheme cannot separate HER2-ultralow (0+).
   - Recommendation: **Exclude** — Virtual staining of HER2 from H&E is outside the target scope (real IHC scoring); the cited review R083 already covers this line of work and the HER2-low point is better sourced from guidelines and R092.
36. **R070** — A Multi-Stain Breast Cancer Histological Whole-Slide-Image Data Set from Routine Diagnostics
   - Similarity: **0.23**
   - Why overlap is limited: Dataset/registration paper on resections with landmark annotations; no nucleus labels, Allred scores or models.
   - Relevance: 0.65 · Unique value: 0.60 — Public multi-scanner ER/PR/HER2 IHC WSIs that could serve as an external test source and contrast with the target's proprietary dataset.
   - Recommendation: **Keep** — Currently cited (ref 55); supports public-data context and offers an external-validation resource.
37. **R045** — HER2-low and ultralow expression of invasive breast carcinoma: clinicopathological features and immunohistochemical consistency analysis
   - Similarity: **0.22**
   - Why overlap is limited: Clinicopathological/ring study using an off-the-shelf AI tool; no model development, ER/PR Allred or platform engineering.
   - Relevance: 0.55 · Unique value: 0.50 — Quantified multi-lab discordance at HER2 1+ and an error analysis of AI-assisted scoring (unrecognised cells, cytoplasmic staining).
   - Recommendation: **Conditional** — Not cited; good full-text evidence for the HER2 0/1+ variability claim, overlapping R044.
38. **R052** — CellViT: Vision Transformers for precise cell segmentation and classification
   - Similarity: **0.21**
   - Why overlap is limited: H&E instance segmentation with foundation-model backbones on public datasets; no IHC intensity, Allred, HER2 or platform.
   - Relevance: 0.50 · Unique value: 0.45 — Representative state-of-the-art alternative to box-based YOLO nucleus detection, including WSI runtime comparison.
   - Recommendation: **Keep** — Currently cited (v12 ref 86) to position YOLO detection against segmentation-based nucleus models.
39. **R076** — Transfer learning drives automatic HER2 scoring on HE-stained WSIs for breast cancer: a multi-cohort study
   - Similarity: **0.21**
   - Why overlap is limited: Uses H&E not IHC tiles, slide-level labels and aggregation; no ER/PR Allred or platform.
   - Relevance: 0.45 · Unique value: 0.40 — Evidence that H&E-based HER2 scoring remains weak at patch level, supporting IHC-based tile classification.
   - Recommendation: **Conditional** — Relevant to HER2 positioning but H&E-based and not cited.
40. **R092** — Reproducibility of Immunohistochemical Testing of Estrogen Receptors, Progesterone Receptors, Human Epidermal Growth Factor Receptor-2 (HER2) and Ki-67 in Vietnam
   - Similarity: **0.21**
   - Why overlap is limited: Human EQA study with no image analysis or AI; measures inter-lab agreement rather than building a scoring tool.
   - Relevance: 0.70 · Unique value: 0.60 — Recent quantitative evidence of poor HER2-low reproducibility and of Allred-based ER/PR agreement in a resource-limited setting.
   - Recommendation: **Keep** — Currently cited (v12 ref 11); it directly supports the Introduction claim that manual IHC scoring varies, particularly for HER2-low.
41. **R006** — Examination of Low ERBB2 Protein Expression in Breast Cancer Tissue
   - Similarity: **0.20** (provisional)
   - Why overlap is limited: A human concordance study with no AI model and no ER/PR or Allred content.
   - Relevance: 0.70 · Unique value: 0.60 — The most widely cited quantitative evidence of poor 0 vs 1+ concordance, drawn from a large multi-laboratory dataset.
   - Recommendation: **Keep** — Currently cited (ref 12); it is the primary evidence for the HER2 0/1+ variability claim.
42. **R010** — Development and Validation of a HER2-Low Focused Immunohistochemical Scoring System With High-Interobserver Concordance: The Australian HER2-Low Breast Cancer Concordance Study
   - Similarity: **0.20** (provisional)
   - Why overlap is limited: A pathologist consensus and training study with no AI model or ER/PR scoring.
   - Relevance: 0.45 · Unique value: 0.40 — Gives explicit scoring conventions and pitfalls plus a consensus reference set, which could inform HER2 label definitions and a future reference standard.
   - Recommendation: **Conditional** — Relevant but not cited, and its variability evidence overlaps R006/R007; its distinct value is methodological (consensus reference standard).
43. **R054** — CoNIC Challenge: Pushing the frontiers of nuclear detection, segmentation, classification and counting
   - Similarity: **0.20**
   - Why overlap is limited: Colon H&E cell types; challenge benchmark rather than IHC scoring; no platform or report.
   - Relevance: 0.50 · Unique value: 0.45 — Shows nucleus count accuracy propagates to downstream clinical measures, and documents class-imbalance handling.
   - Recommendation: **Keep** — Currently cited (v12 ref 76); authoritative benchmark for nucleus counting.
44. **R062** — Evaluating the effectiveness of stain normalization techniques in automated grading of invasive ductal carcinoma histopathological images
   - Similarity: **0.20**
   - Why overlap is limited: H&E grading of 888 images from public sets (FBCG); classification only, no IHC intensity, nucleus detection, Allred or platform.
   - Relevance: 0.55 · Unique value: 0.50 — Controlled evidence that SN (including Reinhard) may not help and is template-sensitive, motivating an SN ablation in the target.
   - Recommendation: **Keep** — Currently cited (ref 78) and supports a specific methodological caveat on Reinhard normalisation and the need for ablation.
45. **R072** — Clinical utility of receptor status prediction in breast cancer and misdiagnosis identification using deep learning on hematoxylin and eosin-stained slides
   - Similarity: **0.20**
   - Why overlap is limited: Predicts status from H&E with slide-level MIL rather than counting IHC nuclei; no Allred, intensity classes or platform.
   - Relevance: 0.55 · Unique value: 0.50 — Real-world evidence of IHC receptor misdiagnosis and negative-to-positive changes, supporting the target's variability motivation.
   - Recommendation: **Keep** — Currently cited (ref 46); provides evidence for IHC inter-read variability and the H&E-prediction alternative.
46. **R077** — Toward Accurate Deep Learning-Based Prediction of Ki67, ER, PR, and HER2 Status From H&E-Stained Breast Cancer Images
   - Similarity: **0.20** (provisional)
   - Why overlap is limited: Goal is H&E prediction; IHC analysis only produces labels; no Allred, nucleus detection model or platform.
   - Relevance: 0.55 · Unique value: 0.45 — Public paired H&E-IHC dataset with image-analysis-derived ordinal ER/PR labels.
   - Recommendation: **Keep** — Currently cited (ref 44) and supports context on IHC-derived quantitative labels and public paired data.
47. **R091** — Deep learning for fully-automated nuclear pleomorphism scoring in breast cancer
   - Similarity: **0.20**
   - Why overlap is limited: H&E morphology (pleomorphism), not IHC DAB intensity/proportion; no Allred rule or end-to-end inference/report platform.
   - Relevance: 0.25 · Unique value: 0.25 — Multi-pathologist panel used as reference standard and overlapping-tile inference that avoids edge effects (a target limitation).
   - Recommendation: **Exclude** — Related only by technique; the overlapping-tile and multi-reader ideas are generic and can be supported by IHC-specific sources already in the collection.
48. **R007** — Interobserver and Interantibody Reproducibility of HER2 Immunohistochemical Scoring in an Enriched HER2-Low–Expressing Breast Cancer Cohort
   - Similarity: **0.19**
   - Why overlap is limited: A manual reader study with no image analysis, AI or ER/PR scoring.
   - Relevance: 0.55 · Unique value: 0.40 — Adds antibody-clone (HercepTest vs 4B5) variability, a pre-analytic source of variation relevant to models trained on external HER2 data.
   - Recommendation: **Keep** — Currently cited (ref 13); it corroborates R006 and adds the interantibody dimension, which bears on training the HER2 classifier on an external dataset.
49. **R008** — Low interobserver agreement among subspecialised breast pathologists in evaluating HER2-low breast cancer
   - Similarity: **0.19** (provisional)
   - Why overlap is limited: A manual ring study with no AI model, WSI pipeline or ER/PR content.
   - Relevance: 0.45 · Unique value: 0.30 — Shows that even trained subspecialists with a structured counting algorithm stay suboptimal, but this largely repeats R006/R007.
   - Recommendation: **Exclude** — Not cited, and the HER2-low variability claim is already supported by cited R006 and R007; it adds no distinct evidence the manuscript needs.
50. **R073** — Multi-site validation of an AI-based biomarker test for determining ER, PR, and HER2 status from H&E-stained breast cancer slides
   - Similarity: **0.19**
   - Why overlap is limited: H&E-based slide-level classification, commercial and multi-site; no IHC nucleus counting, Allred or platform.
   - Relevance: 0.45 · Unique value: 0.35 — Multi-site commercial validation and explicit gap on ER-low/HER2-low reporting.
   - Recommendation: **Conditional** — Recent and relevant to H&E-prediction context but overlaps with cited R072.
51. **R078** — BCI: Breast Cancer Immunohistochemical Image Generation through Pyramid Pix2pix
   - Similarity: **0.19**
   - Why overlap is limited: Image generation from H&E rather than classification; no ER/PR, nucleus detection, Allred or platform.
   - Relevance: 0.50 · Unique value: 0.45 — Public HER2-level-labelled IHC patch set and evidence that virtual IHC is not yet diagnostically reliable.
   - Recommendation: **Keep** — Currently cited (ref 49); public HER2 IHC data and a caution against virtual staining as a replacement.
52. **R083** — H&E to IHC virtual staining methods in breast cancer: an overview and benchmarking
   - Similarity: **0.19**
   - Why overlap is limited: A review of image translation from H&E, not detection/scoring on real IHC WSIs; no Allred computation or platform.
   - Relevance: 0.45 · Unique value: 0.45 — Consolidated table of public breast IHC datasets and evidence that virtual staining is not yet reliable for scoring, which positions real-IHC scoring as the practical route.
   - Recommendation: **Keep** — Currently cited (v12 ref 50); it is the most authoritative single source for the virtual-staining alternative and public breast IHC datasets, so it supports a specific Related Work claim.
53. **R088** — PathOrchestra: a comprehensive foundation model for computational pathology with over 100 diverse clinical-grade tasks
   - Similarity: **0.19**
   - Why overlap is limited: Slide/ROI-level linear-probe classification from a generic encoder rather than nucleus-level four-class detection and an explicit Allred rule; no annotation/review platform.
   - Relevance: 0.45 · Unique value: 0.40 — Only foundation model in the batch with explicit breast IHC HER2/ER/PR tasks, showing generic encoders struggle with fine-grained nuclear-marker distinctions.
   - Recommendation: **Keep** — Being added in v13; it most directly links foundation models to IHC HER2/ER/PR assessment and supports the Discussion claim that FMs are complementary rather than a substitute for traceable scoring.
54. **R031** — Artificial intelligence-assisted HER2 interpretation for breast cancers in a multi-laboratory study
   - Similarity: **0.18**
   - Why overlap is limited: Multi-lab staining/interpretation study on TMA images from a microscope camera; no WSI, model development or ER/PR.
   - Relevance: 0.35 · Unique value: 0.25 — Inter-laboratory (staining + reading) perspective on HER2 variability.
   - Recommendation: **Exclude** — Not cited and redundant with R030 for the 0/1+ argument; TMA microscope design adds little to a WSI development study.
55. **R050** — Crowdsourcing enables robust cell annotation for breast cancer pathology
   - Similarity: **0.18**
   - Why overlap is limited: H&E cell typing via gamified crowdsourcing with mIF ground truth; no IHC, intensity grading, detection or scoring.
   - Relevance: 0.30 · Unique value: 0.30 — Protein-marker ground truth showing even experts mislabel some cell types.
   - Recommendation: **Exclude** — Not cited; the annotation-reliability point is already covered by R049 and the target uses pathologist annotation, not crowdsourcing.
56. **R053** — CellViT++: Energy-efficient and adaptive cell segmentation and classification using foundation models
   - Similarity: **0.18**
   - Why overlap is limited: Foundation-model H&E framework on public datasets; no DAB intensity grading, Allred or clinical platform.
   - Relevance: 0.40 · Unique value: 0.40 — Shows new class schemes can be added via a light classifier on frozen cell embeddings, relevant as a future extension.
   - Recommendation: **Conditional** — Not cited; overlaps R052 and adds value only as a future-work pointer.
57. **R063** — Standardized CycleGAN training for unsupervised stain adaptation in invasive carcinoma classification for breast histopathology
   - Similarity: **0.18**
   - Why overlap is limited: H&E/H&E&S invasive carcinoma vs rest classification, multi-centre with case-level split; no IHC, nucleus detection or scoring.
   - Relevance: 0.40 · Unique value: 0.40 — Concrete multi-centre evidence of performance collapse and a label-free stain-augmentation remedy relevant to future external validation.
   - Recommendation: **Conditional** — Adds quantified cross-centre failure beyond R062/R064, but is H&E-only and not cited.
58. **R065** — GrandQC: A comprehensive solution to quality control problem in digital pathology
   - Similarity: **0.18**
   - Why overlap is limited: H&E QC segmentation, multi-institution; no IHC scoring, detection of intensity classes or reporting platform.
   - Relevance: 0.50 · Unique value: 0.55 — Tissue/artefact QC step absent from the target pipeline; explicit statement that IHC QC is untrained.
   - Recommendation: **Keep** — Currently cited (ref 87); supports discussion of missing tissue/artefact QC and its effect on cell counts.
59. **R012** — Accuracy of human epidermal growth factor receptor 2 (HER2) immunohistochemistry scoring by pathologists in breast cancer, including the HER2-low cutoff
   - Similarity: **0.17**
   - Why overlap is limited: A manual concordance study with no AI, and it reaches a more optimistic conclusion (training makes scoring reproducible).
   - Relevance: 0.40 · Unique value: 0.35 — Counter-evidence that trained pathologists can score HER2-low reproducibly, useful for a balanced variability argument.
   - Recommendation: **Conditional** — Not cited; its value is as a balancing counterpoint to R006/R007 rather than new support for the manuscript's claims.
60. **R095** — Mitosis domain generalization in histopathology images — The MIDOG challenge
   - Similarity: **0.17** (provisional)
   - Why overlap is limited: H&E mitosis detection rather than IHC nucleus intensity; multi-scanner benchmark versus single-centre development data.
   - Relevance: 0.50 · Unique value: 0.50 — Canonical evidence that detectors degrade across scanners, supporting the need for external, multi-scanner testing.
   - Recommendation: **Keep** — Currently cited (v12 ref 84) to support the single-scanner/domain-shift limitation; no other batch paper covers this.
61. **R011** — Interobserver consistency and diagnostic challenges in HER2-ultralow breast cancer: a multicenter study
   - Similarity: **0.16**
   - Why overlap is limited: Microscope-based reader study focused on ultralow, a category the manuscript's four-class HER2 tile classifier does not model.
   - Relevance: 0.40 · Unique value: 0.35 — The only reference in the batch quantifying reader variability at the HER2-ultralow boundary.
   - Recommendation: **Conditional** — Not cited; useful only if the manuscript discusses HER2-ultralow, and otherwise redundant with R006/R007.
62. **R027** — Optimizing breast core needle biopsy biomarker throughput using an AI-based workflow
   - Similarity: **0.16**
   - Why overlap is limited: H&E triage and ordering logistics, not IHC scoring; no model development, nucleus scoring or HER2/ER/PR image analysis.
   - Relevance: 0.30 · Unique value: 0.35 — Real-world evidence that workflow-integrated AI shortens biomarker reporting time.
   - Recommendation: **Conditional** — Not cited and off-topic for scoring; keep only if the Discussion argues for LIS/workflow integration benefits of the platform, otherwise exclude.
63. **R064** — Impact of stain variation and color normalization for prognostic predictions in pathology
   - Similarity: **0.16**
   - Why overlap is limited: Lung cancer H&E prognosis with slide-level labels; no breast IHC, nucleus detection, scoring or platform.
   - Relevance: 0.50 · Unique value: 0.50 — Strong evidence that even same-lab batch differences break models despite normalisation.
   - Recommendation: **Keep** — Currently cited (ref 79) and supports the limitation that Reinhard normalisation does not guarantee cross-batch generalisation.
64. **R094** — Evaluation of Grading Estrogen Receptors in Breast Cancer Using Fully Automated Rapid Immunohistochemistry Based on Alternating-Current Electric Field Technology
   - Similarity: **0.16**
   - Why overlap is limited: Wet-lab staining technology study; scoring is manual, no digital image analysis, AI or platform.
   - Relevance: 0.30 · Unique value: 0.25 — Shows pre-analytic staining protocol and specimen age change ER intensity, which feeds directly into Allred IS.
   - Recommendation: **Conditional** — Keep only if the Discussion/Limitations cites pre-analytic staining variability as a source of intensity-score error (or needs an example of Allred category agreement statistics); otherwise exclude, as Allred definitions are better cited to the original Allred and ASCO/CAP sources.
65. **R100** — Integrative whole slide image and spatial transcriptomics analysis with QuST and QuPath
   - Similarity: **0.16**
   - Why overlap is limited: Desktop QuPath plug-in for H&E and spatial transcriptomics; no IHC scoring, Allred, multi-tenant web access or review/report workflow.
   - Relevance: 0.25 · Unique value: 0.20 — Shows open-source WSI tools being extended with in-app DL training using molecular labels instead of manual annotation.
   - Recommendation: **Conditional** — Keep only if the Related Work platform comparison discusses QuPath-based extensions that couple annotation and model training; otherwise exclude, since the core QuPath reference suffices.
66. **R051** — Automated cell annotation and classification on histopathology for spatial biomarker discovery
   - Similarity: **0.15**
   - Why overlap is limited: H&E cell typing with mIF-derived labels for spatial biomarkers; no IHC scoring, Allred, HER2 or platform.
   - Relevance: 0.30 · Unique value: 0.35 — Annotation-free label generation via marker co-registration, a possible future alternative to manual box labels.
   - Recommendation: **Exclude** — Not cited; materially different task and modality with little support for any target claim.
67. **R055** — NuInsSeg: A fully annotated dataset for nuclei instance segmentation in H&E-stained histological images
   - Similarity: **0.15**
   - Why overlap is limited: H&E instance masks across organs; no IHC, classification by intensity, scoring or platform.
   - Relevance: 0.30 · Unique value: 0.30 — Explicit ambiguous-area masks, a concept that could inform handling of uncertain nucleus labels.
   - Recommendation: **Exclude** — Not cited; R049 already covers a breast-specific public nucleus dataset more relevant to the target.
68. **R057** — Keep it accurate and robust: An enhanced nuclei analysis framework
   - Similarity: **0.15**
   - Why overlap is limited: H&E segmentation ensembles on public datasets; no IHC intensity, Allred, HER2 or platform.
   - Relevance: 0.25 · Unique value: 0.20 — Accuracy-vs-runtime trade-off of ensembling (limited extra value).
   - Recommendation: **Exclude** — Not cited; a single CoNIC entry adds little beyond the cited CoNIC overview (R054).
69. **R061** — Learnable color space conversion and fusion for stain normalization in pathology images
   - Similarity: **0.15** (provisional)
   - Why overlap is limited: H&E-only, method-development paper on normalisation itself; no IHC/DAB, Allred scoring, detection of intensity classes or platform.
   - Relevance: 0.30 · Unique value: 0.30 — Template-free learnable normalisation that could replace fixed Reinhard templates.
   - Recommendation: **Exclude** — Not cited, abstract only, H&E-specific; the manuscript's normalisation choice is already contextualised by cited R062.
70. **R075** — Predicting estrogen receptor status from HE-stained breast cancer slides using artificial intelligence
   - Similarity: **0.15**
   - Why overlap is limited: H&E TMAs and weakly supervised slide labels; no IHC nuclei, intensity classes, Allred or WSI platform.
   - Relevance: 0.30 · Unique value: 0.25 — Shows external drop in ER-negative accuracy, but similar evidence exists in cited works.
   - Recommendation: **Exclude** — Not cited and redundant with R072 for the H&E-prediction context.
71. **R056** — Contrastive and uncertainty-aware nuclei segmentation and classification
   - Similarity: **0.14** (provisional)
   - Why overlap is limited: Segmentation architecture work presumably on H&E benchmarks; no IHC, scoring or platform.
   - Relevance: 0.20 · Unique value: 0.20 — Uncertainty-aware classification modules (abstract-level only).
   - Recommendation: **Exclude** — Not cited, abstract only and generic nucleus segmentation with no unique support for the target.
72. **R059** — Stain normalization in digital pathology: Clinical multi-center evaluation of image quality
   - Similarity: **0.14**
   - Why overlap is limited: H&E only, human-perception evaluation of a normalisation tool; no IHC, detection or scoring.
   - Relevance: 0.45 · Unique value: 0.45 — Pathologist-centred evidence that normalisation preserves diagnostic image quality.
   - Recommendation: **Keep** — Currently cited (v12 ref 81); supports the stain-normalisation rationale, though an IHC-specific normalisation source would be stronger.
73. **R002** — Human Epidermal Growth Factor Receptor 2 Testing in Breast Cancer: ASCO–College of American Pathologists Guideline Update
   - Similarity: **0.13** (provisional)
   - Why overlap is limited: A clinical guideline with no computational method, data or model evaluation.
   - Relevance: 0.75 · Unique value: 0.55 — The current authoritative HER2 scoring and reporting standard, including the 0 vs 1+ best-practice comment.
   - Recommendation: **Keep** — Currently cited (ref 6) and is the normative source for the HER2 categories and for the importance of the 0/1+ boundary.
74. **R080** — ODA-GAN: Orthogonal Decoupling Alignment GAN Assisted by Weakly-supervised Learning for Virtual Immunohistochemistry Staining
   - Similarity: **0.11** (provisional)
   - Why overlap is limited: Virtual staining method; no real IHC scoring, nucleus detection, Allred or platform.
   - Relevance: 0.15 · Unique value: 0.20 — Feature decoupling for staining-related vs morphology features.
   - Recommendation: **Exclude** — Not cited, abstract only and off-scope; virtual IHC context already covered by R078.
75. **R087** — A multimodal whole-slide foundation model for pathology
   - Similarity: **0.11**
   - Why overlap is limited: H&E-based, language-aligned representation; no IHC, cell counting or explicit scoring rule; reports are generated rather than traced step by step.
   - Relevance: 0.30 · Unique value: 0.30 — Only batch paper giving slide-level (not tile-level) foundation embeddings and generated pathology reports.
   - Recommendation: **Keep** — Being added in v13 for the foundation-model Discussion paragraph; it supports the point on slide-level models and report generation contrasted with the target's traceable rule-based report.
76. **R090** — Deep learning-based breast cancer grading and survival analysis on whole-slide histopathology images
   - Similarity: **0.11**
   - Why overlap is limited: H&E histological grading with weak slide labels and survival endpoints; no IHC, nucleus intensity classes, Allred or platform.
   - Relevance: 0.15 · Unique value: 0.15 — MIL-based slide grading with survival validation in young patients.
   - Recommendation: **Exclude** — Materially unrelated to IHC receptor scoring; adds no method, dataset or claim the target manuscript needs.
77. **R003** — Endocrine Therapy Omission in Estrogen Receptor–Low (1%-10%) Early-Stage Breast Cancer
   - Similarity: **0.10** (provisional)
   - Why overlap is limited: A registry outcomes study with no image analysis, scoring method or WSI data.
   - Relevance: 0.55 · Unique value: 0.55 — Outcome evidence that the ER-low call changes treatment and survival, which justifies an explicit ER-low flag.
   - Recommendation: **Keep** — Currently cited (ref 72); it is the only reference in this batch giving clinical-outcome support for reporting ER-low separately.
78. **R074** — Deep learning-enabled breast cancer endocrine response determination from H&E staining based on ESR1 signaling activity
   - Similarity: **0.10**
   - Why overlap is limited: H&E-to-transcriptomic signalling and prognosis; no IHC images, nucleus detection, Allred or platform.
   - Relevance: 0.20 · Unique value: 0.25 — Argument that IHC ER positivity may not equal ER signalling activity.
   - Recommendation: **Exclude** — Not cited and materially distant from IHC scoring; weak correlations add little to the manuscript.
79. **R079** — Virtual Immunohistochemistry Staining for Histological Images Assisted by Weakly-supervised Learning
   - Similarity: **0.10** (provisional)
   - Why overlap is limited: Virtual staining from H&E, partly non-breast; no IHC scoring, nucleus detection or platform.
   - Relevance: 0.20 · Unique value: 0.20 — Unpaired virtual IHC generation.
   - Recommendation: **Exclude** — Not cited, abstract only and off-scope; R078 already covers virtual IHC context.
80. **R084** — A foundation model for clinical-grade computational pathology and rare cancers detection
   - Similarity: **0.10**
   - Why overlap is limited: H&E-only representation learning at million-slide scale; no IHC, nucleus-level intensity classes, Allred or platform workflow.
   - Relevance: 0.35 · Unique value: 0.35 — Evidence that foundation-model embeddings reduce labelled-data needs, motivating future replacement of task-specific backbones.
   - Recommendation: **Keep** — Being added in v13 to the Discussion paragraph on pathology foundation models; it is the canonical clinical-grade FM reference and supports that claim.
81. **R085** — Towards a general-purpose foundation model for computational pathology
   - Similarity: **0.10**
   - Why overlap is limited: H&E-only general encoder; no IHC staining intensity, Allred scoring or annotation/inference platform.
   - Relevance: 0.40 · Unique value: 0.35 — Widely used off-the-shelf encoder (also used as the comparator in R088) that could replace ImageNet-pretrained backbones in the target pipeline.
   - Recommendation: **Keep** — Being added in v13 for the foundation-model Discussion paragraph; UNI is the most common reference encoder and supports a future-work claim.
82. **R001** — Principles of Analytic Validation of Immunohistochemical Assays: Guideline Update
   - Similarity: **0.09** (provisional)
   - Why overlap is limited: A laboratory assay-validation guideline with no image analysis, AI model or WSI data.
   - Relevance: 0.40 · Unique value: 0.45 — Authoritative source for the validation steps any IHC scoring tool would need before clinical use.
   - Recommendation: **Keep** — Currently cited (ref 83); it supports the manuscript's statement that clinical use would require formal validation, which no other reference in this batch covers.
83. **R004** — Trastuzumab Deruxtecan in Previously Treated HER2-Low Advanced Breast Cancer
   - Similarity: **0.08**
   - Why overlap is limited: A therapeutic trial with no image analysis or scoring algorithm.
   - Relevance: 0.60 · Unique value: 0.50 — The pivotal trial that created the clinically actionable HER2-low category.
   - Recommendation: **Keep** — Currently cited (ref 7); it is the primary evidence behind the clinical motivation for accurate HER2 0/1+ scoring.
84. **R005** — Trastuzumab Deruxtecan after Endocrine Therapy in Metastatic Breast Cancer
   - Similarity: **0.08**
   - Why overlap is limited: A therapeutic trial with no computational method; the manuscript does not score HER2-ultralow.
   - Relevance: 0.50 · Unique value: 0.40 — Extends the actionable range to HER2-ultralow (IHC 0 with membrane staining), beyond what DESTINY-Breast04 covers.
   - Recommendation: **Keep** — Currently cited (ref 89); it supports any statement that the actionable HER2 range now reaches ultralow, which R004 alone does not cover.
85. **R066** — Quantitative assessment of H&E staining for pathology: development and clinical evaluation of a novel system
   - Similarity: **0.08**
   - Why overlap is limited: Wet-lab physical QC device for H&E; no image analysis model, IHC, scoring or software platform.
   - Relevance: 0.20 · Unique value: 0.25 — Quantifies day-to-day stainer variation in a clinical lab.
   - Recommendation: **Exclude** — Not cited and materially distant (laboratory H&E QC hardware); stain-variability point is covered by cited R062/R064.
86. **R086** — A visual-language foundation model for computational pathology
   - Similarity: **0.08** (provisional)
   - Why overlap is limited: Vision-language H&E model with no IHC scoring, nucleus intensity classes or workflow platform.
   - Relevance: 0.30 · Unique value: 0.30 — Represents the image-text branch of foundation models (zero-shot, captioning), distinct from vision-only UNI/Virchow.
   - Recommendation: **Keep** — Being added in v13 for the foundation-model Discussion paragraph; keep as the vision-language example, though it could be dropped if space is tight because R087 also covers vision-language.
87. **R093** — Quantitative expression of estrogen, progesterone and human epidermal growth factor receptor-2 and their correlation with immunohistochemistry in breast cancer at Uganda Cancer Institute
   - Similarity: **0.08**
   - Why overlap is limited: Molecular (qPCR) validation study on 20 samples; no imaging, WSIs, AI or scoring automation.
   - Relevance: 0.10 · Unique value: 0.10 — Molecular cross-check of IHC receptor status in an African cohort.
   - Recommendation: **Exclude** — Materially unrelated to automated IHC image scoring and too small to support any manuscript claim.
88. **R096** — Checklist for Artificial Intelligence in Medical Imaging (CLAIM): 2024 Update
   - Similarity: **0.06** (provisional)
   - Why overlap is limited: A reporting guideline with no experiment, data or model.
   - Relevance: 0.55 · Unique value: 0.45 — Imaging-specific AI reporting checklist that the manuscript can follow for transparent reporting.
   - Recommendation: **Keep** — Currently cited (v12 ref 56) as the reporting standard for an imaging-AI development study; most directly applicable of the guidelines in this batch.
89. **R099** — Reporting guideline for the early-stage clinical evaluation of decision support systems driven by artificial intelligence: DECIDE-AI
   - Similarity: **0.06**
   - Why overlap is limited: Reporting guideline for live clinical evaluation; the target is a retrospective development study with no clinical deployment.
   - Relevance: 0.30 · Unique value: 0.30 — Only guideline in the batch covering human factors and early live use of a decision-support tool.
   - Recommendation: **Conditional** — Keep only if the Discussion/future work describes a prospective or live in-workflow evaluation of the platform with pathologists; otherwise exclude as out of scope for a retrospective development study.
90. **R097** — TRIPOD+AI statement: updated guidance for reporting clinical prediction models that use regression or machine learning methods
   - Similarity: **0.05**
   - Why overlap is limited: Targets clinical prediction models (diagnostic/prognostic risk) rather than image-analysis tools; no data or model.
   - Relevance: 0.30 · Unique value: 0.20 — General ML prediction-model reporting items (e.g., data splitting, fairness) not imaging-specific.
   - Recommendation: **Conditional** — Keep only if the authors decide to report against TRIPOD+AI in addition to CLAIM (e.g., when slide-level Allred/HER2 categories are framed as a diagnostic prediction model); otherwise exclude because CLAIM (R096) covers imaging-AI reporting.
91. **R098** — The STARD-AI reporting guideline for diagnostic accuracy studies using artificial intelligence
   - Similarity: **0.05**
   - Why overlap is limited: Reporting guideline with no model, data or results comparable to the target.
   - Relevance: 0.45 · Unique value: 0.40 — Defines what a future diagnostic-accuracy validation of the platform must report.
   - Recommendation: **Keep** — Currently cited (v12 ref 57) to frame the planned slide-level diagnostic accuracy evaluation; supports a specific future-work claim.

## List F — Highest research relevance (top 15, any similarity)

1. **R021** — AI-Driven Breast Cancer Nuclei Segmentation, Classification, and Scoring in PR-IHC Images — relevance 0.95, similarity 0.70, Keep
2. **R017** — Allred Scoring of ER-IHC Stained Whole-Slide Images for Hormone Receptor Status in Breast Carcinoma — relevance 0.90, similarity 0.64, Keep
3. **R020** — Automated whole slide Allred score estimation for estrogen receptor assessment in breast cancer — relevance 0.90, similarity 0.63, Keep
4. **R023** — Leveraging Artificial Intelligence (AI) Based Algorithm for Accurate Estrogen Receptor (ER) and Progesterone Receptor (PR) Analysis in Breast Cancer Diagnostics: Potential to be a Crucial Aid in Routine Workflow — relevance 0.90, similarity 0.63, Keep
5. **R015** — Augmented interpretation of HER2, ER, and PR in breast cancer by artificial intelligence analyzer: enhancing interobserver agreement through a reader study of 201 cases — relevance 0.85, similarity 0.48, Keep
6. **R016** — DCS_PathIMS: AI-powered Digital Pathology Diagnostics Platform for Breast Cancer Histology Imaging Biomarker Discovery for Precision Oncology — relevance 0.85, similarity 0.41, Keep
7. **R013** — Integrating and validating automated digital imaging analysis of estrogen receptor immunohistochemistry in a fully digital workflow for clinical use — relevance 0.80, similarity 0.44, Keep
8. **R014** — Histopathologic Differential Diagnosis and Estrogen Receptor/Progesterone Receptor Immunohistochemical Evaluation of Breast Carcinoma Using a Deep Learning–Based Artificial Intelligence Architecture — relevance 0.80, similarity 0.56, Keep
9. **R018** — Multi-Configuration Analysis of DenseNet Architecture for Whole Slide Image Scoring of ER-IHC — relevance 0.80, similarity 0.57, Keep
10. **R002** — Human Epidermal Growth Factor Receptor 2 Testing in Breast Cancer: ASCO–College of American Pathologists Guideline Update — relevance 0.75, similarity 0.13, Keep
11. **R022** — PR-IHC-40X: Progesterone Receptor Immunohistochemistry Dataset for Breast Cancer Diagnosis — relevance 0.75, similarity 0.57, Keep
12. **R030** — Fully Automated Artificial Intelligence Solution for Human Epidermal Growth Factor Receptor 2 Immunohistochemistry Scoring in Breast Cancer: A Multireader Study — relevance 0.75, similarity 0.31, Keep
13. **R041** — Deep learning based automated HER2 score prediction using immunohistochemistry histopathological images: a dual-center study — relevance 0.75, similarity 0.42, Keep
14. **R006** — Examination of Low ERBB2 Protein Expression in Breast Cancer Tissue — relevance 0.70, similarity 0.20, Keep
15. **R024** — AI-Assisted Scoring Improves Interobserver Agreement in Breast Cancer Biomarker Evaluation — relevance 0.70, similarity 0.35, Keep

## List G — Most likely redundant references

Criteria: unique research value ≤ 0.35 and named overlap with at least one other corpus paper.

1. **R090** — Deep learning-based breast cancer grading and survival analysis on whole-slide histopathology images — unique value 0.15, similarity 0.11; overlaps R091; Exclude
2. **R028** — Determining HER2 Status by Artificial Intelligence: An Investigation of Primary, Metastatic, and HER2 Low Breast Tumors — unique value 0.20, similarity 0.25; overlaps R029, R030, R031, R032; Exclude
3. **R056** — Contrastive and uncertainty-aware nuclei segmentation and classification — unique value 0.20, similarity 0.14; overlaps R052, R057; Exclude
4. **R057** — Keep it accurate and robust: An enhanced nuclei analysis framework — unique value 0.20, similarity 0.15; overlaps R054; Exclude
5. **R060** — A stain color normalization with robust dictionary learning for breast cancer histological images processing — unique value 0.20, similarity NA; overlaps R059; Conditional
6. **R079** — Virtual Immunohistochemistry Staining for Histological Images Assisted by Weakly-supervised Learning — unique value 0.20, similarity 0.10; overlaps R078, R080; Exclude
7. **R080** — ODA-GAN: Orthogonal Decoupling Alignment GAN Assisted by Weakly-supervised Learning for Virtual Immunohistochemistry Staining — unique value 0.20, similarity 0.11; overlaps R078, R079; Exclude
8. **R097** — TRIPOD+AI statement: updated guidance for reporting clinical prediction models that use regression or machine learning methods — unique value 0.20, similarity 0.05; overlaps R096, R098, R099; Conditional
9. **R031** — Artificial intelligence-assisted HER2 interpretation for breast cancers in a multi-laboratory study — unique value 0.25, similarity 0.18; overlaps R028, R029, R030, R032; Exclude
10. **R038** — Immunohistochemical HER2 Recognition and Analysis of Breast Cancer Based on Deep Learning — unique value 0.25, similarity 0.35; overlaps R034, R035, R036; Exclude
11. **R066** — Quantitative assessment of H&E staining for pathology: development and clinical evaluation of a novel system — unique value 0.25, similarity 0.08; overlaps R064; Exclude
12. **R074** — Deep learning-enabled breast cancer endocrine response determination from H&E staining based on ESR1 signaling activity — unique value 0.25, similarity 0.10; overlaps R072, R075; Exclude
13. **R075** — Predicting estrogen receptor status from HE-stained breast cancer slides using artificial intelligence — unique value 0.25, similarity 0.15; overlaps R072, R073, R077; Exclude
14. **R082** — HER2 Score-Aware Virtual Immunohistochemistry via Non-Contrastive Multi-Task Translation — unique value 0.25, similarity 0.24; overlaps R081, R083; Exclude
15. **R091** — Deep learning for fully-automated nuclear pleomorphism scoring in breast cancer — unique value 0.25, similarity 0.20; overlaps R090; Exclude
16. **R008** — Low interobserver agreement among subspecialised breast pathologists in evaluating HER2-low breast cancer — unique value 0.30, similarity 0.19; overlaps R006, R007, R011; Exclude
17. **R039** — Development of a deep-learning model tailored for HER2 detection in breast cancer to aid pathologists in interpreting HER2-low cases — unique value 0.30, similarity 0.29; overlaps R030, R036; Exclude
18. **R050** — Crowdsourcing enables robust cell annotation for breast cancer pathology — unique value 0.30, similarity 0.18; overlaps R049; Exclude
19. **R055** — NuInsSeg: A fully annotated dataset for nuclei instance segmentation in H&E-stained histological images — unique value 0.30, similarity 0.15; overlaps R049; Exclude
20. **R061** — Learnable color space conversion and fusion for stain normalization in pathology images — unique value 0.30, similarity 0.15; overlaps R062, R063; Exclude
21. **R086** — A visual-language foundation model for computational pathology — unique value 0.30, similarity 0.08; overlaps R085, R087; Keep
22. **R087** — A multimodal whole-slide foundation model for pathology — unique value 0.30, similarity 0.11; overlaps R085, R086, R088; Keep
23. **R099** — Reporting guideline for the early-stage clinical evaluation of decision support systems driven by artificial intelligence: DECIDE-AI — unique value 0.30, similarity 0.06; overlaps R096, R098; Conditional
24. **R011** — Interobserver consistency and diagnostic challenges in HER2-ultralow breast cancer: a multicenter study — unique value 0.35, similarity 0.16; overlaps R006, R008, R012; Conditional
25. **R012** — Accuracy of human epidermal growth factor receptor 2 (HER2) immunohistochemistry scoring by pathologists in breast cancer, including the HER2-low cutoff — unique value 0.35, similarity 0.17; overlaps R007, R010, R011; Conditional
26. **R019** — New Automatic Allred Scoring for Breast Cancer Nuclei Detection and Scoring from ER-IHC Stained Images — unique value 0.35, similarity 0.54; overlaps R018, R020; Keep
27. **R032** — Artificial Intelligence (AI)–Assisted Human Epidermal Growth Factor Receptor 2 (HER2) Scoring in Breast Cancer: Diagnostic Agreement and Understanding Discordance — unique value 0.35, similarity 0.26; overlaps R028, R029, R030, R031, R033; Exclude
28. **R040** — Lightweight deep models based on domain adaptation and network pruning for breast cancer HER2 scoring: IHC vs. H&E histopathological images — unique value 0.35, similarity 0.30; overlaps R035, R036; Conditional
29. **R051** — Automated cell annotation and classification on histopathology for spatial biomarker discovery — unique value 0.35, similarity 0.15; overlaps R053; Exclude
30. **R069** — Slideflow: deep learning for digital histopathology with real-time whole-slide visualization — unique value 0.35, similarity 0.26; overlaps R067, R068; Conditional
31. **R073** — Multi-site validation of an AI-based biomarker test for determining ER, PR, and HER2 status from H&E-stained breast cancer slides — unique value 0.35, similarity 0.19; overlaps R072, R075, R077; Conditional
32. **R084** — A foundation model for clinical-grade computational pathology and rare cancers detection — unique value 0.35, similarity 0.10; overlaps R085, R086, R087, R088; Keep
33. **R085** — Towards a general-purpose foundation model for computational pathology — unique value 0.35, similarity 0.10; overlaps R084, R086, R087, R088; Keep

## List H — Unavailable or insufficiently assessed

See `inaccessible_and_unverified_1.md` for details.

1. **R001** — Principles of Analytic Validation of Immunohistochemical Assays: Guideline Update — Abstract only; score 0.09
2. **R002** — Human Epidermal Growth Factor Receptor 2 Testing in Breast Cancer: ASCO–College of American Pathologists Guideline Update — Abstract only; score 0.13
3. **R003** — Endocrine Therapy Omission in Estrogen Receptor–Low (1%-10%) Early-Stage Breast Cancer — Abstract only; score 0.10
4. **R006** — Examination of Low ERBB2 Protein Expression in Breast Cancer Tissue — Abstract only; score 0.20
5. **R008** — Low interobserver agreement among subspecialised breast pathologists in evaluating HER2-low breast cancer — Abstract only; score 0.19
6. **R009** — Immunohistochemical assessment of HER2 low breast cancer: interobserver reproducibility and correlation with digital image analysis — Abstract only; score 0.29
7. **R010** — Development and Validation of a HER2-Low Focused Immunohistochemical Scoring System With High-Interobserver Concordance: The Australian HER2-Low Breast Cancer Concordance Study — Abstract only; score 0.20
8. **R014** — Histopathologic Differential Diagnosis and Estrogen Receptor/Progesterone Receptor Immunohistochemical Evaluation of Breast Carcinoma Using a Deep Learning–Based Artificial Intelligence Architecture — Abstract only; score 0.56
9. **R018** — Multi-Configuration Analysis of DenseNet Architecture for Whole Slide Image Scoring of ER-IHC — Abstract only; score 0.57
10. **R019** — New Automatic Allred Scoring for Breast Cancer Nuclei Detection and Scoring from ER-IHC Stained Images — Abstract only; score 0.54
11. **R022** — PR-IHC-40X: Progesterone Receptor Immunohistochemistry Dataset for Breast Cancer Diagnosis — Abstract only; score 0.57 (renormalised)
12. **R029** — The Role of Artificial Intelligence in Accurate Interpretation of HER2 Immunohistochemical Scores 0 and 1+ in Breast Cancer — Abstract only; score 0.25
13. **R032** — Artificial Intelligence (AI)–Assisted Human Epidermal Growth Factor Receptor 2 (HER2) Scoring in Breast Cancer: Diagnostic Agreement and Understanding Discordance — Abstract only; score 0.26
14. **R033** — Examination of Pathologist–Artificial Intelligence Interactions and Their Impact on Pathologist Accuracy Using Artificial Intelligence–Assisted Scoring of Immunohistochemistry for Human Epidermal Growth Factor Receptor 2 — Abstract only; score 0.26
15. **R044** — Systematic Analysis of Factors Affecting Human Epidermal Growth Factor Receptor 2 Interpretation Consistency: Staining Protocols, Artificial Intelligence-Based Image Standardization, and Classification Criteria — Abstract only; score 0.26
16. **R056** — Contrastive and uncertainty-aware nuclei segmentation and classification — Abstract only; score 0.14 (renormalised)
17. **R060** — A stain color normalization with robust dictionary learning for breast cancer histological images processing — Metadata only; score NA
18. **R061** — Learnable color space conversion and fusion for stain normalization in pathology images — Abstract only; score 0.15
19. **R077** — Toward Accurate Deep Learning-Based Prediction of Ki67, ER, PR, and HER2 Status From H&E-Stained Breast Cancer Images — Abstract only; score 0.20
20. **R079** — Virtual Immunohistochemistry Staining for Histological Images Assisted by Weakly-supervised Learning — Abstract only; score 0.10
21. **R080** — ODA-GAN: Orthogonal Decoupling Alignment GAN Assisted by Weakly-supervised Learning for Virtual Immunohistochemistry Staining — Abstract only; score 0.11 (renormalised)
22. **R086** — A visual-language foundation model for computational pathology — Abstract only; score 0.08
23. **R095** — Mitosis domain generalization in histopathology images — The MIDOG challenge — Abstract only; score 0.17
24. **R096** — Checklist for Artificial Intelligence in Medical Imaging (CLAIM): 2024 Update — Abstract only; score 0.06 (renormalised)
