---
title: "Amidase"
type: entity
category: enzyme
aliases: []
sources: [wu-2026-food-enzymes]
engineering_approach: [Rational design]
created: 2026-10-16
updated: 2026-10-23
---

# Amidase

**Definition:** An enzyme whose catalytic pocket was mutated at two positions to increase active-site
flexibility, the review's largest activity gain from loop regulation
([[wu-2026-food-enzymes]] §3.2.3, p. 9).

## Profile

| Field | Value |
|---|---|
| EC number | not stated |
| Source organism | not stated (§3.2.3, p. 9) |
| Mutations | I97L/G195A (two residues near the catalytic pocket, mutated in combination) (§3.2.3, p. 9) |
| Screening or selection method | rational design followed by combinatorial mutation of the two chosen residues; [[molecular-dynamics]] used afterwards to explain the result (§3.2.3, p. 9) |
| Library size | not stated; only two positions were combined (§3.2.3, p. 9) |
| Rounds | not stated |
| Measured improvements | catalytic activity 6.2-fold above wild type (§3.2.3, p. 9) |
| Approach combination | rational selection of two positions, combinatorial mutation, then MD analysis as explanation rather than as a design step (§3.2.3, p. 9) |
| Source wording | "rationally designed and combinatorially mutated two key residues (I97 and G195) near the catalytic pocket" (§3.2.3, p. 9) |
| Classification rationale | `Rational design`: stated in the source (ingest inference not needed) |

## Key Details

### In [[wu-2026-food-enzymes]] (§3.2.3, p. 9)

- The mechanism given: MD simulations showed the variant forms a highly flexible loop at residues P381–D383,
  increasing active-site flexibility (§3.2.3, p. 9).
- The review's framing is that catalysis depends on dynamic conformational change, and excessively rigid
  active sites limit substrate binding and product release; loops at the channel entrance regulate induced
  fit (§3.2.3, p. 9; Fig. 5d, p. 8).
- Amidase also appears as a [[molecular-docking|docking]] application for [[discovery-studio]] and as an [[alphafold2]] modelling
  target (Table 3, p. 7; §3.3.1, p. 9).

## Variants

| Variant | Mutations or genotype | Parent | Approach | Measured change | Conditions & scale | Source |
|---|---|---|---|---|---|---|
| I97L/G195A | I97L, G195A | wild-type amidase (not further identified) | Rational design + combinatorial mutation of two positions | catalytic activity 6.2-fold | not stated; in vitro | [[wu-2026-food-enzymes]] §3.2.3, p. 9 |

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Catalytic activity of I97L/G195A vs. wild type | 6.2 | -fold increase | not stated | in vitro | not stated | [[wu-2026-food-enzymes]] §3.2.3, p. 9 |

## Relationships

- **is-a** example of [[active-site-engineering]]
- **validated-by** [[molecular-dynamics]] (flexible loop at P381–D383)
- **uses** [[alphafold2]], [[discovery-studio]]
- **measured-by** [[catalytic-efficiency]]

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §3.2.3, p. 9; §3.3.1, p. 9;
  Table 3, p. 7
