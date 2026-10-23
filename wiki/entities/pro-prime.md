---
title: "Pro-PRIME"
type: entity
category: computational-model
aliases: []
sources: [wu-2026-food-enzymes]
model_class: [Deep Learning]
validation: experimentally validated
code_or_weights_available: Not stated
created: 2026-10-16
updated: 2026-10-16
---

# Pro-PRIME

**Definition:** The language model credited with the engineered [[maltogenic-amylase]] variant V296F/K418I in
the review's comparison of purified versus food-matrix performance
([[wu-2026-food-enzymes]] Table 1, p. 2).

## Profile

| Field | Value |
|---|---|
| Architecture | not stated beyond "language model" (Table 1, p. 2) |
| Task | propose stabilising, activity-enhancing substitutions for a food enzyme (Table 1, p. 2) |
| Inputs | not stated; by model type, protein sequence (ingest inference) |
| Outputs | the variant V296F/K418I (Table 1, p. 2) |
| Training data | not stated |
| Performance | through its variant: specific activity 2.16-fold, optimal temperature 60 → 65 °C, > 60% residual activity after 30 min at 55–80 °C (Table 1, p. 2) |
| Validation details | experimentally validated: the variant was characterised in purified conditions and tested in a wheat flour rheological system, where it delayed staling at 45 ppm versus 60 ppm for the wild type (Table 1, p. 2) |
| Code or weights | not stated in this source |
| Source wording | "Language model Pro-PRIME" (Table 1, p. 2) |
| Classification rationale | `Deep Learning`: a language model used to predict beneficial variants; the review does not describe it generating novel sequences, so `GenAI` is not recorded (ingest inference) |

## Key Details

### In [[wu-2026-food-enzymes]] (Table 1, p. 2)

- It appears only in Table 1; the body text never discusses the model (ingest observation).
- Its case is the review's clearest demonstration of a language-model-designed enzyme working in a real food
  matrix, which is the table's purpose (§1, p. 2; Table 1, p. 2).
- The dose comparison (45 ppm versus 60 ppm) is the only cost-relevant number in the review
  (ingest observation).

## Relationships

- **produces** the [[maltogenic-amylase]] variant V296F/K418I
- **is-a** application of [[protein-language-model]]
- **validated-by** baking trials in a wheat flour system — see [[food-matrix-effects]]

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §1, p. 2; Table 1, p. 2
