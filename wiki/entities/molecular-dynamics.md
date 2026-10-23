---
title: "Molecular dynamics simulation"
type: entity
category: computational-model
aliases: ["MD", "molecular dynamics", "CpHMD", "constant-pH MD"]
sources: [wu-2026-food-enzymes]
model_class: [Physics-based/Molecular Simulation]
validation: both
code_or_weights_available: Not stated
created: 2026-10-16
updated: 2026-10-16
---

# Molecular dynamics simulation

**Definition:** Simulation of molecular motion at the atomic level, which the review presents as the dynamic
perspective that static structures lack, and as the validation layer for AI-proposed designs
([[wu-2026-food-enzymes]] §1, pp. 1–2; §3.3.4, p. 11).

## Profile

| Field | Value |
|---|---|
| Architecture | force-field-based simulation of atomic motion; variants named are enhanced sampling, constant-pH MD (CpHMD) and hybrid QM/MM (§1, p. 2; §3.1.1, p. 7) |
| Task | evaluate dynamic stability of enzyme–substrate complexes, reveal conformational evolution, quantify mutation effects with free-energy calculations, and screen designs before experiment (§3, p. 6; §3.3.4, p. 11) |
| Inputs | a structure, often predicted by [[alphafold2]]; a substrate; simulation conditions (§3.3.1, p. 9) |
| Outputs | trajectories, conformational and flexibility analyses, free-energy estimates, pKa predictions (CpHMD) (§3, p. 6; §3.1.1, p. 7) |
| Training data | n/a (not a learned model) |
| Performance | not quantified; the review's assessment is that physics-based simulations are computationally intensive, which limits high-throughput screening in large mutational spaces (§1, p. 2) |
| Validation details | both: MD explained the flexible loop P381–D383 in the [[amidase]] variant and selected the [[alpha-galactosidase]] mutants, cases with experimental outcomes; elsewhere it is used purely computationally (§3.2.3, p. 9; §3.3.1, p. 9) |
| Code or weights | not stated; Table 3 lists the packages Amber, Gromacs, CHARMM and NAMD with their websites (Table 3, p. 7) |
| Source wording | "By reproducing the molecular motions at the atomic level, it provides an important dynamic perspective for understanding the conformational changes and catalytic mechanisms of enzymes" (§1, p. 1) |
| Classification rationale | `Physics-based/Molecular Simulation`: force-field simulation, which the review contrasts throughout with data-driven models (§1, p. 2) |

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

## Relationships

- **validated-by** n/a; **validates** [[emocpd]], [[thermorl]], [[alpha-galactosidase]], [[amidase]] designs
- **used-by** [[pectin-lyase]] (GROMACS), [[mannanase]], [[lipase]], [[asparaginase]]
- **extends** [[alphafold2]] predictions into dynamic analysis
- **contrasts-with** [[protein-language-model]] (physics versus data-driven)
- **part-of** [[rational-design]]

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §1, pp. 1–2; §3, p. 6;
  §3.1.1, pp. 7–8; §3.2, p. 9; §3.2.3, p. 9; §3.3.1, p. 9; §3.3.4, p. 11; §6, p. 15; Table 3, p. 7
