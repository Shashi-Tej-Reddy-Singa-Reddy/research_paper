"""Author-source manuscript content. Citation keys resolve during document building."""

TITLE = 'AI-Based Allred Scoring for Breast Cancer'
SUBTITLE = 'An integrated platform for ER/PR quantification and HER2 classification in whole-slide images'
AUTHORS = 'Shashi Tej Reddy Singa Reddy, Harinath Reddy, Surya Narayana, Vishnu Dath, Devikarubi Rajasekaran, Rajasekaran Subramanian'
AFFILIATIONS = ''

KEYS = {
 'prognosis':'10.3390/diseases12060111', 'sun':'10.5858/arpa.2022-0464-RA',
 'lehrer':'10.1002/cncr.34828', 'steen':'10.1016/j.modpat.2025.100850',
 'digital':'10.15407/exp-oncology.2024.04.289','rakha':'10.1159/000521149',
 'munir':'10.3390/cancers11091235','aireview':'10.3390/life14111451',
 'datwani':'10.1016/j.humpath.2025.105819','fauzi':'10.3390/diagnostics12123093',
 'densenet':'10.1109/ACCESS.2023.3296848','priego':'10.1016/j.eswa.2021.116471',
 'jamaluddin':'10.1109/TENCON50793.2020.9293726','feng':'10.1109/ACCESS.2020.3011294',
 'shafi':'10.1016/j.jpi.2022.100122','salama':'10.1038/s41379-021-00908-5',
 'jung':'10.1186/s13058-024-01784-y','naik':'10.1038/s41467-020-19334-3',
 'trahearn':'10.1002/cyto.a.23035','jeon':'10.4132/jptm.2020.09.29',
 'pathoduet':'10.1016/j.media.2024.103289','taube':'10.1136/jitc-2024-008875',
 'reinhard':'10.1109/38.946629','dimitriou':'10.3389/fmed.2019.00264',
 'end onuke':'10.3390/data7060075','baba':'10.1093/ajcp/aqad150.223',
 'wetstein':'10.1038/s41598-022-19112-9','liu':'10.1093/bioinformatics/btac381',
 'corredor':'10.1016/j.clbc.2023.06.004',
 'lee':'10.1158/1538-7445.am2023-5404','srinivas':'10.1158/1538-7445.am2023-5357',
 'kapadia':'10.1158/1538-7445.sabcs21-p1-02-17',
}
EXTRA_REFS = {
 'cap':('College of American Pathologists. Template for Reporting Results of Biomarker Testing of Specimens from Patients with Carcinoma of the Breast. Version 1.5.0.1. Version cited in the study records.', 'https://documents.cap.org/documents/Breast.Bmk_1.5.0.1.REL_CAPCP.pdf'),
 'jha':('Jha SK, Mishra P, Mathur S, Singh G, Kumar R, Aatre K, Rengarajan S. Development and validation of fully automatic deep learning-based algorithms for immunohistochemistry reporting of invasive breast ductal carcinoma. arXiv. 2024;2406.10893. Preprint.', 'https://arxiv.org/abs/2406.10893'),
 'akbarnejad':('Akbarnejad A, Ray N, Barnes PJ, Bigras G. Predicting Ki67, ER, PR, and HER2 statuses from H&E-stained breast cancer images. arXiv. 2023;2308.01982. Preprint.', 'https://arxiv.org/abs/2308.01982'),
 'acrobat':('Weitz P, Valkonen M, Solorzano L, et al. ACROBAT—a multi-stain breast cancer histological whole-slide-image data set from routine diagnostics for computational pathology. arXiv. 2022;2211.13621. Preprint version supplied by the authors.', 'https://arxiv.org/abs/2211.13621'),
 'jia':('Jia Y, Yu X, Ji Z, Lai S, Yue Y. Adaptive H&E-IHC information fusion staining framework based on feature extra. arXiv. 2025;2502.20156. Preprint; title as registered.', 'https://arxiv.org/abs/2502.20156'),
 'vims':('Dubey S, Chong Y, Knudsen B, Elhabian SY. VIMs: Virtual Immunohistochemistry Multiplex staining via Text-to-Stain Diffusion Trained on Uniplex Stains. arXiv. 2024;2407.19113.', 'https://arxiv.org/abs/2407.19113'),
 'biox':('Gallagher-Syed A, Senior H, Alwazzan O, et al. BioX-CPath: Biologically-driven explainable diagnostics for multistain IHC computational pathology. arXiv. 2025;2503.20880. Preprint.', 'https://arxiv.org/abs/2503.20880'),
 'qiu':('Qiu J, Aubreville M, Wilm F, Öttl M, Utz J, Schlereth M, Breininger K. Leveraging image captions for selective whole slide image annotation. arXiv. 2024;2407.06363. Preprint.', 'https://arxiv.org/abs/2407.06363'),
 'tafavvoghi':('Tafavvoghi M, Sildnes A, Rakaee M, Shvetsov N, Bongo LA, Busund LTR, Møllersen K. Deep learning-based classification of breast cancer molecular subtypes from H&E whole-slide images. arXiv. 2024;2409.09053. Preprint version supplied by the authors.', 'https://arxiv.org/abs/2409.09053'),
 'yolo':('Redmon J, Divvala S, Girshick R, Farhadi A. You Only Look Once: Unified, real-time object detection. Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition. 2016:779–788.', 'https://openaccess.thecvf.com/content_cvpr_2016/html/Redmon_You_Only_Look_CVPR_2016_paper.html'),
}

def p(text):return {'type':'p','text':text}
def h(text):return {'type':'h','text':text}
def small(text):return {'type':'small','text':text}
def equation(text):return {'type':'equation','text':text}
def image(path,caption,height):return {'type':'image','path':path,'caption':caption,'max_height':height}
def table(title,headers,rows,widths=None,note=''):
    return {'type':'table','title':title,'headers':headers,'rows':rows,'widths':widths,'note':note}
def columns(left,right):return {'type':'columns','left':left,'right':right}

ABSTRACT = [
 ('Background','Manual assessment of estrogen receptor (ER) and progesterone receptor (PR) immunohistochemistry requires the evaluation of staining proportion and intensity over large tissue areas. A digital workflow that links cell detection to interpretable scores may support consistent review. This study presents an integrated platform for automated ER/PR quantification and Allred scoring, with an accompanying HER2 classification module.'),
 ('Methods','The study material comprises 75 breast cancer whole-slide images obtained from Basavatarakam Indo-American Hospital, Hyderabad, and digitized at 40× using a Morphle scanner at Tapadia Diagnostic Center. The workflow comprises tiling, tissue filtering, Reinhard normalization, expert annotation, augmentation, model inference, and interactive reporting. YOLOv8 was trained on 512 × 512-pixel ER/PR tiles to assign nuclei to negative, weak, moderate, and strong classes. Class counts determine the proportion score, while the strongest positive class determines the prototype intensity score. DenseNet-121 classifies HER2 image tiles into four dataset categories.'),
 ('Results','The reported development performance was ER/PR mean average precision of 0.98 after 800 epochs and approximately 16 hours of training, and HER2 classification accuracy of 94%. Each ER/PR dataset comprised 5,902 tiles before augmentation and 23,608 afterward. The implemented interface displays cell annotations, whole-slide overlays, and score calculations. Independent slide-level agreement was not reported. The mAP evaluation convention and patient-level partitioning remain unspecified.'),
 ('Conclusion','The platform connects whole-slide handling, expert annotation, biomarker inference, and score reporting in a single workflow. The findings support technical feasibility. Clinical reliability requires validation of the scoring implementation, patient-separated evaluation, and comparison with pathologist reference scores.'),
]
KEYWORDS='Allred score; breast cancer; immunohistochemistry; estrogen receptor; progesterone receptor; HER2; whole-slide imaging; YOLOv8; DenseNet.'

PAGES = [
 {'label':'Introduction','blocks':[
 columns([
 h('Introduction'),
 p('Breast cancer assessment combines tissue morphology with biomarkers that provide information relevant to prognosis and treatment selection. In a systematic review of studies from 1995 to 2022, Rahman and colleagues examined breast cancer-specific survival across 1,386,663 cases from 30 countries, illustrating the importance of clinicopathological factors in understanding outcomes [@prognosis]. Immunohistochemical assessment of ER, PR, and HER2 supplies information that complements routine histological examination [@sun]. The present study addresses the practical task of quantifying these biomarkers in digitized breast cancer tissue.'),
 p('ER and PR are evaluated through nuclear staining, whereas HER2 assessment concerns membrane staining. The location of the signal makes the computational tasks different: nuclear-marker analysis requires reliable identification and classification of relevant nuclei; HER2 analysis must preserve information about membrane expression and tissue context. The clinical significance of PR expression has also been examined in luminal breast cancer [@lehrer]. Histological grade remains a separate morphological measure and retains prognostic value in studies of neoadjuvant-treated disease [@steen]. Consequently, an automated biomarker score should not be presented as a complete substitute for histological grading.'),
 p('Manual IHC evaluation can require review of many cells and multiple fields of a whole-slide image (WSI). Differences in region selection, staining interpretation, and the treatment of heterogeneous areas can affect reproducibility. Digital pathology makes high-resolution tissue images available for storage, transfer, annotation, and computational analysis [@digital;rakha]. However, digitization alone does not establish a validated score. The transition from a model prediction to a report requires explicit class definitions, interpretable aggregation, and comparison with an appropriate reference assessment.'),
 h('Study objective'),
 p('This work develops a web-based workflow for ER/PR detection and Allred scoring and incorporates a companion HER2 classifier. The contribution is the integration of WSI upload, tiled viewing, pathologist annotation, model inference, count aggregation, and visual reporting. The study addresses technical development and preliminary performance. Patient outcomes, prospective clinical effectiveness, and reductions in reporting time are not evaluated here.'),
 ],[
 h('Related work'),
 p('Reviews of deep learning in cancer diagnosis and breast pathology describe a broad range of applications, from image classification to biomarker quantification [@munir;aireview;datwani]. Within ER-IHC, Fauzi and colleagues investigated Allred scoring on WSIs, and Ahmad and colleagues evaluated DenseNet configurations for the classification of staining intensity [@fauzi;densenet]. These studies are relevant because errors at the cell-classification stage can propagate into a slide-level score.'),
 p('Cell detection and instance segmentation have been studied as alternative ways to obtain biomarker measurements [@jamaluddin;priego]. Trahearn and colleagues linked hormone-receptor scoring with co-registration in tumor regions [@trahearn]. Feng and colleagues addressed ER, PR, HER2, and Ki-67 through an automated image-analysis model [@feng]. Jha and colleagues described a modular system for automated IHC reporting [@jha]. The present work applies the same general need for quantitative analysis to an integrated annotation-and-reporting workflow using the authors’ breast IHC material.'),
 p('Clinical workflow studies provide a distinct form of evidence. Shafi and colleagues examined automated ER image analysis within a digital workflow; Salama and colleagues assessed digital breast-biomarker interpretation across scanners [@shafi;salama]. Jung and colleagues evaluated AI-assisted interpretation of ER, PR, and HER2 in a reader study of 201 cases [@jung]. Jeon and colleagues compared automated immunohistochemical assessment with a molecular assay [@jeon]. Such evaluations test reporting agreement or clinical interpretation, whereas an object-detection mAP describes a different endpoint.'),
 p('A separate literature attempts to infer receptor status directly from H&E morphology. Naik and colleagues examined hormonal-receptor prediction from H&E; Akbarnejad and colleagues developed a registered H&E/IHC dataset for receptor-status prediction [@naik;akbarnejad]. ACROBAT provides multi-stain breast WSIs for computational pathology [@acrobat]. These resources motivate further evaluation but do not constitute training or validation data for the current study unless explicitly stated.'),
 p('Virtual staining and representation learning extend these directions. Jia and colleagues investigated H&E–IHC feature fusion, while VIMs introduced prompt-conditioned virtual multiplex staining [@jia;vims]. PathoDuet and BioX-CPath explore multi-stain representation learning and explainable analysis, respectively [@pathoduet;biox]. The current platform instead measures the authors’ acquired IHC images. No virtual-staining or foundation-model experiments are claimed here.'),
 ])]},
 {'label':'Methods · study material','blocks':[
 h('Methods'),
 columns([
 h('1. Study material and digitization'),
 p('The study material comprises 75 breast cancer WSIs from Basavatarakam Indo-American Hospital, Hyderabad. IHC-stained slides were digitized at Tapadia Diagnostic Center using a Morphle scanner at 40× magnification. File sizes were approximately 8–12 GB per WSI. ER and PR formed the nuclear-biomarker analysis tasks, and HER2 formed the accompanying four-class image-classification task.'),
 p('The supplied records do not provide the number of patients, per-marker WSI totals, collection dates, antibody clones, staining platform, scanner pixel spacing, or the allocation of slides to training and testing. These details are necessary for complete reproduction of the dataset and for identifying the independent unit of evaluation. The total of 75 WSIs must therefore not be interpreted as 75 independent patients or as 75 WSIs for each marker.'),
 ],[
 h('2. Tile preparation and augmentation'),
 p('The ER/PR YOLOv8 model was trained using 512 × 512-pixel tiles. Preprocessing included tissue/background filtering and Reinhard color normalization [@reinhard]. The tile dimensions define the image unit used for ER/PR training; tile counts should not be interpreted as counts of independent slides or patients.'),
 p('Horizontal flipping, vertical flipping, and right-angle rotation were used for augmentation. Each ER and PR dataset contains 5,902 original tiles and 23,608 images after augmentation, consistent with four images per original tile. The HER2 dataset contains 11,500 images before augmentation and 46,000 afterward. Table 1 summarizes these datasets without treating augmented copies as additional independent cases.'),
 ]),
 table('Table 1. Dataset and image-partition counts recorded in the supplied study material.',
 ['Dataset','Before augmentation','After augmentation','Recorded training / test images','Classes'],
 [['ER','5,902','23,608','20,066 / 3,542','4'],['PR','5,902','23,608','20,066 / 3,542','4'],['HER2','11,500','46,000','40,000 / 6,000','4']],
 widths=[.12,.21,.21,.32,.14],
 note='The listed partitions are image counts, not documented patient- or slide-level splits. HER2 counts correspond to 10,000 training and 1,500 test images per class. Augmented images are not additional independent patients or slides.'),
 columns([
 h('3. Expert annotation'),
 p('Three pathologists annotated the preprocessed tiles. ER/PR nuclei were assigned to four classes: negative, weak, moderate, and strong. The annotation platform exported tile images and corresponding JSON records containing bounding-box coordinates. These records were converted into YOLO-compatible text files. Figure 1 illustrates the resulting expert annotations and model predictions.'),
 p('For a tile of width W and height H, a box defined by its corners was converted to a normalized center, width, and height. Each output row contained a numerical class identifier followed by x-center, y-center, width, and height. The numerical class mapping must be tied to the final model configuration; the class order must not be inferred from screenshot colors.'),
 ],[
 h('4. Reference assessment and partitioning'),
 p('The annotation records do not specify independent double reading, a consensus procedure, adjudication rules, or interobserver agreement. They also do not establish that each annotated nucleus was an invasive tumor nucleus. Because the scoring denominator depends on this distinction, tumor-region selection and exclusion of benign or stromal nuclei require explicit documentation.'),
 p('The recorded train/test image counts do not show whether source slides were separated before tiling and augmentation. Patient- or slide-level separation is needed to prevent related tissue regions and transformed copies from appearing in both partitions. Accordingly, the reported development results cannot yet establish performance on independent patients.'),
 ])]},
 {'label':'Methods · annotation examples','blocks':[
 h('Annotation and prediction examples'),
 p('Paired expert annotations and model predictions illustrate the detection task in ER- and PR-stained tissue. The panels retain the original labels and overlays and show how localized nuclei are assigned staining-intensity classes. Quantitative scoring agreement requires evaluation across an independently defined set of slides.'),
 image('fig01_annotation_prediction.jpg','Figure 1. Expert annotation and model prediction examples. (A) ER-stained tissue. (B) PR-stained tissue. In each panel, the left image shows annotation and the right image shows model output with class labels and confidence values. These selected visual examples illustrate localization and intensity classification; their independent-test-set membership is not documented.',580),
 ]},
 {'label':'Methods · platform and models','blocks':[
 h('5. Integrated platform and prediction pipeline'),
 image('fig02_workflow.png','Figure 2. Processing workflow reconstructed from the authors’ platform descriptions. Training annotations and inference outputs remain associated with their source tiles. HER2 is a companion classification branch; Allred scoring is applied to the ER/PR branch.',160),
 columns([
 h('WSI upload and interactive viewing'),
 p('The React-based dashboard accepts individual TIFF files or ZIP archives containing multiple slides. The frontend passes the selected file and topic information to a Flask upload service. The implementation notes describe a subsequent metadata request to a separate image service. Image name, topic, dimensions, and type support retrieval and organization in the viewing interface.'),
 p('VIPS converts slide images to the Deep Zoom Image (DZI) format. OpenSeadragon displays the resulting image pyramid with zoom and pan controls. The workflow is consistent with the practical need to process gigapixel WSIs through smaller regions [@dimitriou]. Images and annotations are retained in structured topic and image folders.'),
 h('Tile-wise inference and aggregation'),
 p('The implementation notes describe inference over high-resolution DZI tiles, with a minimum compressed-file size of 15 KB used as a filter. Detections at a confidence threshold of approximately 0.5 are retained. Images are submitted in groups of 500 for processing; this is a dispatch-group size and is not a confirmed training batch size or GPU minibatch setting.'),
 p('Class counts and detection coordinates are saved as JSON and CSV outputs. Annotated tiles are assembled into row-wise TIFF images, combined into a full-resolution image, and converted back into DZI for viewing. This reconstruction produces a visual report, while the stored coordinates and count summaries support further inspection.'),
 ],[
 h('ER/PR detection model'),
 p('YOLOv8 was used for ER/PR nucleus detection and staining-intensity classification, as confirmed by the authors. The implementation notes describe loading the detector through the Ultralytics interface. YOLO originates from a single-stage object-detection framework [@yolo]; the cited foundational paper is not a specification of the YOLOv8 architecture. The present task uses bounding boxes and four intensity classes. Pixel-accurate nuclear segmentation is not demonstrated by the supplied labels.'),
 p('The training summary reports 800 epochs, approximately 16 hours, and an ER/PR mAP of 0.98, which the authors attribute to YOLOv8. The final checkpoint, Ultralytics package version, model-size variant, optimizer, learning rate, hardware, seed, and validation protocol remain to be supplied. Consequently, the recorded development result is retained without inferring undocumented training settings.'),
 h('HER2 classification model'),
 p('DenseNet-121 is specified for HER2 tile classification. Dense connectivity combines features from preceding layers, and transition layers reduce spatial resolution between dense blocks. The study draft reports fine-tuning on the KMIT_HER2 dataset and a four-class accuracy of 94%. Training duration, epoch count, optimizer, and class-level metrics are not available.'),
 p('The image folders are labeled 0, 1, 2, and 3. These labels are retained as dataset classes. Their final mapping to clinical 0/1+/2+/3+ interpretation must be confirmed with the annotation protocol. No validated whole-slide HER2 aggregation rule or confirmatory in situ hybridization result is reported.'),
 ])]},
 {'label':'Methods · Allred calculation','blocks':[
 h('6. Allred score calculation and reporting'),
 p('For an analyzed region or slide, let n0, n1, n2, and n3 be the retained counts of negative, weak, moderate, and strong detections. The detected positive-cell percentage is computed as below. Calling this a tumor-cell percentage additionally requires a validated tumor-cell denominator. Slides with no eligible detections require an explicit unscorable state.'),
 equation('N = n0 + n1 + n2 + n3;   P = 100 × (n1 + n2 + n3) / N'),
 table('Table 2. Proportion score (PS) used in the documented scoring workflow.',
       ['Positive detections, P (%)','PS'],[['0','0'],['0 < P < 1','1'],['1 ≤ P ≤ 10','2'],['10 < P ≤ 33','3'],['33 < P ≤ 66','4'],['P > 66','5']],widths=[.76,.24],
       note='The continuous intervals make explicit the intended boundaries of the source’s rounded percentage bins. Final implementation must be checked at each boundary. The CAP breast-biomarker template is the scoring reference supplied by the authors [@cap].'),
 p('The final implementation uses the strongest positive class to assign IS: 3 if strong detections are present, otherwise 2 if moderate detections are present, otherwise 1 if weak detections are present. IS is 0 when no positive detections are present but N > 0. Allred-style reporting combines PS and IS. This prototype rule requires comparison with pathologist-assessed intensity; equivalence to a clinically validated intensity assessment has not been established.'),
 equation('Prototype combined score = PS + IS'),
 image('fig03_allred_reporting.jpg','Figure 3. Author-supplied calculation panel for the final strongest-positive rule, cropped from the interface for legibility. Counts are 14,553 weak, 22,239 moderate, 20,058 strong, and 47,071 negative detections (N = 103,921). The 56,850 positive detections give P ≈ 54.71% and PS = 4. Strong detections are present, so IS = 3 and the prototype combined score is 7. This is an implementation example, not an independently verified diagnosis.',285),
 small('Earlier modal-class screenshots are retained in the supplement as historical interface variants, not as the final scoring rule. No agreement statistic for the final Allred score is supplied.'),
 ]},
 {'label':'Results · ER and PR','blocks':[
 h('Results'),
 p('The development evaluation is summarized in Table 3. ER/PR detection and HER2 classification produced the reported metrics, and the platform rendered predictions alongside tissue images and converted detections into structured counts. The accompanying visual examples demonstrate the implemented workflow. A systematic error analysis and independent score-level validation are not available.'),
 table('Table 3. Development results recorded in the supplied manuscript.',
 ['Task','Model / method','Reported metric','Training record'],
 [['ER/PR detection','YOLOv8','mAP = 0.98','800 epochs; ≈16 h'],['HER2 tile classification','DenseNet-121','Accuracy = 94%','Fine-tuning; details not supplied'],['ER/PR score reporting','Count aggregation + PS/IS','No score-agreement metric supplied','Interface examples available']],
 widths=[.22,.24,.27,.27],note='The reported mAP is not identified as mAP@0.5 or mAP@0.5:0.95, and separate ER and PR results are not provided. Accuracy and mAP are different metrics; these values do not support a direct numerical comparison.'),
 h('ER/PR detection and WSI visualization'),
 p('Figure 4 shows the ER and PR viewing interfaces with detection overlays. The original material also contains tile galleries, enlarged local fields, and interactive scoring panels. These views connect spatial evidence with the aggregate output, allowing the user to revisit the tissue associated with a prediction.'),
 image('fig04_wsi_predictions.jpg','Figure 4. Whole-slide prediction interfaces from the authors’ study notes. (A) ER. (B) PR. Original class colors and predicted boxes are retained. The displayed panels demonstrate implementation of spatial overlays but do not establish sensitivity, specificity, or pathologist agreement.',365),
 p('The example in Figure 3 demonstrates an internally traceable count-to-score calculation under the strongest-positive rule. No raw slide-level result table is available to estimate exact-score agreement, weighted kappa, positive/negative agreement, or performance near a decision boundary. Therefore, the recorded mAP of 0.98 is reported only as a detector-development result.'),
 ]},
 {'label':'Results · HER2','blocks':[
 h('HER2 classification and visual output'),
 p('The HER2 training record contains 10,000 training images and 1,500 test images for each of four classes, totaling 40,000 training and 6,000 test images. The reported overall classification accuracy is 94%. The class sample images in Figure 5 and prediction overlays in Figure 6 are reproduced from the supplied study material.'),
 image('fig05_her2_samples.jpg','Figure 5. HER2 dataset examples labeled in the authors’ material. (A–D) Test examples for classes 0–3. (E–H) Training examples for classes 0–3. Labels are transcribed from the source; no independent reclassification or inference of diagnostic status has been performed. Original patches are 500 × 500 pixels.',260),
 p('The overlay marks tile-level category predictions in their tissue context. Because the source does not supply a slide-level aggregation rule, these tile outputs are not reported as validated final HER2 status. An overall accuracy also does not reveal which classes are confused or whether performance is consistent between slides.'),
 image('fig06_her2_overlay.jpg','Figure 6. Two author-supplied HER2 overlay fields. Colored tile boundaries show the source classifier output. The original visualization convention is retained. The study records contain no class-wise confusion matrix or independent slide-level HER2 concordance analysis.',210),
 ]},
 {'label':'Discussion','blocks':[
 h('Discussion'),
 columns([
 h('Integration and interpretability'),
 p('The central contribution is a connected digital workflow: tissue images are uploaded and tiled; pathologists create spatial annotations; models generate detections or tile classes; and the platform returns counts, scores, and overlays for review. The contribution is practical because it makes intermediate results visible. A final score can be inspected in relation to the corresponding nuclei, class counts, and tissue region rather than being displayed without supporting evidence.'),
 p('This approach complements earlier work on ER-IHC Allred scoring, intensity classification, and instance segmentation [@fauzi;densenet;priego]. The present detector uses bounding-box annotations and a four-class output, whereas other systems may segment nuclei or combine tissue and cell models. These differences affect both annotation burden and the types of errors that propagate into the final percentage. They also prevent a simple ranking of models from headline metrics.'),
 p('The recorded results support continued development, but the 0.98 mAP and 94% HER2 accuracy measure different tasks. Neither establishes the reliability of the Allred score. A reader study such as Jung and colleagues’ work evaluates a separate endpoint, and digital clinical-workflow validation such as that of Shafi and colleagues cannot be inferred from visual similarity alone [@jung;shafi]. Conference abstracts on automated nuclear-marker scoring and receptor prediction provide additional context but should be distinguished from full validation reports [@kapadia;lee;srinivas].'),
 h('Sources of measurement error'),
 p('The selection of the counting denominator is especially important. Detection of non-neoplastic nuclei may change the estimated positive fraction even when staining intensity is classified correctly. Missed nuclei, overlapping boxes, and repeated detections along tile boundaries may similarly affect counts. The supplied notes do not describe a tumor-cell eligibility model, boundary deduplication, or a slide-level adjudication process.'),
 p('Compressed-file size is a practical filtering heuristic but does not directly measure tissue content. A fixed 15 KB rule depends on image compression and texture, and could remove informative sparse regions. Reinhard normalization can reduce color differences, but its effect on IHC intensity classes requires assessment rather than assumption. Work on staining quality assurance and scanner validation illustrates why image-quality control matters to quantitative analysis [@baba;salama].'),
 ],[
 h('Validation and reproducibility limits'),
 p('The principal limitations concern incomplete experimental records. The current material lacks patient-level splits, the number of slides per marker, a final checkpoint identifier, class-wise performance, confidence intervals, and raw predictions. It does not establish the order of dataset splitting relative to augmentation. These omissions prevent estimation of generalization to independent patients and reproducibility of the reported training values.'),
 p('The strongest-positive intensity rule is an additional source of uncertainty. By construction, a retained strong detection determines IS even when weaker classes are more numerous; a false strong-class prediction could therefore change the score. The effect of rare detections, confidence thresholds, and staining heterogeneity requires measurement against pathologist reference scores. The older modal-class interface is not the final implementation.'),
 p('For HER2, confirmation is needed that the dataset labels correspond to the intended clinical interpretation and that membrane-related criteria were reflected in labeling. Cases with equivocal or heterogeneous staining require appropriate reference assessment. The available image-level accuracy does not establish performance for those cases or replace the complete biomarker-testing workflow described in the authors’ CAP reference [@cap].'),
 h('Relationship to broader research'),
 p('The supplied literature includes H&E-based subtype and survival analysis [@tafavvoghi;wetstein;liu] and computational pathology in triple-negative breast cancer [@corredor]. These studies motivate future extensions but are not experiments performed in this project. Similarly, caption-assisted annotation, virtual staining, and multi-stain representation learning remain potential research directions [@qiu;jia;vims;pathoduet;biox].'),
 p('Guidance for multiplex IHC/IF emphasizes documentation, image analysis, and data sharing [@taube]. Although the current study is not a multiplex-staining investigation, a similarly explicit record of slide provenance, annotation definitions, model versions, and output variables would improve the ability to audit and reproduce this platform. The complete original image set is retained in the accompanying supplement to preserve the available visual record.'),
 ])]},
 {'label':'Conclusion and declarations','blocks':[
 columns([
 h('Conclusion'),
 p('This study presents an integrated digital pathology platform for ER/PR cell detection, prototype Allred scoring, and companion HER2 tile classification. The platform combines WSI handling, expert annotation, tiled inference, structured count aggregation, and interactive visualization. The supplied development record reports an ER/PR mAP of 0.98 and HER2 classification accuracy of 94%, supported by qualitative examples of the implemented workflow.'),
 p('The findings demonstrate technical feasibility within the recorded study material. They do not yet establish independent slide-level scoring accuracy, clinical benefit, or improved patient outcomes. Complete documentation of preprocessing and evaluation settings, validation of the strongest-positive intensity rule, and comparison with pathologist reference scores are needed to determine the reliability of the complete reporting pipeline.'),
 h('Future directions'),
 p('The immediate priority is a reproducible evaluation with patients or slides separated before tiling and augmentation. This evaluation should retain the original slide identifier for every tile, report the number of independent cases in each partition, and include an untouched external or otherwise independent test set.'),
 p('ER/PR evaluation should report per-class detection results together with percentage-positive agreement and exact and weighted agreement for the final score. Borderline and heterogeneous cases need deliberate representation. The effects of tissue filtering, color normalization, threshold selection, non-tumor nuclei, and tile-edge duplication should be measured separately.'),
 p('HER2 evaluation should establish the class-label definition and compare tile-level and slide-level results with an appropriate pathology reference. A confusion matrix, class-wise precision and recall, and uncertainty estimates would clarify the meaning of the recorded overall accuracy. Evaluation across scanners and staining batches would address robustness.'),
 p('Further platform development may incorporate annotation adjudication, explicit quality-control flags, and versioned reports. Multi-stain alignment and representation-learning methods in the supplied references offer possible extensions once the present IHC scoring workflow has been validated.'),
 ],[
 h('Acknowledgements'),
 p('The study records identify Basavatarakam Indo-American Hospital, Hyderabad, as the source of tissue material and Tapadia Diagnostic Center as the scanning site. Three pathologists contributed annotations. Individual names, roles, and acknowledgement wording require confirmation by the authors.'),
 h('Author contributions'),
 p('[To be completed by the authors: conceptualization; data curation; clinical annotation; software; model development; validation; manuscript preparation; supervision.]'),
 h('Ethics and consent'),
 p('[To be completed by the authors: institutional review approval or waiver, approval identifier, consent or consent-waiver determination, and handling of patient information.] These details are not present in the supplied research documents.'),
 h('Funding'),
 p('[Funding sources and grant identifiers to be confirmed by the authors.]'),
 h('Competing interests'),
 p('[Competing-interest declaration to be supplied by each author.]'),
 h('Data and code availability'),
 p('The supplied resources contain manuscript text, dataset summaries, implementation descriptions, and selected images. They do not include a public dataset release, training code repository, or downloadable model checkpoint. The final availability statement should specify any access conditions and the location of releasable code or derived annotations.'),
 h('Supplementary material'),
 p('The accompanying supplementary document preserves all 41 extracted image assets, identifies their source documents, and contains a catalogue of the supplied bibliography. It includes alternate interface versions and additional tile examples that are not used as independent validation evidence.'),
 h('Manuscript status'),
 p('Prepared from the authors’ supplied material for author review. Bracketed administrative fields and the experimental reporting gaps listed in the separate author-verification document require resolution before submission.'),
 ])]},
]
