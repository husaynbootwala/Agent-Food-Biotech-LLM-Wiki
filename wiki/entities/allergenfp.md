---
title: "AllergenFP"
type: entity
category: computational-model
aliases: []
sources: [du-2024-plm4alg]
model_class: [Machine Learning]
validation: [computational only]
code_or_weights_available: [web server or API only]
created: 2026-10-27
updated: 2026-10-27
---

# AllergenFP

**Definition:** A 2014 allergenicity predictor sharing its data set size with [[allertop]], and the second of
the three models [[du-2024-plm4alg]] re-fitted its own models against (Table 2, p. 5; §Comparison…, p. 6).

## Profile

| Field | Value |
|---|---|
| Architecture | not described in [[du-2024-plm4alg]]; the name indicates a fingerprint-based descriptor, which the source does not state (ingest observation) |
| Task | binary allergenicity prediction |
| Inputs | protein sequences |
| Outputs | an allergenic / non-allergenic call |
| Performance | ACC 87.9%, Sn 86.8%, Sp 89.1%, MCC 0.759 on a 4854-sequence set; AUC not reported (Table 2, p. 5) |
| Code or weights | a working web server, per Table 2 (p. 5) |
| Training data | its own data set, whose size [[du-2024-plm4alg]] gives in Table 2 (p. 5); the sequences themselves are not described here |
| Validation details | computational only. [[du-2024-plm4alg]] reports its published metrics as given and re-fits its own models on this data set where it was available online (§Comparison…, p. 6) |
| Source wording | the Table 2 row and, where the body text discusses it, §Comparison with Existing Methods (pp. 6–7) |
| Classification rationale | `Machine Learning` on the description [[du-2024-plm4alg]] gives; this wiki has only that one source for the model, so the value rests on a comparator row rather than on the model's own paper (ingest inference) |

## Key Details

### In [[du-2024-plm4alg]]

- **It is the lowest-scoring of the comparators with a full metric row**: ACC 87.9%, against
  AllerTOPv2's 88.7% and AlgPred 2.0's 92.7% (comparison over the rows of Table 2 that report ACC;
  ingest observation) (Table 2, p. 5).
- **It was one of the three like-for-like tests**: pLM4Alg re-fitted on its data set reached
  91.2–92.8% accuracy (§Comparison…, p. 6).
- Its data set, shared in size with AllerTOPv2 at 4854 sequences, "was only two-thirds of ours"
  (§Comparison…, pp. 6–7).
- Table 2 records a working web server and a 2014 release (p. 5).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Accuracy | 87.9 | % | n/a (sequence classifier) | in silico | 4854-sequence set; no spread reported | [[du-2024-plm4alg]] Table 2, p. 5 |
| Sensitivity | 86.8 | % | n/a | in silico | as above | [[du-2024-plm4alg]] Table 2, p. 5 |
| Specificity | 89.1 | % | n/a | in silico | as above | [[du-2024-plm4alg]] Table 2, p. 5 |
| MCC | 0.759 | dimensionless | n/a | in silico | as above | [[du-2024-plm4alg]] Table 2, p. 5 |
| pLM4Alg accuracy on this model's data set | 91.2–92.8 | % | n/a | in silico | re-fitted | [[du-2024-plm4alg]] §Comparison…, p. 6 |

## Relationships

- **contrasts-with** [[plm4alg]], [[allertop]]
- **used-in-process** [[allergenicity-assessment]]
- **measured-by** [[matthews-correlation-coefficient]]
- **trained-on** [[allergen-database]]

## Sources

- [[du-2024-plm4alg]] (`14 pLM4alg allergenic proteins.pdf`): Table 2, p. 5; §Comparison with Existing Methods, pp. 6–7
