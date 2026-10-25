---
title: "Toxicity assessment"
type: entity
category: regulatory-safety
aliases: []
sources: [wu-2026-food-enzymes, lu-2026-microbial-proteins]
created: 2026-10-16
updated: 2026-10-23
---

# Toxicity assessment

**Definition:** Evaluation of whether an enzyme or its production organism poses a toxic hazard, combining
in-silico homology screening against toxin databases with animal toxicity testing
([[wu-2026-food-enzymes]] §5, p. 12; §5.2, p. 13).

## Key Details

### In [[wu-2026-food-enzymes]] (§5, p. 12; §5.2, p. 13; §5.4, p. 14)

- The regulatory gold standard is the 90-day oral toxicity test in rodents, which remains required for final
  verification but is too slow, costly and low-throughput for the large mutant libraries AI design produces
  (§5, p. 12).
- That mismatch is the review's stated reason for introducing bioinformatic pre-screening at early design
  stages (§5, p. 12).
- Molecular-level screening: de novo designed sequences should be compared against toxin databases such as
  ToxProt, using BLASTp, to exclude homology with known toxins or virulence factors (§5.2, p. 13).
- Post-generation filtering with standalone predictors such as ToxinPred2 is "easily integrated" but
  reactive, which motivates [[safe-by-design]] (§5.3, pp. 13–14).
- In the regulatory tier, hazard characterisation is divided into systemic toxicity assessment and
  allergenicity risk assessment; the former requires mandatory genotoxicity tests and a 90-day subchronic
  oral toxicity study following OECD test guidelines (§5.4, p. 14).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Subchronic oral toxicity study duration | 90 | days | rodents | not stated | OECD test guidelines; oral administration | [[wu-2026-food-enzymes]] §5, p. 12; §5.4, p. 14 |

### In [[lu-2026-microbial-proteins]] (§2.1.1, p. 4; §4.3, p. 19; §4.5.1, p. 20)

- **Where it sits in the approval:** every novel-food framework the review surveys assesses
  "potential toxicological and allergenic risks, estimated dietary exposure, and appropriate
  labeling and claims" alongside identity, composition and manufacturing (§4.5.1, p. 20). See
  [[novel-food-authorization]].
- **The hazards specific to precision fermentation** are substrate-borne and process-borne rather
  than inherent to the protein: "Raw materials used as microbial culture substrates may introduce
  heavy metals (Pb, As, Hg, Cd), pesticide residues, and mycotoxins, which can be concentrated
  during the fermentation process", and the products "present additional risks from toxic
  metabolites and process-related contaminants that are inherently linked to the fermentation
  organism and conditions" (§4.3, p. 19).
- **A knowledge gap the review names twice:** "the effects of downstream processing on these
  contaminants, including their potential transformation or concentration, remain poorly understood,
  representing a critical knowledge gap" (§4.3, p. 19).
- **A worked case:** [[impossible-foods]] "conducted comprehensive safety assessments, including
  allergenicity and toxicological testing, to validate the product's safety" before its soy
  leghemoglobin was approved (§2.1.1, p. 4).

## Relationships

- **part-of** the safety framework with [[allergenicity-assessment]] and [[production-strain-safety]]
- **regulated-by** [[efsa]], [[fda]]
- **used-in-process** [[safe-by-design]] (ADMET properties as generative constraints)
- **validated-by** animal testing (90-day oral toxicity) and genotoxicity tests

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §5, p. 12; §5.2, p. 13;
  §5.3, pp. 13–14; §5.4, p. 14; Fig. 8, p. 13
- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §2.1.1, p. 4; §4.3, p. 19; §4.5.1, p. 20
