---
title: "Protease"
type: entity
category: enzyme
aliases: []
sources: [wu-2026-food-enzymes, lu-2026-microbial-proteins]
engineering_approach: [Rational design, Natural/unengineered]
created: 2026-10-16
updated: 2026-10-26
---

# Protease

**Definition:** A protein-degrading enzyme; the review's example is a structure-guided multi-point variant for
high-acid fruit pulp and juice ([[wu-2026-food-enzymes]] Table 1, p. 2).

## Profile

| Field | Value |
|---|---|
| EC number | not stated |
| Source organism | not stated in [[wu-2026-food-enzymes]] (Table 1, p. 2). [[lu-2026-microbial-proteins]] names bovine [[chymosin]] as the protease of cheese-making, a bacterial protease expressed in [[escherichia-coli]], and an *Aspergillus oryzae* neutral protease expressed in [[komagataella-phaffii]] (§2.5.1, p. 11; reference list, p. 27) |
| Mutations | M84, a "Structure-guided multi-point variant" whose substitutions are not listed ([[wu-2026-food-enzymes]] Table 1, p. 2). None in [[lu-2026-microbial-proteins]], where the protein is wild-type and the engineering is of the signal peptide and the host (§2.5.1, p. 11) |
| Screening or selection method | virtual mutagenesis on an [[alphafold2]] model ([[wu-2026-food-enzymes]] Table 1, p. 2); signal-peptide engineering, with no library or screen described, in [[lu-2026-microbial-proteins]] (§2.5.1, p. 11) |
| Library size | not stated |
| Rounds | not stated |
| Measured improvements | thermal denaturation limit 85 → 92 °C by thermal shift assay ([[wu-2026-food-enzymes]] Table 1, p. 2). In [[lu-2026-microbial-proteins]], extracellular activity from 61.6 ± 9.6 to 5200 ± 230 U/mL with the extracellular fraction rising from 10% to 91.5% in [[escherichia-coli]], and 12,870 mg/L (about 49,370 U/mL) in [[komagataella-phaffii]] (§2.5.1, p. 11; see Quantitative Data) |
| Approach combination | structure prediction then virtual mutagenesis, as one computational pipeline ([[wu-2026-food-enzymes]] Table 1, p. 2). In [[lu-2026-microbial-proteins]] the two cases are process engineering rather than protein engineering: signal-peptide engineering to move product out of the cell, and high-cell-density fermentation to raise the yield (§2.5.1, p. 11) |
| Source wording | "M84(Structure-guided multi-point variant)"; "AlphaFold2 and virtual mutagenesis" ([[wu-2026-food-enzymes]] Table 1, p. 2); "Proteases represent one of the most widely used enzymes, with applications spanning food processing, detergents, and biotechnology" ([[lu-2026-microbial-proteins]] §2.5.1, p. 11) |
| Classification rationale | `Rational design` for the structure-guided M84 variant ([[wu-2026-food-enzymes]] Table 1, p. 2). `Natural/unengineered` is added for [[lu-2026-microbial-proteins]], whose two protease cases alter the expression system and not the enzyme (ingest inference) |

## Key Details

### In [[wu-2026-food-enzymes]] (Table 1, p. 2)

- The matrix is demanding on three counts at once — low pH, high viscosity and endogenous inhibitors — and
  the review reports that the variant kept high degradation efficiency there without giving a number
  (Table 1, p. 2; ingest observation).
- A separate case: [[rosettafold]] provided the structural framework for a wine-making protease, identifying
  a sandwich fold critical for thermal stability under harsh operating conditions (§3.3.1, p. 9).
- Serine protease appears as a [[molecular-docking|docking]] application for AutoDock, and protease as an MD application for Amber
  (Table 3, p. 7).

### In [[lu-2026-microbial-proteins]] (§2.5.1, p. 11; §4.5.2.2, p. 22; Table 1, p. 7; Table 2, p. 21)

- Proteases head the review's processing and enabling class: "one of the most widely used enzymes,
  with applications spanning food processing, detergents, and biotechnology" (§2.5.1, p. 11).
- **Two production cases.** In [[escherichia-coli]], "signal peptide engineering increased
  extracellular protease activity from 61.6 ± 9.6 U/mL to 5200 ± 230 U/mL, raising the extracellular
  activity percentage from 10% to 91.5%". In [[komagataella-phaffii]], "the yield of the proteases
  reached 12,870 mg/L, and the enzyme activity was approximately 49,370 U/mL" — the highest mg/L (ingest observation, from Table 1)
  figure for any enzyme in the review. See [[signal-peptide]].
- **Bovine [[chymosin]]** is treated here as a protease sub-case: expressed in *P. pastoris* under
  constitutive glycolytic promoters as methanol-free alternatives to PAOX1 (§2.5.1, p. 11).
- **Regulatory:** "several PF-derived proteases have obtained regulatory approval for food use, as
  evidenced by their GRAS notifications (e.g., GRAS Notice (GRN) No. 1061)" (§2.5.1, p. 11); Table 2
  lists "Protease approved" for the United States (p. 21). See [[gras]].
- The table's reference cell for this row omits the study the text cites for the 12,870 mg/L value
  (ingest observation; [[extracted/lu-2026-microbial-proteins/gaps.md|gaps]] item 4).

## Variants

| Variant | Mutations or genotype | Parent | Approach | Measured change | Conditions & scale | Source |
|---|---|---|---|---|---|---|
| M84 | multi-point, substitutions not listed | wild-type protease (not further identified) | Rational design ([[alphafold2]] + virtual mutagenesis) | thermal denaturation limit 85 → 92 °C | thermal shift assay; in vitro. Fruit pulp and juice trials: scale not stated | [[wu-2026-food-enzymes]] Table 1, p. 2 |

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Extracellular activity after signal-peptide engineering | 5200 ± 230 | U/mL | [[escherichia-coli]] | not stated | from 61.6 ± 9.6 U/mL; extracellular fraction 10% → 91.5%; unit not defined | [[lu-2026-microbial-proteins]] §2.5.1, p. 11; Table 1, p. 7 |
| Yield in a yeast host | 12,870 | mg/L | [[komagataella-phaffii]] | not stated | activity about 49,370 U/mL | [[lu-2026-microbial-proteins]] §2.5.1, p. 11; Table 1, p. 7 |
| Thermal denaturation limit of M84 | 85 → 92 | °C | not stated | in vitro | thermal shift assay | [[wu-2026-food-enzymes]] Table 1, p. 2 |

## Relationships

- **uses** [[alphafold2]] (structure for virtual mutagenesis)
- **is-a** example of [[rational-design]]
- **used-in-process** [[food-matrix-effects]] (high-acid fruit pulp and juice)
- **measured-by** [[melting-temperature]] (thermal shift assay)

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): Table 1, p. 2; §3.3.1, p. 9;
  Table 3, p. 7
- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §2.5.1, p. 11; §4.5.2.2, p. 22;
  Table 1, p. 7; Table 2, p. 21
