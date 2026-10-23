---
title: "Postprandial glucose response"
type: entity
category: metric
aliases: ["PPGR", "postprandial glycemic response"]
sources: [xiao-2025-ml-omics]
created: 2026-10-22
updated: 2026-10-22
---

# Postprandial glucose response

**Definition:** The rise in blood glucose after a meal; the review uses the "personalized postprandial
glucose response (PPGR)" as its flagship target for ML in personalised nutrition ([[xiao-2025-ml-omics]] §3,
p. 5).

## Key Details

### In [[xiao-2025-ml-omics]]

- **Heterogeneity:** "identical meals caused up to a 3-fold variation in PPGR among 800 participants, with
  some individuals displaying surprisingly low glycemic responses to high-glycemic-index (GI) foods" (§6.1,
  p. 14).
- **Prediction:** a system "developed by Segal's team" combined microbiome data, continuous glucose
  monitoring and gradient boosting regression; validated across 800 volunteers, it "reduced prediction error
  by 28% compared to conventional methods" (§3, p. 5) ([[gradient-boosting]]). Both statements cite
  reference 10 (Zeevi et al., Cell 2015, p. 20).
- A large study of 640,000 data points reported R² 0.82 for ML prediction of postprandial glucose
  fluctuations (§3, p. 6) ([[coefficient-of-determination]]); decision trees linked nutrient combinations to
  PPGR (§6.1, p. 14).
- "Postprandial glycemic index prediction" is listed among ML's representative applications (§1, p. 2).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Variation in PPGR to identical meals | up to 3 | -fold | n/a (human cohort, 800 participants) | not stated | identical meals | [[xiao-2025-ml-omics]] §6.1, p. 14 |
| Reduction of PPGR prediction error vs. conventional methods | 28 | % | n/a (human cohort, 800 volunteers) | in silico | gradient boosting; microbiome + continuous glucose monitoring | [[xiao-2025-ml-omics]] §3, p. 5 |
| R² for postprandial glucose fluctuation prediction | 0.82 | dimensionless | n/a (human data) | in silico | 640,000 data points | [[xiao-2025-ml-omics]] §3, p. 6 |

## Relationships

- **measured-by** continuous glucose monitoring
- **part-of** [[personalized-nutrition]]
- **used-by** [[gradient-boosting]] (as prediction target)

## Sources

- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §1, p. 2; §3, pp. 5–6; §6.1, p. 14; reference 10, p. 20
