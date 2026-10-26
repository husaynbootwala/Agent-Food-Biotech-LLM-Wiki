---
title: "Hierarchical cluster analysis"
type: entity
category: computational-model
aliases: ["HCA", "hierarchical clustering analysis", "hierarchical clustering"]
sources: [xiao-2025-ml-omics, li-2026-baijiu-yeasts]
model_class: [Machine Learning]
validation: computational only
code_or_weights_available: Not stated
created: 2026-10-22
updated: 2026-10-25
---

# Hierarchical cluster analysis

**Definition:** "Hierarchical clustering analysis (HCA), which relies on tree diagrams, measures the
similarity or distance between samples, progressively merging or dividing them to create a hierarchical
structure" ([[xiao-2025-ml-omics]] §4.1, p. 7).

## Profile

| Field | Value |
|---|---|
| Architecture | tree-based (agglomerative or divisive) clustering by similarity or distance ([[xiao-2025-ml-omics]] §4.1, p. 7; Table 2, p. 9) |
| Task | unsupervised grouping of samples by quality indicators or odour profiles ([[xiao-2025-ml-omics]] §4.1, p. 7) |
| Inputs | multiple food quality indicators; principal components of electronic-nose odour data ([[xiao-2025-ml-omics]] §4.1, p. 7); concentrations of the VIP > 1 volatiles from OPLS-DA ([[li-2026-baijiu-yeasts]] §3.4, p. 8) |
| Outputs | a hierarchy of clusters (dendrogram) |
| Training data | n/a (unsupervised) |
| Performance | not reported as a number |
| Validation details | computational only |
| Code or weights | n/a (a general method) |
| Source wording | "tree-based hierarchical clustering" (Table 2, p. 9) |
| Classification rationale | `Machine Learning`: listed with clustering under classical ML ([[xiao-2025-ml-omics]] Table 2, p. 9) (unambiguous) |
| Sources reviewed | [[xiao-2025-ml-omics]], [[li-2026-baijiu-yeasts]] |

## Key Details

### In [[xiao-2025-ml-omics]]

- Allows "a thorough evaluation of numerous quality indicators in food, enabling swift classification and
  assessment of the food quality" (§4.1, p. 7).
- Worked example: odour data from local Chinese and Western pig breeds were captured with an
  [[electronic-nose]], condensed by [[principal-component-analysis]], then clustered by HCA, "successfully
  classifying samples from different breeds into separate clusters" (§4.1, p. 7; Table 2, p. 9).

### In [[li-2026-baijiu-yeasts]]

- Heatmaps with dendrograms of the VIP > 1 volatiles grouped baijiu fermentation treatments (e.g.
  0.05% with 0.10% acetic acid, 0.20% with 0.25%, and 0.15% with the traditional process) and strains of
  [[wickerhamomyces-anomalus]] into four groups (§3.4, p. 8; §3.7, p. 13; Fig. 5A-3, D-3, p. 11).
- The clustering sometimes disagreed with the PCA of all compounds, which the authors attribute to HCA
  using only "key discriminative metabolites" (§3.4, p. 8); for the strains, the groupings the text
  reports match the HCA but not the PCA plot (ingest observation,
  [[extracted/li-2026-baijiu-yeasts/gaps.md|gaps]] item 9).

## Relationships

- **is-a** unsupervised clustering method within [[machine-learning]]
- **uses** [[principal-component-analysis]] output in the pig-breed example
- **contrasts-with** [[k-means-clustering]]

## Sources

- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §4.1, p. 7; Table 2, p. 9
- [[li-2026-baijiu-yeasts]] (`07 Fengxiang Taibai Baijiu Fermentation.pdf`): §3.4, p. 8; §3.7, p. 13;
  Fig. 5, p. 11
