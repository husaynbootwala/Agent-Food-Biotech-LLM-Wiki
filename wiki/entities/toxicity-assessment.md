---
title: "Toxicity assessment"
type: entity
category: regulatory-safety
aliases: []
sources: [wu-2026-food-enzymes]
created: 2026-10-16
updated: 2026-10-16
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

## Relationships

- **part-of** the safety framework with [[allergenicity-assessment]] and [[production-strain-safety]]
- **regulated-by** [[efsa]], [[fda]]
- **used-in-process** [[safe-by-design]] (ADMET properties as generative constraints)
- **validated-by** animal testing (90-day oral toxicity) and genotoxicity tests

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §5, p. 12; §5.2, p. 13;
  §5.3, pp. 13–14; §5.4, p. 14; Fig. 8, p. 13
