---
title: "Principal component analysis"
type: entity
category: computational-model
aliases: ["PCA"]
sources: [xiao-2025-ml-omics, li-2026-baijiu-yeasts, chen-2020-terpenoid-flavor]
model_class: [Statistical]
validation: computational only
code_or_weights_available: Not stated
created: 2026-10-22
updated: 2026-10-27
---

# Principal component analysis

**Definition:** "a statistical method for reducing data set dimensions", "extensively used to analyze large
data sets containing numerous features per observation"; in Table 2, "linear dimensionality reduction,
maximizing variance retention" ([[xiao-2025-ml-omics]] §4.1, p. 7; Table 2, p. 9).

## Profile

| Field | Value |
|---|---|
| Architecture | linear projection onto principal components that retain most of the variance ([[xiao-2025-ml-omics]] Table 2, p. 9; §4.1, p. 7) |
| Task | unsupervised dimensionality reduction, visualisation and pattern recognition; preprocessing before clustering or classification ([[xiao-2025-ml-omics]] §2.1, p. 3; §4.1, p. 7). [[chen-2020-terpenoid-flavor]] puts it to a different use — locating a rate-limiting step from targeted proteomics, a hypothesis that was then tested by adding the gene (§Diversification…, p. 4) |
| Inputs | high-dimensional omics, spectral or sensor data ([[xiao-2025-ml-omics]] §4.1, p. 7); GC-MS volatile concentrations, median-imputed and UV-scaled ([[li-2026-baijiu-yeasts]] §3.4, p. 7); targeted proteomics of a monoterpene pathway, with no preprocessing stated ([[chen-2020-terpenoid-flavor]] §Diversification…, p. 4) |
| Outputs | principal components (scores) summarising the data; in [[chen-2020-terpenoid-flavor]] the reported output is not a component but the conclusion drawn from it, that monoterpene synthase concentration should be raised (§Diversification…, p. 4) |
| Training data | n/a (an unsupervised method fitted to each dataset) |
| Performance | not reported as a number in [[xiao-2025-ml-omics]] (§4.1, p. 7); variance explained by PC1 + PC2 of 63.16%–67.57% across four baijiu-yeast datasets ([[li-2026-baijiu-yeasts]] §§3.4–3.7, pp. 7–13); no variance figure in [[chen-2020-terpenoid-flavor]], which reports only the downstream experimental gain of ∼40% more limonene (§Diversification…, p. 4) |
| Validation details | computational only and descriptive in [[xiao-2025-ml-omics]] and [[li-2026-baijiu-yeasts]]; **experimentally followed up** in [[chen-2020-terpenoid-flavor]], where the bottleneck the analysis pointed at was tested by introducing an additional limonene synthase gene (§Diversification…, p. 4) — the only use of PCA across the three sources whose conclusion was checked in the laboratory |
| Code or weights | n/a (a general method); SIMCA-P 14.1 in [[li-2026-baijiu-yeasts]] (§2.10, p. 5); no software named in [[chen-2020-terpenoid-flavor]] (§Diversification…, p. 4) |
| Source wording | "By preserving key information and facilitating multidimensional data representation, PCA improves data interpretability" ([[xiao-2025-ml-omics]] §4.1, p. 7); "a principle component analysis of targeted proteomics data suggested that elevating monoterpene synthases concentration would increase pathway productivity" ([[chen-2020-terpenoid-flavor]] §Diversification…, p. 4, where "principle" is the source's spelling) |
| Classification rationale | `Statistical`: the review itself calls PCA "a statistical method", although Table 2 lists it under "classical ML algorithms" (ingest inference; the statistical label follows the review's definition); [[li-2026-baijiu-yeasts]] lists it among "Multivariate statistical analyses" (§2.10, p. 5). [[chen-2020-terpenoid-flavor]] applies no label to it at all, and the value is unchanged by that source |
| Sources reviewed | [[xiao-2025-ml-omics]], [[li-2026-baijiu-yeasts]], [[chen-2020-terpenoid-flavor]] |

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

### In [[li-2026-baijiu-yeasts]]

- PCA of HS-SPME-GC-MS volatiles separated the traditional baijiu process from every acetic acid, ethanol
  and inoculum-volume treatment, and grouped the treatments (e.g. 14% and 16% inoculum apart from 12%,
  18% and 20%) (§3.4–3.6, pp. 7–12; Fig. 5A-1, B-1, C-1, p. 11).
- The paper reads its strain PCA as grouping TT with F6D-1 and F18D-18 with F12D-38, but the plot shows
  eight separate groups; those groupings appear only in the hierarchical clustering (§3.7, p. 13;
  Fig. 5D-1, D-3, p. 11; ingest observation, [[extracted/li-2026-baijiu-yeasts/gaps.md|gaps]] item 9).
- Where PCA and VIP-based clustering disagreed, the authors explain that "PCA uses all variables, where
  minor compounds may enhance apparent similarity", while the clustering "focuses on key discriminative
  metabolites" (§3.4, p. 8).


### In [[chen-2020-terpenoid-flavor]]

- **Used once, to locate a pathway bottleneck from proteomics**: "a principle component analysis of
  targeted proteomics data suggested that elevating monoterpene synthases concentration would increase
  pathway productivity. Indeed, by introducing an additional limonene synthase gene, limonene
  production increased by ∼40%" (§Diversification of Terpenoid Structures, p. 4; "principle" is the
  source's spelling). Table 2 records the resulting 600 mg/L limonene row as "PCA of proteomics guided
  identification of bottleneck enzyme" (p. 3).
- **It is one of only two computational methods the review names at all**, with
  [[genome-scale-metabolic-model]]-based target identification; neither is given a tool, a dataset or a
  performance figure (ingest observation). This is the review's whole computational content, which is
  what makes it a pre-AI baseline against the model-driven sources in this wiki.
- **The result was validated experimentally**, which is unusual for a target-identification claim here:
  the prediction was tested by adding the gene and measuring the gain (§Diversification…, p. 4).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Variance explained, PC1; PC2 (acetic acid dataset) | 47.38; 16.70 | % | *W. anomalus* strains, averaged | in silico | GC-MS volatiles, UV scaling | [[li-2026-baijiu-yeasts]] §3.4, p. 7 |
| Variance explained, PC1; PC2 (ethanol dataset) | 38.81; 24.35 | % | as above | in silico | as above | [[li-2026-baijiu-yeasts]] §3.5, p. 8 |
| Variance explained, PC1; PC2 (inoculum dataset) | 39.50; 26.51 | % | as above | in silico | as above | [[li-2026-baijiu-yeasts]] §3.6, p. 12 |
| Variance explained, PC1; PC2 (strain dataset) | 42.58; 24.99 | % | seven strains + TT | in silico | as above | [[li-2026-baijiu-yeasts]] §3.7, p. 13 |
| Limonene production increase after PCA-guided addition of a limonene synthase gene | ∼40 | % | not stated | not stated | target from principal component analysis of targeted proteomics | [[chen-2020-terpenoid-flavor]] §Diversification…, p. 4 |

## Relationships

- **is-a** dimensionality-reduction method within [[machine-learning]] (classical)
- **contrasts-with** [[partial-least-squares]] (PLS-DA is the supervised counterpart)
- **used-by** [[hierarchical-cluster-analysis]], [[support-vector-machine]], [[random-forest]] pipelines
- **used-in-process** [[food-authentication]]
- **contrasts-with** [[protocatechuic-acid]] — unrelated, but also abbreviated PCA in the fermentation
  literature; the alias PCA belongs to this page only (ingest observation)

## Sources

- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §2.1, p. 3; §4.1, p. 7; §5.1, p. 10; §5.2,
  p. 12; §7.1, p. 17; Table 2, p. 9; Table 4, p. 17
- [[li-2026-baijiu-yeasts]] (`07 Fengxiang Taibai Baijiu Fermentation.pdf`): §2.10, p. 5; §3.4–3.7,
  pp. 7–13; Fig. 5, p. 11
- [[chen-2020-terpenoid-flavor]] (`12 terpenoid flavor and fragrance.pdf`): §Diversification of Terpenoid Structures, p. 4; Table 2, p. 3
