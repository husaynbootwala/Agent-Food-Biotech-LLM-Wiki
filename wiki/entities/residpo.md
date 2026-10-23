---
title: "ResiDPO"
type: entity
category: computational-model
aliases: ["Residue-level Designability Preference Optimization"]
sources: [wu-2026-food-enzymes]
model_class: [Hybrid]
validation: computational only
code_or_weights_available: Not stated
created: 2026-10-16
updated: 2026-10-16
---

# ResiDPO

**Definition:** A preference-optimisation method that applies residue-specific reward signals, derived from
AlphaFold confidence scores, to keep generative protein design from collapsing structurally
([[wu-2026-food-enzymes]] §2.3.3, p. 6; §3.3.3, p. 11).

## Profile

| Field | Value |
|---|---|
| Architecture | preference optimisation over a generative model, guided by residue-level rewards; the underlying generator is not specified (§2.3.3, p. 6) |
| Task | regularise generative design so that redesigned variants stay foldable, while allowing targeted changes near functional regions (§3.3.3, p. 11) |
| Inputs | candidate designed sequences and AlphaFold-derived predicted local distance difference test scores (§2.3.3, p. 6) |
| Outputs | preference-optimised sequences with reduced misfolding risk (§3.3.3, p. 11) |
| Training data | not stated |
| Performance | not quantified anywhere in the review (ingest observation) |
| Validation details | computational only: the review describes structural confidence metrics and regularisation, with no experimental results (§3.3.3, p. 11) |
| Code or weights | not stated in this source |
| Source wording | "Residue-level Designability Preference Optimization (ResiDPO) introduces residue-specific reward signals guided by AlphaFold-derived predicted local distance difference test scores" (§2.3.3, p. 6) |
| Classification rationale | `Hybrid`: a learned optimisation procedure whose reward comes from a separate structure prediction model, so neither a pure generative model nor a predictor on its own (ingest inference) |

## Key Details

### In [[wu-2026-food-enzymes]] (§2.3.3, p. 6; §3.3.3, p. 11)

- The stated mechanism: it discourages destabilising mutations in the core while permitting targeted
  modifications near functional regions such as binding pockets (§2.3.3, p. 6).
- The review raises it twice — once as a remedy for [[out-of-distribution]] failure in sequence-based
  optimisation, and once as a regularisation step inside the [[inverse-folding]] pipeline
  (§2.3.3, p. 6; §3.3.3, p. 11).
- The food-specific argument: it improves the structural reliability of redesigned variants while still
  allowing functional optimisation at active sites, which matters when stability and activity must both hold
  under processing conditions (§2.3.3, p. 6).

## Relationships

- **uses** [[alphafold2]] (confidence scores as reward signal)
- **validated-by** n/a (computational only)
- **improves** [[proteinmpnn]] and other [[inverse-folding]] designs
- **part-of** the response to [[out-of-distribution]] failure

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §2.3.3, p. 6; §3.3.3, p. 11;
  Fig. 6, p. 10
