---
title: "Multiomics integration"
type: entity
category: concept
aliases: ["multiomics", "multi-omics integration", "data fusion"]
sources: [xiao-2025-ml-omics, khan-2026-water-kefir]
created: 2026-10-22
updated: 2026-10-27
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


### In [[khan-2026-water-kefir]]

- **Three integration strategies, named and distinguished** (§A roadmap…, p. 4): *sequence- or
  genome-centric* integration maps metatranscriptomics and metaproteomics onto metagenomics; *data
  fusion* links different layers statistically, with network-based integration as its example, "where
  nodes represent the biological features such as genes, proteins, and metabolites, and edges
  represent the coordinated changes"; and *knowledge-based* integration "maps different meta-omics
  data onto known metabolic pathways to model community function in-silico".
- **A survey of 12 tools** with their omics types, advantages and limitations
  ([[extracted/khan-2026-water-kefir/tables/table-2.md|Table 2]], p. 6). [[mofa]] and [[mixomics]]
  are the two the review puts on the face of its framework (Fig. 1, p. 5).
- **The obstacles are specific and mostly about reference data.** Compositional rather than absolute
  abundance, which "can also complicate the statistical analysis and mislead the interpretation";
  sparsity and missing values across layers; and above all that "many microbial genes, proteins, and
  metabolites of traditional fermented food communities like those of WK are not well characterized
  to date and are underrepresented in publicly available databases" (§Key challenges…, pp. 4–5).
- **Naming is a practical barrier**: "across different metabolomic platforms, the same chemical
  compounds are sometimes listed under different names and therefore may require manual curation to
  allow comparisons between datasets", and taxonomic profilers such as MetaPhlAn 4 and Kraken 2
  "rely on different classification strategies and databases, and delivers variable taxonomic
  assignments" (§Key challenges…, p. 5).
- **Co-extraction is the recommended design**: "simultaneous co-extraction of biomolecules from the
  same samples ensures consistency across omics datasets and reduces the chance of missing data",
  using biphasic solvent systems (§Key challenges…, pp. 4–5).
- **For this food it has not been done.** "To our knowledge, a multi-omics analysis combining all
  meta-omics approaches has not yet been applied to WK" (§Limitations…, p. 4).

## Relationships

- **uses** [[metabolomics]], [[metagenomics]], [[transcriptomics]], [[proteomics]], [[genomics]]
- **uses** [[graph-neural-network]], [[autoencoder]], [[artificial-neural-network]], [[random-forest]]
- **part-of** [[foodomics]], [[nutriomics]]

## Sources

- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §2.2, p. 4; §4.2, p. 8; §7.2, p. 19; Table 1, p. 6;
  Table 3, p. 11; Fig. 3, p. 14
- [[khan-2026-water-kefir]] (`13 water kefir multi omics.pdf`): §Limitations of single-omics approaches…, p. 4; §A roadmap…, p. 4; §Key challenges…, pp. 4–5; Table 2, p. 6; Fig. 1, p. 5
