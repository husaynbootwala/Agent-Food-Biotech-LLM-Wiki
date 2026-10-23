---
title: "Optimal temperature"
type: entity
category: metric
aliases: ["Topt"]
sources: [wu-2026-food-enzymes]
created: 2026-10-16
updated: 2026-10-16
---

# Optimal temperature

**Definition:** The temperature at which an enzyme shows its highest activity; a design target in the review
because food processes such as starch liquefaction and baking run hot
([[wu-2026-food-enzymes]] §1, p. 1; Table 1, p. 2).

## Key Details

### In [[wu-2026-food-enzymes]]

- Reported shifts: [[maltogenic-amylase]] V296F/K418I 60 → 65 °C; [[phytase]] LpPH mutant +15 °C;
  [[xylanase]] TmxN3 reaching 100 °C (Table 1, p. 2; §3.1.2, p. 8).
- Optimal pH is treated as the companion property: [[pectin-lyase]] S514D/S538E shifted its optimum to
  pH 4.0 for acidic juice (Table 1, p. 2).
- It is also an AI prediction target rather than only a measurement: regression models predict optimal pH
  and temperature of [[cellulase]] enzymes, and the MCIC platform characterises cellulases from metagenomic
  data by temperature and pH (Table 2, p. 5).
- Fig. 3 lists "Predicting Optimal Conditions" as one of the two regression tasks in the downstream
  workflow (Fig. 3, p. 5).
- The review never states how optimal temperature was measured in any case — substrate, buffer or assay
  duration — so the shifts cannot be compared across enzymes (ingest observation).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Optimal temperature, maltogenic amylase V296F/K418I | 60 → 65 | °C | not stated | in vitro | purified laboratory conditions | [[wu-2026-food-enzymes]] Table 1, p. 2 |
| Optimal temperature, xylanase TmxN3 | 100 | °C | not stated | in vitro | purified laboratory conditions | [[wu-2026-food-enzymes]] Table 1, p. 2 |
| Optimal reaction temperature gain, phytase LpPH mutant | 15 | °C increase | [[lactobacillus-plantarum]] (gene source) | in vitro | not stated | [[wu-2026-food-enzymes]] §3.1.2, p. 8 |

## Relationships

- **measured-by** activity assays (conditions not stated in this source)
- **improves** through [[disulfide-bond-engineering]] and [[ancestral-sequence-reconstruction]]
- **part-of** the property set predicted by [[protein-language-model]] based regression
- **contrasts-with** [[melting-temperature]] (activity optimum versus unfolding)

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §1, p. 1; §3.1.2, p. 8;
  Table 1, p. 2; Table 2, p. 5; Fig. 3, p. 5
