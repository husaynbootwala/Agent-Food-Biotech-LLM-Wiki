---
title: "Nattokinase"
type: entity
category: enzyme
aliases: ["natto-kinase"]
sources: [wu-2026-food-enzymes, shi-2026-ai-enzyme-engineering]
engineering_approach: [Rational design, Semi-rational design]
created: 2026-10-16
updated: 2026-10-26
---

# Nattokinase

**Definition:** The primary fibrinolytic enzyme in the functional food natto, stabilised by introducing
disulfide bonds with three prediction tools ([[wu-2026-food-enzymes]] §3.1.2, p. 8) and, in
[[shi-2026-ai-enzyme-engineering]], the showcase for "flexible region shifting" — relocating flexible
loops rather than rigidifying them (§3.4.1, p. 7).

## Profile

| Field | Value |
|---|---|
| EC number | not stated in either source |
| Source organism | not stated in either source; [[wu-2026-food-enzymes]] identifies the enzyme by its food, natto (§3.1.2, p. 8) |
| Mutations | [[wu-2026-food-enzymes]] gives two variants, each a cysteine pair: F50C-N109C and A15C-Q271C (§3.1.2, p. 8). [[shi-2026-ai-enzyme-engineering]] names no residue, only the strategy of relocating flexible regions (§3.4.1, p. 7) |
| Screening or selection method | computational prediction with MODIP, DbD2 and BridgeD ([[wu-2026-food-enzymes]] §3.1.2, p. 8); "AI-guided simulations" to choose where to move the flexible regions, with no library or screen described ([[shi-2026-ai-enzyme-engineering]] §3.4.1, p. 7) |
| Library size | not stated in either source |
| Rounds | not stated in either source |
| Measured improvements | [[wu-2026-food-enzymes]]: half-life at 55 °C 2.50-fold (F50C-N109C) and 5.17-fold (A15C-Q271C); specific activity 2.37-fold and 1.66-fold respectively (§3.1.2, p. 8). [[shi-2026-ai-enzyme-engineering]]: "a staggering 20.7-fold increase in half-life and a doubling of catalytic efficiency" (§3.4.1, p. 7). All values in Quantitative Data |
| Approach combination | three disulfide predictors used together, then experimental characterisation of the resulting variants ([[wu-2026-food-enzymes]] §3.1.2, p. 8). [[shi-2026-ai-enzyme-engineering]] describes the opposite tactic on the same enzyme: not adding rigidity but "relocating thermolabile points to protected areas of the scaffold", so that global flexibility is preserved (§3.4.1, p. 7) |
| Source wording | "Disulfide bonds were introduced using computational tools including MODIP, DbD2, and BridgeD, resulting in thermostable variants" ([[wu-2026-food-enzymes]] §3.1.2, p. 8); "Instead of conventional rigidification, which often quenches activity, they utilized AI-guided simulations to shift the location of flexible regions" ([[shi-2026-ai-enzyme-engineering]] §3.4.1, p. 7) |
| Classification rationale | `Rational design` for [[wu-2026-food-enzymes]]: specific cysteine pairs chosen from structural prediction. `Semi-rational design` for [[shi-2026-ai-enzyme-engineering]]: simulation picks which flexible regions to relocate, a structurally defined set of positions rather than named residues, with no library screened (ingest inference) |
| Sources reviewed | [[wu-2026-food-enzymes]], [[shi-2026-ai-enzyme-engineering]] |

## Key Details

### In [[wu-2026-food-enzymes]] (§3.1.2, p. 8)

- This is the review's clearest case that one structural strategy can raise stability and activity together:
  both variants gained half-life and specific activity, against the usual
  [[stability-activity-tradeoff]] (§3.1.2, p. 8; ingest observation).
- The two variants rank in opposite orders on the two measures: A15C-Q271C is the more stable
  (5.17-fold vs. 2.50-fold) but the less active (1.66-fold vs. 2.37-fold) (§3.1.2, p. 8).
- It is also the review's only functional-food example, as distinct from a processing aid (§3.1.2, p. 8).

### In [[shi-2026-ai-enzyme-engineering]] (§3.4.1, p. 7; Table 2, p. 7)

- **The review's counter-example to rigidification.** "In the engineering of Nattokinase, researchers
  discovered that shifting the location of flexible loops, rather than merely rigidifying them, could
  maintain global flexibility while enhancing local stability" — a "dynamic compensation" mechanism
  (§3.1.2, p. 5).
- **How it was done:** "Instead of conventional rigidification, which often quenches activity, they
  utilized AI-guided simulations to shift the location of flexible regions. By relocating thermolabile
  points to protected areas of the scaffold, they maintained the global conformational entropy necessary
  for catalysis while protecting the fold from thermal denaturation" (§3.4.1, p. 7).
- **Result:** "a staggering 20.7-fold increase in half-life and a doubling of catalytic efficiency"
  (§3.4.1, p. 7); Table 2 records the same case as "20.7-fold increased t1/2; 2.0-fold increased
  catalytic efficiency" against the objective "counteracting the stability−activity trade-off" (p. 7).
- **Why it matters for the review's argument:** this is the case that carries its thesis that the enzyme
  is "a dynamic system where entropy must be managed rather than simply suppressed" (§3.4.1, p. 7). See
  [[stability-activity-tradeoff]].
- The two sources engineer this enzyme by opposite tactics — adding disulfide bonds against relocating
  flexible loops — and report different magnitudes (5.17-fold against 20.7-fold half-life) at different
  temperatures, so the numbers are not comparable (ingest observation).

## Variants

| Variant | Mutations or genotype | Parent | Approach | Measured change | Conditions & scale | Source |
|---|---|---|---|---|---|---|
| F50C-N109C | F50C, N109C (disulfide pair) | wild-type nattokinase | Rational design (MODIP, DbD2, BridgeD) | half-life 2.50-fold; specific activity 2.37-fold | 55 °C; in vitro | [[wu-2026-food-enzymes]] §3.1.2, p. 8 |
| A15C-Q271C | A15C, Q271C (disulfide pair) | wild-type nattokinase | Rational design (MODIP, DbD2, BridgeD) | half-life 5.17-fold; specific activity 1.66-fold | 55 °C; in vitro | [[wu-2026-food-enzymes]] §3.1.2, p. 8 |
| Flexible-region-shifted variant | flexible regions relocated; residues not stated | wild-type nattokinase | Semi-rational design | half-life 20.7-fold; catalytic efficiency 2.0-fold | in vitro; temperature not stated | [[shi-2026-ai-enzyme-engineering]] §3.4.1, p. 7; Table 2, p. 7 |

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Half-life of F50C-N109C vs. wild type | 2.50 | -fold increase | not stated | in vitro | 55 °C | [[wu-2026-food-enzymes]] §3.1.2, p. 8 |
| Half-life of A15C-Q271C vs. wild type | 5.17 | -fold increase | not stated | in vitro | 55 °C | [[wu-2026-food-enzymes]] §3.1.2, p. 8 |
| Specific activity of F50C-N109C | 2.37 | -fold increase | not stated | in vitro | not stated | [[wu-2026-food-enzymes]] §3.1.2, p. 8 |
| Specific activity of A15C-Q271C | 1.66 | -fold increase | not stated | in vitro | not stated | [[wu-2026-food-enzymes]] §3.1.2, p. 8 |
| Half-life after flexible region shifting | 20.7 | -fold increase | not stated | in vitro | temperature not stated | [[shi-2026-ai-enzyme-engineering]] §3.4.1, p. 7; Table 2, p. 7 |
| Catalytic efficiency after flexible region shifting | 2.0 | -fold increase | not stated | in vitro | temperature not stated | [[shi-2026-ai-enzyme-engineering]] §3.4.1, p. 7; Table 2, p. 7 |

The two sources' half-life gains (5.17-fold at 55 °C; 20.7-fold, temperature not stated) come from
different strategies on different variants and are not comparable (§7.7; ingest observation).

## Relationships

- **is-a** example of [[disulfide-bond-engineering]] ([[wu-2026-food-enzymes]]) and of flexible region
  shifting ([[shi-2026-ai-enzyme-engineering]])
- **measured-by** [[half-life]], [[catalytic-efficiency]]
- **contrasts-with** [[stability-activity-tradeoff]] (both properties improved together in both sources)
- **validated-by** [[molecular-dynamics]] simulations that located the flexible regions
  ([[shi-2026-ai-enzyme-engineering]] §3.4.1, p. 7)

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §3.1.2, p. 8
- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §3.1.2, p. 5; §3.4.1, p. 7;
  Table 2, p. 7
