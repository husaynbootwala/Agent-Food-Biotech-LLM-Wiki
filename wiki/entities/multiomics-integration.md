---
title: "Multiomics integration"
type: entity
category: concept
aliases: ["multiomics", "multi-omics integration", "data fusion"]
sources: [xiao-2025-ml-omics]
created: 2026-10-22
updated: 2026-10-23
---

# Multiomics integration

**Definition:** Combining data from several omics layers (genomics, transcriptomics, proteomics,
metabolomics and others) in one analysis; in the review, [[deep-learning|deep learning]] models "integrate heterogeneous data
sources through various fusion strategies" ([[xiao-2025-ml-omics]] §4.2, p. 8).

## Key Details

### In [[xiao-2025-ml-omics]]

- **Three fusion levels** (§4.2, p. 8):
  - "Soft-level fusion (or early fusion) combines raw or preprocessed data inputs from different sources
    prior to model training";
  - "midlevel fusion (or intermediate fusion) learns separate representations for each data type before
    integrating them in intermediate layers";
  - "high-level fusion (or late fusion) trains separate models on different data sources and merges their
    predictions post hoc".
- **Trade-off:** "data fusion at the feature level (genes, proteins, and metabolites) typically yields the
  highest predictive accuracy; data fusion at the decision level provides the most interpretable framework
  for quantifying the contribution of each omic layer to the final model" (§4.2, p. 8).
- **Other strategies:** multiview learning aligns latent representations of complementary views;
  [[graph-neural-network]]s operate directly on biological networks (§4.2, p. 8); [[autoencoder]]s compress
  and integrate layers (Table 1, p. 6); ensemble learning suits metabolome–metagenome fusion (Table 3, p. 11).
- **Knowledge-driven integration:** adding metabolic pathway and gene ontology information to ML workflows
  "can significantly improve model performance and interpretability" (§7.2, p. 19).
- **Still open:** integrating metabolomics, metagenomics, transcriptomics and proteomics "within longitudinal
  or interventional study designs" remains a challenge (§2.2, p. 4); multidimensional data integration is one
  of the four challenges in Fig. 3 (p. 14).

## Relationships

- **uses** [[metabolomics]], [[metagenomics]], [[transcriptomics]], [[proteomics]], [[genomics]]
- **uses** [[graph-neural-network]], [[autoencoder]], [[artificial-neural-network]], [[random-forest]]
- **part-of** [[foodomics]], [[nutriomics]]

## Sources

- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §2.2, p. 4; §4.2, p. 8; §7.2, p. 19; Table 1, p. 6;
  Table 3, p. 11; Fig. 3, p. 14
