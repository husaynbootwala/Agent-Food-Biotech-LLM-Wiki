---
title: "Coefficient of determination (R²)"
type: entity
category: metric
aliases: ["R²", "R2", "R-squared"]
sources: [xiao-2025-ml-omics, li-2026-baijiu-yeasts]
created: 2026-10-22
updated: 2026-10-25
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

### In [[li-2026-baijiu-yeasts]]

- **Model selection:** "the coefficient of determination (R²) and mean absolute error (MAE)" scored nine
  regressors, and "The model with the highest average R² across folds was selected" — XGBoost at 0.89
  ([[gradient-boosting]]) (§2.9, p. 4; §3.9, p. 14).
- **Other uses in the same paper:** R²X and R²Y of OPLS-DA models ([[partial-least-squares]]) and the R² of
  PERMANOVA, read as the share of aroma variance a factor explains — acetic acid 0.57, "approximately
  57.24% of the aroma differences" (§3.8, p. 14).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| R², fat content (pork, SVM + NIRS) | 0.996 | dimensionless | n/a (pork) | in silico | SVM regression | [[xiao-2025-ml-omics]] §5.1, p. 10 |
| R², protein content (pork, SVM + NIRS) | 0.993 | dimensionless | n/a (pork) | in silico | SVM regression | [[xiao-2025-ml-omics]] §5.1, p. 10 |
| R², postprandial glucose fluctuations | 0.82 | dimensionless | n/a (human data) | in silico | 640,000 data points | [[xiao-2025-ml-omics]] §3, p. 6 |
| R², beer sensory attributes | > 0.72 | dimensionless | n/a (commercial beers) | in silico | from chemical composition | [[xiao-2025-ml-omics]] §5.3, p. 13 |
| R², wine sensory scores (XGBoost) | exceeding 0.5 | dimensionless | n/a (wine) | in silico | 15 sensory descriptors | [[xiao-2025-ml-omics]] §5.3, p. 13 |
| R², total volatiles of baijiu yeasts (XGBoost; RF; Extra Trees) | 0.89; 0.88; 0.87 | dimensionless | seven *W. anomalus* strains | in silico | 315 samples; 5-fold CV grouped by strain | [[li-2026-baijiu-yeasts]] §3.9, p. 14 |
| PERMANOVA R²: acetic acid; inoculum volume; ethanol; strain | 0.57; 0.55; 0.40; 0.49 | dimensionless | seven *W. anomalus* strains | bench | volatile profiles of simulated baijiu fermentation | [[li-2026-baijiu-yeasts]] §3.7–3.8, pp. 13–14 |

## Relationships

- **contrasts-with** [[area-under-the-curve]]
- **measured-by** — measures [[support-vector-machine]], [[gradient-boosting]] and other regressors

## Sources

- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §3, p. 6; §5.1, p. 10; §5.3, p. 13
- [[li-2026-baijiu-yeasts]] (`07 Fengxiang Taibai Baijiu Fermentation.pdf`): §2.9, p. 4; §3.7–3.9,
  pp. 13–14
