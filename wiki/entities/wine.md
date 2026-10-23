---
title: "Wine"
type: entity
category: food-product
aliases: []
sources: [xiao-2025-ml-omics]
created: 2026-10-22
updated: 2026-10-23
---

# Wine

**Definition:** A fermented beverage that appears in the review in three ML applications: aroma prediction,
origin identification and sensory-score prediction ([[xiao-2025-ml-omics]] §2.1, p. 3; §5.1, p. 10;
§5.3, p. 13).

## Key Details

### In [[xiao-2025-ml-omics]]

- **Aroma:** ANNs predicted "the aroma profile of Pinot Noir wine based on environmental variables and GC−MS
  volatility maps" (§2.1, p. 3) ([[artificial-neural-network]], [[gc-ms]]).
- **Origin:** GC−MS data analysed by PCA and discriminant analysis distinguished wines of different origins
  and identified origin-specific peaks, "a rapid and nondestructive way to detect wine origins" (§5.1,
  p. 10); SVM accuracy above 95 % is cited for wine-producing area discrimination (Table 3, p. 11)
  ([[food-authentication]]).
- **Sensory scores:** XGBoost reached R² above 0.5 across 15 sensory descriptors, outperforming traditional
  statistics, with value in pinpointing key aroma compounds and in monitoring fermentation (§5.3, p. 13)
  ([[gradient-boosting]]).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| R² for wine sensory scores (XGBoost) | exceeding 0.5 | dimensionless | n/a (wine) | in silico | 15 sensory descriptors | [[xiao-2025-ml-omics]] §5.3, p. 13 |
| Accuracy rate of SVM for wine-producing area discrimination | exceeds 95 | % | n/a (wine) | in silico | dataset not stated | [[xiao-2025-ml-omics]] Table 3, p. 11 |

## Relationships

- **measured-by** [[gc-ms]]
- **uses** [[artificial-neural-network]], [[gradient-boosting]], [[support-vector-machine]],
  [[principal-component-analysis]] in the cited studies

## Sources

- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §2.1, p. 3; §5.1, p. 10; §5.3, p. 13; Table 3, p. 11
