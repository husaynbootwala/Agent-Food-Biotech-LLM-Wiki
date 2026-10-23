---
title: "Pullulanase"
type: entity
category: enzyme
aliases: []
sources: [wu-2026-food-enzymes]
engineering_approach: [Rational design]
created: 2026-10-16
updated: 2026-10-23
---

# Pullulanase

**Definition:** A starch-debranching enzyme stabilised by predicting favourable hydrophobic contacts and
hydrogen bonds with three energy-based tools ([[wu-2026-food-enzymes]] §3.1.1, p. 7).

## Profile

| Field | Value |
|---|---|
| EC number | not stated |
| Source organism | not stated in the text; Table 3 lists pullulanase applications citing Bi et al., 2020 and Chen et al., 2015 (§3.1.1, p. 7; Table 3, p. 7) |
| Mutations | G692M (single substitution) (§3.1.1, p. 7) |
| Screening or selection method | computational prediction with [[foldx]], I-Mutant3.0 and dDFIRE, then introduction of the predicted mutations (§3.1.1, p. 7) |
| Library size | not stated |
| Rounds | not stated |
| Measured improvements | melting temperature +3.8 °C; half-life at 70 °C 2.1-fold vs. wild type (§3.1.1, p. 7) |
| Approach combination | three stability predictors used together on the same structure, then experimental characterisation; the review presents this consensus-of-predictors tactic as the method (§3.1.1, p. 7) |
| Source wording | "integrated the use of FoldX, I-Mutant3.0, and dDFIRE to predict favorable hydrophobic contacts and hydrogen bonds" (§3.1.1, p. 7) |
| Classification rationale | `Rational design`: specific substitutions chosen by energy prediction, with no library and no learned model (ingest inference) |

## Key Details

### In [[wu-2026-food-enzymes]] (§3.1.1, p. 7)

- The case illustrates the review's point that energy functions in tools such as [[rosetta]] and [[foldx]]
  can quantify how much a mutation changes stability before any wet-lab work (§3.1.1, p. 7).
- Pullulanase is the review's most-repeated folding-free-energy application: Table 3 lists it for both
  I-Mutant and [[foldx]] (Table 3, p. 7).

## Variants

| Variant | Mutations or genotype | Parent | Approach | Measured change | Conditions & scale | Source |
|---|---|---|---|---|---|---|
| G692M | G692M | wild-type pullulanase (not further identified) | Rational design ([[foldx]], I-Mutant3.0, dDFIRE) | Tm +3.8 °C; half-life 2.1-fold | 70 °C; in vitro | [[wu-2026-food-enzymes]] §3.1.1, p. 7 |

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Melting temperature (Tm) of G692M | 3.8 | °C increase | not stated | in vitro | not stated | [[wu-2026-food-enzymes]] §3.1.1, p. 7 |
| Half-life of G692M vs. wild type | 2.1 | -fold increase | not stated | in vitro | 70 °C | [[wu-2026-food-enzymes]] §3.1.1, p. 7 |

## Relationships

- **uses** [[foldx]] (stability prediction)
- **is-a** example of [[distal-site-engineering]]
- **measured-by** [[melting-temperature]], [[half-life]]

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §3.1.1, p. 7; Table 3, p. 7
