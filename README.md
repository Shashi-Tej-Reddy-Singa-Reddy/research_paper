# research_paper
research paper

## Prepared manuscript

**AI-Based Allred Scoring for Breast Cancer**

- [Editable manuscript](manuscript/AI_Based_Allred_Scoring_for_Breast_Cancer.docx)
- [Print PDF](manuscript/AI_Based_Allred_Scoring_for_Breast_Cancer.pdf)
- [Complete document package](manuscript/Manuscript_Package.zip)
- [Supplementary images and reference catalogue](manuscript/Supplementary_Images_and_References.pdf)
- [Author-verification notes](manuscript/Author_Verification_Notes.pdf)
- [Text-editing version](manuscript/AI_Based_Allred_Scoring_for_Breast_Cancer.md)

The manuscript follows the layout and section pattern of the Shaistha Aara coauthored reference article. Its study material, images, and references come from the three author-supplied Google Docs. No results or images were transferred from the layout reference.

The six authors are included in the supplied order. The confirmed ER/PR model is **YOLOv8**, trained on **512 × 512-pixel tiles**, and the confirmed PR counts are **5,902 → 23,608**. The final intensity rule uses the **strongest positive class**. These decisions supersede conflicting entries in the original documents. Affiliations and corresponding-author details are intentionally left blank at the author's request.

This is an author-review manuscript. Administrative declarations and missing evaluation details identified in the verification notes require completion before submission. The confirmed scoring implementation still requires validation against pathologist reference scores.

The supplementary document preserves all 41 original image assets and the supplied reference catalogue. Editable Word versions of the supplement and verification notes are also in `manuscript/`. Original source documents are in `sources/`; extracted originals and image provenance are retained.

## Rebuilding

Install the packages in `tools/requirements.txt` into a Python environment, then run:

```sh
python3 tools/prepare_figures.py
python3 tools/build_documents.py
python3 tools/check_documents.py
```

The builder uses the Arial fonts installed on macOS. Both main outputs share the content in `tools/manuscript_content.py`. `tools/check_documents.py` checks text retention, image counts, arithmetic, and PDF page boundaries and generates page previews. Word pagination can vary by editor; the PDF is the visually checked print edition.
