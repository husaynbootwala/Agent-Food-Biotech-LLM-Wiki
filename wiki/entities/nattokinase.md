---
title: "Nattokinase"
type: entity
category: enzyme
aliases: ["natto-kinase"]
sources: [wu-2026-food-enzymes]
engineering_approach: [Rational design]
created: 2026-10-16
updated: 2026-10-16
---

# Nattokinase

**Definition:** The primary fibrinolytic enzyme in the functional food natto, stabilised by introducing
disulfide bonds with three prediction tools ([[wu-2026-food-enzymes]] §3.1.2, p. 8).

## Profile

| Field | Value |
|---|---|
| EC number | not stated |
| Source organism | not stated; the review identifies the enzyme by its food, natto (§3.1.2, p. 8) |
| Mutations | two variants, each a cysteine pair: F50C-N109C and A15C-Q271C (§3.1.2, p. 8) |
| Screening or selection method | computational prediction with MODIP, DbD2 and BridgeD (§3.1.2, p. 8) |
| Library size | not stated |
| Rounds | not stated |
| Measured improvements | half-life at 55 °C 2.50-fold (F50C-N109C) and 5.17-fold (A15C-Q271C); specific activity 2.37-fold and 1.66-fold respectively (§3.1.2, p. 8) |
| Approach combination | three disulfide predictors used together, then experimental characterisation of the resulting variants (§3.1.2, p. 8) |
| Source wording | "Disulfide bonds were introduced using computational tools including MODIP, DbD2, and BridgeD, resulting in thermostable variants" (§3.1.2, p. 8) |
| Classification rationale | `Rational design`: specific cysteine pairs chosen from structural prediction (ingest inference) |

## Key Details

### In [[wu-2026-food-enzymes]] (§3.1.2, p. 8)

- This is the review's clearest case that one structural strategy can raise stability and activity together:
  both variants gained half-life and specific activity, against the usual
  [[stability-activity-tradeoff]] (§3.1.2, p. 8; ingest observation).
- The two variants rank in opposite orders on the two measures: A15C-Q271C is the more stable
  (5.17-fold vs. 2.50-fold) but the less active (1.66-fold vs. 2.37-fold) (§3.1.2, p. 8).
- It is also the review's only functional-food example, as distinct from a processing aid (§3.1.2, p. 8).

## Variants

| Variant | Mutations or genotype | Parent | Approach | Measured change | Conditions & scale | Source |
|---|---|---|---|---|---|---|
| F50C-N109C | F50C, N109C (disulfide pair) | wild-type nattokinase | Rational design (MODIP, DbD2, BridgeD) | half-life 2.50-fold; specific activity 2.37-fold | 55 °C; in vitro | [[wu-2026-food-enzymes]] §3.1.2, p. 8 |
| A15C-Q271C | A15C, Q271C (disulfide pair) | wild-type nattokinase | Rational design (MODIP, DbD2, BridgeD) | half-life 5.17-fold; specific activity 1.66-fold | 55 °C; in vitro | [[wu-2026-food-enzymes]] §3.1.2, p. 8 |

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Half-life of F50C-N109C vs. wild type | 2.50 | -fold increase | not stated | in vitro | 55 °C | [[wu-2026-food-enzymes]] §3.1.2, p. 8 |
| Half-life of A15C-Q271C vs. wild type | 5.17 | -fold increase | not stated | in vitro | 55 °C | [[wu-2026-food-enzymes]] §3.1.2, p. 8 |
| Specific activity of F50C-N109C | 2.37 | -fold increase | not stated | in vitro | not stated | [[wu-2026-food-enzymes]] §3.1.2, p. 8 |
| Specific activity of A15C-Q271C | 1.66 | -fold increase | not stated | in vitro | not stated | [[wu-2026-food-enzymes]] §3.1.2, p. 8 |

## Relationships

- **is-a** example of [[disulfide-bond-engineering]]
- **measured-by** [[half-life]]
- **contrasts-with** [[stability-activity-tradeoff]] (both properties improved together)

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §3.1.2, p. 8
