# Table 3 — xiao-2025-ml-omics

**Caption (verbatim):** Table 3. Applications of Machine Learning in Food Component Analysis

**Page:** 11 (PDF page index; the table is printed rotated 90° in the lower part of the page)
- read_via: text-layer, visual
- read_via notes: cell text from the PyMuPDF 1.28.2 text layer; row and column assignment from a 200 dpi
  render of the rotated region, read visually. Docling 2.140.0 scrambled this table and was not used. Every
  cell string was checked against the text layer by script (all 20 cells found verbatim).

| algorithm type | typical application scenario | advantages | limitations | references |
|---|---|---|---|---|
| supervised learning | food origin traceability, such as wine-producing area discrimination | the classification accuracy is quite high. For instance, the accuracy rate of SVM exceeds 95%. | in supervised learning methods, the performance optimization of the model is highly dependent on the continuous supply of large-scale and high-quality labeled sample sets. | 121 |
| unsupervised learning | microbial community clustering analysis, such as flora clustering at different fermentation stages | without the need for manual label marking, it can effectively reveal the inherent correlations and distribution patterns among data samples. | due to the lack of clear supervisory signals in unsupervised learning methods, the interpretability of their nonlinear feature extraction process is significantly limited, resulting in a decrease in the credibility of modeling in fields such as bioinformatics that require mechanism explanations. | 256 |
| ensemble learning | multiomics data fusion, such as metabolome and metagenome fusion | it has remarkable antioverfitting characteristics. For instance, the RF algorithm effectively selects key variables through a feature importance ranking mechanism. | due to the iterative superposition characteristic of the base model and the complexity of the high-dimensional parameter space, its memory consumption and parallel computing requirements increase exponentially, resulting in challenges in hardware resource adaptation in industrial-scale massive data scenarios. | 257 |
| DL | feature extraction of high-dimensional spectral data, such as near-infrared image analysis | through the automation feature construction technology, it is possible to effectively depict complex nonlinear correlation features, and it is particularly suitable for the ensemble learning methods of the gradient boosting framework. | based on the multilayer nonlinear transformation characteristics of DNNs, the feature representation of the hidden layer exhibits a significant tendency toward black-box operation, making it difficult to meet the transparency requirements for model auditing in high-sensitivity application scenarios such as medical decision support. | 257 |

**Footnotes and abbreviations:** none printed with the table. SVM support vector machine; RF random forest;
DL deep learning; DNNs deep neural networks.

**Hyphenation:** line-break hyphens removed inside cells ("dis-crimination", "cluster-ing", "fer-mentation",
"meta-genome", "learn-ing").

**Notes:** references 256 and 257 are cited only in this table. Reference 257 (soluble solids content of
apple by near-infrared spectra with PLSR and CNN) is cited for both the ensemble-learning and the DL rows;
its title does not concern ensemble learning (`gaps.md` item 7). The 95 % SVM accuracy is given without a
dataset or conditions.

**Unreadable cells:** none.
