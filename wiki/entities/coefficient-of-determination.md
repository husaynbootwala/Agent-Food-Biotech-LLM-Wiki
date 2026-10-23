---
title: "Coefficient of determination (R²)"
type: entity
category: metric
aliases: ["R²", "R2", "R-squared"]
sources: [xiao-2025-ml-omics]
created: 2026-10-22
updated: 2026-10-22
---

# Coefficient of determination (R²)

**Definition:** A regression performance measure, reported in the review as R² for predictions of nutrient
content, glucose fluctuations and sensory scores; the review does not define it ([[xiao-2025-ml-omics]] §3,
p. 6; §5.1, p. 10; §5.3, p. 13).

## Key Details

### In [[xiao-2025-ml-omics]]

The values span different tasks and data, so they are not comparable with each other (§7.7 of the wiki
schema; ingest observation):
- R² 0.996 (fat) and 0.993 (protein) for SVM regression on NIRS of pork (§5.1, p. 10);
- R² 0.82 for postprandial glucose fluctuations from 640,000 data points (§3, p. 6);
- R² above 0.72 for beer sensory attributes from chemical composition (§5.3, p. 13);
- R² above 0.5 across 15 wine sensory descriptors with XGBoost (§5.3, p. 13).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| R², fat content (pork, SVM + NIRS) | 0.996 | dimensionless | n/a (pork) | in silico | SVM regression | [[xiao-2025-ml-omics]] §5.1, p. 10 |
| R², protein content (pork, SVM + NIRS) | 0.993 | dimensionless | n/a (pork) | in silico | SVM regression | [[xiao-2025-ml-omics]] §5.1, p. 10 |
| R², postprandial glucose fluctuations | 0.82 | dimensionless | n/a (human data) | in silico | 640,000 data points | [[xiao-2025-ml-omics]] §3, p. 6 |
| R², beer sensory attributes | > 0.72 | dimensionless | n/a (commercial beers) | in silico | from chemical composition | [[xiao-2025-ml-omics]] §5.3, p. 13 |
| R², wine sensory scores (XGBoost) | exceeding 0.5 | dimensionless | n/a (wine) | in silico | 15 sensory descriptors | [[xiao-2025-ml-omics]] §5.3, p. 13 |

## Relationships

- **contrasts-with** [[area-under-the-curve]]
- **measured-by** — measures [[support-vector-machine]], [[gradient-boosting]] and other regressors

## Sources

- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §3, p. 6; §5.1, p. 10; §5.3, p. 13
