---
title: "FoldX"
type: entity
category: computational-model
aliases: []
sources: [wu-2026-food-enzymes]
model_class: [Physics-based/Molecular Simulation]
validation: experimentally validated
code_or_weights_available: Not stated
created: 2026-10-16
updated: 2026-10-16
---

# FoldX

**Definition:** An energy-function tool that predicts how mutations change protein stability, used in the
review's consensus-design and distal-site cases
([[wu-2026-food-enzymes]] §2.1, p. 3; §3.1.1, p. 7).

## Profile

| Field | Value |
|---|---|
| Architecture | empirical energy function for folding free energy change (ΔΔG) on a given structure (§3.1.1, p. 7) |
| Task | assess stability changes caused by mutations, through energy prediction and mutation simulation (§3.1.1, p. 7) |
| Inputs | a protein structure and candidate mutations (§3.1.1, p. 7) |
| Outputs | predicted stability change per mutation (§3.1.1, p. 7) |
| Training data | n/a (empirical energy function, not a learned model) |
| Performance | not quantified in the review (ingest observation) |
| Validation details | experimentally validated through its applications: the [[glutaminase]] mutant mPG-5M (55.1-fold half-life at 60 °C) and the [[pullulanase]] mutant G692M (Tm +3.8 °C) (§2.1, p. 3; §3.1.1, p. 7) |
| Code or weights | not stated; Table 3 lists FoldX as "Local installation" rather than a web service (Table 3, p. 7) |
| Source wording | "energy functions in tools such as Rosetta … and FoldX … which assess stability changes caused by mutations through energy prediction and mutation simulation" (§3.1.1, p. 7) |
| Classification rationale | `Physics-based/Molecular Simulation`: an empirical force-field-style energy function; the review groups it with Rosetta against learned models (ingest inference) |

## Key Details

### In [[wu-2026-food-enzymes]]

- It appears in both of the review's stability workflows: after consensus pre-selection for
  [[glutaminase]] (with DynaMut2 and FireProt), and as one of three predictors for [[pullulanase]] (with
  I-Mutant3.0 and dDFIRE) (§2.1, p. 3; §3.1.1, p. 7).
- Table 3 lists it under folding free energy, with pullulanase and lipase as applications
  (Table 3, p. 7).
- The review's pattern is to combine several predictors rather than trust one, though it never says why or
  compares their agreement (ingest observation).

## Relationships

- **used-by** [[glutaminase]], [[pullulanase]], [[lipase]]
- **contrasts-with** [[rosetta]] (both physics-based, used for the same task)
- **measured-by** folding free energy change (ΔΔG)

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §2.1, p. 3; §3.1.1, p. 7;
  Table 3, p. 7; Fig. 4, p. 7
