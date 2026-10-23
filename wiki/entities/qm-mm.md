---
title: "QM/MM"
type: entity
category: computational-model
aliases: ["quantum mechanics/molecular mechanics"]
sources: [wu-2026-food-enzymes]
model_class: [Physics-based/Molecular Simulation, Hybrid]
validation: computational only
code_or_weights_available: Not stated
created: 2026-10-16
updated: 2026-10-23
---

# QM/MM

**Definition:** Hybrid quantum mechanics/molecular mechanics methods, applied to resolve bond breaking and
formation in the active site at a level of detail that force fields cannot reach
([[wu-2026-food-enzymes]] §1, p. 2; §3.2, p. 9).

## Profile

| Field | Value |
|---|---|
| Architecture | hybrid: a quantum-mechanical treatment of the active site embedded in a molecular-mechanics description of the rest; packages named are CP2K and Gaussian's ONIOM framework (§3.2, p. 9) |
| Task | elucidate catalytic steps — transition state structures, proton transfers, electron redistribution — and refine enzyme–substrate binding affinity (§1, p. 2; §3.2.1, p. 9) |
| Inputs | a structure with a defined QM region and a substrate (§3.2, p. 9) |
| Outputs | reaction energetics, transition states, refined interaction networks (§1, p. 2; §3.2.1, p. 9) |
| Training data | n/a (not a learned model) |
| Performance | not quantified; the review's assessment is accuracy at high computational cost (§1, p. 2) |
| Validation details | computational only in this review: it reports structural refinement and mechanistic insight, not measured enzyme performance (§3.2.1, p. 9) |
| Code or weights | not stated in this source |
| Source wording | "hybrid quantum mechanics/molecular mechanics (QM/MM) methods are widely applied to elucidate key catalytic steps within the active site, such as transition state structures and proton transfers" (§1, p. 2) |
| Classification rationale | Both `Physics-based/Molecular Simulation` and `Hybrid` are recorded: the method is physics-based throughout, and "hybrid" is the source's own word for combining two levels of theory (§1, p. 2) (ingest inference) |

## Key Details

### In [[wu-2026-food-enzymes]]

- The review's stated reason for needing it: active-site engineering aims to stabilise the transition state,
  so resolving electron redistribution and bond-breaking events is essential (§3.2, p. 9).
- A concrete use: static crystal structures from the [[protein-data-bank|Protein Data Bank]] often fail to resolve fine hydrogen
  bonding networks at the binding interface, and QM/MM optimisation can reconstruct them, revealing the
  physicochemical basis of substrate recognition (§3.2.1, p. 9).
- Together with ordinary MD it forms the computational-cost argument that motivates AI: physics-based
  simulations are too intensive for high-throughput screening of large mutational spaces (§1, p. 2).

## Relationships

- **extends** [[molecular-dynamics]] (quantum treatment of the active site)
- **part-of** [[active-site-engineering]]
- **contrasts-with** [[protein-language-model]] (accuracy versus scale)

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §1, p. 2; §3, p. 6; §3.2, p. 9;
  §3.2.1, p. 9
