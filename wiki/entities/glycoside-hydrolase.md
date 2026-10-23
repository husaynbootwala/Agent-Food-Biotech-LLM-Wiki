---
title: "Glycoside hydrolase"
type: entity
category: enzyme
aliases: ["GH"]
sources: [wu-2026-food-enzymes]
engineering_approach: [ML-guided engineering]
created: 2026-10-16
updated: 2026-10-16
---

# Glycoside hydrolase

**Definition:** A family of sugar-bond-hydrolysing enzymes; the review's example of a convolutional neural
network, [[deepgh]], that classifies them and whose interpretability then guides mutant design
([[wu-2026-food-enzymes]] §2.3.2, p. 6; Table 2, p. 5).

## Profile

| Field | Value |
|---|---|
| EC number | not stated |
| Source organism | not stated (Table 2, p. 5) |
| Mutations | not stated; the review says mutants with improved catalytic performance were designed, without listing residues (Table 2, p. 5) |
| Screening or selection method | classification by [[deepgh]], then identification of key sequence motifs with Grad-CAM to guide rational mutant design (§2.3.2, p. 6) |
| Library size | not stated |
| Rounds | not stated |
| Measured improvements | "significantly enhanced kcat/Km"; no values given (§2.3.2, p. 6) |
| Approach combination | two stages in one pipeline: a CNN classifies and, through interpretability, points to motifs critical for catalytic efficiency, which then guide design (§2.3.2, p. 6) |
| Source wording | "DeepGH identifies key sequence motifs critical for catalytic efficiency, thereby guiding the rational design of mutants with significantly enhanced kcat/Km" (§2.3.2, p. 6) |
| Classification rationale | `ML-guided engineering`: a learned model selects the positions, and the design follows from its attributions (ingest inference) |

## Key Details

### In [[wu-2026-food-enzymes]] (§2.3.2, p. 6; Table 2, p. 5)

- The case is the review's bridge from classification to design: a model trained to label enzymes becomes a
  design tool once its attributions are read (§2.3.2, p. 6).
- It is also where the review marks the limit of CNNs: they capture local motifs well but miss global,
  long-range dependencies, which is the stated reason for moving to transformer-based
  [[protein-language-model|PLMs]] (§2.3.2, p. 6).
- The improvement is reported only as "significantly enhanced kcat/Km", with no number
  (ingest observation).
- [[beta-glucosidase]] belongs to this family, though the review does not make the connection
  (background, not from sources).

## Relationships

- **used-by** [[deepgh]] (classification and motif attribution)
- **is-a** example of [[rational-design]] guided by machine learning
- **measured-by** [[catalytic-efficiency]] (kcat/Km)

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §2.3.2, p. 6; Table 2, p. 5
