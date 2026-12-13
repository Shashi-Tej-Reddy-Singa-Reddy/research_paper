# Evaluator questions — DCS_PathIMS_IHC_10

Questions a journal editor or peer reviewer is likely to raise on manuscript **v10** (27 Oct 2026), with where in the paper each one arises, why it matters, and what we need from the authors. Answers feed **v11**.

**74 questions** — 19 Critical (likely rejection if unanswered), 38 Major, 17 Minor. Where a question overlaps an existing author query in v10, the AQ number is given; answering either answers both.

Fill in the **Answer** lines (or use the .docx version of this file, which has answer boxes).

## Critical questions at a glance

| ID | Where | Question |
|---|---|---|
| EQ1 | Whole paper | Is this a finished study or a protocol? |
| EQ2 | §2.4, §2.5, §5.2 | What is new? |
| EQ8 | §3.2, Table 2 | How many patients, and how many WSIs per marker? confirm with devika mam (on hold EQ8) |
| EQ9 | §3.2 | Do the 75 cases have their original clinical ER/PR/HER2 reports (Allred or %, HER2 0–3+, ISH where done)? |
| EQ10 | §3.2 | Ethics committee name, approval/waiver number and date, consent handling, and data-transfer agreements between BIACH&RI, TDC and KMIT/NGIT. |
| EQ14 | §3.4 | Who are the three annotators (specialty, years, breast pathology)? answered by vishnu |
| EQ15 | §3.4, §5.7(3) | Which nuclei were boxed: invasive tumour only, or also stroma, lymphocytes, normal ducts and DCIS? confirm with devika mam (on hold EQ15) |
| EQ21 | §3.5, Table 3 | Splits were made at tile level, and augmented copies cross between train and test for ER and HER2. Why should we believe 0.98 mAP and 94% accuracy? |
| EQ22 | §3.6, §3.10 | Was there a separate validation set? |
| EQ31 | §3.6, §5.4 | There are no baselines. How does the detector compare with another detector (e.g. YOLOv8/11 or RT-DETR), with a classical DAB colour-deconvolution plus threshold method (e.g. QuPath positive cell detection), or with a published model? |
| EQ32 | §4.2, Table 5 | mAP 0.98 is very high for four intensity classes where pathologists themselves disagree on weak vs moderate. Where are per-class AP, the confusion matrix and the CIs? |
| EQ33 | §3.10 | Why evaluate mAP rather than the quantity that drives the score? |
| EQ39 | §3.7 | What does a HER2 tile label mean clinically? |
| EQ40 | §3.7 | Where does KMIT_HER2 come from? |
| EQ45 | §3.9 | Allred ≥ 3 is reported as 'positive', but a slide with P < 1% (PS 1) and moderate or strong intensity (IS 2–3) totals 3–4, which is Allred-positive yet ER-negative under ASCO/CAP (< 1%). What does the platform report in that case? |
| EQ47 | §3.9, §5.7(3) | The denominator includes non-tumour nuclei. Can a pathologist outline the invasive tumour region on the platform before scoring, so that only nuclei inside it are counted? |
| EQ51 | §3.10 | Sample size: how many held-out patients and slides, with what justification (power or CI width)? |
| EQ61 | §2.1 | Directly competing work is missing: Lin et al. 2024 (ISCAS-Net, R019) reported 59.46% exact Allred agreement and 83.78% therapy agreement on 37 ER WSIs, cutting processing time from 1.72 h to 11 min per WSI. It is the same task, probably by the same Malaysian group and cohort. |
| EQ74 | Declarations | CRediT roles, competing interests (any role or equity in DigiClinics, TDC or Morphle? |

## A. Readiness, novelty and framing

*What an editor decides in the first ten minutes, often before peer review.*

### EQ1 · Critical · Whole paper

**Evaluator asks:** Is this a finished study or a protocol? Table 2 is entirely 'pending', Table 7 is 'pending', RQ3 is unanswered, and the abstract says agreement 'is pending'.

**Why it matters:** Most journals desk-reject manuscripts that contain planned results. This is the single biggest risk.

**What we need from you:** Decide: (a) run the agreement study before submission, (b) drop RQ3 and reframe as a development/technical paper, or (c) target a venue that takes software or technical notes. Tell us which. *(Linked: AQ1, AQ5, AQ28, AQ33)*

**Answer:** 

### EQ2 · Critical · §2.4, §2.5, §5.2

**Evaluator asks:** What is new? The platform was published in 2025 [54], QuPath already does annotation and biomarker scoring [51], and the most-frequent-class intensity rule is already used in [23, 25, 26]. Beyond engineering, what does this paper add that a reader cannot get elsewhere?

**Why it matters:** 'Incremental over the authors' own prior work' is a standard reason to reject.

**What we need from you:** List what only you have, e.g. an Indian single-centre IHC cohort, Morphle scanner data, an end-to-end pipeline from annotation to report, speed, cost or deployment in a real lab. Do you have any measured evidence (time saved, pathologist feedback, live deployment)?

**Answer:** 

### EQ3 · Major · Title, highlights

**Evaluator asks:** 'Traceable' is in the title and three highlights, but traceability is a design feature that is never measured. How do you show it helps?

**Why it matters:** Reviewers challenge headline claims that rest only on a description.

**What we need from you:** Do you have any pathologist feedback, a usability score (e.g. SUS), or cases where a pathologist used the overlay to correct a score? If not, we soften the title.

**Answer:** 

### EQ4 · Major · Highlight 4, §4.3, Table 6

**Evaluator asks:** The 'two-point shift' rests on one slide, and on a 'strongest class present' rule that no guideline uses. Isn't this a straw man?

**Why it matters:** n = 1 and a non-standard comparator invite the criticism that the example was cherry-picked.

**What we need from you:** Can you run the three intensity rules on all ER/PR slides (counts already exist), so that we report how often the total or category changes?

**Answer:** 

### EQ5 . Major · Title, §3.7, §4.4

**Evaluator asks:** Why is HER2 in the title? HER2 is tile classification only, with no slide-level result, no ISH, an unclear dataset origin and no per-class results.

**Why it matters:** A weak secondary task drags down the reviewers' view of the main one.

**What we need from you:** Decide: strengthen HER2 (slide-level rule, per-class metrics, 0 vs 1+ analysis) or demote it to a short secondary section or supplement and take it out of the title. *(Linked: AQ25, AQ26)*

**Answer:** 

### EQ6 · Major · Whole paper vs [54]

**Evaluator asks:** How does this paper relate to your 2025 paper? That paper describes the same DigiClinics dataset (150 WSIs, BIACH&RI → TDC, Morphle, H&E and IHC), the same YOLOv5 box-annotation workflow and similar mAP (0.97 on DC-mitosis). Is there text or data overlap?

**Why it matters:** Journals run similarity checks, and the platform description in §3.8 will be compared against [54]. Dr Rohit Tapadia is an author of [54] but is only acknowledged here.

**What we need from you:** Confirm the 75 IHC WSIs are not reported in [54], explain how they relate to the 150, and confirm the authorship decision for Dr Tapadia. *(Linked: AQ2, AQ10)*

**Answer:** 

### EQ7 · Major · Contribution 2, §2.5

**Evaluator asks:** Is the annotated ER/PR dataset a contribution if nobody else can access it?

**Why it matters:** Unreleased data is a study resource, not a contribution.

**What we need from you:** Will you release it (where, licence)? If not, we reword contribution 2. *(Linked: AQ8, AQ37)*

**Answer:** 

## B. Cohort, specimens and ethics

*Clinical and pathology reviewers check these before anything else.*

### EQ8 · Critical · §3.2, Table 2

**Evaluator asks:** How many patients, and how many WSIs per marker? Are 75 WSIs split across three markers (about 25 each)? Are the ER, PR and HER2 slides from the same patients?

**Why it matters:** Per-marker sample size decides how credible every result is.

**What we need from you:** Fill Table 2: patients, WSIs per marker, period, specimen type, histological type. *(Linked: AQ13)*

**Answer:** 

### EQ9 · Critical · §3.2

**Evaluator asks:** Do the 75 cases have their original clinical ER/PR/HER2 reports (Allred or %, HER2 0–3+, ISH where done)?

**Why it matters:** If they do, those reports can serve as a slide-level reference standard now, which may answer RQ3 without a new study (subject to ethics).

**What we need from you:** Yes/no. If yes, can they be retrieved with ethics approval? *(Linked: AQ28)*

**Answer:** 

### EQ10 · Critical · §3.2

**Evaluator asks:** Ethics committee name, approval/waiver number and date, consent handling, and data-transfer agreements between BIACH&RI, TDC and KMIT/NGIT.

**Why it matters:** No journal will review without this.

**What we need from you:** Provide the approval details. Also: is the data handling compliant with India's Digital Personal Data Protection Act 2023? *(Linked: AQ9, AQ12)*

**Answer:** 

### EQ11 · Major · §3.2

**Evaluator asks:** Pre-analytical conditions: fixation type and time, cold ischaemia time, antibody clones, staining platform, on-slide controls, and external quality assessment (e.g. UK NEQAS or CAP).

**Why it matters:** ASCO/CAP ER/PR and HER2 guidelines make these mandatory for valid IHC. Pathology reviewers ask every time.

**What we need from you:** Give what TDC can document. *(Linked: AQ13)*

**Answer:** 

### EQ12 · Major · §3.2

**Evaluator asks:** Inclusion/exclusion criteria and case spectrum. Were slides chosen to cover negative, ER-low, borderline and strongly positive cases, or were they consecutive?

**Why it matters:** Spectrum bias inflates accuracy, and STARD-AI requires this information.

**What we need from you:** Describe how cases were selected and the pathologist score distribution. *(Linked: AQ11)*

**Answer:** 

### EQ13 · Minor · §3.2, §1

**Evaluator asks:** Is the 8–12 GB per WSI measured on these biopsy slides? Core biopsies are usually much smaller than resections.

**Why it matters:** A figure that looks implausible undermines the rest.

**What we need from you:** Give the actual size range (and the pixel dimensions) of these files. *(Linked: AQ45)*

**Answer:** 

## C. Annotation and reference standard

*Computational pathology reviewers start here.*

### EQ14 · Critical · §3.4

**Evaluator asks:** Who are the three annotators (specialty, years, breast pathology)? Did each tile get one annotator or several? How were disagreements resolved?

**Why it matters:** A single-reader reference with no agreement measure is a standard criticism.

**What we need from you:** Answer AQ15. If tiles were annotated once, say so. *(Linked: AQ15)*

**Answer:**  Each and every tile is marked as either benign, malignant, or none. After marking every tile with the AI result, we correlate and decide the accuracy, and we also use this input to retrain our models. 

### EQ15 · Critical · §3.4, §5.7(3)

**Evaluator asks:** Which nuclei were boxed: invasive tumour only, or also stroma, lymphocytes, normal ducts and DCIS? The worked example has 141,024 negative nuclei, which suggests every nucleus was counted.

**Why it matters:** Allred and ASCO/CAP score invasive tumour cells only. If non-tumour nuclei are counted, P is diluted and the score is wrong by design.

**What we need from you:** State the annotation rule exactly. *(Linked: AQ16)*

**Answer:** 

### EQ16 · Major · §3.4

**Evaluator asks:** How were weak, moderate and strong defined: reference images, written criteria, or DAB optical-density thresholds? Was there a calibration session?

**Why it matters:** Intensity is the least reproducible part of IHC scoring, and reviewers will ask how the labels were made consistent.

**What we need from you:** Describe any criteria or calibration used. *(Linked: AQ18)*

**Answer:** 

### EQ17 · Major · §3.4

**Evaluator asks:** Were annotations made on raw tiles or on Reinhard-normalised tiles?

**Why it matters:** Normalisation changes the brown DAB colour that defines intensity. Labels made on normalised tiles are a different reference.

**What we need from you:** Which one? *(Linked: AQ14)*

**Answer:** 

### EQ18 · Major · §3.4

**Evaluator asks:** Was every nucleus in each tile annotated (exhaustive), or only some?

**Why it matters:** Non-exhaustive labels make precision and mAP meaningless.

**What we need from you:** Answer, and give the number of annotated nuclei per class for ER and PR. *(Linked: AQ17)*

**Answer:** 

### EQ19 · Major · §3.4

**Evaluator asks:** How many of the 75 WSIs were annotated, and how were the annotated tiles chosen (random, regions of interest, hotspots)?

**Why it matters:** Tile selection determines what the test set represents.

**What we need from you:** Give the WSIs annotated per marker and the tile-selection method.

**Answer:** 

### EQ20 · Major · §3.4

**Evaluator asks:** Inter- and intra-annotator agreement?

**Why it matters:** Without it, nobody can tell whether 0.98 mAP exceeds human consistency.

**What we need from you:** Can 2–3 pathologists re-label a shared subset (e.g. 50 tiles)? *(Linked: AQ18)*

**Answer:** 

## D. Data partitioning and leakage

*This is where your current numbers are most exposed.*

### EQ21 · Critical · §3.5, Table 3

**Evaluator asks:** Splits were made at tile level, and augmented copies cross between train and test for ER and HER2. Why should we believe 0.98 mAP and 94% accuracy?

**Why it matters:** Reviewers will treat these figures as invalid until the data are re-split by patient.

**What we need from you:** Can you re-split by patient (or slide), augment the training set only, and retrain? This is the single most important fix. *(Linked: AQ20, AQ22)*

**Answer:** 

### EQ22 · Critical · §3.6, §3.10

**Evaluator asks:** Was there a separate validation set? Over 800 epochs, which checkpoint was kept (last or best), and best on what data?

**Why it matters:** Choosing the 'best' epoch on the test set is a second leak, on top of the split problem.

**What we need from you:** State the checkpoint rule and the data used to choose it. *(Linked: AQ24)*

**Answer:** 

### EQ23 · Major · §4.3, Fig. 5

**Evaluator asks:** Were tiles from the worked-example slide used in training?

**Why it matters:** If they were, the worked example is not a test.

**What we need from you:** Yes or no. Which split?

**Answer:** 

### EQ24 · Major · §3.5, §3.7, Table 3

**Evaluator asks:** The HER2 classes are exactly balanced (10,125 / 1,500 per class) and 11,625 per class is not divisible by 4. Was the data under- or oversampled? Real HER2 class prevalence is far from uniform.

**Why it matters:** Balanced test sets inflate accuracy relative to clinical prevalence, and the arithmetic does not reconcile.

**What we need from you:** Give the original per-class counts and any balancing step. *(Linked: AQ21)*

**Answer:** 

### EQ25 · Major · Table 3

**Evaluator asks:** PR has 592 original tiles and 89 original test tiles. Is that enough to report PR performance?

**Why it matters:** Reviewers will ask for confidence intervals and per-marker results.

**What we need from you:** Can more PR tiles be annotated? *(Linked: AQ30)*

**Answer:** 

## E. Pre-processing

*Inconsistencies a careful reviewer will spot.*

### EQ26 · Major · Fig. 2 vs §3.8

**Evaluator asks:** Fig. 2 lists Reinhard normalisation in the pipeline, but the inference steps in §3.8 (1–4) do not include it. Is normalisation applied at inference?

**Why it matters:** If training used normalised tiles and inference does not, the intensity classes shift at inference. Either way the text is inconsistent.

**What we need from you:** State exactly where normalisation is applied. *(Linked: AQ14)*

**Answer:** 

### EQ27 · Major · §3.3 vs §3.8

**Evaluator asks:** The training tissue filter ('mostly white' tiles removed) differs from the inference filter (file size < 15 KB). What are the exact thresholds, and why do they differ?

**Why it matters:** Train and inference pre-processing should match.

**What we need from you:** Give both thresholds, or confirm they are the same method.

**Answer:** 

### EQ28 · Major · §5.5

**Evaluator asks:** Your own Discussion argues the evidence for Reinhard is weak. Why use it, and where is the ablation?

**Why it matters:** Reviewers will ask for the ablation the paper already promises.

**What we need from you:** Can you train with and without normalisation after the re-split?

**Answer:** 

### EQ29 · Minor · §3.5

**Evaluator asks:** Augmentation is geometric only. Why no stain or colour augmentation, given the robustness evidence you cite [80]?

**Why it matters:** This is a robustness question.

**What we need from you:** Was any colour augmentation used inside YOLOv5 (HSV defaults)? *(Linked: AQ24)*

**Answer:** 

## F. ER/PR detection model and its evaluation

*Methods reviewers: choices, baselines and the right metric.*

### EQ30 · Major · §3.6

**Evaluator asks:** YOLOv5n6 is a P6 model designed for 1280-pixel inputs. Why use it on 512-pixel tiles, and at what training image size?

**Why it matters:** This looks like a mismatched model choice unless it is explained.

**What we need from you:** Give the --img size and the reason for n6 over n. *(Linked: AQ23, AQ24)*

**Answer:** 

### EQ31 · Critical · §3.6, §5.4

**Evaluator asks:** There are no baselines. How does the detector compare with another detector (e.g. YOLOv8/11 or RT-DETR), with a classical DAB colour-deconvolution plus threshold method (e.g. QuPath positive cell detection), or with a published model?

**Why it matters:** Methods papers without a baseline are routinely sent back.

**What we need from you:** Can you run at least one baseline (QuPath positive cell detection is cheap) on the same test set?

**Answer:** 

### EQ32 · Critical · §4.2, Table 5

**Evaluator asks:** mAP 0.98 is very high for four intensity classes where pathologists themselves disagree on weak vs moderate. Where are per-class AP, the confusion matrix and the CIs?

**Why it matters:** A result above human agreement reads as leakage or an easy test set.

**What we need from you:** Give per-class AP, a class confusion matrix, and ER and PR reported separately. *(Linked: AQ30)*

**Answer:** 

### EQ33 · Critical · §3.10

**Evaluator asks:** Why evaluate mAP rather than the quantity that drives the score? Compare predicted vs annotated P (%) and IS per tile or region: mean absolute error, Bland–Altman, and PS/IS agreement.

**Why it matters:** This needs no new pathologist study (it uses existing test annotations) and directly supports RQ1.

**What we need from you:** Approve adding this analysis. Can you run inference on the test tiles and export the counts?

**Answer:** 

### EQ34 · Major · §3.8

**Evaluator asks:** How was the 0.5 confidence threshold chosen, and how sensitive are P and the Allred total to it?

**Why it matters:** With about 98% negative nuclei, a small shift in weak-class detections changes P and the ER-low call.

**What we need from you:** Can you rerun the worked example (and ideally all slides) at 0.3/0.4/0.5/0.6?

**Answer:** 

### EQ35 · Major · §3.6

**Evaluator asks:** Training details: weight source, GPU, batch size, optimiser, learning rate and schedule, seed. Was training repeated with different seeds?

**Why it matters:** Reproducibility (CLAIM) requires these.

**What we need from you:** Give the settings. Mean ± SD over three seeds would be ideal. *(Linked: AQ24)*

**Answer:** 

### EQ36 · Major · §5.7(4)

**Evaluator asks:** How are nuclei on tile edges handled, and how much does double counting change P?

**Why it matters:** This affects the core output, not just a side detail.

**What we need from you:** Is there overlap or cross-tile NMS? If not, can you estimate the duplicate rate? *(Linked: AQ44)*

**Answer:** 

### EQ37 · Major · Results

**Evaluator asks:** Where is the error analysis: false positives in stroma, DCIS, folds, edge artefacts, pigment?

**Why it matters:** Reviewers expect examples of failures, not only successes.

**What we need from you:** Provide 4–6 failure tiles for a figure.

**Answer:** 

### EQ38 · Minor · §3.6

**Evaluator asks:** Why YOLOv5 in 2026, when you cite evidence that YOLOv8 is more accurate on breast WSIs [32]?

**Why it matters:** This is a 'dated method' criticism.

**What we need from you:** Keep the speed argument, but do you have measured speed data? *(Linked: AQ23)*

**Answer:** 

## G. HER2 model

*Clinical validity of tile-level HER2 classes.*

### EQ39 · Critical · §3.7

**Evaluator asks:** What does a HER2 tile label mean clinically? ASCO/CAP HER2 scores depend on the percentage of invasive tumour cells with complete or incomplete membrane staining across the tumour. How did pathologists give a 500-pixel tile a 0/1+/2+/3+ label, and what about tiles with no tumour?

**Why it matters:** Without a defensible label definition, 94% accuracy has no clinical meaning.

**What we need from you:** Describe the tile-labelling rule and the folder-to-class map. *(Linked: AQ25)*

**Answer:** 

### EQ40 · Critical · §3.7

**Evaluator asks:** Where does KMIT_HER2 come from? Is it built from this study's HER2 WSIs, and from how many patients?

**Why it matters:** If it is a separate dataset, the HER2 part is not about your cohort at all.

**What we need from you:** Give its provenance. *(Linked: AQ25)*

**Answer:** 

### EQ41 · Major · §3.7, §2.2

**Evaluator asks:** Why DenseNet-121, when Ma et al. [41], whom you cite, found it worse than AlexNet and VGG16 for HER2?

**Why it matters:** Citing evidence against your own model choice invites the question.

**What we need from you:** Give the reason, or add a comparison backbone. *(Linked: AQ26)*

**Answer:** 

### EQ42 · Major · §4.4, Table 5

**Evaluator asks:** Where are the per-class metrics, especially the 0 vs 1+ confusion (the HER2-low treatment boundary)?

**Why it matters:** That boundary is the clinically important error since trastuzumab deruxtecan.

**What we need from you:** Give the confusion matrix. *(Linked: AQ30)*

**Answer:** 

### EQ43 · Minor · Fig. 7

**Evaluator asks:** The caption says 'box colour shows the predicted class', but a classifier does not draw boxes. Are these tile outlines?

**Why it matters:** A precise caption avoids confusion.

**What we need from you:** Confirm.

**Answer:** 

### EQ44 · Minor · §3.8

**Evaluator asks:** HER2 tiles are 500 pixels but DZI tiles are 512. How is this handled at inference?

**Why it matters:** This is a pipeline consistency question.

**What we need from you:** Answer AQ43. *(Linked: AQ43)*

**Answer:** 

## H. Allred logic and clinical reporting

*A clinical reviewer may find these the most serious.*

### EQ45 · Critical · §3.9

**Evaluator asks:** Allred ≥ 3 is reported as 'positive', but a slide with P < 1% (PS 1) and moderate or strong intensity (IS 2–3) totals 3–4, which is Allred-positive yet ER-negative under ASCO/CAP (< 1%). What does the platform report in that case?

**Why it matters:** This is a direct conflict between the two rules in the report and a patient-safety issue: it can label an ASCO/CAP-negative tumour as positive.

**What we need from you:** Confirm the code's behaviour. We propose making the ASCO/CAP percentage category the primary output and the Allred total secondary.

**Answer:** 

### EQ46 · Major · §3.9, Table 7

**Evaluator asks:** ASCO/CAP defines an 'ER Low Positive' category. Is there a formally defined 'PR low' category? Table 7 has an 'ER/PR-low agreement' column.

**Why it matters:** Reviewers check guideline wording closely.

**What we need from you:** We will verify against the 2020 guideline [4]. Tell us if your clinical collaborators report PR-low.

**Answer:** 

### EQ47 · Critical · §3.9, §5.7(3)

**Evaluator asks:** The denominator includes non-tumour nuclei. Can a pathologist outline the invasive tumour region on the platform before scoring, so that only nuclei inside it are counted?

**Why it matters:** This is a cheap, convincing fix to the most fundamental validity problem.

**What we need from you:** Is a region-of-interest restriction feasible on the platform now? *(Linked: AQ16)*

**Answer:** 

### EQ48 · Minor · §3.9

**Evaluator asks:** How are boundary percentages (e.g. 10.5%, 66.5%) binned?

**Why it matters:** This is a correctness detail.

**What we need from you:** Answer AQ27. *(Linked: AQ27)*

**Answer:** 

### EQ49 · Major · Fig. 5

**Evaluator asks:** The interface screenshot contains known errors (a blank 'Total Cells' line, and 'moderate-to-strong' for a weak result). Will it be re-captured?

**Why it matters:** A screenshot with errors in a paper about traceability is damaging.

**What we need from you:** Fix the interface and re-capture the screenshot, including the ER-low label. *(Linked: AQ32)*

**Answer:** 

### EQ50 · Minor · §5.3

**Evaluator asks:** Is there a minimum-count floor or quality-control flag for slides with very few positive nuclei?

**Why it matters:** This is the known failure mode in ER-negative slides [23].

**What we need from you:** Does the platform have one, or should we add it as future work?

**Answer:** 

## I. Validation study design and statistics

*Needed if the agreement study is run.*

### EQ51 · Critical · §3.10

**Evaluator asks:** Sample size: how many held-out patients and slides, with what justification (power or CI width)?

**Why it matters:** STARD-AI requires a sample-size rationale.

**What we need from you:** Give the planned n and its basis. *(Linked: AQ28)*

**Answer:** 

### EQ52 · Major · §3.10

**Evaluator asks:** What is the reference standard (consensus, majority, or the original clinical report)? Will the readers be independent of the annotators and blinded to clinical reports?

**Why it matters:** This determines how much a reviewer trusts the agreement figures.

**What we need from you:** Answer AQ28. *(Linked: AQ28)*

**Answer:** 

### EQ53 · Major · §1, Abstract

**Evaluator asks:** The paper says visual scoring is slow. Did you measure time to score with and without the platform?

**Why it matters:** An efficiency claim with no time data will be flagged.

**What we need from you:** Any timing data? If none, we soften the claim.

**Answer:** 

### EQ54 · Major · All results

**Evaluator asks:** There are no confidence intervals anywhere in the current results.

**Why it matters:** CLAIM and STARD-AI expect them.

**What we need from you:** Approve bootstrap CIs by slide after the re-split. *(Linked: AQ30)*

**Answer:** 

## J. Platform, deployment and governance

*Informatics journals ask these.*

### EQ55 · Major · §3.11

**Evaluator asks:** Hardware, software versions, and processing time per WSI from upload to report.

**Why it matters:** Without these, the platform claims cannot be reproduced or judged.

**What we need from you:** Answer AQ29. *(Linked: AQ29)*

**Answer:** 

### EQ56 · Major · §3.8

**Evaluator asks:** Security and privacy: authentication, role-based access, audit trail, encryption, hosting (cloud or on-premise), and DPDP Act compliance.

**Why it matters:** Clinical-informatics reviewers always ask about these for a web platform.

**What we need from you:** Describe the current state, even if minimal.

**Answer:** 

### EQ57 · Minor · §3.8

**Evaluator asks:** Storage: the stitched full-resolution composite roughly doubles storage per slide (another 8–12 GB). Is that acceptable at scale?

**Why it matters:** This is a scalability question.

**What we need from you:** Give the storage per WSI. *(Linked: AQ45)*

**Answer:** 

### EQ58 · Minor · §2.4, §5.6

**Evaluator asks:** Integration with a laboratory information system, DICOM WSI support, and model version stamping in reports.

**Why it matters:** These are deployment-readiness questions; cf. Angeloni 2025 (R071 in your 100-reference list).

**What we need from you:** What exists now?

**Answer:** 

### EQ59 · Major · Declarations

**Evaluator asks:** Regulatory status: is the platform research-use only? Any CDSCO medical-device software consideration?

**Why it matters:** Clinical journals ask for the intended-use status.

**What we need from you:** Confirm research-use only.

**Answer:** 

### EQ60 · Major · Declarations

**Evaluator asks:** Code and model availability.

**Why it matters:** Reproducibility requirement.

**What we need from you:** Answer AQ38. *(Linked: AQ38)*

**Answer:** 

## K. Related work and references

*Gaps a domain reviewer will notice.*

### EQ61 · Critical · §2.1

**Evaluator asks:** Directly competing work is missing: Lin et al. 2024 (ISCAS-Net, R019) reported 59.46% exact Allred agreement and 83.78% therapy agreement on 37 ER WSIs, cutting processing time from 1.72 h to 11 min per WSI. It is the same task, probably by the same Malaysian group and cohort.

**Why it matters:** Omitting the closest competitor looks like either poor search or selective citation.

**What we need from you:** Approve adding it to §2.1, Table 1 and §5.2.

**Answer:** 

### EQ62 · Major · §2.2

**Evaluator asks:** HER2 inter-observer and AI literature from your own 100-reference list is unused: Turashvili 2024, Farshid 2024, Wu 2025 (ultralow), Wróbel 2025 (R008, R010–R012); Palm 2023, Wu 2023, Yang 2025, Deman 2026, Shamshoian 2026, Bannier 2024, Kapil 2024, Aidt 2025, Jiang 2025 (R028–R044).

**Why it matters:** Expected context for any HER2 claim.

**What we need from you:** Depends on the HER2 decision in A. If HER2 stays, we add the key ones.

**Answer:** 

### EQ63 · Major · §2, §5.4

**Evaluator asks:** Why not pathology foundation models (UNI, Virchow, CONCH, TITAN; R084–R088) or the universal IHC analyzer (Brattoli 2024, R089)?

**Why it matters:** Expected 2026 reviewer question: 'Why train from scratch?'

**What we need from you:** Approve a short paragraph positioning against them (and possibly a foundation-model baseline for HER2).

**Answer:** 

### EQ64 · Minor · §3.1

**Evaluator asks:** Why CLAIM and STARD-AI but not TRIPOD+AI or DECIDE-AI (R097, R099)?

**Why it matters:** Reviewers may ask why these were left out.

**What we need from you:** We will add one sentence explaining the choice.

**Answer:** 

### EQ65 · Minor · References

**Evaluator asks:** Many 2026 'published online' references and arXiv preprints (e.g. Jha [29]) support key claims.

**Why it matters:** Reviewers distrust preprints and unfinalised citations.

**What we need from you:** We will update to final versions where available. No answer needed unless you know of published versions.

**Answer:** 

### EQ66 · Minor · References

**Evaluator asks:** Metadata errors: Reinhard [58] should be 21(5), not 21(4); BCI [49] page range differs from the curated list.

**Why it matters:** These are small credibility errors.

**What we need from you:** No answer needed. We will fix and re-verify all 90.

**Answer:** 

### EQ67 · Minor · §1

**Evaluator asks:** India context: late-stage presentation is mentioned in your 2025 paper (about 60% stage III/IV in South Asia) but is uncited here.

**Why it matters:** This strengthens the motivation.

**What we need from you:** Add it? We need the primary source. *(Linked: AQ6)*

**Answer:** 

### EQ68 · Major · —

**Evaluator asks:** Should we run the full 100-reference similarity and keep/exclude analysis (DOC/prompt.txt) before the next draft?

**Why it matters:** It decides which of the 52 unused curated references enter v11.

**What we need from you:** Yes or no.

**Answer:** 

## L. Writing, figures and presentation

*Things reviewers mark as minor but notice.*

### EQ69 · Minor · Title, Abstract

**Evaluator asks:** 'DCS' is never expanded. What does DCS_PathIMS stand for?

**Why it matters:** Every acronym needs to be defined.

**What we need from you:** Give the expansion (DigiClinics …?).

**Answer:** 

### EQ70 · Minor · §3.2, §3.7

**Evaluator asks:** Two dataset names (DC IHC dataset and KMIT_HER2) are confusing.

**Why it matters:** Clarity.

**What we need from you:** Can we use one naming scheme? *(Linked: AQ25)*

**Answer:** 

### EQ71 · Minor · Figs 1, 4, 6–8

**Evaluator asks:** Micrographs have no scale bars, and the class colour legend is not in the figure (is it colour-blind safe?).

**Why it matters:** Standard figure requirements.

**What we need from you:** Can you export figures with scale bars and a legend? *(Linked: AQ31)*

**Answer:** 

### EQ72 · Minor · Fig. 3, Fig. 5

**Evaluator asks:** Screenshots need high-resolution, current, clean captures.

**Why it matters:** Journal artwork requirements (typically ≥ 300 dpi).

**What we need from you:** Re-capture them when the interface is fixed. *(Linked: AQ32)*

**Answer:** 

### EQ73 · Major · §5.7

**Evaluator asks:** There are seven limitations plus many 'pending' items. Is the overall tone too preliminary?

**Why it matters:** Reviewers weigh the length of the limitations against the size of the contribution.

**What we need from you:** Decide after A1. Fixing D, F and H removes several limitations.

**Answer:** 

### EQ74 · Critical · Declarations

**Evaluator asks:** CRediT roles, competing interests (any role or equity in DigiClinics, TDC or Morphle?), funding, corresponding author, affiliations, ORCID iDs.

**Why it matters:** These are required for submission.

**What we need from you:** Answer AQ2–AQ4, AQ34–AQ36, AQ39 and AQ40. *(Linked: AQ2–4, AQ34–36)*

**Answer:** 

---

## Open author queries after v13 (13 Dec 2026)

From v13 the manuscript has no Author-queries appendix and no [AQn] marks. The author queries still open live only here. Numbers are the v9–v12 AQ numbers, so older notes still match.

### Answered or closed in v13

| AQ | How v13 handles it |
|---|---|
| AQ5 | The abstract no longer promises slide-level agreement. The hospital reports were not bundled with the TIFF archive, so the blinded multi-reader concordance study is presented as the next step (§3.10, §5.8). |
| AQ8 | Contribution 2 is now an "internal study resource". The Data availability statement says the WSIs and annotations were acquired commercially by DigiClinics and are proprietary. |
| AQ22 | Retraining is not possible because the data owner holds the raw WSIs. The tile-level split stays as limitation 1 (§5.7); patient-level retraining is listed under future work (§5.8). |
| AQ23 | The model is YOLOv5m6u (medium, not nano), with separate ER and PR models. T4 inference times are now in §3.11 and §5.4. |
| AQ33 | Table 7 is removed and RQ3 now asks about the platform workflow (upload → auditable score). |
| AQ37 | A Data availability statement has been added. |

### Partly answered — what is still needed

| AQ | Still needed |
|---|---|
| AQ20 | The partition is now described as a random tile-level `train_test_split`. Still needed: confirm whether PR was split before augmentation and ER and HER2 after it. |
| AQ21 | HER2 now comes from the external KMIT_HER2 dataset. The new brief says 40,000 training tiles, but the confirmed per-class count gives 40,500 (10,125 × 4). v13 keeps 40,500. Which number is right? |
| AQ24 | Given: 800 epochs, 4× A100, PyTorch, Ultralytics 8.1.31 / 8.2.11. Still needed: pretrained-weight source, batch size, optimiser, learning rate and schedule, augmentation settings, seed, checkpoint rule. |
| AQ25 | Given: KMIT_HER2 is external, not from the study slides. Still needed: the mapping from folders 0–3 to HER2 0 / 1+ / 2+ / 3+, who labelled the tiles, and where the dataset came from. |
| AQ26 | Given: 50 epochs, ~2 h. Still needed: initial weights, input size, which layers were fine-tuned, batch size, optimiser, learning rate, loss, checkpoint rule. |
| AQ29 | Given: training and inference GPUs, Ultralytics versions. Still needed: OS; Python, PyTorch, pyvips/libvips, OpenSeadragon, Annotorious, React, Node and Flask versions; processing time per WSI from upload to report; code repository. |
| AQ30 | Given: ER and PR overall P/R/mAP and per-class mAP. Still needed: per-class precision and recall, detection confusion matrix, HER2 precision/recall and confusion matrix, loss curves, 95% CIs. |
| AQ41 | Given: pyvips, 512 × 512 JPEG tiles. Still needed: libvips version, overlap, JPEG quality, base level, SVS support. |
| AQ42 | Given: Annotorious is used for annotation. Still needed: Annotorious version, the zoom level at which nuclei were annotated, and how boxes become per-tile YOLO labels. |
| AQ45 | Given: Pillow draws the boxes and stitches them into a TIFF and result DZI. Still needed: pyramidal or flat TIFF, what fills skipped background tiles, storage and time per WSI. |

### Still open (unchanged)

AQ1 (target journal) · AQ6 · AQ7 · AQ9 · AQ10 · AQ11 · AQ12 (ethics) · AQ13 (Table 2 cohort facts) · AQ14 · AQ15 · AQ16 · AQ17 · AQ18 · AQ19 · AQ27 · AQ28 (concordance-study design, now future work) · AQ31 · AQ32 · AQ34 (CRediT) · AQ35 (competing interests) · AQ36 (funding) · AQ38 (code availability) · AQ39 · AQ40 · AQ43 · AQ44. The full wording is in the v12 appendix (`Final/DCS_PathIMS_IHC_12.docx`, "Author queries").

In v13 the CRediT, competing-interest, funding, code-availability and ethics statements are `xxxxxxxxxxxxxxx` placeholders.

### New questions raised by the v13 facts

| ID | Question |
|---|---|
| NQ1 | The ER and PR validation runs used 2,833 and 336 tiles, but Table 2 gives 3,542 (ER) and 356 (PR) test tiles. Which set produced the reported metrics, and why do the counts differ? |
| NQ2 | Is "≈16 h" the time for each model or for both? Does "80 GB total VRAM" mean 4 × 20 GB slices (MIG) or something else? A standard A100 has 40 or 80 GB per card. |
| NQ3 | Version 8 confirmed one combined ER/PR model; the v13 brief says two separate YOLOv5m6u models. v13 follows the brief. Please confirm. |
| NQ4 | Which Ultralytics release trained which model (8.1.31 vs 8.2.11)? |
| NQ5 | Fig. 2 was edited to read "ER, PR: YOLOv5m6u (×2)" and "HER2: DenseNet-121 (external)". If you have the source file, please re-export the figure. |
| NQ6 | Is it "Tapadia Diagnostics Center" (page 1) or "Tapadia Diagnostic Center" (elsewhere)? |
| NQ7 | `all_links.txt` lists a paper by Shaistha Aara that the manuscript does not cite. Should it be cited, and for what? |
| NQ8 | Ref. [62] cites YOLOv5 v7.0 (Jocher et al., Zenodo). The "u" models (YOLOv5m6u, anchor-free head) come from the Ultralytics 8.x package, which has no citation, because only approved references could be added. Add the Ultralytics YOLO software citation? |
