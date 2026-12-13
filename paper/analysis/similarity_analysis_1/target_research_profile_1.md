# Target Research Profile — DCS_PathIMS IHC manuscript (comparison target: v13, Final/DCS_PathIMS_IHC_13.docx; built from v12 + authors' v13 brief)

**Title.** DCS_PathIMS: traceable Allred scoring and HER2 tile classification on breast cancer immunohistochemistry whole slide images.

**Research problem and motivation.** Manual ER/PR Allred and HER2 IHC scoring is slow and varies between readers, especially for exact Allred totals, ER-low (1–10%) results and the HER2 0/1+ boundary. Gigapixel WSIs (2–12 GB) need tiling and a web platform; annotation tools are usually separate from model inference and reporting, and few reports show how a model output becomes the final score.

**Objectives / research questions.**
- RQ1: Can detectors trained on pathologist box labels produce the four-class (negative, weak, moderate, strong) nucleus counts that the Allred score needs, on ER and PR IHC WSIs?
- RQ2: How sensitive is the Allred total to the intensity rule (most-frequent positive class vs average intensity vs strongest class), and how should ER-low results be reported?
- RQ3: Can one web platform carry a gigapixel IHC WSI from upload through annotation, inference and pathologist review to an auditable report?

**Scope and boundaries.** Retrospective single-centre development study; tile-level development metrics; no slide-level agreement with pathologists (planned next); no clinical claim; HER2 tile classification only (no slide-level HER2 rule, no ISH).

**Methodology / models.**
- Data: 75 breast cancer biopsy IHC WSIs (BIACH&RI, Hyderabad; stained and scanned at 40× on a Morphle scanner at Tapadia Diagnostic Center). ER 5,902 and PR 592 original 512×512 tiles, ×4 flip/rotation augmentation, tile-level train/test split (leakage acknowledged). Reinhard colour normalisation.
- Annotation: three pathologists drew bounding boxes on nuclei in the web platform; labels negative/weak/moderate/strong, exported to YOLO format.
- ER/PR detection: two separate YOLOv5m6u detectors (Ultralytics; ~41 M parameters; 512×512 input), 800 epochs, 4× A100 GPUs; inference 16.0 ms/tile (ER), 37.6 ms/tile (PR) on a T4.
- HER2: DenseNet-121 four-class tile classifier trained on an external HER2 tile dataset (KMIT_HER2; 500×500 tiles).
- Allred: PS from the percentage of positive detections (standard bins), IS from the most frequent positive class; total 0–8; ER-low flag under ASCO/CAP 2020.
- Platform: React + OpenSeadragon + Annotorious front end; Node.js/Express API gateway with multi-tenant role-based access (company / hospital levels; upload, assign, view, annotate & review, predict); Flask worker with pyvips DZI pyramid (512×512 JPEG tiles), YOLO tile inference, Pillow box drawing, tile stitching to a result DZI; MongoDB metadata; chunked resumable upload; pathologist review (approve/discard runs, label predicted cells benign/malignant/none, flag wrong tiles); export of verified tiles + YOLO labels for retraining (human-in-the-loop).

**Evaluation metrics.** Detection precision, recall, mAP@0.5, mAP@0.5:0.95 per class (ER val: P 0.935, R 0.925, mAP@0.5 0.970, mAP@0.5:0.95 0.714; PR val: P 0.969, R 0.958, mAP@0.5 0.987, mAP@0.5:0.95 0.771). HER2 tile accuracy 94.10% (per class 90.47 / 95.53 / 91.13 / 99.27%). Worked Allred example (P = 2.13%, Allred 3 → 5 under strongest-class rule; ER-low).

**Claimed contributions.** (1) IHC scoring module linking annotation, detection and a step-by-step Allred report; (2) pathologist-annotated four-class ER/PR nucleus dataset as an internal (proprietary) study resource; (3) intensity-rule sensitivity analysis with ER-low reporting; (4) DenseNet-121 HER2 tile classifier; (5) multi-tenant platform architecture with review and retraining-export loop.

**Limitations.** Tile-level split with augmentation leakage; single centre/scanner; no external test; denominator includes non-tumour nuclei; no tile overlap (edge double counts); intensity rule approximates original method; inter-annotator agreement not reported; HER2 tile-level only and trained on external data.

**Key terminology.** Allred score, proportion score, intensity score, ER-low positive, DAB, nucleus detection, YOLO, DenseNet, whole slide image, DZI, OpenSeadragon, human-in-the-loop, stain normalisation, data leakage, HER2-low.
