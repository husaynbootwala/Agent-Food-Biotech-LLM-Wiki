# Table 2 — xiao-2025-ml-omics

**Caption (verbatim):** Table 2. Representative Machine Learning Algorithms in Omics Data Analysis

**Page:** 9 (PDF page index; the table is printed rotated 90° and fills the page)
- read_via: text-layer, visual
- read_via notes: cell text from the PyMuPDF 1.28.2 text layer; row and column assignment from a 200 dpi
  render of the rotated page, read visually. Docling 2.140.0 scrambled this table and was not used. Every
  cell string was checked against the text layer by script (all 55 cells found verbatim).

| ML | representative algorithm | functions | application in omics data analysis | references |
|---|---|---|---|---|
| classical ML algorithms | dimensionality reduction | reduce data dimension; retain key information; assist in visualization and feature extraction | PCA of the texture differences in abalone muscle; PLS-DA correlation of obesity genes with metabolites | 73−75 |
| classical ML algorithms | PCA | linear dimensionality reduction, maximizing variance retention | analysis of the effect of plant protein sources on the chewing properties of abalone | 77 |
| classical ML algorithms | PLS-DA | supervised dimensionality reduction, enhancing intergroup differences | metabolomics—transcriptomics combined analysis of obesity risk | 79 |
| classical ML algorithms | clustering | unsupervised sample grouping; discovering potential data patterns | K-means algorithm identifies dietary patterns and their correlation with health; HCA combined with electronic nose distinguishes odor characteristics of different pig breeds | 81−84 |
| classical ML algorithms | K-means | fast clustering based on distance | user dietary demand segmentation, such as athletes and pregnant women | 82 |
| classical ML algorithms | HCA | tree-based hierarchical clustering | using the electronic nose combined with PCA and HCA algorithms to identify the odor differences between Chinese and Western pig breeds | 84 |
| classical ML algorithms | RF | integrating learning to combat overfitting; ranking of feature importance | GC−MS combined with RF algorithm for identifying the origin of Donghua Xiang rice; development of personalized dietary recommendation system | 86,87 |
| DL | DNNs | automatic feature extraction; processing heterogeneous data fusion | Identification of tianmacin glycosides and its association with antioxidant activity; prediction of texture by fish ball starch/salt concentration | 94−99 |
| DL | CNNs | local feature capture; advantages in image/spectrum processing | food RGB image classification; prediction of multisource data on fruit and vegetable sugar and acid content | 103−105 |
| DL | RNNs | temporal dynamic modeling; nonlinear relationship mining | prediction of lipid metabolism pathways in peanut processing; dynamic analysis of sugar-acid ratio during apple storage period | 106−108,110 |
| DL | LSTM/GRU | solve the problem of long-term sequence dependence | modeling the association between the APOE4 gene and the temporal sequence of fatty acid metabolism | 68 |

**Merged cells:** the first column is printed as two spanning cells, "classical ML algorithms" (rows 1–7) and
"DL" (rows 8–11); the value is repeated on every row in the CSV and in the table above. Reference ranges use
the minus-sign character (−) as printed.

**Footnotes and abbreviations:** none printed with the table. PCA principal component analysis; PLS-DA
partial least-squares discriminant analysis; HCA hierarchical clustering analysis; RF random forest; DNNs
deep neural networks; CNNs convolutional neural networks; RNNs recurrent neural networks; LSTM long
short-term memory; GRU gated recurrent units (all defined in the body text).

**Discrepancies with the body text:** (1) the RF row names "Donghua Xiang rice", while the body text on
p. 7 names the same study (reference 86) "“Daohuaxiang” rice" (`gaps.md` item 2); (2) the DNN row
attributes "Identification of tianmacin glycosides" to DNNs (references 94−99), while the body text on p. 8
attributes the Gastrodiae rhizoma glycoside grading to a combined SVM and CNN model (reference 97)
(`gaps.md` item 3). "Tianmacin" is printed as here; tianma is the Chinese name of Gastrodia (background,
not from sources).

**Unreadable cells:** none.
