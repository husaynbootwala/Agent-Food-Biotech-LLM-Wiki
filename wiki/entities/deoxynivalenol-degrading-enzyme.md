---
title: "Deoxynivalenol-degrading enzyme"
type: entity
category: enzyme
aliases: ["DON-degrading enzyme", "Anc216", "Anc216_M5"]
sources: [wu-2026-food-enzymes]
engineering_approach: [Ancestral sequence reconstruction, Rational design]
created: 2026-10-16
updated: 2026-10-16
---

# Deoxynivalenol-degrading enzyme

**Definition:** An enzyme that degrades the mycotoxin [[deoxynivalenol]]; the review's example is the
evolutionary intermediate Anc216 and its engineered mutant Anc216_M5
([[wu-2026-food-enzymes]] §2.2, p. 4).

## Profile

| Field | Value |
|---|---|
| EC number | not stated; the extant comparator is called "the extant specialized glyoxalase I enzyme OR9" (§2.2, p. 4) |
| Source organism | not stated; Anc216 is a reconstructed ancestral sequence obtained from a phylogenetic analysis of DON-degrading enzymes (§2.2, p. 4) |
| Mutations | Anc216_M5: F28I/F65M/K101F/R121I/D152G (five substitutions on the Anc216 scaffold) (§2.2, p. 4) |
| Screening or selection method | phylogenetic analysis and ancestral inference for Anc216; then molecular modelling combined with consensus protein design to identify conserved residues for rational mutation (§2.2, p. 4) |
| Library size | not stated |
| Rounds | one reported design round on the ancestral scaffold (§2.2, p. 4) |
| Measured improvements | Anc216_M5 vs. wild type: 16.3 °C increase in T50^10; DON-degrading activity about 40% higher than the extant glyoxalase I enzyme OR9 (§2.2, p. 4) |
| Approach combination | two stages: [[ancestral-sequence-reconstruction]] produces the stable, plastic scaffold Anc216, then rational mutation guided by molecular modelling and consensus design produces Anc216_M5 (§2.2, p. 4) |
| Source wording | "the evolutionary intermediate Anc216, exhibiting significant heat resistance"; "an engineered mutant, Anc216_M5 … was constructed through rational mutation" (§2.2, p. 4) |
| Classification rationale | Both values apply and the order is stated: ASR first, rational design second (§2.2, p. 4) |

## Key Details

### In [[wu-2026-food-enzymes]] (§2.2, p. 4)

- The review draws a general lesson from this case: the core advantage of
  [[ancestral-sequence-reconstruction]] is not a single high-performance enzyme but "an ancestral protein
  scaffold with both stability and plasticity", a foundation for later design and directed evolution
  (§2.2, p. 4).
- It is presented as ASR addressing a food-safety parameter, mycotoxin detoxification, rather than a
  processing property (§2.2, p. 4).
- The thermostability measure is T50^10, printed with a superscript and subscript that text extraction
  garbles; it was read visually and is recorded in the extraction's equations file (ingest observation).
- The activity comparison is against a different enzyme (OR9), not against the ancestral parent, so it is a
  cross-enzyme comparison rather than a fold-improvement on the same scaffold (ingest observation).

## Variants

| Variant | Mutations or genotype | Parent | Approach | Measured change | Conditions & scale | Source |
|---|---|---|---|---|---|---|
| Anc216 | reconstructed ancestral sequence | inferred ancestral node of DON-degrading enzymes | Ancestral sequence reconstruction | "significant heat resistance" (not quantified) | not stated; in vitro | [[wu-2026-food-enzymes]] §2.2, p. 4 |
| Anc216_M5 | F28I/F65M/K101F/R121I/D152G | Anc216 | Rational design (molecular modelling + consensus design) | T50^10 +16.3 °C vs. wild type; DON-degrading activity ~40% above OR9 | not stated; in vitro | [[wu-2026-food-enzymes]] §2.2, p. 4 |

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| T50^10 of Anc216_M5 vs. wild type | 16.3 | °C increase | not stated | in vitro | not stated | [[wu-2026-food-enzymes]] §2.2, p. 4 |
| DON-degrading activity of Anc216_M5 vs. glyoxalase I enzyme OR9 | ~40 | % higher | not stated | in vitro | not stated | [[wu-2026-food-enzymes]] §2.2, p. 4 |

## Agreements & Contradictions

Register entries that involve this page:
- [[contradictions#t50-superscript-definition-unstated]]: tension (minor, uncertain); status open

## Relationships

- **catalyzes** degradation of [[deoxynivalenol]]
- **is-a** example of [[ancestral-sequence-reconstruction]] and of [[rational-design]]
- **engineered-from** Anc216 (the ancestral scaffold, see Variants)
- **contrasts-with** [[zearalenone-degrading-enzyme]] (mined by AI rather than reconstructed)
- **measured-by** [[melting-temperature]] (as T50^10)

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §2.2, p. 4
