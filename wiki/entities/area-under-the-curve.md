---
title: "Area under the curve (AUC)"
type: entity
category: metric
aliases: ["AUC"]
sources: [xiao-2025-ml-omics]
created: 2026-10-22
updated: 2026-10-26
---

# Area under the curve (AUC)

**Definition:** A model performance measure for classifiers; the review writes "area under the curve (AUC)"
without saying which curve (ROC is standard: background, not from sources) ([[xiao-2025-ml-omics]] §2.2,
p. 4).

## Key Details

### In [[xiao-2025-ml-omics]]

- The only two AUC values in the review are both 0.91 (a scan of the extraction finds exactly two
  AUC figures; ingest observation): XGBoost on microbiome data predicting
  metabolic-syndrome intervention outcomes (§2.2, p. 4) and a model on gut microbial features predicting
  glycaemic responses to high-fiber diets (§3, p. 5), under different references.

> [!uncertain] One value, two claims
> Whether these are two results or one result reported twice cannot be determined from the review.
> See [[contradictions#two-auc-0-91-claims]].

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| AUC, XGBoost, metabolic-syndrome intervention outcomes | 0.91 | dimensionless | n/a (human gut microbiome data) | in silico | diastolic blood pressure and body weight | [[xiao-2025-ml-omics]] §2.2, p. 4 |
| AUC, glycaemic responses to high-fiber diets | 0.91 | dimensionless | n/a (gut microbial features, metabolic syndrome patients) | in silico | "one reported model" | [[xiao-2025-ml-omics]] §3, p. 5 |

## Agreements & Contradictions

Register entries that involve this page:
- [[contradictions#two-auc-0-91-claims]]: tension (within one source, uncertain); status open

## Relationships

- **measured-by** — measures [[gradient-boosting]] and other classifiers
- **contrasts-with** [[coefficient-of-determination]] (classification vs. regression measure)

## Sources

- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §2.2, p. 4; §3, p. 5
