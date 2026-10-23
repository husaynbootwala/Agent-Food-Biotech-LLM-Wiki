---
title: "Xylanase"
type: entity
category: enzyme
aliases: ["TmxN3", "rMxylcd"]
sources: [wu-2026-food-enzymes]
engineering_approach: [Ancestral sequence reconstruction, Rational design]
created: 2026-10-16
updated: 2026-10-23
---

# Xylanase

**Definition:** A xylan-degrading enzyme used in baking; the review treats it as its main
[[ancestral-sequence-reconstruction]] success story and also as a disulfide-engineering case
([[wu-2026-food-enzymes]] §2.2, p. 4; §3.1.2, p. 8).

## Profile

| Field | Value |
|---|---|
| EC number | not stated |
| Source organism | not stated for either variant; the ancestral variant TmxN3 is a reconstructed sequence, not an extant organism's (§2.2, p. 4) |
| Mutations | TmxN3: an inferred ancestral sequence, individual substitutions not listed (§2.2, p. 4). rMxylcd: "an extra disulfide bond", positions not given (§3.1.2, p. 8) |
| Screening or selection method | TmxN3: ancestral inference plus molecular docking, then characterisation; rMxylcd: computational disulfide prediction (§2.2, p. 4; §3.1.2, p. 8) |
| Library size | not stated |
| Rounds | not stated |
| Measured improvements | TmxN3: Vmax 2.7-fold, catalytic efficiency 1.7-fold, half-life at 100 °C 55 → 330 min, 87.3% activity retained after 120 min at 100 °C; rMxylcd: half-life at 80 °C increased more than five-fold (§2.2, p. 4; §3.1.2, p. 8; Table 1, p. 2) |
| Approach combination | TmxN3 combines [[ancestral-sequence-reconstruction]] with molecular docking; Table 1 names FastML (ancestral inference), Swiss-Model (homology modelling) and AutoDock (docking) for the same case. rMxylcd is a separate, rational disulfide design (§2.2, p. 4; Table 1, p. 2; §3.1.2, p. 8) |
| Source wording | "TmxN3 (Ancestral variant)"; "FastML, Swiss-Model and AutoDock" (Table 1, p. 2); "integrated ASR with molecular docking" (§2.2, p. 4) |
| Classification rationale | Two independent cases on one page: TmxN3 is `Ancestral sequence reconstruction` (stated), rMxylcd is `Rational design` (computational prediction of a specific disulfide bond). FastML performs maximum-likelihood ancestral inference, which is statistical phylogenetics rather than ML-guided enzyme engineering, so no ML value is recorded (ingest inference) |

## Key Details

### Ancestral variant TmxN3 ([[wu-2026-food-enzymes]] §2.2, p. 4; Table 1, p. 2)

- The review's argument is that ancestral enzymes are intrinsically stable because they adapted to ancient
  extreme temperatures, which suits harsh food processing (§2.2, pp. 3–4).
- TmxN3 reaches an optimal temperature of 100 °C, the highest value reported anywhere in the review
  (Table 1, p. 2).
- In wheat dough and bread it raised loaf height by about 30% and cut hardness and gumminess by more than
  50%, which the review attributes to overcoming thermal inactivation (Table 1, p. 2).
- The prose and the table describe the same study from different angles: §2.2 reports kinetics and, for
  "baking matrices" (the matrix is not specified further), "attenuating hardness, chewiness, and
  stickiness by 55.2%, 40.1%, and 53.5%", while Table 1 reports bread height and texture. The shared
  values (100 °C, 330 min) agree (ingest observation).

### Disulfide-engineered variant rMxylcd ([[wu-2026-food-enzymes]] §3.1.2, p. 8)

- Adding one disulfide bond raised the half-life at 80 °C more than five-fold, cited as a short example of
  [[disulfide-bond-engineering]] (§3.1.2, p. 8).

### As a simulation target

- Xylanase is named among the enzymes whose conformational changes and catalytic mechanisms have been studied
  by [[molecular-dynamics]] (§1, p. 1).
- A predictive regression model (support vector machine, k-nearest neighbours, random forest) estimates the
  activity of newly discovered xylanases under given conditions (Table 2, p. 5).

## Variants

| Variant | Mutations or genotype | Parent | Approach | Measured change | Conditions & scale | Source |
|---|---|---|---|---|---|---|
| TmxN3 | reconstructed ancestral sequence; substitutions not listed | inferred ancestral node (thermophilic xylanase lineage) | Ancestral sequence reconstruction + docking | Vmax 2.7-fold; catalytic efficiency 1.7-fold; half-life 55 → 330 min; 87.3% activity retained | 100 °C, 120 min; in vitro. Baking trials: scale not stated | [[wu-2026-food-enzymes]] §2.2, p. 4; Table 1, p. 2 |
| rMxylcd | one added disulfide bond; positions not stated | wild-type xylanase rMxylcd | Rational design | half-life increased more than five-fold | 80 °C; in vitro | [[wu-2026-food-enzymes]] §3.1.2, p. 8 |

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Optimal temperature (TmxN3) | 100 | °C | not stated | in vitro | purified laboratory conditions | [[wu-2026-food-enzymes]] Table 1, p. 2 |
| Half-life (TmxN3) vs. wild type | 55 → 330 | min | not stated | in vitro | 100 °C | [[wu-2026-food-enzymes]] Table 1, p. 2 |
| Activity retained (TmxN3) | 87.3 | % | not stated | in vitro | 120 min at 100 °C | [[wu-2026-food-enzymes]] §2.2, p. 4 |
| Vmax (TmxN3) | 2.7 | -fold increase | not stated | in vitro | not stated | [[wu-2026-food-enzymes]] §2.2, p. 4 |
| Catalytic efficiency (TmxN3) | 1.7 | -fold improvement | not stated | in vitro | not stated | [[wu-2026-food-enzymes]] §2.2, p. 4 |
| Bread height (TmxN3) | ~30 | % increase | not stated | not stated | wheat dough/bread; not stated | [[wu-2026-food-enzymes]] Table 1, p. 2 |
| Bread hardness/gumminess (TmxN3) | > 50 | % reduction | not stated | not stated | wheat dough/bread; not stated | [[wu-2026-food-enzymes]] Table 1, p. 2 |
| Hardness, chewiness, stickiness of baking matrices (TmxN3) | 55.2, 40.1, 53.5 | % attenuation | not stated | not stated | "incorporation into baking matrices"; matrix, dose and conditions not stated | [[wu-2026-food-enzymes]] §2.2, p. 4 |
| Half-life (rMxylcd) vs. wild type | > 5 | -fold increase | not stated | in vitro | 80 °C | [[wu-2026-food-enzymes]] §3.1.2, p. 8 |

## Relationships

- **is-a** example of [[ancestral-sequence-reconstruction]] (TmxN3) and of [[disulfide-bond-engineering]] (rMxylcd)
- **measured-by** [[half-life]], [[catalytic-efficiency]], [[optimal-temperature]]
- **used-in-process** [[food-matrix-effects]] (wheat dough and bread)
- **validated-by** [[molecular-dynamics]]
- **contrasts-with** [[maltogenic-amylase]] (the other baking enzyme in Table 1)

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §1, p. 1; §2.2, pp. 3–4; §3.1.2, p. 8;
  Table 1, p. 2; Table 2, p. 5
