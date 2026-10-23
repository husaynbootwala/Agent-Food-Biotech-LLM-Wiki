---
title: "Beer"
type: entity
category: food-product
aliases: []
sources: [xiao-2025-ml-omics]
created: 2026-10-22
updated: 2026-10-22
---

# Beer

**Definition:** A fermented beverage; in the review, the subject of its most complete flavour-prediction
example ([[xiao-2025-ml-omics]] §5.3, p. 13).

## Key Details

### In [[xiao-2025-ml-omics]] (§5.3, pp. 12–13)

- RF predicts the flavour categories of beer volatiles "(such as aroma and bitterness)" and handles
  multi-component associations such as thiols and esters ([[random-forest]]).
- A model fusing [[electronic-nose]] and electronic tongue data classified and predicted beer flavours.
- **The beer flavour model:** "Belgian researchers conducted a systematic analysis of over 200 chemical
  indicators from 250 commercially available beers across 22 categories, developing a model that integrates
  chemical components, flavor perception, and consumer preferences". It predicted sensory attributes from
  composition with R² above 0.72 and consumer scores with error below 8.5 %; reformulated commercial beers,
  including nonalcoholic varieties, scored 12.7 % higher in double-blind tests. The review calls it "the first
  comprehensive prediction framework spanning molecular composition to consumer behavior" (reference 164)
  ([[flavor-prediction]]).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Beers analysed | 250 | beers | n/a (commercial beers, 22 categories) | not stated | over 200 chemical indicators | [[xiao-2025-ml-omics]] §5.3, p. 13 |
| R² for sensory attribute prediction | > 0.72 | dimensionless | n/a (commercial beers) | in silico | from chemical composition | [[xiao-2025-ml-omics]] §5.3, p. 13 |
| Consumer score prediction error | <8.5 | % | n/a (commercial beers) | in silico | market acceptance | [[xiao-2025-ml-omics]] §5.3, p. 13 |
| Increase in sensory scores of reformulated beers | 12.7 | % | n/a (commercial beers incl. nonalcoholic) | human sensory | double-blind testing | [[xiao-2025-ml-omics]] §5.3, p. 13 |

## Relationships

- **measured-by** [[electronic-nose]], [[sensory-panel]], [[coefficient-of-determination]]
- **uses** [[random-forest]], [[machine-learning]] for flavour modelling

## Sources

- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §5.3, pp. 12–13
