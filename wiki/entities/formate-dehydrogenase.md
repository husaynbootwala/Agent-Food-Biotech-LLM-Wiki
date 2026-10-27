---
title: "Formate dehydrogenase"
type: entity
category: enzyme
aliases: []
sources: [wu-2026-food-enzymes, shi-2026-ai-enzyme-engineering]
engineering_approach: [Rational design]
created: 2026-10-16
updated: 2026-10-26
---

# Formate dehydrogenase

**Definition:** An enzyme whose active-site steric hindrance was reduced by replacing a bulky side chain with
a hydrogen atom, [[wu-2026-food-enzymes]]'s example of steric relief (§3.2.2, p. 9), and which
[[shi-2026-ai-enzyme-engineering]] lists for a separate flexible-loop redesign aimed at CO₂
bioelectrocatalysis (Table 2, p. 7).

## Profile

| Field | Value |
|---|---|
| EC number | not stated in either source |
| Source organism | not stated in either source ([[wu-2026-food-enzymes]] §3.2.2, p. 9; [[shi-2026-ai-enzyme-engineering]] Table 2, p. 7) |
| Mutations | P68G, a single substitution ([[wu-2026-food-enzymes]] §3.2.2, p. 9); [[shi-2026-ai-enzyme-engineering]] names no residue, only "rational redesign of flexible loops (B-factor analysis)" (Table 2, p. 7) |
| Screening or selection method | homology modelling and molecular docking to identify residues influencing substrate binding ([[wu-2026-food-enzymes]] §3.2.2, p. 9); B-factor analysis to locate the flexible loops, with no library or screen described ([[shi-2026-ai-enzyme-engineering]] Table 2, p. 7) |
| Library size | not stated in either source |
| Rounds | not stated in either source |
| Measured improvements | enzymatic activity 11% above wild type ([[wu-2026-food-enzymes]] §3.2.2, p. 9); "19.4-fold enhancement in kcat/Km; extended half-life" for the flexible-loop case ([[shi-2026-ai-enzyme-engineering]] Table 2, p. 7) |
| Approach combination | [[wu-2026-food-enzymes]]: model, dock, then substitute one identified residue (§3.2.2, p. 9). [[shi-2026-ai-enzyme-engineering]]: locate flexible loops by B-factor, then redesign them (Table 2, p. 7). The two are separate studies on the same enzyme, with different targets — the active site against the loops (ingest observation) |
| Source wording | "used homology modeling and molecular docking to analyze formate dehydrogenase and pinpoint residues influencing substrate binding" (§3.2.2, p. 9) |
| Classification rationale | `Rational design`: one position changed on an explicit steric rationale ([[wu-2026-food-enzymes]] §3.2.2, p. 9), and [[shi-2026-ai-enzyme-engineering]] records the same case as "rational redesign of flexible loops (B-factor analysis)" (Table 2, p. 7). Neither source reports a library, a screen or an evolution round, so no semi-rational or evolutionary value applies (ingest inference) |

## Key Details

### In [[wu-2026-food-enzymes]] (§3.2.2, p. 9)

- The general strategy the case illustrates: replacing bulky side-chain residues with smaller amino acids to
  relieve spatial constraints, which matters most for bulky food substrates such as polysaccharides and
  proteins (§3.2.2, p. 9; Fig. 5c, p. 8).
- The review describes the mechanism concretely: the side-chain phenyl ring is replaced by a hydrogen atom,
  markedly reducing steric hindrance during substrate entry (§3.2.2, p. 9).
- At 11%, this is the smallest activity gain reported in the review's active-site section, and it is offered
  as a general, transferable approach rather than a large effect (ingest observation).

### In [[shi-2026-ai-enzyme-engineering]] (Table 2, p. 7)

- Listed among the fourteen engineered-enzyme cases, with the objective "CO2 bioelectrocatalysis to
  formic acid", the strategy "rational redesign of flexible loops (B-factor analysis)" and the result
  "19.4-fold enhancement in kcat/Km; extended half-life" (Table 2, p. 7).
- The case appears **only in the table**: the body text never discusses this enzyme, and the half-life
  extension is given without a value or a temperature (ingest observation).
- It is the review's one CO₂-utilisation case; every other Table 2 entry targets hydrolysis, synthesis
  or plastic degradation (ingest observation).

## Variants

| Variant | Mutations or genotype | Parent | Approach | Measured change | Conditions & scale | Source |
|---|---|---|---|---|---|---|
| P68G | P68G | wild-type formate dehydrogenase (not further identified) | Rational design (homology modelling + docking) | enzymatic activity +11% | not stated; in vitro | [[wu-2026-food-enzymes]] §3.2.2, p. 9 |

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Enzymatic activity of P68G vs. wild type | 11 | % increase | not stated | in vitro | not stated | [[wu-2026-food-enzymes]] §3.2.2, p. 9 |
| kcat/Km enhancement, flexible-loop redesign | 19.4 | -fold | not stated | in vitro | not stated | [[shi-2026-ai-enzyme-engineering]] Table 2, p. 7 |

The two gains come from different studies targeting different parts of the enzyme and are not
comparable (§7.7; ingest observation).

## Relationships

- **is-a** example of [[active-site-engineering]] ([[wu-2026-food-enzymes]]) and of flexible-loop
  redesign ([[shi-2026-ai-enzyme-engineering]] Table 2, p. 7)
- **uses** molecular docking — see [[rational-design]]
- **measured-by** [[catalytic-efficiency]], [[half-life]]

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §3.2.2, p. 9
- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): Table 2, p. 7
