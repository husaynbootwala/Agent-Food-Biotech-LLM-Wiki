---
title: "K-means clustering"
type: entity
category: computational-model
aliases: ["K-means", "k-means"]
sources: [xiao-2025-ml-omics]
model_class: [Machine Learning]
validation: computational only
code_or_weights_available: Not stated
created: 2026-10-22
updated: 2026-10-22
---

# K-means clustering

**Definition:** "a partition-based clustering approach" that "segments (n) samples into (K) clusters,
ensuring maximal similarity among samples within each cluster" ([[xiao-2025-ml-omics]] §4.1, p. 7).

## Profile

| Field | Value |
|---|---|
| Architecture | partition-based clustering into K groups by distance ([[xiao-2025-ml-omics]] §4.1, p. 7; Table 2, p. 9) |
| Task | unsupervised grouping of samples or people, e.g. dietary patterns or user segments ([[xiao-2025-ml-omics]] §4.1, p. 7) |
| Inputs | dietary intake data; physiological characteristics, health goals and dietary needs; sensory and concentration data ([[xiao-2025-ml-omics]] §4.1, p. 7; §5.3, p. 13) |
| Outputs | cluster assignments |
| Training data | n/a (unsupervised, fitted per dataset) |
| Performance | not reported |
| Validation details | computational only |
| Code or weights | n/a (a general method) |
| Source wording | "fast clustering based on distance" (Table 2, p. 9) |
| Classification rationale | `Machine Learning`: the review calls cluster analysis "a vital unsupervised learning technique" and lists it under classical ML (§4.1, p. 7; Table 2, p. 9) (unambiguous) |

## Key Details

### In [[xiao-2025-ml-omics]]

- Used on dietary intake data to relate dietary patterns to health outcomes, "laying the groundwork for
  tailored nutritional interventions" (§4.1, p. 7).
- In a personalised diet recommendation system, K-means grouped users (e.g. athletes, bodybuilders, pregnant
  individuals) and [[random-forest]] then recommended meals within each cluster (§4.1, p. 7; Table 2, p. 9).
- With ANOVA, it supported the finding that piperine at 0.55 mg/L raised the perceived saltiness of tomato
  soup by 40.5 % (§5.3, p. 13; values on [[flavor-prediction]]).

## Relationships

- **is-a** unsupervised clustering method within [[machine-learning]]
- **contrasts-with** [[hierarchical-cluster-analysis]] (partition vs. tree-based clustering)
- **used-in-process** [[personalized-nutrition]]

## Sources

- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §4.1, p. 7; §5.3, p. 13; Table 2, p. 9
