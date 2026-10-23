---
title: "ThermoRL"
type: entity
category: computational-model
aliases: []
sources: [wu-2026-food-enzymes]
model_class: [Deep Learning]
validation: computational only
code_or_weights_available: Not stated
created: 2026-10-16
updated: 2026-10-16
---

# ThermoRL

**Definition:** A hierarchical reinforcement learning method that systematically identifies and optimises
stabilising mutations across a whole sequence ([[wu-2026-food-enzymes]] §3.3.4, p. 11).

## Profile

| Field | Value |
|---|---|
| Architecture | hierarchical reinforcement learning (§3.3.4, p. 11) |
| Task | identify and optimise global stabilising mutations across the sequence (§3.3.4, p. 11) |
| Inputs | not stated; by its task, protein sequence and structure (ingest inference) |
| Outputs | proposed stabilising mutations (§3.3.4, p. 11) |
| Training data | not stated |
| Performance | not quantified in the review (ingest observation) |
| Validation details | computational only in this review; proposed for coupling with MD-based stability screens (§3.3.4, p. 11) |
| Code or weights | not stated in this source |
| Source wording | "ThermoRL utilizes hierarchical reinforcement learning to systematically identify and optimize global stabilizing mutations across the sequence" (§3.3.4, p. 11) |
| Classification rationale | `Deep Learning`: reinforcement learning with learned policies; the review groups it with physics-informed AI frameworks rather than with simulation (ingest inference) |

## Key Details

### In [[wu-2026-food-enzymes]] (§3.3.4, p. 11)

- It is the global counterpart to [[emocpd]]'s local modelling; the review says the two "can be conceptually
  integrated into a multi-scale design paradigm" (§3.3.4, p. 11).
- The review presents such hybrid pipelines as improving the reliability of computational screening before
  experimental validation, rather than replacing it (§3.3.4, p. 11).
- Thermostability is the target property, which the review treats as the central requirement for food
  enzymes throughout (§1, p. 1; §3.3.4, p. 11).

## Relationships

- **contrasts-with** [[emocpd]] (global versus per-residue scope)
- **improves** thermostability — see [[melting-temperature]], [[stability-activity-tradeoff]]
- **validated-by** [[molecular-dynamics]] (proposed screening layer)

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §1, p. 1; §3.3.4, p. 11
