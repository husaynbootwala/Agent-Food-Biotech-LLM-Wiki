---
title: "Olive oil"
type: entity
category: food-product
aliases: ["extra virgin olive oil", "EVOO"]
sources: [xiao-2025-ml-omics]
created: 2026-10-22
updated: 2026-10-22
---

# Olive oil

**Definition:** A food oil used in the review as a standard case of ML-based authentication: adulteration of
extra virgin olive oil and classification of varieties ([[xiao-2025-ml-omics]] §2.1, p. 3; §5.2, p. 12).

## Key Details

### In [[xiao-2025-ml-omics]]

- **Adulteration:** SVM models on chromatographic fingerprints of extra virgin olive oil (EVOO) "detect
  adulteration with lower-grade oils, greatly enhancing the efficiency and reliability of screening protocols"
  (§2.1, p. 3) ([[support-vector-machine]]). The cited study (reference 25) is about pigment compositions
  (reference title, p. 21).
- **Varieties:** NMR metabolomics with chemometrics, PCA and RF classified olive oils "from four different
  varieties in California's ultrahigh-density cultivation systems" (§5.2, p. 12; Table 1, p. 6)
  ([[nmr-spectroscopy]], [[random-forest]]).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Olive oil varieties classified | 4 | varieties | n/a (olive oil) | not stated | NMR metabolomics; PCA and RF; California ultrahigh-density cultivation | [[xiao-2025-ml-omics]] §5.2, p. 12 |

## Relationships

- **measured-by** [[nmr-spectroscopy]]
- **part-of** [[food-authentication]] examples

## Sources

- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §2.1, p. 3; §5.2, p. 12; Table 1, p. 6;
  reference 25, p. 21
