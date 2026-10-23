---
title: "Formate dehydrogenase"
type: entity
category: enzyme
aliases: []
sources: [wu-2026-food-enzymes]
engineering_approach: [Rational design]
created: 2026-10-16
updated: 2026-10-23
---

# Formate dehydrogenase

**Definition:** An enzyme whose active-site steric hindrance was reduced by replacing a bulky side chain with
a hydrogen atom, the review's example of steric relief
([[wu-2026-food-enzymes]] §3.2.2, p. 9).

## Profile

| Field | Value |
|---|---|
| EC number | not stated |
| Source organism | not stated (§3.2.2, p. 9) |
| Mutations | P68G (single substitution) (§3.2.2, p. 9) |
| Screening or selection method | homology modelling and molecular docking to identify residues influencing substrate binding (§3.2.2, p. 9) |
| Library size | not stated |
| Rounds | not stated |
| Measured improvements | enzymatic activity 11% above wild type (§3.2.2, p. 9) |
| Approach combination | single approach: model, dock, then substitute one identified residue (§3.2.2, p. 9) |
| Source wording | "used homology modeling and molecular docking to analyze formate dehydrogenase and pinpoint residues influencing substrate binding" (§3.2.2, p. 9) |
| Classification rationale | `Rational design`: one position changed on an explicit steric rationale (ingest inference) |

## Key Details

### In [[wu-2026-food-enzymes]] (§3.2.2, p. 9)

- The general strategy the case illustrates: replacing bulky side-chain residues with smaller amino acids to
  relieve spatial constraints, which matters most for bulky food substrates such as polysaccharides and
  proteins (§3.2.2, p. 9; Fig. 5c, p. 8).
- The review describes the mechanism concretely: the side-chain phenyl ring is replaced by a hydrogen atom,
  markedly reducing steric hindrance during substrate entry (§3.2.2, p. 9).
- At 11%, this is the smallest activity gain reported in the review's active-site section, and it is offered
  as a general, transferable approach rather than a large effect (ingest observation).

## Variants

| Variant | Mutations or genotype | Parent | Approach | Measured change | Conditions & scale | Source |
|---|---|---|---|---|---|---|
| P68G | P68G | wild-type formate dehydrogenase (not further identified) | Rational design (homology modelling + docking) | enzymatic activity +11% | not stated; in vitro | [[wu-2026-food-enzymes]] §3.2.2, p. 9 |

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Enzymatic activity of P68G vs. wild type | 11 | % increase | not stated | in vitro | not stated | [[wu-2026-food-enzymes]] §3.2.2, p. 9 |

## Relationships

- **is-a** example of [[active-site-engineering]]
- **uses** molecular docking — see [[rational-design]]

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §3.2.2, p. 9
