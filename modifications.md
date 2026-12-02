# DCS_PathIMS IHC Manuscript Modification Register

This register consolidates the modifications discussed for manuscript v10 and its proposed revision. It translates the 74 evaluator answers into specific editorial changes, author-information requests, implementation checks, and analyses, with evidence required to close each item.

The entries are recommendations and unresolved requirements. Recording a modification here does not mean the authors have accepted it or that it has been implemented in the manuscript or software. Missing documentation must not be replaced with assumed facts, default settings, or invented results.

## Document control

| Field | Value |
|---|---|
| Register version | 1.0 |
| Date recorded | 2 December 2026 |
| Manuscript under review | [DCS_PathIMS_IHC_10.docx](Final/DCS_PathIMS_IHC_10.docx) |
| Evaluator questions | [74 evaluator questions](questions/DCS_PathIMS_IHC_10_evaluator_questions.md) |
| Detailed answers | [answer.txt](questions/answer.txt) |
| Coverage | EQ1 through EQ74 |
| Baseline status | Open proposals and evidence requests; no manuscript or software modification is marked complete |
| Priority definitions | Critical, Major, and Minor are retained from the evaluator question file |
| Responsibility | Individual owners and deadlines remain unassigned unless explicitly identified in the source notes |

## Decisions and author input already recorded

| Item | Recorded position | Treatment in this register |
|---|---|---|
| Manuscript framing | A technical development paper focused on completed work was recommended. | Proposed; the final article type and treatment of RQ3 require an author decision. |
| HER2 scope | Removing HER2 from the title and retaining it as exploratory work was recommended. | Proposed; strengthening HER2 remains an alternative if the required evidence is supplied. |
| EQ8 | The question file places cohort counts on hold pending confirmation with Devika. | Preserve the hold; do not infer patients or marker counts from 75 WSIs. |
| EQ15 | The question file places the nucleus-eligibility policy on hold pending confirmation with Devika. | Preserve the hold; denominator validity remains unresolved. |
| EQ14 | The source note attributes an answer to Vishnu. The response describes benign/malignant/none tile review, comparison with AI results, and retraining. | Partial response received. It does not resolve annotator credentials, allocation, blinding, adjudication, or the relationship to four-class nuclear labels. |

## A. Study readiness, novelty, and framing

| ID | Priority | Manuscript location | Required modification | Completion evidence |
|---|---|---|---|---|
| EQ1 | Critical | Whole paper; Abstract; RQ3; Tables 2 and 7 | Describe the work as a development study with preliminary results. If the technical-paper route is selected, move RQ3 to future work and remove the pending agreement-results table. Complete essential cohort and ethics information. If clinical validation remains a main claim, finish that study before presenting its results. | Recorded scope decision; consistent title, abstract, objectives, results, and conclusions; completed essential study documentation. |
| EQ2 | Critical | Sections 2.4, 2.5, and 5.2 | Define the contribution as the IHC extension connecting annotation, four-class ER/PR detection, counts, and inspectable Allred reporting. Acknowledge that the architecture, modal intensity rule, and WSI viewer are established methods. Remove unmeasured speed, cost, usability, and clinical-performance advantages. | Revised contribution statement and evidence supporting each retained comparative claim. |
| EQ3 | Major | Title and highlights | Describe visible detections, counts, and calculation steps as inspectable scoring. Do not imply demonstrated usability or clinical benefit without a reader study. Consider the title “DCS_PathIMS: an integrated web platform for automated ER/PR scoring in breast cancer immunohistochemistry.” | Final title and highlights aligned with available evidence; usability or correction-study results if stronger claims are retained. |
| EQ4 | Major | Highlight 4; Section 4.3; Table 6 | Explain that the worked example produces Allred 3 under both the modal and rounded-mean rules and Allred 5 under the strongest-class rule, without changing the binary call. Label the strongest-class rule as an illustrative sensitivity check. Compare modal and mean-based rules across independent slides before generalising. | Revised example and claims; slide-level comparison results if a broader sensitivity claim is retained. |
| EQ5 | Major | Title; Sections 3.7 and 4.4 | Decide whether to demote HER2 to a secondary section or supplement and remove it from the title. To retain HER2 as a principal contribution, establish provenance, labels, independent per-class evaluation, and a validated slide-level interpretation. | Recorded scope decision and corresponding edits; required HER2 evidence for any retained clinical claims. |
| EQ6 | Major | Relationship to reference 54; cohort; declarations | Disclose how the 75 IHC WSIs relate to the 150-WSI collection described in the 2025 paper. Identify reused patients, slides, text, figures, and platform components. Resolve Dr Tapadia’s authorship according to his contribution to this manuscript. | Patient/slide overlap assessment, explicit prior-work statement, and confirmed authorship decision. |
| EQ7 | Major | Contribution 2; Section 2.5; data availability | Describe the private annotated cohort as a study resource unless it is actually released. Retain a public-resource claim only when distribution permissions, repository, licence, and documentation are established. | Accurate availability statement and, if applicable, a working release with documented permissions. |

## B. Cohort, specimens, and ethics

| ID | Priority | Manuscript location | Required modification | Completion evidence |
|---|---|---|---|---|
| EQ8 | Critical | Section 3.2; Table 2 | **On hold pending Devika’s confirmation.** Record unique patients, WSIs per marker, patient-level marker pairing, collection period, specimen type, and histological distribution. Preserve the distinction between 75 WSIs and an unknown number of patients. | Reconciled cohort manifest and completed Table 2; no inferred equal allocation across markers. |
| EQ9 | Critical | Section 3.2; reference standard | Confirm whether original ER, PR, HER2, and relevant ISH reports exist and can be retrieved under the study permissions. Match reports to the correct specimens and stains. Use only endpoints supported by their detail; binary reports cannot establish exact Allred agreement. | Report inventory, linkage method, permitted-use confirmation, and defined comparison endpoints. |
| EQ10 | Critical | Section 3.2; ethics declaration | Supply committee name, approval or waiver identifier, date, consent determination, institutional data-transfer permissions, de-identification procedure, and linkage-key custody. Do not infer approval from anonymisation or the previous paper. | Institutional documentation covering this study and a consistent ethics and data-handling statement. |
| EQ11 | Major | Section 3.2; Table 2 | Document fixation, cold-ischaemia conditions, antibody clones, staining instruments and protocols, assay controls, and laboratory quality assurance. Identify historical information that cannot be recovered instead of substituting typical values. | Laboratory records or an explicit account of unavailable variables and their implications. |
| EQ12 | Major | Section 3.2 | Specify inclusion/exclusion criteria, collection dates, consecutive versus convenience or enriched sampling, exclusions and reasons, and reference-score distributions by marker. Disclose deliberate enrichment of borderline or low-expression cases. | Cohort selection description, exclusion accounting, and marker-specific case distributions. |
| EQ13 | Minor | Sections 1 and 3.2 | Replace or qualify the unverified 8–12 GB estimate with measurements from the actual cohort, including pixel dimensions, compression, pyramid structure, and specimen type. | Measured file-size distribution and acquisition metadata. |

## C. Annotation and reference standard

| ID | Priority | Manuscript location | Required modification | Completion evidence |
|---|---|---|---|---|
| EQ14 | Critical | Section 3.4 | Expand Vishnu’s partial response to identify annotator specialty, experience, breast-pathology expertise, tile allocation, exposure to AI predictions, and adjudication. Explain how benign/malignant/none tile review relates to four-class nuclear annotation. Exclude cases used for iterative retraining from an untouched test set. | Annotation workflow and annotator records; documented separation of training feedback from final evaluation. |
| EQ15 | Critical | Sections 3.4 and 5.7(3) | **On hold pending Devika’s confirmation.** Establish whether annotations include invasive tumour, benign epithelium, DCIS, stroma, and lymphocytes. Define the clinical denominator using eligible invasive tumour nuclei. Do not infer cell composition solely from the number of negative detections. | Confirmed eligibility policy and evidence that the scoring denominator follows it. |
| EQ16 | Major | Section 3.4 | State the actual definitions of weak, moderate, and strong intensity, including reference images, written criteria, optical-density thresholds, or calibration sessions if used. If labels relied on visual judgement, say so. Describe later calibration as new work. | Original annotation instructions or an explicit account of the original labelling method. |
| EQ17 | Major | Sections 3.3 and 3.4 | Verify whether annotators viewed raw or normalised images. Describe annotation, training, evaluation, and inference image transformations separately. | Image provenance and matching descriptions of all four stages. |
| EQ18 | Major | Section 3.4 | Audit exhaustive labelling of eligible nuclei, supply original nucleus counts per class and marker, and document the class-number map. If labels are incomplete, explain appropriate treatment of unlabelled regions or objects in evaluation. Keep augmented copies separate from original counts. | Annotation audit, class-count table, label map, and evaluation policy. |
| EQ19 | Major | Section 3.4 | Record how many patients and WSIs contributed annotations and how tiles or regions were selected, including random sampling, systematic sampling, or hotspots. | Tile-to-slide-to-patient manifest with marker and selection method. |
| EQ20 | Major | Section 3.4 | Measure inter-reader and repeat-reader agreement on a shared, independently annotated subset spanning intensity levels and difficult tissue. Define a washout period for repeat readings. Report detection disagreement separately from class agreement among matched nuclei. | Prespecified reading procedure and agreement results with sample sizes and uncertainty. |

## D. Data partitioning and leakage

| ID | Priority | Manuscript location | Required modification | Completion evidence |
|---|---|---|---|---|
| EQ21 | Critical | Section 3.5; Tables 3 and 5 | Partition by patient before augmentation, keeping related slides and markers together. Augment training data only. Audit original-tile families and patient overlap, retrain, and replace the reported evaluation with independent results. Until then, label 0.98 mAP and 94% accuracy as development results. Treat count inconsistencies as evidence requiring an audit, not a complete reconstruction of leakage. | Verified patient-separated manifests, augmentation lineage, retraining records, and new evaluation results. |
| EQ22 | Critical | Sections 3.6 and 3.10 | Recover validation-set membership and checkpoint-selection criteria. If the test set guided model selection, treat it as validation data and establish a new untouched test set. | Training configuration, checkpoint logs, and documented separation of model selection from testing. |
| EQ23 | Major | Section 4.3; Figure 5 | Verify whether the worked-example patient or slide contributed to training. Until verified, identify the example as an illustration of the calculation and interface. | Patient/slide membership check and an accurate figure caption. |
| EQ24 | Major | Sections 3.5 and 3.7; Table 3 | Reconcile original HER2 counts by class with augmentation, filtering, balancing, and split counts. The overall totals reconcile, but exactly four images per original do not explain 11,625 augmented images in every class. Replace the blanket statement that balanced testing inflates accuracy with an explanation of changed class weighting and prevalence. | Per-class data accounting and a transparent sampling/balancing description. |
| EQ25 | Major | Table 3; PR results | Assess PR adequacy using independent patients, slides, and case spectrum rather than 592 original tiles or the implied 89 original test tiles alone. Report PR separately with uncertainty; use exploratory wording where justified. Prioritise additional independent cases if more data are needed. | Patient-level PR sample description, per-marker results, and justified limitations. |

## E. Preprocessing

| ID | Priority | Manuscript location | Required modification | Completion evidence |
|---|---|---|---|---|
| EQ26 | Major | Figure 2; Sections 3.3 and 3.8 | Confirm whether Reinhard normalisation actually runs at inference and identify the reference-image configuration. Resolve differences between the diagram and the written procedure. | Verified processing configuration and consistent methods and figure descriptions. |
| EQ27 | Major | Sections 3.3 and 3.8 | Specify the training tissue filter and inference file-size filter, including encoding settings. Measure sparse tissue incorrectly discarded. Do not treat compressed file size as equivalent to tissue content; consider a consistent validated content-based rule. | Filter parameters, exclusion audit, and documented rationale for any differences. |
| EQ28 | Major | Section 5.5 | Compare no normalisation, Reinhard, and any proposed alternative on identical patient partitions. Evaluate positive-percentage and intensity agreement as well as detection performance. Present normalisation as an unvalidated development choice until this analysis is complete. | Controlled ablation results and revised claims about normalisation. |
| EQ29 | Minor | Section 3.5 | Recover all online and offline augmentation settings, including any HSV or stain transformations. Do not infer run settings from software defaults. Assess whether colour transformations preserve intensity labels. | Saved hyperparameters and a complete augmentation description. |

## F. ER and PR model development and evaluation

| ID | Priority | Manuscript location | Required modification | Completion evidence |
|---|---|---|---|---|
| EQ30 | Major | Section 3.6 | Record the actual training input size and rationale for n6 rather than n. Clarify that the source tile size does not establish the training input size and that P6 is not inherently limited to 1280 pixels. Compare accuracy, speed, and memory if an architectural advantage is claimed. | Training configuration, model-selection rationale, and any claimed comparative measurements. |
| EQ31 | Critical | Sections 3.6 and 5.4 | Add a colour-deconvolution/positive-cell baseline and, if feasible, another detector. Use identical independent patients and eligible tumour regions, tune on validation data, and compare scoring endpoints as well as detection. | Reproducible baseline methods and a fair comparison on the corrected test set. |
| EQ32 | Critical | Section 4.2; Table 5 | Report ER and PR separately, with class support, per-class AP, precision/recall, detection confusion matrices including unmatched and missed objects, and patient-clustered confidence intervals. Do not reconstruct these from aggregate mAP. | Labels and predictions from the corrected evaluation; complete per-marker and per-class results. |
| EQ33 | Critical | Section 3.10 | Add predicted-versus-reference comparisons for class counts, positive percentage, PS, IS, and total score. Report percentage-point error, agreement, and an appropriate Bland–Altman analysis where justified. Use existing annotations only where eligible tumour nuclei are adequately labelled; distinguish tile/region results from WSI validation. | Count exports, valid reference annotations, and analyses tied directly to the scoring outputs. |
| EQ34 | Major | Section 3.8 | Document why confidence 0.5 was selected. Examine 0.3, 0.4, 0.5, and 0.6 and report changes in counts, percentage, score, and ER category. Select the operating threshold on validation data and freeze it for testing. | Threshold-sensitivity results and a documented selection rule. |
| EQ35 | Major | Section 3.6 | Preserve the reported combined pretrained ER/PR model, 800 epochs, and approximately 16-hour training duration as reported facts. Add weight source, hardware, input size, batch size, optimiser, learning rate and schedule, seed, and checkpoint rule. State whether repeated seeds were used and report variability if additional runs are performed. | Original run artefacts and reproducible settings; repeat-run results only if actually obtained. |
| EQ36 | Major | Sections 3.8 and 5.7(4) | Confirm tile overlap and cross-tile duplicate handling. Audit border nuclei for missed or fragmented detections and quantify their effect on positive percentage. Evaluate overlap with centre assignment or validated deduplication if needed. | Documented boundary policy and a measured border-error analysis. |
| EQ37 | Major | Results; failure figure | Add representative held-out failure tiles involving relevant tissue confounders and artefacts, with reference labels, predictions, and scoring consequences. Include approximately 4–6 examples where available and quantify failure frequencies. | Reviewed failure examples linked to independent cases and an accompanying error summary. |
| EQ38 | Minor | Section 3.6; Discussion | Explain YOLOv5n6 as the chosen engineering implementation. Support a speed advantage with inference measurements on stated hardware, or remove the comparative claim. Do not equate model age with performance. | Accurate rationale and measured support for any retained speed comparison. |

## G. HER2 model

| ID | Priority | Manuscript location | Required modification | Completion evidence |
|---|---|---|---|---|
| EQ39 | Critical | Section 3.7 | Define the folder-to-class mapping and whether labels describe each tile’s membrane pattern or are inherited from the parent slide. Identify inherited labels as weak supervision. Define treatment of tumour-free tiles without automatically assigning HER2 0. Retain a clear distinction between tile prediction and clinical slide interpretation. | Written labelling protocol, class map, and tumour-eligibility policy. |
| EQ40 | Critical | Section 3.7 | Establish KMIT_HER2 source patients, slides, institutions, and relationship to the 75-WSI cohort. Do not assume common provenance from its use in the same platform. | Complete provenance manifest and reconciled patient/slide counts. |
| EQ41 | Major | Sections 2.2 and 3.7 | State the actual DenseNet-121 selection rationale and training settings. Treat dense feature reuse as a methodological motivation, not proof of superiority. Compare with another backbone if a comparative claim is retained. | Recorded rationale and configuration; matched evaluation for any claimed advantage. |
| EQ42 | Major | Section 4.4; Table 5 | Add the confusion matrix, class support, per-class performance, and uncertainty, including errors between 0 and 1+. Update the treatment-context discussion to acknowledge the specified HER2-ultralow indication and the inability of this four-class model to resolve that subgroup. | Independent per-class results and clinical wording supported by the cited indication. |
| EQ43 | Minor | Figure 7 | Verify whether the coloured boxes are tile outlines. If so, replace wording that implies detected cells with “tile outlines indicate predicted class.” | Confirmed rendering behaviour and a matching caption. |
| EQ44 | Minor | Section 3.8 | Explain how 512-pixel DZI tiles become HER2 inputs: separate extraction, cropping, resizing, padding, or another verified operation. State network input size, physical field of view, and consistency between training and inference. | Actual transformation configuration and a consistent pipeline description. |

## H. Allred calculation and clinical reporting

| ID | Priority | Manuscript location | Required modification | Completion evidence |
|---|---|---|---|---|
| EQ45 | Critical | Section 3.9; report interface | Verify the implemented behaviour when Allred is at least 3 but positive tumour nuclei are below 1%. Make the percentage-based ER category primary: below 1% negative, 1–10% ER Low Positive, and above 10% positive, assuming an adequate assay. Report Allred separately and flag discordance for review. | Verified scoring logic and consistent manuscript/interface reporting using an eligible tumour denominator. |
| EQ46 | Major | Section 3.9; Table 7 | Replace “ER/PR-low agreement” with marker-specific endpoints. Reserve the guideline ER Low Positive category and comment for ER. If PR-low is used locally, define it explicitly as a local convention. | Revised table, clinical wording, and confirmation of the laboratory’s reporting practice. |
| EQ47 | Critical | Sections 3.9 and 5.7(3) | Establish whether the platform supports invasive-tumour ROI selection. Recognise that tumour regions can contain non-tumour cells; combine region restriction with eligible-cell identification or sufficiently precise manual inclusion/exclusion. | Demonstrated ROI behaviour and a verified method for excluding ineligible nuclei. |
| EQ48 | Minor | Section 3.9; proportion-score table | Specify continuous bins using unrounded percentages: PS0 at 0%; PS1 above 0% and below 1%; PS2 at 1–10%; PS3 above 10% through 33%; PS4 above 33% through 66%; PS5 above 66%. Under these manuscript bins, 10.5% maps to PS3 and 66.5% to PS5. Define N=0 as unscorable. | Code checked against documented boundaries and consistent report labels. |
| EQ49 | Major | Figure 5; report interface | Fill Total Cells with 144,091 for the supplied example, show 3,067 positives and 2.1285% before display rounding, and describe modal intensity as weak with Allred 3. Show an ER Low Positive interpretation only with a valid tumour-only denominator and adequate controls. Recapture the figure after correction. | Checked calculations, corrected explanation text, and a current screenshot. |
| EQ50 | Minor | Section 5.3; quality control | Add or explicitly propose a review/unscorable mechanism for inadequate tumour counts, poor controls, artefacts, and unstable borderline outputs. Do not apply an arbitrary positive-cell floor that silently changes genuine low expression to negative. | Defined quality-control behaviour and justification/validation of any numerical threshold. |

## I. Validation design and statistics

| ID | Priority | Manuscript location | Required modification | Completion evidence |
|---|---|---|---|---|
| EQ51 | Critical | Section 3.10 | Choose the validation sample size from a primary endpoint, desired precision, independent patient count, clustering, and subgroup requirements. The examples of about 139 observations at 90% agreement and 385 at 50% agreement for approximate ±5-point precision are illustrative normal-approximation calculations, not an adopted study design. | Prespecified sample-size rationale and feasible patient/slide recruitment or selection plan. |
| EQ52 | Major | Section 3.10 | Define independent pathologist reads, AI blinding, access to clinical information, reader independence from training annotation, and adjudication. Use historical reports as an appropriate comparator where justified. Avoid undefined averaging of ordinal Allred scores. | Written reading protocol and a reproducible reference-standard rule. |
| EQ53 | Major | Introduction; Abstract; efficiency claims | Remove unmeasured claims of time saving or conduct a manual-versus-assisted reading study accounting for case comparability, order, and recall. Separate active reading time from upload, computation, and total elapsed time. | Timing results and study procedure, or appropriately restrained wording. |
| EQ54 | Major | Statistical methods and all results | Add confidence intervals after correcting the split. Resample by patient where multiple slides belong to one patient, retaining their related observations together. Specify the bootstrap procedure and number of resamples. Do not present confidence intervals as a remedy for leakage or inadequate independent sample size. | Documented uncertainty method and intervals for the reported endpoints. |

## J. Platform, deployment, and governance

| ID | Priority | Manuscript location | Required modification | Completion evidence |
|---|---|---|---|---|
| EQ55 | Major | Section 3.11 | Record actual server/GPU hardware, operating system, software and library versions, code version, and execution settings. Measure conversion, filtering, inference, aggregation, rendering, and upload-to-report time with slide sizes and tile counts. | Reproducible environment specification and measured processing times. |
| EQ56 | Major | Section 3.8; governance | Document verified authentication, roles, audit logging, encryption, hosting, retention, deletion, and de-identification controls. Obtain institutional assessment of applicable data-protection obligations, including phased DPDP commencement. Avoid unsupported compliance claims. | Current control description and institutionally supported applicability/compliance statement. |
| EQ57 | Minor | Section 3.8; scalability | Measure storage for the original WSI, viewing pyramid, composite, prediction pyramid, and metadata. Do not assume a fixed doubling or another 8–12 GB. Treat coordinate overlays over the original pyramid as a proposed optimisation unless implemented and measured. | Measured storage breakdown and an accurate description of the implemented rendering approach. |
| EQ58 | Minor | Sections 2.4 and 5.6 | State actual LIS integration and DICOM WSI support. Keep unimplemented features in future work. Record model, preprocessing, threshold, scoring-rule, and analysis-date information in reports when version stamping is implemented. | Demonstrated integrations and report provenance, or explicit statements of current limitations. |
| EQ59 | Major | Declarations; intended use | Confirm actual research deployment and intended use. Describe the system as a research prototype where accurate; do not imply undocumented regulatory approval or assume a research-use label determines regulatory applicability. | Author/institution confirmation and an accurate intended-use and regulatory-status statement. |
| EQ60 | Major | Code and model availability | State whether code and weights are currently released, restricted, or planned. Supply repository/access route and licence where available. Include versioned inference settings, class maps, and scoring logic in any reproducible release. | Working release/access information or an explicit and accurate restriction statement. |

## K. Related work and reference corrections

| ID | Priority | Manuscript location | Required modification | Completion evidence |
|---|---|---|---|---|
| EQ61 | Critical | Section 2.1; Table 1; Section 5.2 | Add Lin et al. 2024 ISCAS-Net as a close comparator: 37 ER WSIs, 59.46% exact Allred agreement, 83.78% therapy agreement, and 11 minutes per WSI versus 1.72 hours. Distinguish those endpoints from detection mAP. Do not assert patient reuse solely from shared authorship. | Accurate citation and contextual comparison in the related-work table and discussion. |
| EQ62 | Major | Section 2.2 | Select the HER2 studies most relevant to observer variability, low/ultralow expression, independent validation, and slide interpretation. Scale coverage to the final HER2 scope; do not include references merely because they are currently unused. | Focused literature synthesis supporting retained HER2 claims. |
| EQ63 | Major | Related work; Section 5.4 | Correct any suggestion that the ER/PR detector was trained from scratch. Position the work against pathology foundation models and the universal IHC analyser. Treat suitability for IHC intensity and cell counting as an empirical question; add a baseline only if it can be evaluated fairly. | Accurate pretraining statement, focused positioning paragraph, and results for any claimed comparison. |
| EQ64 | Minor | Section 3.1 | Explain why CLAIM and STARD-AI fit the relevant development and diagnostic-evaluation components. Assess TRIPOD+AI applicability to individual diagnostic prediction and DECIDE-AI applicability to actual-user clinical evaluation. Do not equate checklist selection with study validation. | Scope-based reporting-guideline explanation and an honest completion checklist. |
| EQ65 | Minor | References | Replace preprints with verified final publications where available, preserve genuine preprint labels, and avoid treating online-first publication as inherently inferior. Retain Jha et al. as arXiv:2406.10893 unless a subsequent publication is established. | Updated bibliographic records with publication status verified individually. |
| EQ66 | Minor | References 49 and 58; bibliography | Correct Reinhard et al. to 21(5):34–41 and the author surname to Ashikhmin. Use 1815–1824 for the cited CVF BCI proceedings record, resolving any publisher-pagination discrepancy consistently. Verify remaining references separately rather than claiming all 90 have already been audited. | Corrected entries and a record of the wider reference checks actually completed. |
| EQ67 | Minor | Introduction | Omit the exact 60% late-stage statistic until a suitable primary source supports the population, period, and stage definition. Do not substitute South Asia for India or locally advanced disease for combined stage III/IV. | Matched primary evidence for any retained statistic, or removal of the unsupported number. |
| EQ68 | Major | Literature review planning | Conduct a structured relevance and overlap review using the framework in DOC/prompt.txt, prioritising direct competitors and evidence supporting core claims. Keep relevance distinct from similarity, and do not represent similarity scores as plagiarism percentages. | Completed evidence-based reference review; no claim that this register itself performs that analysis. |

## L. Writing, figures, and submission information

| ID | Priority | Manuscript location | Required modification | Completion evidence |
|---|---|---|---|---|
| EQ69 | Minor | Title; Abstract; abbreviations | Use “DigiClinics Pathology Imaging Platform” as the descriptive name supported by the earlier paper. Obtain owner confirmation before inventing a letter-by-letter expansion of DCS or IMS. | Consistent naming and a confirmed formal expansion if one is supplied. |
| EQ70 | Minor | Sections 3.2 and 3.7 | Use a common DC-IHC naming scheme only after confirming common provenance, with explicit ER, PR, and HER2 subsets. Retain a distinct name for KMIT_HER2 if it is a separate collection. | Dataset terminology aligned with the verified provenance manifest. |
| EQ71 | Minor | Figures 1, 4, and 6–8 | Add scale bars derived from verified micrometres-per-pixel metadata and displayed image scale. Add explicit class legends and redundant labels or line styles for accessibility. Do not derive scale bars from “40×” alone. | Calibrated figure exports and readable, accessible legends. |
| EQ72 | Minor | Figures 3 and 5 | Recapture the corrected current interface with sufficient pixel dimensions, readable text, and identifiers removed. Apply the target journal’s artwork requirements; changing DPI metadata alone does not improve image quality. | Final captures checked at intended publication size after implementation corrections. |
| EQ73 | Major | Section 5.7; Abstract; Conclusions | Align the tone and claims with completed evidence after resolving partitioning, denominator validity, cohort documentation, and reporting behaviour. Preserve substantive limitations and distinguish completed work from future work. | Consistent scope and conclusions supported by the final results. |
| EQ74 | Critical | Author information and declarations | Confirm author names/order, affiliations, corresponding-author details, ORCIDs where available, CRediT roles, funding/material support, competing interests, acknowledgements, and Dr Tapadia’s authorship. Update AI-assistance disclosure to reflect actual manuscript preparation. Do not carry forward “no funding” or “no conflicts” without confirmation. | Author-confirmed front matter and declarations appropriate to the target journal. |

## Recommended order of work

1. Resolve the article scope, HER2 scope, cohort provenance, ethics documentation, and annotation eligibility.
2. Establish the patient-level dataset manifest, independent partitions, reference standard, and reproducible preprocessing and scoring rules.
3. Complete retraining, baselines, count-based evaluation, sensitivity analyses, and uncertainty estimation using the corrected data design.
4. Complete any retained reader-agreement or efficiency study; otherwise describe those studies as future work and remove pending result claims.
5. Update related work, references, platform documentation, declarations, and figures to match the verified implementation and results.
6. Reconcile the abstract, highlights, tables, discussion, and conclusions with the final scope and evidence.

## Sources supporting the recorded modifications

These links preserve the supporting material cited in the earlier answers. They do not represent a new comprehensive literature or regulatory review.

| Related entries | Source |
|---|---|
| EQ6 and EQ69 | [Earlier DCS_PathIMS paper in the local reference collection](documents/reference_sources_1/R016.md) |
| EQ30 | [Ultralytics YOLOv5 P6 architecture](https://github.com/ultralytics/yolov5/blob/master/models/hub/yolov5-p6.yaml) |
| EQ42 | [FDA HER2-low and HER2-ultralow indication](https://www.fda.gov/drugs/cancer-approvals/fda-approves-fam-trastuzumab-deruxtecan-nxki-unresectable-or-metastatic-hr-positive-her2-low-or-her2) |
| EQ45 | [ASCO/CAP ER and PR guideline](https://pubmed.ncbi.nlm.nih.gov/31928404/) |
| EQ46 | [CAP ER and PR update recommendations](https://documents.cap.org/documents/erpgr_updates.pdf) |
| EQ56 | [Digital Personal Data Protection Rules 2025](https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf) |
| EQ61 | [ISCAS-Net institutional publication record](https://waseda.elsevierpure.com/ja/publications/new-automatic-allred-scoring-for-breast-cancer-nuclei-detection-a/) |
| EQ63 | [Universal immunohistochemistry analyser](https://www.nature.com/articles/s41698-024-00770-z) |
| EQ64 | [TRIPOD+AI source](documents/reference_sources_1/R097.md) and [DECIDE-AI source](documents/reference_sources_1/R099.md) |
| EQ65 | [Jha et al. preprint](https://arxiv.org/abs/2406.10893) |
| EQ66 | [Reinhard publication record](https://research-information.bris.ac.uk/en/publications/color-transfer-between-images/) and [BCI CVF proceedings record](https://openaccess.thecvf.com/content/CVPR2022W/CVMI/html/Liu_BCI_Breast_Cancer_Immunohistochemical_Image_Generation_Through_Pyramid_Pix2pix_CVPRW_2022_paper.html) |
| EQ68 | [Reference-comparison framework](DOC/prompt.txt) |

## Recording subsequent modifications

For each further author-supplied modification, retain the relevant EQ identifier and record the date, contributor, exact decision or factual clarification, affected manuscript location, supporting evidence, and implementation status. Add a separate identifier for changes that do not map to an existing EQ. Preserve the previous decision when a later instruction supersedes it.

Use **Proposed**, **Awaiting information**, **On hold**, **Confirmed**, **Implemented**, or **Verified** as applicable. A confirmed instruction or fact is not automatically an implemented change. Mark an item verified only after the revised manuscript, software behaviour, or analysis has been checked against its completion evidence.

## Revision history

| Version | Date | Change | Status |
|---|---|---|---|
| 1.0 | 2 December 2026 | Consolidated EQ1–EQ74 into a structured modification register, retaining priorities, existing author notes, evidence requirements, dependencies, and source links. | Documentation complete; proposed manuscript and software changes remain open. |
