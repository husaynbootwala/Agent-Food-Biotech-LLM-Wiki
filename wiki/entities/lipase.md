---
title: "Lipase"
type: entity
category: enzyme
aliases: []
sources: [wu-2026-food-enzymes]
engineering_approach: [Rational design, Natural/unengineered]
created: 2026-10-16
updated: 2026-10-16
---

# Lipase

**Definition:** A fat-hydrolysing enzyme that appears in the review as a classification target for deep
learning, a disulfide-engineering success, and an MD and stability-prediction application
([[wu-2026-food-enzymes]] Table 2, p. 5; §3.1.2, p. 8; Table 3, p. 7).

## Profile

| Field | Value |
|---|---|
| EC number | EC 3 (hydrolase class), as the classification task of DeEPn (Table 2, p. 5) |
| Source organism | *Rhizopus oryzae* for the disulfide-engineering case (§3.1.2, p. 8); not stated elsewhere |
| Mutations | not stated; the review names no residues for any lipase case (§3.1.2, p. 8) |
| Screening or selection method | DeEPn, a deep neural network, classifies lipases into the hydrolase class for functional annotation (Table 2, p. 5) |
| Library size | not stated |
| Rounds | not stated |
| Measured improvements | not quantified: disulfide bond engineering is said to enhance activity and thermostability of *Rhizopus oryzae* lipase, with no values (§3.1.2, p. 8) |
| Approach combination | separate lines of work: annotation by deep learning (Table 2), disulfide engineering (§3.1.2), and use as a test case for MD (Gromacs) and folding free energy (FoldX) (Table 3) |
| Source wording | "Classifies lipases into hydrolase class (EC3) for functional annotation" (Table 2, p. 5); "enhance the activity and thermostability of enzymes such as *Rhizopus oryzae* lipase" (§3.1.2, p. 8) |
| Classification rationale | `Rational design` covers the disulfide work; `Natural/unengineered` covers the annotation and simulation cases, where the enzyme is studied as found (ingest inference) |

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

## Relationships

- **is-a** example of [[disulfide-bond-engineering]] (*Rhizopus oryzae* lipase)
- **used-by** [[molecular-dynamics]], [[foldx]] (as a test case)
- **part-of** the hydrolase class EC 3 (Table 2)

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §3.1.2, p. 8; §3.3, p. 9;
  Table 2, p. 5; Table 3, p. 7
