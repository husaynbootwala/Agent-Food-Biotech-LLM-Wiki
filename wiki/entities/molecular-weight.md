---
title: "Molecular weight"
type: entity
category: metric
aliases: ["MW", "molecular mass"]
sources: [steuer-2026-bitter-peptides]
created: 2026-10-20
updated: 2026-10-26
---

# Molecular weight

**Definition:** The mass of a molecule, used here as the size axis of peptide chemical space and computed
with "the RDKit Python library, specifically employing the rd.chem module.descriptors module"
([[steuer-2026-bitter-peptides]] §Methods, p. 5).

## Key Details

### In [[steuer-2026-bitter-peptides]]

- Paired with [[logp]] to define the chemical space in which both libraries are projected
  (§Results and discussion, p. 2; Figs. 1–2, p. 3).
- **Range of the tripeptide library:** 231 Da for VGG to 530 Da for WYY, the extremes of the
  library's own masses (ingest observation); all
  tripeptides "cluster within a similar MW range" at the low-mass edge of the [[bps-1000|BPS-1000]] cloud
  (§Results and discussion, p. 2; Fig. 1A, p. 3).
- **In the de novo library:** predicted non-bitter peptides "tend to have lower LogP values and higher MW"
  than predicted bitter ones (§Results and discussion, p. 4; Fig. 2B, p. 3).
- The BPS-1000 database spans a far wider range, to several thousand Da, but no exact maximum is stated and
  the figures carry no labelled values, so none is recorded (Fig. 1A, p. 3; image).
- Molecular weight also connects the two threshold units in Table 2, since mg/L and µmol/L differ by the
  peptide's molar mass; that relation is what exposes the inconsistent rows
  ([[contradictions#threshold-unit-mismatch-in-table-2]]).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Lowest tripeptide molecular weight (VGG) | 231 | Da | n/a (computational) | in silico | RDKit descriptor over the tripeptide library | [[steuer-2026-bitter-peptides]] §Results and discussion, p. 2 |
| Highest tripeptide molecular weight (WYY) | 530 | Da | n/a (computational) | in silico | RDKit descriptor over the tripeptide library | [[steuer-2026-bitter-peptides]] §Results and discussion, p. 2 |

## Agreements & Contradictions

Register entries that involve this page:
- [[contradictions#threshold-unit-mismatch-in-table-2]]: tension (within one source, uncertain); status open

## Relationships

- **measures** size of [[bitter-peptide]]s
- **contrasts-with** [[logp]], the hydrophobicity axis of the same chemical space
- **used-in-process** projection of generated libraries onto the known chemical space

## Sources

- [[steuer-2026-bitter-peptides]] (`de novo bitter peptides.pdf`): §Results and discussion, pp. 2, 4;
  §Methods, p. 5; Figs. 1–2, p. 3; Table 2, p. 4
