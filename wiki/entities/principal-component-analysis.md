---
title: "Principal component analysis"
type: entity
category: computational-model
aliases: ["PCA"]
sources: [xiao-2025-ml-omics]
model_class: [Statistical]
validation: computational only
code_or_weights_available: Not stated
created: 2026-10-22
updated: 2026-10-22
---

# Principal component analysis

**Definition:** "a statistical method for reducing data set dimensions", "extensively used to analyze large
data sets containing numerous features per observation"; in Table 2, "linear dimensionality reduction,
maximizing variance retention" ([[xiao-2025-ml-omics]] §4.1, p. 7; Table 2, p. 9).

## Profile

| Field | Value |
|---|---|
| Architecture | linear projection onto principal components that retain most of the variance ([[xiao-2025-ml-omics]] Table 2, p. 9; §4.1, p. 7) |
| Task | unsupervised dimensionality reduction, visualisation and pattern recognition; preprocessing before clustering or classification ([[xiao-2025-ml-omics]] §2.1, p. 3; §4.1, p. 7) |
| Inputs | high-dimensional omics, spectral or sensor data |
| Outputs | principal components (scores) summarising the data |
| Training data | n/a (an unsupervised method fitted to each dataset) |
| Performance | not reported as a number; described as improving interpretability ([[xiao-2025-ml-omics]] §4.1, p. 7) |
| Validation details | computational only; used descriptively in the cited studies |
| Code or weights | n/a (a general method) |
| Source wording | "By preserving key information and facilitating multidimensional data representation, PCA improves data interpretability" (§4.1, p. 7) |
| Classification rationale | `Statistical`: the review itself calls PCA "a statistical method", although Table 2 lists it under "classical ML algorithms" (ingest inference; the statistical label follows the review's definition) |

## Key Details

### In [[xiao-2025-ml-omics]]

- **Foundation, not endpoint:** PCA and PLS-DA "serve as foundational tools for reducing dimensionality and
  rapidly classifying omics data sets", but "often remain descriptive without further biological
  interpretation" (§2.1, p. 3).
- **Examples:** abalone muscle texture showed that plant-protein source affects chewiness (§4.1, p. 7;
  Table 2, p. 9); with an [[electronic-nose]] and [[hierarchical-cluster-analysis]], PCA condensed odour data
  so that local Chinese and Western pig breeds clustered apart (§4.1, p. 7); with GC−MS and discriminant
  analysis it separated wines by origin (§5.1, p. 10); with NMR metabolomics and RF it classified olive oils
  (§5.2, p. 12); it reduced hyperspectral dimensions before an SVM classified apple origin (§5.2, p. 12).
- **Diagnostics:** batch or instrument effects show up as "batch clustering in PCA plots" (Table 4, p. 17).
- Used with PLS-DA against microbiome data sparsity, alongside pseudo-count methods (§7.1, p. 17).

## Relationships

- **is-a** dimensionality-reduction method within [[machine-learning]] (classical)
- **contrasts-with** [[partial-least-squares]] (PLS-DA is the supervised counterpart)
- **used-by** [[hierarchical-cluster-analysis]], [[support-vector-machine]], [[random-forest]] pipelines
- **used-in-process** [[food-authentication]]

## Sources

- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §2.1, p. 3; §4.1, p. 7; §5.1, p. 10; §5.2,
  p. 12; §7.1, p. 17; Table 2, p. 9; Table 4, p. 17
