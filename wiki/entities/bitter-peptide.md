---
title: "Bitter peptide"
type: entity
category: concept
aliases: ["bitter peptides"]
sources: [steuer-2026-bitter-peptides, xiao-2025-ml-omics]
created: 2026-10-20
updated: 2026-10-26
---

# Bitter peptide

**Definition:** A peptide, typically released by protein breakdown, that elicits bitter taste; such peptides
"exhibit enormous structural variability, ranging widely in length, hydrophobicity, and physicochemical
properties" ([[steuer-2026-bitter-peptides]] §Introduction, p. 1).

## Key Details

### In [[steuer-2026-bitter-peptides]]

- **Why they matter in food:** bitterness is "a key factor in consumer acceptance, particularly in complex
  foods such as fermented products and protein hydrolysates", and the problem is sharpened by the shift to
  plant-based proteins, whose processing "often yields bitter peptides, which can severely hinder market
  viability" (§Introduction, p. 1).
- **Mechanism:** their activity is attributed to a subset of bitter taste receptors, the [[tas2r]] family
  (§Introduction, p. 1).
- **The motif hypothesis:** because TAS2R binding pockets are relatively constrained, the paper
  hypothesises that "receptor binding must be governed by specific, low-molecular-weight core motifs as
  hotspots, even for larger peptides" — which is the rationale for studying tripeptides
  (§Results and discussion, p. 2).
- **Known space:** the [[bps-1000|BPS-1000]] database holds 570 bitter and 423 non-bitter peptides, said to be a small
  portion of the possible peptide space; it is skewed toward dipeptides (§Introduction, p. 1;
  §Results and discussion, pp. 2, 4).
- **Size:** the tripeptide WWW is "one of the most potent bitter agonists known in receptor assays", and it
  had the lowest threshold measured here, 4.13 µmol/L — the smallest of the thresholds printed in
  Table 2 (ingest observation), far below the other tested peptides, whose
  thresholds run from about 100 to about 1100 µmol/L (§Results and discussion, p. 2; Table 1, p. 2;
  Table 2, p. 4).
- **Hydrophobicity is not sufficient:** hydrophobicity "has been revealed to be a central property of
  bitter-tasting peptides and a measure to distinguish between bitter and non-bitter peptides", yet within
  the tripeptide library, predicted bitter and non-bitter peptides were not separated by [[logp]] and
  [[molecular-weight]] (§Results and discussion, p. 2; Fig. 1, p. 3).
- **Composition:** P, G and F are the most frequent residues in bitter peptides, in both the BPS-1000
  bitter set and the generated set (§Results and discussion, p. 4; Fig. 2D, p. 3).
- **Taste is rarely pure:** most tested peptides drew several taste descriptors from the panel, and four
  confirmed bitter peptides containing glutamic acid (EVF, FPE, LEQ, PEV) were also sour at higher
  concentrations (§Results and discussion, p. 5; Table 2, p. 4).
- **Novel sequences:** the study reports 15 peptides confirmed bitter that had not been tested before,
  including de novo generated ones (§Results and discussion, p. 4).

### In [[xiao-2025-ml-omics]]

- "A groundbreaking study led by Prof. Yan Jin's team created a bitter-peptide classification model,
  achieving an impressive 90.3% accuracy in independent tests. This work reveals the molecular basis of milk
  bitterness and offers valuable methodological insights for predicting flavor components in other food
  materials" (§5.3, p. 13). The cited study (reference 158) combines peptidomics with machine learning on
  milk-derived bitter peptides (reference title, p. 25); the review names neither the model nor its dataset
  ([[milk]], [[flavor-prediction]]).

> [!tension] Two classifiers, two accuracies
> [[xiao-2025-ml-omics]] reports 90.3 % accuracy "in independent tests" for a milk bitter-peptide classifier
> (§5.3, p. 13); [[steuer-2026-bitter-peptides]] reports 80 % for [[bitterpep-gcn]] on 31 peptides judged by
> a human panel (Fig. 3, p. 5). Different models, peptide sets (milk-derived vs. designed short peptides) and
> validation (an in silico test set vs. prospective sensory testing), so the numbers are not comparable.
> See [[contradictions#bitter-peptide-classifier-accuracy]].

## Quantitative Data

Per-peptide thresholds are tabulated on the source page
([[steuer-2026-bitter-peptides]] §Quantitative Results). The range-level figures:

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Lowest bitter threshold measured (WWW) | 4.13 | µmol/L | n/a (human sensory panel) | human sensory | pH 5.5; 22–25 °C; 12 panelists; duo-trio | [[steuer-2026-bitter-peptides]] Table 1, p. 2 |
| Highest bitter threshold measured (RQPF) | 1093 | µmol/L | n/a (human sensory panel) | human sensory | pH 5.5; 22–25 °C; 11 panelists; duo-trio | [[steuer-2026-bitter-peptides]] Table 2, p. 4 |
| Bitter peptides in BPS-1000 | 570 | peptides | n/a (database) | in silico | database contents as described | [[steuer-2026-bitter-peptides]] §Introduction, p. 1 |
| Non-bitter peptides in BPS-1000 | 423 | peptides | n/a (database) | in silico | database contents as described | [[steuer-2026-bitter-peptides]] §Introduction, p. 1 |
| Molecular weight range of the tripeptide library | 231 to 530 | Da | n/a (computational) | in silico | VGG lowest, WYY highest | [[steuer-2026-bitter-peptides]] §Results and discussion, p. 2 |
| Newly confirmed bitter peptides | 15 | peptides | n/a (human sensory panel) | human sensory | of 30 selected candidates | [[steuer-2026-bitter-peptides]] §Results and discussion, p. 4 |
| Accuracy of a milk bitter-peptide classifier | 90.3 | % | n/a (milk-derived peptides) | in silico | independent tests; model and dataset not named | [[xiao-2025-ml-omics]] §5.3, p. 13 |

## Agreements & Contradictions

Register entries that involve this page:
- [[contradictions#non-bitter-count-versus-stated-criterion]]: contradiction (within one source); status open
- [[contradictions#threshold-unit-mismatch-in-table-2]]: tension (within one source, uncertain); status open
- [[contradictions#bitter-peptide-classifier-accuracy]]: tension; status open

## Relationships

- **measured-by** [[taste-recognition-threshold]], [[sensory-panel]], [[duo-trio-test]]
- **produced-by** protein hydrolysis during food processing
- **regulated-by** n/a — no regulatory status is discussed in this source
- **is-a** taste-active compound class, acting on [[tas2r]] receptors
- **measured-by** [[logp]] and [[molecular-weight]] as descriptors of its chemical space
- **produced-by** [[milk]] protein breakdown (milk bitterness; [[xiao-2025-ml-omics]] §5.3, p. 13)
- **part-of** [[flavor-prediction]]

## Sources

- [[steuer-2026-bitter-peptides]] (`de novo bitter peptides.pdf`): §Introduction, p. 1; §Results and
  discussion, pp. 2, 4, 5; Table 1, p. 2; Table 2, p. 4; Figs. 1–2, p. 3
- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §5.3, p. 13; reference 158, p. 25
