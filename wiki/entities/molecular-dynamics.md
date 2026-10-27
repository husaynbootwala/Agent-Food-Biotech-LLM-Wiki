---
title: "Molecular dynamics simulation"
type: entity
category: computational-model
aliases: ["MD", "molecular dynamics", "CpHMD", "constant-pH MD"]
sources: [wu-2026-food-enzymes, shi-2026-ai-enzyme-engineering, ullah-2026-enzyme-engineering]
model_class: [Physics-based/Molecular Simulation]
validation: both
code_or_weights_available: Not stated
created: 2026-10-16
updated: 2026-10-26
---

# Molecular dynamics simulation

**Definition:** Simulation of molecular motion at the atomic level, which the review presents as the dynamic
perspective that static structures lack, and as the validation layer for AI-proposed designs
([[wu-2026-food-enzymes]] §1, pp. 1–2; §3.3.4, p. 11).

## Profile

| Field | Value |
|---|---|
| Architecture | force-field-based simulation of atomic motion; variants named are enhanced sampling, constant-pH MD (CpHMD) and hybrid QM/MM (§1, p. 2; §3.1.1, p. 7) |
| Task | in [[ullah-2026-enzyme-engineering]] it is what makes AI predictions interpretable rather than a predictor itself, "improv[ing] the interpretation of calculated mutations using mechanistic interpretations" with docking and [[qm-mm]], and B-factor analysis also serves to define focused libraries (§4.1, pp. 9–10; Table 1, p. 4). In [[wu-2026-food-enzymes]] the workflow is dock, then MD for dynamic stability, then free-energy calculations, with enhanced sampling and QM/MM for harder cases, and CpHMD extending it to dynamic protonation states (§3, p. 6; §3.1.1, pp. 7–8). Across the sources: evaluate dynamic stability of enzyme–substrate complexes, reveal conformational evolution, quantify mutation effects with free-energy calculations, and screen designs before experiment (§3, p. 6; §3.3.4, p. 11) In [[shi-2026-ai-enzyme-engineering]] the dominant task is locating flexible regions by B-factor and RMSF for redesign, plus filtering generated designs and supplying environmental features for physics-informed models (§3.1.2, p. 5; §6.1, p. 12; §5.3, pp. 11–12) |
| Inputs | a structure, often predicted by [[alphafold2]]; a substrate; simulation conditions (§3.3.1, p. 9) |
| Outputs | trajectories, conformational and flexibility analyses, free-energy estimates, pKa predictions (CpHMD) (§3, p. 6; §3.1.1, p. 7) |
| Training data | n/a (not a learned model) |
| Performance | not quantified; the review's assessment is that physics-based simulations are computationally intensive, which limits high-throughput screening in large mutational spaces (§1, p. 2) |
| Validation details | both: MD explained the flexible loop P381–D383 in the [[amidase]] variant and selected the [[alpha-galactosidase]] mutants, cases with experimental outcomes; elsewhere it is used purely computationally (§3.2.3, p. 9; §3.3.1, p. 9) |
| Code or weights | not stated; [[ullah-2026-enzyme-engineering]] names the force fields AMBER and CHARMM for conformational sampling (Table 2, p. 11; ingest observation that the force fields are this source's addition), and [[wu-2026-food-enzymes]] Table 3 lists the packages Amber, Gromacs, CHARMM and NAMD with their websites (Table 3, p. 7) |
| Source wording | "By reproducing the molecular motions at the atomic level, it provides an important dynamic perspective for understanding the conformational changes and catalytic mechanisms of enzymes" (§1, p. 1) |
| Classification rationale | `Physics-based/Molecular Simulation`: force-field simulation, which the review contrasts throughout with data-driven models (§1, p. 2) |
| Sources reviewed | [[wu-2026-food-enzymes]], [[shi-2026-ai-enzyme-engineering]], [[ullah-2026-enzyme-engineering]] |

## Key Details

### In [[wu-2026-food-enzymes]]

- Enzymes named as MD targets in food: amylase, β-fructofuranosidase, [[xylanase]] and β-galactosidase
  (§1, p. 1).
- The standard workflow given: dock to get the initial complex, run MD to evaluate dynamic stability, then
  add free-energy calculations to quantify mutation effects; enhanced sampling and QM/MM are introduced for
  harder cases (§3, p. 6).
- CpHMD extends MD to dynamic protonation states, predicting pKa values and guiding pH-adaptive
  modification; it identified the salt-bridge switch in [[glutamic-acid-decarboxylase]]
  (§3.1.1, pp. 7–8).
- Packages named: Amber, Gromacs, CHARMM, NAMD, often with the enhanced-sampling library PLUMED
  (§3.2, p. 9; Table 3, p. 7).
- The review's closing proposal is a physics-informed framework integrating MD with data-driven models,
  embedding dynamic conformational ensembles in the Design-Build-Test-Learn cycle (§6, p. 15).

### In [[shi-2026-ai-enzyme-engineering]] (§3.1.2, p. 5; §4.5, pp. 9–10; §5.2, p. 11; §5.3, pp. 11–12; §6.1, p. 12; Table 3, p. 8)

- **Its main role here is locating flexible regions:** "Molecular dynamics (MD) simulations are often used
  to identify regions with high B-factors or root-mean-square fluctuation (RMSF) values" (§3.1.2, p. 5),
  which is how the [[xylanase]] and [[nattokinase]] cases chose their targets.
- **As a filter on generated designs:** physics-based post-processing with MD or Rosetta energy functions
  acts "as a high-fidelity filter, effectively pruning nonviable designs before costly experimental
  validation" (§6.1, p. 12), and [[grace]] ends in MD simulations "to assess stability" (§4.5,
  pp. 9–10).
- **As the route to interpretability:** combining MD with AI gives the opportunity to "identify key
  dynamic features that contribute to the stability−activity trade-off" (§5.2, p. 11). See
  [[explainable-ai]].
- **As the source of environmental features** for [[physics-informed-machine-learning]]: the field "is
  shifting toward “Physics-Informed Machine Learning”, which integrates environmental stress features
  derived from molecular dynamics (MD) simulations into deep learning architectures" (§5.3,
  pp. 11–12).
- **Its stated cost:** Table 3 (p. 8) records that the iCASE/network methodology "requires complex MD
  data". See [[icase]].

### In [[ullah-2026-enzyme-engineering]] (§4.1, pp. 9–10; Table 1, p. 4; Table 2, p. 11)

- **Positioned as what makes AI predictions interpretable**, not as a predictor itself: with docking and
  [[qm-mm]], its accessibility "through the workflow process of AI has improved the interpretation of
  calculated mutations using mechanistic interpretations" (§4.1, pp. 9–10).
- **Tabulated capability:** "Classical force fields (AMBER, CHARMM) for conformational sampling" and
  QM/MM for active-site electronic structure, applied to "Mechanistic understanding of catalysis; free
  energy calculations for transition states; validating AI-designed enzyme structures; simulating
  conformational landscapes" (Table 2, p. 11). The named force fields are this source's addition
  (ingest observation).
- **Also a semirational targeting tool:** Table 1 lists B-factor analysis among the methods that define
  focused libraries (p. 4). See [[semi-rational-design]].

## Relationships

- **validated-by** n/a; **validates** [[emocpd]], [[thermorl]], [[alpha-galactosidase]], [[amidase]] designs
- **used-by** [[pectin-lyase]] (GROMACS), [[mannanase]], [[lipase]], [[asparaginase]]
- **extends** [[alphafold2]] predictions into dynamic analysis
- **contrasts-with** [[protein-language-model]] (physics versus data-driven)
- **part-of** [[rational-design]]

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §1, pp. 1–2; §3, p. 6;
  §3.1.1, pp. 7–8; §3.2, p. 9; §3.2.3, p. 9; §3.3.1, p. 9; §3.3.4, p. 11; §6, p. 15; Table 3, p. 7
- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §3.1.2, p. 5; §4.5, pp. 9–10; §5.2, p. 11; §5.3, pp. 11–12; §6.1, p. 12; Table 3, p. 8
- [[ullah-2026-enzyme-engineering]] (`10 AI driven biocatalyst design.pdf`): §4.1, pp. 9–10; Table 1, p. 4; Table 2, p. 11
