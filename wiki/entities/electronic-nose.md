---
title: "Electronic nose"
type: entity
category: analytical-method
aliases: ["e-nose"]
sources: [xiao-2025-ml-omics]
created: 2026-10-22
updated: 2026-10-22
---

# Electronic nose

**Definition:** A sensor array that captures odour data; the review uses it, often together with an
electronic tongue, as a multisensor input to ML for flavour and quality evaluation
([[xiao-2025-ml-omics]] §4.1, p. 7; §5.2, p. 12; §5.3, p. 13).

## Key Details

### In [[xiao-2025-ml-omics]]

- **Pig breeds:** odour data from local Chinese and Western pig breeds, captured by electronic nose, were
  condensed by PCA and clustered by HCA into separate breed clusters (§4.1, p. 7; Table 2, p. 9)
  ([[hierarchical-cluster-analysis]]).
- **Multisensor quality evaluation:** "ML is highly proficient at integrating multisensor data—such as from
  electronic tongues, electronic noses, and spectral analysis—to enable comprehensive food quality
  evaluation" (§5.2, p. 12).
- **Flavour:** deep ANNs decoded electronic tongue/nose signals into umami intensity with ">92% accuracy"
  for fermented sauces (§5.3, p. 13); a model fusing electronic tongue and nose data "has succeeded in
  classifying and predicting beer flavors" (§5.3, p. 13) ([[beer]], [[flavor-prediction]]).
- Reference 24 concerns Chinese liquor discrimination by electronic nose (reference title, p. 21).

## Relationships

- **used-by** [[principal-component-analysis]], [[hierarchical-cluster-analysis]],
  [[artificial-neural-network]]
- **used-in-process** [[flavor-prediction]]
- **contrasts-with** [[sensory-panel]] (instrumental vs. human assessment of odour and taste)

## Sources

- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §4.1, p. 7; §5.2, p. 12; §5.3, p. 13; Table 2,
  p. 9; reference 24, p. 21
