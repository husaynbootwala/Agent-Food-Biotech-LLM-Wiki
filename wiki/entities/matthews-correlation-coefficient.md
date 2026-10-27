---
title: "Matthews correlation coefficient"
type: entity
category: metric
aliases: ["MCC"]
sources: [du-2024-plm4alg]
created: 2026-10-27
updated: 2026-10-27
---

# Matthews correlation coefficient

**Definition:** A single-number summary of a binary classifier's confusion matrix, defined in
[[du-2024-plm4alg]] by an equation over true and false positives and negatives and reported alongside accuracy,
sensitivity, specificity and AUC (§Model Evaluation, p. 4;
[[extracted/du-2024-plm4alg/equations.md|equations]]).

## Key Details

### In [[du-2024-plm4alg]]

- **It is the metric the abstract leads with, after accuracy**: the models score "accuracy, Matthews
  correlation coefficient, and area under the curve scoring 93.4−95.1%, 0.869−0.902, and
  0.981−0.990, respectively" (Abstract, p. 1).
- **Why it earns that place on this task**: unlike accuracy it does not flatter a classifier on an
  imbalanced set, and four of the nine comparators in Table 2 used imbalanced data (footnote c,
  p. 5) — [[allerstat]], for one, has 2248 allergenic against 18 906 non-allergenic sequences and an
  MCC of 0.4495 despite a respectable AUC of 0.878 (Table 2, p. 5; ingest inference).
- **Its printed formula in this source is wrong in one factor.** The denominator reads
  `√((TP + FN)*(TN + FP)*(TP + FP)*(TN*FN))`: the fourth factor is a product where the standard
  definition has the sum `(TN + FN)` (p. 4). The expression is recorded as printed in
  [[extracted/du-2024-plm4alg/equations.md|equations]] and flagged as
  [[extracted/du-2024-plm4alg/gaps.md|gaps]] item 1; the reported MCC values come from the authors' code, not
  from this expression, so no number in the paper depends on it (ingest observation).
- **Its range is not stated** in the source, nor is any threshold for "good" (ingest observation).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| MCC, pLM4Alg-2560 | 0.902 ± 0.008 | dimensionless | n/a (sequence classifier) | in silico | 16 058-sequence balanced set; mean ± SD over 10 random 8:2 splits | [[du-2024-plm4alg]] Table 2, p. 5 |
| MCC, pLM4Alg-320 | 0.869 ± 0.006 | dimensionless | n/a | in silico | as above | [[du-2024-plm4alg]] Table 2, p. 5 |
| MCC, AlgPred 2.0 | 0.86 | dimensionless | n/a | in silico | 20 150-sequence set; no SD reported | [[du-2024-plm4alg]] Table 2, p. 5 |
| MCC, AllerStat | 0.4495 | dimensionless | n/a | in silico | 21 154-sequence imbalanced set (2248 allergenic) | [[du-2024-plm4alg]] Table 2, p. 5 |
| MCC, AllerTOPv2 | 0.775 | dimensionless | n/a | in silico | 4854-sequence set | [[du-2024-plm4alg]] Table 2, p. 5 |

## Relationships

- **measured-by** n/a; it is itself a measure
- **measures** [[plm4alg]], [[algpred]], [[allertop]], [[allergenfp]], [[allerstat]]
- **contrasts-with** [[area-under-the-curve]], which is threshold-free, and with accuracy, which is
  misleading on imbalanced sets
- **part-of** model evaluation in [[machine-learning]]

## Sources

- [[du-2024-plm4alg]] (`14 pLM4alg allergenic proteins.pdf`): Abstract, p. 1; §Model Evaluation, p. 4; Table 2, p. 5
