---
title: "LogP"
type: entity
category: metric
aliases: ["SLogP", "octanol-water partition coefficient"]
sources: [steuer-2026-bitter-peptides]
created: 2026-10-20
updated: 2026-10-23
---

# LogP

**Definition:** The logarithm of the octanol–water partition coefficient, used as a measure of
hydrophobicity; computed here as "SLogP (octanol-water partition coefficient) … using the RDKit Python
library" ([[steuer-2026-bitter-peptides]] §Methods, p. 5).

## Key Details

### In [[steuer-2026-bitter-peptides]]

- One of the two axes of the "chemical space" the paper works in, the other being [[molecular-weight]]
  (§Results and discussion, p. 2; Fig. 1, p. 3).
- **Its established standing:** hydrophobicity "has been revealed to be a central property of
  bitter-tasting peptides and a measure to distinguish between bitter and non-bitter peptides"
  (§Results and discussion, p. 2).
- **But not within tripeptides:** all tripeptides span LogP from approximately −5 to 0, and "no significant
  differences are observed between predicted bitter and non-bitter peptides" on these descriptors
  (§Results and discussion, p. 2; Fig. 1B, p. 3). This is a limit on hydrophobicity as a standalone
  discriminator at short chain length, and part of the case for a learned model such as
  [[bitterpep-gcn]] (ingest inference).
- **Within the de novo library it does separate:** "the predicted bitter peptides cluster in an area of
  higher LogP values, while the predicted non-bitter peptides tend to have lower LogP values and higher
  MW" (§Results and discussion, p. 4; Fig. 2B, p. 3).
- Across the [[bps-1000|BPS-1000]] cloud, bitter peptides sit at higher LogP than non-bitter ones of comparable mass
  (Fig. 1A, p. 3; image).
- Values are computational only; no partition coefficient was measured experimentally (§Methods, p. 5).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| LogP range of the tripeptide library | approximately −5 to 0 | dimensionless | n/a (computational) | in silico | RDKit SLogP; stated as approximate | [[steuer-2026-bitter-peptides]] §Results and discussion, p. 2 |

No per-peptide LogP value is printed in the article, and the figures carry no labelled values, so none is
recorded (Figs. 1–2, p. 3).

## Relationships

- **measures** hydrophobicity of [[bitter-peptide]]s
- **contrasts-with** [[molecular-weight]], the second axis of the same chemical space
- **used-in-process** candidate selection, alongside predicted solubility (§Methods, pp. 5–6)

## Sources

- [[steuer-2026-bitter-peptides]] (`de novo bitter peptides.pdf`): §Results and discussion, pp. 2, 4;
  §Methods, p. 5; Figs. 1–2, p. 3
