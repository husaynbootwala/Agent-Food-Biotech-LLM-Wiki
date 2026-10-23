---
title: "Glutamic acid decarboxylase"
type: entity
category: enzyme
aliases: []
sources: [wu-2026-food-enzymes]
engineering_approach: [Rational design]
created: 2026-10-16
updated: 2026-10-16
---

# Glutamic acid decarboxylase

**Definition:** An enzyme whose neutral-pH inactivation was traced to a salt-bridge switch by constant-pH
molecular dynamics, leading to a mutant with a large gain in catalytic efficiency
([[wu-2026-food-enzymes]] §3.1.1, pp. 7–8).

## Profile

| Field | Value |
|---|---|
| EC number | not stated |
| Source organism | not stated (§3.1.1, p. 8) |
| Mutations | not stated; the review reports only that a mutant was designed from the mechanism (§3.1.1, p. 8) |
| Screening or selection method | constant-pH MD (CpHMD) simulation to predict pKa values and identify the salt-bridge switch governing inactivation (§3.1.1, pp. 7–8) |
| Library size | not stated |
| Rounds | not stated |
| Measured improvements | catalytic efficiency 43.5-fold above the starting enzyme (§3.1.1, p. 8) |
| Approach combination | mechanism first, design second: CpHMD identifies the pH-dependent switch, and the mutation follows from it (§3.1.1, p. 8) |
| Source wording | "CpHMD analysis of glutamic acid decarboxylase revealed the specific salt-bridge switch governing its neutral inactivation … Guided by this mechanism, a mutant with a 43.5-fold boost in catalytic efficiency was designed" (§3.1.1, pp. 7–8) |
| Classification rationale | `Rational design`: the mutation follows directly from a simulated mechanism (ingest inference) |

## Key Details

### In [[wu-2026-food-enzymes]] (§3.1.1, pp. 7–8)

- The practical payoff the review reports: the variant allows robust fermentative production without strict
  pH control, removing a process constraint rather than only improving a kinetic constant (§3.1.1, p. 8).
- The case is the review's argument for pH-aware simulation: ordinary MD holds protonation states fixed,
  while CpHMD simulates dynamic protonation and so can predict pKa values and pH-dependent conformational
  change (§3.1.1, p. 7).
- At 43.5-fold, this is the largest catalytic-efficiency gain reported in the review
  (ingest observation).
- The review gives neither the mutation nor the assay conditions, so the result cannot be reproduced from the
  text (ingest observation).

## Variants

| Variant | Mutations or genotype | Parent | Approach | Measured change | Conditions & scale | Source |
|---|---|---|---|---|---|---|
| not named | not stated | wild-type glutamic acid decarboxylase | Rational design (CpHMD-guided) | catalytic efficiency 43.5-fold | not stated; in vitro | [[wu-2026-food-enzymes]] §3.1.1, p. 8 |

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Catalytic efficiency of the designed mutant | 43.5 | -fold increase | not stated | in vitro | pH-driven inactivation addressed; conditions not stated | [[wu-2026-food-enzymes]] §3.1.1, p. 8 |

## Relationships

- **validated-by** [[molecular-dynamics]] (constant-pH MD)
- **is-a** example of [[distal-site-engineering]]
- **measured-by** [[catalytic-efficiency]]
- **used-in-process** fermentative production without strict pH control — see [[food-matrix-effects]]

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §3.1.1, pp. 7–8
