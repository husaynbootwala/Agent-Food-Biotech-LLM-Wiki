---
title: "Area under the curve (AUC)"
type: entity
category: metric
aliases: ["AUC"]
sources: [xiao-2025-ml-omics, du-2024-plm4alg]
created: 2026-10-22
updated: 2026-10-27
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


### In [[du-2024-plm4alg]]

- **How it was computed, named down to the function**: "The AUC is calculated using the sklearn
  'roc_auc_score' function through the portability distribution of the model prediction in the test
  data set" (§Model Evaluation, p. 4; "portability" is printed for "probability",
  [[extracted/du-2024-plm4alg/gaps.md|gaps]] item 2).
- **It is the metric that stays usable when the data set is imbalanced**, which four of this paper's
  nine comparators are: [[allerstat]] reports an AUC of 0.878 beside an MCC of 0.4495 on a set with
  2248 allergenic against 18 906 non-allergenic sequences (Table 2, p. 5). See
  [[matthews-correlation-coefficient]].
- **Its range across the five pLM4Alg models is narrow**, 0.981 ± 0.001 to 0.990 ± 0.001, where
  accuracy spans 93.4% to 95.1% — so AUC separates these five models less than accuracy does
  (comparison over the five pLM4Alg rows of Table 2; ingest observation) (Table 2, p. 5).
- It is also the metric used for the one head-to-head re-fit on an imbalanced competitor's data:
  96.8–97.7% against 87.8% (§Comparison…, p. 6).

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
- [[du-2024-plm4alg]] (`14 pLM4alg allergenic proteins.pdf`): §Model Evaluation, p. 4; §Comparison with Existing Methods, p. 6; Table 2, p. 5
