---
title: "Lipase"
type: entity
category: enzyme
aliases: []
sources: [wu-2026-food-enzymes, lu-2026-microbial-proteins]
engineering_approach: [Rational design, Natural/unengineered]
created: 2026-10-16
updated: 2026-10-23
---

# Lipase

**Definition:** A fat-hydrolysing enzyme that appears in the review as a classification target for deep
learning, a disulfide-engineering success, and an MD and stability-prediction application
([[wu-2026-food-enzymes]] Table 2, p. 5; §3.1.2, p. 8; Table 3, p. 7).

## Profile

| Field | Value |
|---|---|
| EC number | EC 3 (hydrolase class), as the classification task of DeEPn (Table 2, p. 5) |
| Source organism | *Rhizopus oryzae* for the disulfide-engineering case ([[wu-2026-food-enzymes]] §3.1.2, p. 8). [[lu-2026-microbial-proteins]] adds *Candida antarctica* lipase B (CalB) expressed in [[escherichia-coli]], *Yarrowia lipolytica* Lip2 expressed in [[komagataella-phaffii]], and an unnamed lipase in *Aspergillus* (§2.5.3, p. 12) |
| Mutations | not stated; the review names no residues for any lipase case (§3.1.2, p. 8) |
| Screening or selection method | DeEPn, a deep neural network, classifies lipases into the hydrolase class for functional annotation ([[wu-2026-food-enzymes]] Table 2, p. 5). In [[lu-2026-microbial-proteins]], comparison of promoter systems (PAOX1 vs PFLD1) and expression platforms including PichiaPink, rather than a library screen (§2.5.3, p. 12) |
| Library size | not stated |
| Rounds | not stated |
| Measured improvements | not quantified in [[wu-2026-food-enzymes]]: disulfide bond engineering is said to enhance activity and thermostability without values (§3.1.2, p. 8). [[lu-2026-microbial-proteins]] gives three production figures — 61 U/mg (CalB in *E. coli*), 38,500 U/mL with 2820 mg/L protein (Lip2 in *P. pastoris*) and 550 U/mL (*Aspergillus*) — none of them a protein-engineering gain (§2.5.3, p. 12; see Quantitative Data) |
| Approach combination | in [[wu-2026-food-enzymes]], separate lines: annotation by deep learning (Table 2), disulfide engineering (§3.1.2) and use as a test case for MD and FoldX (Table 3). In [[lu-2026-microbial-proteins]] the combinations are expression-side: a cspA promoter with a thioredoxin–CalB fusion plus chaperone coexpression; and codon-optimized syn-lip under PAOX1 with promoter and platform comparison, then bench-scale fermentation (§2.5.3, p. 12) |
| Source wording | "Classifies lipases into hydrolase class (EC3) for functional annotation"; "enhance the activity and thermostability of enzymes such as *Rhizopus oryzae* lipase" ([[wu-2026-food-enzymes]] Table 2, p. 5; §3.1.2, p. 8); "Lipases are key industrial biocatalysts widely used in food processing, particularly for lipid modification processes such as interesterification, transesterification, and structured lipid production" ([[lu-2026-microbial-proteins]] §2.5.3, p. 12) |
| Classification rationale | `Rational design` covers the disulfide work and `Natural/unengineered` the annotation and simulation cases in [[wu-2026-food-enzymes]]. [[lu-2026-microbial-proteins]] adds only unengineered enzymes produced in new hosts, which keeps `Natural/unengineered` (ingest inference) |

## Key Details

### In [[wu-2026-food-enzymes]]

- Lipases are the example the review uses for the "lid" dynamics that make 3D geometry decisive for enzyme
  function, alongside the tunnel architecture of cellobiohydrolases (§3.3, p. 9).
- DeEPn is one of two deep neural networks in Table 2; its task is annotation rather than design
  (Table 2, p. 5).
- *Rhizopus oryzae* lipase is listed with [[transglutaminase]] and carrageenase as enzymes improved by
  [[disulfide-bond-engineering]] (§3.1.2, p. 8).
- Lipase appears twice in Table 3: as a Gromacs MD application and as a FoldX folding-free-energy
  application (Table 3, p. 7).

### In [[lu-2026-microbial-proteins]] (§2.5.3, p. 12; §4.5.2.2, p. 22; Table 1, p. 7; Table 2, p. 21)

- The food role here is lipid modification: lipases are "key industrial biocatalysts widely used in
  food processing, particularly for lipid modification processes such as interesterification,
  transesterification, and structured lipid production" (§2.5.3, p. 12).
- **Three hosts, three strategies.** *Candida antarctica* lipase B, "an enzyme containing three
  disulfide bonds", was expressed in the cytoplasm of [[escherichia-coli]] Origami B under a cspA
  promoter for 61 U/mg, giving "a robust platform for high-throughput screening applications,
  including directed evolution experiments". *Yarrowia lipolytica* Lip2 reached 38,500 U/mL in
  [[komagataella-phaffii]] after codon optimization (syn-lip), promoter comparison (PAOX1 vs PFLD1)
  and 96-h methanol induction, with a wet cell weight of 262 g/L and 2820 mg/L protein. Filamentous
  *Aspergillus* hosts reached 550 U/mL "owing to their strong protein secretion capacity and
  well-established fermentation processes". See [[codon-optimization]], [[directed-evolution]].
- **Regulatory:** "several recombinant lipases have received food-use approval under FDA GRAS
  notifications (e.g., GRAS Notice (GRN) No. 1201 and GRAS Notice (GRN) No. 1196)" (§2.5.3, p. 12),
  and Table 2 lists "Lipase approved" for the United States (p. 21). See [[gras]].
- The three activity figures are in different units and from different assays, so they are not
  comparable (ingest observation;
  [[extracted/lu-2026-microbial-proteins/gaps.md|gaps]] item 8).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Specific activity of *Candida antarctica* lipase B | 61 | U/mg | [[escherichia-coli]] Origami B | microplate | cytoplasmic expression under a cspA promoter; thioredoxin fusion and chaperone coexpression | [[lu-2026-microbial-proteins]] §2.5.3, p. 12; Table 1, p. 7 |
| Activity of *Yarrowia lipolytica* Lip2 | 38,500 | U/mL | [[komagataella-phaffii]] | bench | bench-scale fermentation; codon-optimized syn-lip; PAOX1; 96-h methanol induction | [[lu-2026-microbial-proteins]] §2.5.3, p. 12; Table 1, p. 7 |
| Protein content at that activity | 2820 | mg/L | [[komagataella-phaffii]] | bench | wet cell weight 262 g/L | [[lu-2026-microbial-proteins]] §2.5.3, p. 12 |
| Activity in a filamentous fungal host | 550 | U/mL | *Aspergillus* (species not stated) | not stated | large-scale production | [[lu-2026-microbial-proteins]] §2.5.3, p. 12; Table 1, p. 7 |


## Relationships

- **is-a** example of [[disulfide-bond-engineering]] (*Rhizopus oryzae* lipase)
- **used-by** [[molecular-dynamics]], [[foldx]] (as a test case)
- **part-of** the hydrolase class EC 3 (Table 2)

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §3.1.2, p. 8; §3.3, p. 9;
  Table 2, p. 5; Table 3, p. 7
- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §2.5.3, p. 12; §4.5.2.2, p. 22;
  Table 1, p. 7; Table 2, p. 21
