# Table 1 — xiao-2025-ml-omics

**Caption (verbatim):** Table 1. Representative Application of Machine Learning in Foodomics and Nutriomics

**Page:** 6 (PDF page index; the table is printed rotated 90° on the page)
- read_via: text-layer, visual
- read_via notes: cell text from the PyMuPDF 1.28.2 text layer; row and column assignment from a 200 dpi
  render of the rotated table region, read visually. Docling 2.140.0 was tried and failed on this table
  (it does not handle the rotation and scrambles rows and columns), so its output was not used. Every cell
  string was checked against the text layer by script (all 42 cells found verbatim, ignoring line-break
  hyphens).

| omics data sets | analyzing tools | specific algorithms | applications | key outcomes | references |
|---|---|---|---|---|---|
| transcriptomics (e.g., mRNA), proteomics, metabolomics | DL | autoencoders (AEs), e.g., with orthogonal constraints (JISAE-O1) | dimensionality reduction and integration of multiomics data for food origin traceability or biomarker discovery | effectively compresses high-dimensional data while preserving biological information; enables visualization and reveals hidden patterns | 49 |
| whole genome sequencing (WGS), whole exome sequencing (WES) | DL | DNNs, GNNs | integrating multiomics data and revealing the complex mechanisms of cancer | identify the unmarked tumor subtypes and associate them with the known mutation characteristics | 50 |
| metabolomics | ML | SVM, decision tree | distinguish between breast cancer and normal samples, or predict disease subtypes | establish an early detection model for breast cancer, with an accuracy rate of up to 95% | 51 |
| metabolomics | the combination of traditional ML and DL | combined model of SVM and GNNs | distinguishing different grades of Gastrodiae rhizoma based on phenolic glycoside markers | successfully graded Gastrodiae rhizoma by parishin content, revealing parishins A and B as pivotal for its antioxidant activity and overall bioactivity | 97 |
| metabolomics | DL | ANNs | rapid pathogen identification and adaptability prediction in food safety monitoring | enhanced detection efficiency, and informed strategies for food processing and storage to mitigate safety risks | 143 |
| NMR-based metabolomics data | ML | PCA, RF | to trace food geographical origins and authenticate varieties, specifically for classifying olive oils in California’s ultrahigh-density cultivation systems | enabled accurate classification of olive oils from four different varieties, providing a reliable method for origin verification and quality control in the food market | 148 |
| transcriptomics, metabolomics | network analysis | correlation networks, Bayesian networks | constructing interaction networks to understand postharvest biological processes or nutrient biosynthesis pathways | identifies key regulatory genes/metabolites; hypothesizes functional relationships and pathway associations within biological systems | 52 |

**Footnotes and abbreviations:** none printed with the table. Abbreviations are defined in the body text:
DL deep learning, ML machine learning, SVM support vector machine, DNN deep neural network, GNN graph neural
network, ANN artificial neural network, PCA principal component analysis, RF random forest, NMR nuclear
magnetic resonance. "JISAE-O1" is not expanded anywhere in the article. "Gastrodiae rhizoma" is printed in
italics.

**Hyphenation:** line-break hyphens inside cells were removed where the word is unhyphenated ("orthog-onal"
→ "orthogonal", "net-works" → "networks", "func-tional" → "functional").

**Discrepancy with the body text:** the Gastrodiae rhizoma row names a "combined model of SVM and GNNs",
while the body text on p. 8 describes the same study (same reference, 97) as "a combined model of SVM and
CNNs" (`gaps.md` item 1).

**Unreadable cells:** none.
