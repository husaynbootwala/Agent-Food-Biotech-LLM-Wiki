---
title: "Cellulase"
type: entity
category: enzyme
aliases: []
sources: [wu-2026-food-enzymes]
engineering_approach: [Natural/unengineered]
created: 2026-10-16
updated: 2026-10-16
---

# Cellulase

**Definition:** A cellulose-degrading enzyme used in the review as the target of two machine-learning tasks:
mining cellulolytic enzymes from metagenomes and predicting their optimal pH and temperature
([[wu-2026-food-enzymes]] Table 2, p. 5).

## Profile

| Field | Value |
|---|---|
| EC number | not stated |
| Source organism | not stated; the MCIC work draws on metagenomic data rather than a named organism (Table 2, p. 5) |
| Mutations | none: both cases are discovery and property prediction, not engineering (Table 2, p. 5) |
| Screening or selection method | MCIC (decision tree, random forest, support vector machine, neural network) identifies and characterises cellulases from metagenomic data by temperature and pH; a feedforward backpropagation neural network predicts optimal pH and temperature (Table 2, p. 5) |
| Library size | not stated |
| Rounds | not stated |
| Measured improvements | n/a (no engineering reported) |
| Approach combination | two independent ML applications on the same enzyme class, one for discovery and one for property regression (Table 2, p. 5) |
| Source wording | "Identifies and characterizes cellulases from metagenomic data by temperature and pH"; "Predicts optimal pH and temperature of cellulases" (Table 2, p. 5) |
| Classification rationale | `Natural/unengineered`: the review reports discovery and prediction for cellulases, never a designed variant (ingest inference) |

## Key Details

### In [[wu-2026-food-enzymes]] (Table 2, p. 5; §2.3.2, p. 6)

- MCIC is the review's example of a platform combining several classical algorithms rather than one model,
  and of ML driving large-scale biocatalyst discovery (§2.3.2, p. 6; Table 2, p. 5).
- Predicting optimal pH and temperature is the review's example of regression tasks for properties that
  matter in food processing, as opposed to classification (§2.3.3, p. 6).
- Cellulases are also mentioned as a target for generative design: optimising their binding sites for
  cellulose to improve biomass degradation efficiency is suggested as a possible application of constrained
  hallucination (§4, p. 12).

## Relationships

- **used-by** [[protein-language-model]] and classical ML models for discovery and property prediction
- **measured-by** [[optimal-temperature]]
- **substrate-of** cellulose (background, not from sources)

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §2.3.2, p. 6; §2.3.3, p. 6; §4, p. 12;
  Table 2, p. 5
