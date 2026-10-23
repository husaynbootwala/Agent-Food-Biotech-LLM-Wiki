---
title: "Molecular docking"
type: entity
category: computational-model
aliases: ["docking", "virtual docking"]
sources: [wu-2026-food-enzymes, xiao-2025-ml-omics]
model_class: [Physics-based/Molecular Simulation, Deep Learning]
validation: experimentally validated
code_or_weights_available: Not stated
created: 2026-10-23
updated: 2026-10-23
---

# Molecular docking

**Definition:** A structure-based simulation method by which "the initial conformation of the food
enzyme-substrate complex is established … and the key interaction modes are analyzed"; docking tools
"simulate the binding modes between the substrate and the enzyme's active site, and evaluate the changes
in binding energy after mutations" ([[wu-2026-food-enzymes]] §3, p. 6; §3.2, p. 8).

## Profile

| Field | Value |
|---|---|
| Architecture | a method class implemented by several tools, not one model. [[wu-2026-food-enzymes]] names AutoDock, Schrödinger Glide and SwissDock in the text (§3.2, p. 8), [[discovery-studio]], AutoDock and Glide in Table 3 (Table 3, p. 7), and AutoDock, MOE, SYBYL-X, SwissDock, Glide and Vina in Fig. 5a (Fig. 5a, p. 8; image); internal algorithms are not described. [[xiao-2025-ml-omics]] speaks of "DL-assisted molecular docking tools like AlphaFold2" without describing an architecture (§2.2, p. 4) |
| Task | establishing the enzyme–substrate complex and its interaction modes as the first step of structure-based design (§3, p. 6); simulating substrate binding modes and binding-energy changes after mutation (§3.2, p. 8); virtual docking and mutation screening (§3.2.1, p. 9) ([[wu-2026-food-enzymes]]). Predicting "nutrient-receptor binding affinities" ([[xiao-2025-ml-omics]] §2.2, p. 4) |
| Inputs | enzyme structure and substrate (§3, p. 6; §3.2, p. 8); static crystal structures from the [[protein-data-bank]] are mentioned as a structural starting point whose hydrogen-bond networks docking may miss (§3.2.1, p. 9) ([[wu-2026-food-enzymes]]). not stated in [[xiao-2025-ml-omics]] |
| Outputs | binding modes (poses), key interaction modes and binding-energy changes on mutation ([[wu-2026-food-enzymes]] §3, p. 6; §3.2, p. 8); binding-affinity predictions ([[xiao-2025-ml-omics]] §2.2, p. 4) |
| Training data | n/a (physics-based scoring as described in [[wu-2026-food-enzymes]]; no learned component is described). not stated for the "DL-assisted" tools in [[xiao-2025-ml-omics]] (§2.2, p. 4) |
| Performance | not quantified for docking itself in either source; [[wu-2026-food-enzymes]] says only that QM/MM "can further elevate the prediction accuracy of enzyme-substrate binding affinity" beyond docking (§3.2.1, p. 9) |
| Validation details | [[wu-2026-food-enzymes]]: docking-led designs were measured experimentally — xylanase TmxN3 (ASR with docking; Vmax 2.7-fold, catalytic efficiency 1.7-fold) (§2.2, p. 4), transglutaminase TGm1 E28T (activity +23.7%) (§3.2.1, p. 9) and formate dehydrogenase P68G (activity +11%) (§3.2.2, p. 9); see Quantitative Data. [[xiao-2025-ml-omics]]: no validation reported (§2.2, p. 4) |
| Code or weights | not stated for the method; Table 3 lists Discovery Studio and Glide as "Local installation" and AutoDock with the website http://autodock.scripps.edu/ ([[wu-2026-food-enzymes]] Table 3, p. 7) |
| Source wording | "First, the initial conformation of the food enzyme-substrate complex is established by molecular docking, and the key interaction modes are analyzed" ([[wu-2026-food-enzymes]] §3, p. 6). "Beyond correlation, DL-assisted molecular docking tools like AlphaFold2 offer predictions of nutrient-receptor binding affinities, supporting the rational design of novel food formulations" ([[xiao-2025-ml-omics]] §2.2, p. 4) |
| Classification rationale | `Physics-based/Molecular Simulation` for [[wu-2026-food-enzymes]], which groups docking with MD and folding free energy as "Structure-based computational approaches" (§3, p. 6) and names conventional docking programs; `Deep Learning` only because [[xiao-2025-ml-omics]] calls the tools "DL-assisted" and names AlphaFold2 (§2.2, p. 4), a framing that is in tension with the first source (see Agreements & Contradictions) (ingest inference). `experimentally validated` rests on the measured variants in [[wu-2026-food-enzymes]] |
| Sources reviewed | [[wu-2026-food-enzymes]], [[xiao-2025-ml-omics]] |

## Key Details

### In [[wu-2026-food-enzymes]] (§2.2, p. 4; §3, p. 6; Table 3, p. 7; §3.2, p. 8; Fig. 5, p. 8; §3.2.1–§3.2.2, p. 9)

- **Place in the workflow:** "Structure-based computational approaches, including molecular docking,
  molecular dynamics simulations, and protein folding free energy prediction, have been widely applied to
  design enzymes with improved thermal stability and catalytic efficiency in the food industry" (§3,
  p. 6). Docking comes first; then [[molecular-dynamics]] "is used to evaluate the dynamic stability of the
  complex", then free-energy calculations, and [[qm-mm]] for complex catalytic bottlenecks (§3, p. 6).
- **Active-site engineering tools:** "Common docking tools such as AutoDock …, Schrödinger Glide …, and
  SwissDock … can simulate the binding modes between the substrate and the enzyme's active site, and
  evaluate the changes in binding energy after mutations"; MM/PBSA and Prime MM/GBSA then assess binding
  stability, and SiteMap and CASTp identify pocket residues (§3.2, p. 8). See [[active-site-engineering]].
  The text cites Glide to Goodsell et al. 1996, the reference used for AutoDock, while Table 3 cites Glide
  to Friesner et al. 2004 (§3.2, p. 8; Table 3, p. 7) (ingest observation).

  > [!contradiction] Glide's citation
  > The text cites Glide to the AutoDock paper (Goodsell et al. 1996; §3.2, p. 8); Table 3 and the
  > reference list give Glide's own paper (Friesner et al. 2004; Table 3, p. 7; p. 16).
  > See [[contradictions#wu-glide-cited-to-autodock-paper]].
- **Table 3 docking rows (Table 3, p. 7):** Discovery Studio — "Glutaminase (Wang et al., 2021), Amidase
  (Yao et al., 2022)"; AutoDock — "Serine protease (Wang et al., 2023a), Asparaginase (Zhou et al.,
  2022)"; Glide — "Fructosyltransferase (Xia et al., 2022), Esterase (Roda et al., 2021)". See
  [[discovery-studio]], [[glutaminase]], [[amidase]], [[protease]], [[asparaginase]].

  > [!contradiction] Glutaminase or transglutaminase?
  > Table 3 lists the Wang et al. 2021 docking application as "Glutaminase" (Table 3, p. 7), but the text
  > says the same study docked "glutamine transaminase TGm1 from Streptomyces mobaraenesis" (§3.2.1, p. 9).
  > See [[contradictions#wu-wang-2021-glutaminase-versus-transglutaminase]].

- **Fig. 5a** groups "Molecular docking" with "Binding energy calculation" and "Pocket analysis" and
  names MOE, SYBYL-X and Vina in addition to the tools in the text (Fig. 5a, p. 8; image).
- **Worked examples:**
  - "Hu et al. … integrated ASR with molecular docking to develop a thermostable xylanase, TmxN3"
    (§2.2, p. 4); see [[ancestral-sequence-reconstruction]], [[xylanase]].
  - Wang et al. "used Discovery Studio to perform virtual docking and mutation screening of glutamine
    transaminase TGm1 … focusing on residues within 15 Å of the catalytic residue Cys64"; E28T raised
    activity by 23.7% (§3.2.1, p. 9); see [[transglutaminase]].
  - Ni et al. "used homology modeling and molecular docking to analyze formate dehydrogenase and pinpoint
    residues influencing substrate binding"; P68G gave "an 11% increase in enzymatic activity" (§3.2.2,
    p. 9); see [[formate-dehydrogenase]].
- **Limits:** "While virtual screening enables rapid molecular docking assessment, QM/MM models can further
  elevate the prediction accuracy of enzyme-substrate binding affinity to the sub-atomic level. Static
  crystal structures obtained from the Protein Data Bank often fail to resolve the fine hydrogen bonding
  networks at the binding interface" (§3.2.1, p. 9).

### In [[xiao-2025-ml-omics]] (§2.2, p. 4)

- One sentence, in the nutriomics section: "Beyond correlation, DL-assisted molecular docking tools like
  AlphaFold2 offer predictions of nutrient-receptor binding affinities, supporting the rational design of
  novel food formulations. This is exemplified by nanoscale encapsulation strategies that enhance the
  bioaccessibility of hydrophobic vitamins" (§2.2, p. 4). See [[alphafold2]], [[deep-learning]].

  > [!tension] Is AlphaFold2 a docking tool?
  > [[xiao-2025-ml-omics]] calls AlphaFold2 a "DL-assisted molecular docking" tool that predicts binding
  > affinities (§2.2, p. 4); [[wu-2026-food-enzymes]] treats AlphaFold2 as a structure predictor (§3.3.1,
  > p. 9) and assigns complex formation to docking and affinity refinement to QM/MM (§3, p. 6; §3.2.1,
  > p. 9). See [[contradictions#alphafold2-docking-and-affinity-claim]].

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Vmax (xylanase TmxN3, ASR + docking) | 2.7 | -fold increase | not stated | in vitro | not stated | [[wu-2026-food-enzymes]] §2.2, p. 4 |
| Catalytic efficiency (xylanase TmxN3, ASR + docking) | 1.7 | -fold improvement | not stated | in vitro | not stated | [[wu-2026-food-enzymes]] §2.2, p. 4 |
| Enzyme activity of transglutaminase TGm1 E28T vs. wild type (Discovery Studio docking screen) | 23.7 | % increase | [[streptomyces-mobaraensis]] | in vitro | not stated | [[wu-2026-food-enzymes]] §3.2.1, p. 9 |
| Enzymatic activity of formate dehydrogenase P68G vs. wild type (homology modelling + docking) | 11 | % increase | not stated | in vitro | not stated | [[wu-2026-food-enzymes]] §3.2.2, p. 9 |

The three numbers come from different enzymes, substrates and reference states, so they are not
comparable with one another (§7.7; ingest observation).

## Agreements & Contradictions

Register entries that involve this page:
- [[contradictions#alphafold2-docking-and-affinity-claim]]: tension; status open
- [[contradictions#wu-wang-2021-glutaminase-versus-transglutaminase]]: contradiction (within one source);
  status open
- [[contradictions#wu-glide-cited-to-autodock-paper]]: contradiction (within one source) (minor); status open

## Relationships

- **used-in-process** [[rational-design]], [[active-site-engineering]], [[distal-site-engineering]]
- **uses** [[protein-data-bank]] structures as input ([[wu-2026-food-enzymes]] §3.2.1, p. 9)
- **used-by** [[discovery-studio]], [[rosetta]] (binding-energy tools in Fig. 5a, p. 8)
- **contrasts-with** [[qm-mm]] (sub-atomic accuracy beyond docking, §3.2.1, p. 9)
- **part-of** the structure-based pipeline with [[molecular-dynamics]] and folding free-energy prediction
  (§3, p. 6)
- **improves** [[catalytic-efficiency]] and substrate affinity in the cases above (§3.2.1–§3.2.2, p. 9)
- **validated-by** experimental activity assays of the designed variants ([[transglutaminase]],
  [[formate-dehydrogenase]], [[xylanase]])

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §2.2, p. 4; §3, p. 6; Table 3,
  p. 7; §3.2, p. 8; Fig. 5a, p. 8; §3.2.1, p. 9; §3.2.2, p. 9
- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §2.2, p. 4