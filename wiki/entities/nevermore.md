---
title: "Nevermore"
type: entity
category: computational-model
aliases: ["Nevermore-DTI"]
sources: [wu-2026-food-enzymes]
model_class: [Hybrid]
validation: computational only
code_or_weights_available: Not stated
created: 2026-10-16
updated: 2026-10-16
---

# Nevermore

**Definition:** A multi-objective generative optimisation framework, developed for small-molecule ligands,
which the review offers as a conceptual blueprint for building safety constraints into enzyme design
([[wu-2026-food-enzymes]] §5.3, p. 14).

## Profile

| Field | Value |
|---|---|
| Architecture | multi-objective generative optimisation with a single affinity oracle (Nevermore-DTI) and pre-calculated ADMET metric databases instead of real-time safety oracles (§5.3, p. 14) |
| Task | steer generation toward molecules that satisfy both functional affinity targets and safety constraints (§5.3, p. 14) |
| Inputs | target binding objectives; ADMET endpoints retrieved from curated reference libraries such as ChEMBL (§5.3, p. 14) |
| Outputs | candidates in the Pareto optimal zone of function and safety (§5.3, p. 14) |
| Training data | not stated; it draws on "massively curated reference libraries such as ChEMBL" for ADMET values (§5.3, p. 14) |
| Performance | not quantified in the review (ingest observation) |
| Validation details | computational only; and it was developed for small-molecule ligands, not proteins, so its application to enzymes is proposed rather than demonstrated (§5.3, p. 14) |
| Code or weights | not stated in this source |
| Source wording | "Although originally developed for small-molecule ligands, the recent Nevermore framework provides a robust conceptual blueprint for integrating safety constraints into multi-objective generative optimization" (§5.3, p. 14) |
| Classification rationale | `Hybrid`: a generative search combined with a learned affinity oracle and database lookup of precomputed properties (ingest inference) |

## Key Details

### In [[wu-2026-food-enzymes]] (§5.3, p. 14)

- The design choice the review highlights: it explicitly bypasses real-time predictive oracles for safety,
  using pre-calculated ADMET databases instead, with endpoints such as hERG channel inhibition and
  permeability (§5.3, p. 14).
- The scoring function combines affinity targets with explicit penalty terms for ADMET violations, pushing
  the search back into the Pareto optimal zone (§5.3, p. 14).
- It is the review's most concrete model for how [[safe-by-design]] could work mechanically, while remaining
  an analogy from a different molecular domain (ingest observation).

## Relationships

- **part-of** [[safe-by-design]] (as a proposed blueprint)
- **uses** curated ADMET reference libraries (ChEMBL)
- **contrasts-with** [[proteinguide]] (safety-oriented versus function-oriented guidance)

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §5.3, p. 14
