---
title: "AllerTOPv2"
type: entity
category: computational-model
aliases: ["AllerTOP", "AllerTOP v2"]
sources: [du-2024-plm4alg]
model_class: [Machine Learning]
validation: [computational only]
code_or_weights_available: [web server or API only]
created: 2026-10-27
updated: 2026-10-27
---

# AllerTOPv2

**Definition:** A 2014 allergenicity predictor, and one of the three whose own data set [[du-2024-plm4alg]] re-fitted its
models on for a like-for-like comparison (Table 2, p. 5; §Comparison…, p. 6).

## Profile

| Field | Value |
|---|---|
| Architecture | not described in [[du-2024-plm4alg]] beyond its inclusion among the traditional machine-learning predictors (§Comparison…, pp. 6–7) |
| Task | binary allergenicity prediction |
| Inputs | protein sequences |
| Outputs | an allergenic / non-allergenic call |
| Performance | ACC 88.7%, Sn 86.7%, Sp 90.7%, MCC 0.775 on a 4854-sequence set; AUC not reported (Table 2, p. 5) |
| Code or weights | a working web server, per Table 2 (p. 5) |
| Training data | its own data set, whose size [[du-2024-plm4alg]] gives in Table 2 (p. 5); the sequences themselves are not described here |
| Validation details | computational only. [[du-2024-plm4alg]] reports its published metrics as given and re-fits its own models on this data set where it was available online (§Comparison…, p. 6) |
| Source wording | the Table 2 row and, where the body text discusses it, §Comparison with Existing Methods (pp. 6–7) |
| Classification rationale | `Machine Learning` on the description [[du-2024-plm4alg]] gives; this wiki has only that one source for the model, so the value rests on a comparator row rather than on the model's own paper (ingest inference) |

## Key Details

### In [[du-2024-plm4alg]]

- **It is one of the three comparators tested on equal terms.** pLM4Alg models re-fitted on its data
  set reached 91.2–92.8% accuracy against AllerTOPv2's own 88.7% (§Comparison…, p. 6) — the
  comparison that matters, since Table 2's grid otherwise puts different models on different data.
- **Its data set is the smaller one**, which the paper names as part of the explanation: "our data set
  is larger compared to the AllerTOPv2 and AllergenFP data set, which was only two-thirds of ours"
  (§Comparison…, pp. 6–7).
- Table 2 records it with a working web server and a 2014 release — the oldest comparator in the
  table with [[allergenfp]] and Allerdictor (Table 2, p. 5).
- It is grouped with the traditional approaches the paper is arguing past: "traditional ML methods
  (e.g., random forest, support vector machine, k-nearest neighboring, Naïve Bayes, etc.) have been
  the mainstream approaches in previous studies on allergenicity prediction" (§Comparison…, pp. 6–7).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Accuracy | 88.7 | % | n/a (sequence classifier) | in silico | 4854-sequence set; no spread reported | [[du-2024-plm4alg]] Table 2, p. 5 |
| Sensitivity | 86.7 | % | n/a | in silico | as above | [[du-2024-plm4alg]] Table 2, p. 5 |
| Specificity | 90.7 | % | n/a | in silico | as above | [[du-2024-plm4alg]] Table 2, p. 5 |
| MCC | 0.775 | dimensionless | n/a | in silico | as above | [[du-2024-plm4alg]] Table 2, p. 5 |
| pLM4Alg accuracy on this model's data set | 91.2–92.8 | % | n/a | in silico | re-fitted with hyperparameters chosen on the authors' own data | [[du-2024-plm4alg]] §Comparison…, p. 6 |

## Relationships

- **contrasts-with** [[plm4alg]], which beat it on its own data set
- **used-in-process** [[allergenicity-assessment]]
- **measured-by** [[matthews-correlation-coefficient]]
- **trained-on** [[allergen-database]]
- **contrasts-with** [[allergenfp]] (same data set size, same year)

## Sources

- [[du-2024-plm4alg]] (`14 pLM4alg allergenic proteins.pdf`): Table 2, p. 5; §Comparison with Existing Methods, pp. 6–7
