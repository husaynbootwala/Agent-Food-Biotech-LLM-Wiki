---
title: "EMOCPD"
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

# EMOCPD

**Definition:** A physics-informed AI method for protein design that models the microenvironment of each
residue, capturing localised physical constraints and atomic interactions
([[wu-2026-food-enzymes]] §3.3.4, p. 11).

## Profile

| Field | Value |
|---|---|
| Architecture | not stated; described by what it models (per-residue microenvironment) rather than by architecture (§3.3.4, p. 11) |
| Task | per-residue microenvironment modelling for computational protein design (§3.3.4, p. 11) |
| Inputs | not stated; by its task, local structural environments of residues (ingest inference) |
| Outputs | not stated; residue-level design decisions (ingest inference) |
| Training data | not stated |
| Performance | not quantified in the review (ingest observation) |
| Validation details | computational only in this review; the review proposes combining such methods with MD-based stability screens as a validation layer (§3.3.4, p. 11) |
| Code or weights | not stated in this source |
| Source wording | "EMOCPD focuses on per-residue microenvironment modeling, capturing localized physical constraints and atomic interactions" (§3.3.4, p. 11) |
| Classification rationale | `Deep Learning`: presented as a physics-informed AI framework for design; the review gives no physics-based energy function of its own, so `Physics-based/Molecular Simulation` would overstate it (ingest inference) |

## Key Details

### In [[wu-2026-food-enzymes]] (§3.3.4, p. 11; Fig. 6d, p. 10)

- The review pairs it with [[thermorl]] as complementary halves of a multi-scale design paradigm: EMOCPD
  local, ThermoRL global (§3.3.4, p. 11).
- The motivation given: purely data-driven approaches lack explicit thermodynamic constraints, which food
  enzymes need because they work in extreme processing environments (§3.3.4, p. 11).
- The proposed closed loop is AI proposes, physics validates: mutation proposals are iteratively validated
  and refined through physics-based simulation (§3.3.4, p. 11; Fig. 6d, p. 10).

## Relationships

- **contrasts-with** [[thermorl]] (local microenvironment versus global stabilising mutations)
- **validated-by** [[molecular-dynamics]] (as the proposed validation layer)
- **part-of** physics-informed [[rational-design]]

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §3.3.4, p. 11; Fig. 6, p. 10
