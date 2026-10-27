---
title: "Xylanase"
type: entity
category: enzyme
aliases: ["TmxN3", "rMxylcd"]
sources: [wu-2026-food-enzymes, shi-2026-ai-enzyme-engineering]
engineering_approach: [Ancestral sequence reconstruction, Rational design, Semi-rational design, ML-guided engineering]
created: 2026-10-16
updated: 2026-10-26
---

# Xylanase

**Definition:** A xylan-degrading enzyme used in baking; [[wu-2026-food-enzymes]] treats it as its main
[[ancestral-sequence-reconstruction]] success story and also as a disulfide-engineering case
(§2.2, p. 4; §3.1.2, p. 8), while [[shi-2026-ai-enzyme-engineering]] makes it the recurring example of
flexible-region engineering, "highlight[ing] AI's ability to precisely locate and modify structural
“hinges”" (§3.5.3, p. 9).

## Profile

| Field | Value |
|---|---|
| EC number | not stated in either source ([[wu-2026-food-enzymes]] §2.2, p. 4; [[shi-2026-ai-enzyme-engineering]] Table 2, p. 7) |
| Source organism | not stated for either [[wu-2026-food-enzymes]] variant; TmxN3 is a reconstructed sequence, not an extant organism's (§2.2, p. 4). [[shi-2026-ai-enzyme-engineering]] names *Aspergillus niger* for the four-flexible-region case (§3.1.2, p. 5) and gives only the designations xynAm1 and xynA Mut for the two Table 2 cases (p. 7) |
| Mutations | TmxN3: an inferred ancestral sequence, individual substitutions not listed ([[wu-2026-food-enzymes]] §2.2, p. 4). rMxylcd: "an extra disulfide bond", positions not given (§3.1.2, p. 8). [[shi-2026-ai-enzyme-engineering]] names no residue for any of its three cases, only the regions targeted — four highly flexible regions, the N-terminus and loop regions (§3.1.2, p. 5; Table 2, p. 7) |
| Screening or selection method | TmxN3: ancestral inference plus molecular docking, then characterisation; rMxylcd: computational disulfide prediction ([[wu-2026-food-enzymes]] §2.2, p. 4; §3.1.2, p. 8). In [[shi-2026-ai-enzyme-engineering]], [[molecular-dynamics]] identifies the flexible regions by B-factor and RMSF, and a [[graph-neural-network]] drives the topological optimisation; no library or screen is described (§3.1.2, p. 5; §3.5.1, p. 8) |
| Library size | not stated in either source |
| Rounds | not stated in either source |
| Measured improvements | TmxN3: Vmax 2.7-fold, catalytic efficiency 1.7-fold, half-life at 100 °C 55 → 330 min, 87.3% activity retained after 120 min at 100 °C; rMxylcd: half-life at 80 °C increased more than five-fold ([[wu-2026-food-enzymes]] §2.2, p. 4; §3.1.2, p. 8; Table 1, p. 2). [[shi-2026-ai-enzyme-engineering]] adds over 80% activity retained at 90 °C, xynAm1's 137.6-fold half-life and 1.3-fold specific activity, xynA Mut's >85% activity at 90 °C for 12 h, and a 20 °C higher thermal optimum with 42-fold catalytic efficiency from GNN optimisation (§3.1.2, p. 5; §3.5.1, p. 8; Table 2, p. 7). All values in Quantitative Data |
| Approach combination | TmxN3 combines [[ancestral-sequence-reconstruction]] with molecular docking; Table 1 names FastML (ancestral inference), Swiss-Model (homology modelling) and AutoDock (docking) for the same case. rMxylcd is a separate, rational disulfide design ([[wu-2026-food-enzymes]] §2.2, p. 4; Table 1, p. 2; §3.1.2, p. 8). [[shi-2026-ai-enzyme-engineering]]'s three cases share one logic — locate the flexible region computationally, then rigidify or relocate it — applied by MD alone, by N-terminus and loop rigidification, or by GNN-based topological optimisation (§3.1.2, p. 5; §3.5.1, p. 8; §3.5.3, p. 9) |
| Source wording | "TmxN3 (Ancestral variant)"; "FastML, Swiss-Model and AutoDock" ([[wu-2026-food-enzymes]] Table 1, p. 2); "integrated ASR with molecular docking" (§2.2, p. 4); "the thermostability of Aspergillus niger xylanase was significantly improved by modifying four highly flexible regions identified through MD" ([[shi-2026-ai-enzyme-engineering]] §3.1.2, p. 5); "By rigidifying the N-terminus of xylanases or redesigning the substrate channel in nitrilases,62 AI enables a surgical approach to the stability−activity trade-off" (§3.5.3, p. 9) |
| Classification rationale | Four independent cases on one page. From [[wu-2026-food-enzymes]]: TmxN3 is `Ancestral sequence reconstruction` (stated) and rMxylcd is `Rational design` (computational prediction of a specific disulfide bond); FastML performs maximum-likelihood ancestral inference, which is statistical phylogenetics rather than ML-guided enzyme engineering, so no ML value is recorded. From [[shi-2026-ai-enzyme-engineering]]: `Semi-rational design` for the MD-guided flexible-region cases, where computation picks a structurally defined region rather than individual residues and no library is screened, and `ML-guided engineering` for the GNN-based topological optimisation (§3.5.1, p. 8) (ingest inference) |
| Sources reviewed | [[wu-2026-food-enzymes]], [[shi-2026-ai-enzyme-engineering]] |

## Key Details

### Ancestral variant TmxN3 ([[wu-2026-food-enzymes]] §2.2, p. 4; Table 1, p. 2)

- The review's argument is that ancestral enzymes are intrinsically stable because they adapted to ancient
  extreme temperatures, which suits harsh food processing (§2.2, pp. 3–4).
- TmxN3 reaches an optimal temperature of 100 °C, the highest of the optimal temperatures in
  Table 1 (against 60, 65, 80, 85 and 92 °C; count over Table 1, ingest observation) (Table 1, p. 2).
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

### In [[shi-2026-ai-enzyme-engineering]] (§3.1.2, p. 5; §3.5.1, p. 8; §3.5.3, p. 9; Table 2, p. 7)

- **The review's standing example of flexible-region engineering.** "the thermostability of *Aspergillus
  niger* xylanase was significantly improved by modifying four highly flexible regions identified through
  MD, resulting in mutants that retained over 80% activity at 90 °C" (§3.1.2, p. 5). See
  [[molecular-dynamics]].
- **Two further cases in Table 2** (p. 7), both for "industrial high-temperature hydrolysis": xynAm1, by
  "systematic modification of highly flexible regions (HFRs)", gained 137.6-fold in half-life at 50 °C
  and 1.3-fold in specific activity; xynA Mut, by "rigidifying N-terminus and flexible loop regions",
  "retained >85% activity at 90 °C for 12 h".
- **The largest efficiency gain the review reports for a xylanase** — not for any enzyme, since the
  same Table 2 gives [[ene-reductase]] a 358-fold kcat/Km gain (count over Table 2; ingest
  observation): "GNN-based topological optimization
  of industrial xylanases achieved a 20 °C increase in thermal optima and a 42-fold improvement in
  catalytic efficiency for eco-friendly biobleaching processes" (§3.5.1, p. 8). See
  [[graph-neural-network]].
- **It stands for the method as a whole:** the HFR cases "highlight AI's ability to precisely locate and
  modify structural “hinges”" (§3.5.3, p. 9), and rigidifying the xylanase N-terminus is the review's
  first illustration of "a surgical approach to the stability−activity trade-off" (§3.5.3, p. 9). See
  [[stability-activity-tradeoff]].
- Both sources engineer this enzyme for thermostability but share no variant, measurement or source
  organism, so their numbers sit side by side without being comparable (ingest observation).

## Variants

| Variant | Mutations or genotype | Parent | Approach | Measured change | Conditions & scale | Source |
|---|---|---|---|---|---|---|
| TmxN3 | reconstructed ancestral sequence; substitutions not listed | inferred ancestral node (thermophilic xylanase lineage) | Ancestral sequence reconstruction + docking | Vmax 2.7-fold; catalytic efficiency 1.7-fold; half-life 55 → 330 min; 87.3% activity retained | 100 °C, 120 min; in vitro. Baking trials: scale not stated | [[wu-2026-food-enzymes]] §2.2, p. 4; Table 1, p. 2 |
| rMxylcd | one added disulfide bond; positions not stated | wild-type xylanase rMxylcd | Rational design | half-life increased more than five-fold | 80 °C; in vitro | [[wu-2026-food-enzymes]] §3.1.2, p. 8 |
| *A. niger* xylanase mutants | four highly flexible regions modified; residues not stated | *Aspergillus niger* xylanase | Semi-rational design | retained over 80% activity at 90 °C | 90 °C; in vitro; duration not stated | [[shi-2026-ai-enzyme-engineering]] §3.1.2, p. 5 |
| xynAm1 | highly flexible regions modified systematically; residues not stated | not stated | Semi-rational design | half-life 137.6-fold; specific activity 1.3-fold | half-life at 50 °C; in vitro | [[shi-2026-ai-enzyme-engineering]] Table 2, p. 7 |
| xynA Mut | N-terminus and flexible loop regions rigidified; residues not stated | not stated | Semi-rational design | retained >85% activity | 90 °C for 12 h; in vitro | [[shi-2026-ai-enzyme-engineering]] Table 2, p. 7 |
| GNN-optimised industrial xylanase | topological optimisation; residues not stated | not stated | ML-guided engineering | thermal optimum +20 °C; catalytic efficiency 42-fold | biobleaching; in vitro | [[shi-2026-ai-enzyme-engineering]] §3.5.1, p. 8 |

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
| Activity retained after modifying four highly flexible regions | over 80 | % | *Aspergillus niger* xylanase | in vitro | 90 °C; duration not stated | [[shi-2026-ai-enzyme-engineering]] §3.1.2, p. 5 |
| Half-life increase (xynAm1) | 137.6 | -fold | xylanase xynAm1 | in vitro | at 50 °C | [[shi-2026-ai-enzyme-engineering]] Table 2, p. 7 |
| Specific activity increase (xynAm1) | 1.3 | -fold | xylanase xynAm1 | in vitro | not stated | [[shi-2026-ai-enzyme-engineering]] Table 2, p. 7 |
| Activity retained (xynA Mut) | >85 | % | xylanase xynA Mut | in vitro | 90 °C for 12 h | [[shi-2026-ai-enzyme-engineering]] Table 2, p. 7 |
| Thermal optimum increase (GNN topological optimisation) | 20 | °C | industrial xylanase; strain not stated | in vitro | biobleaching | [[shi-2026-ai-enzyme-engineering]] §3.5.1, p. 8 |
| Catalytic efficiency improvement (GNN topological optimisation) | 42 | -fold | industrial xylanase; strain not stated | in vitro | biobleaching | [[shi-2026-ai-enzyme-engineering]] §3.5.1, p. 8 |

The two sources' values are not comparable with one another: different variants, different source
organisms and different assay temperatures, with buffer, pH and substrate unstated throughout
(§7.7; ingest observation).

## Relationships

- **is-a** example of [[ancestral-sequence-reconstruction]] (TmxN3) and of [[disulfide-bond-engineering]] (rMxylcd)
- **measured-by** [[half-life]], [[catalytic-efficiency]], [[optimal-temperature]], [[melting-temperature]]
- **used-in-process** [[food-matrix-effects]] (wheat dough and bread); biobleaching
  ([[shi-2026-ai-enzyme-engineering]] §3.5.1, p. 8)
- **validated-by** [[molecular-dynamics]] (both as a simulation target and, in
  [[shi-2026-ai-enzyme-engineering]], as the method that locates its flexible regions)
- **uses** [[graph-neural-network]] for topological optimisation
  ([[shi-2026-ai-enzyme-engineering]] §3.5.1, p. 8)
- **improves** with [[distal-site-engineering]] of flexible regions and the N-terminus
- **contrasts-with** [[maltogenic-amylase]] (the other baking enzyme in Table 1)
- **contrasts-with** [[nitrilase]], paired with it as the review's two "surgical" cases
  ([[shi-2026-ai-enzyme-engineering]] §3.5.3, p. 9)

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §1, p. 1; §2.2, pp. 3–4; §3.1.2, p. 8;
  Table 1, p. 2; Table 2, p. 5
- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §3.1.2, p. 5; §3.5.1, p. 8;
  §3.5.3, p. 9; Table 2, p. 7
