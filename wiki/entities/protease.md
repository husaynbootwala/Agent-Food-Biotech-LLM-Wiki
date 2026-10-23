---
title: "Protease"
type: entity
category: enzyme
aliases: []
sources: [wu-2026-food-enzymes]
engineering_approach: [Rational design]
created: 2026-10-16
updated: 2026-10-23
---

# Protease

**Definition:** A protein-degrading enzyme; the review's example is a structure-guided multi-point variant for
high-acid fruit pulp and juice ([[wu-2026-food-enzymes]] Table 1, p. 2).

## Profile

| Field | Value |
|---|---|
| EC number | not stated |
| Source organism | not stated (Table 1, p. 2) |
| Mutations | M84, described only as a "Structure-guided multi-point variant"; the individual substitutions are not listed (Table 1, p. 2) |
| Screening or selection method | virtual mutagenesis on an [[alphafold2]] model; wet-lab screening not described (Table 1, p. 2) |
| Library size | not stated |
| Rounds | not stated |
| Measured improvements | thermal denaturation limit 85 → 92 °C by thermal shift assay; degradation efficiency maintained during thermal processing in the matrix (Table 1, p. 2) |
| Approach combination | structure prediction followed by virtual mutagenesis, as one computational pipeline (Table 1, p. 2) |
| Source wording | "M84(Structure-guided multi-point variant)"; "AlphaFold2 and virtual mutagenesis" (Table 1, p. 2) |
| Classification rationale | `Rational design`: the variant is explicitly structure-guided, with no screening of a library and no learned model in the loop (ingest inference) |

## Key Details

### In [[wu-2026-food-enzymes]] (Table 1, p. 2)

- The matrix is demanding on three counts at once — low pH, high viscosity and endogenous inhibitors — and
  the review reports that the variant kept high degradation efficiency there without giving a number
  (Table 1, p. 2; ingest observation).
- A separate case: [[rosettafold]] provided the structural framework for a wine-making protease, identifying
  a sandwich fold critical for thermal stability under harsh operating conditions (§3.3.1, p. 9).
- Serine protease appears as a [[molecular-docking|docking]] application for AutoDock, and protease as an MD application for Amber
  (Table 3, p. 7).

## Variants

| Variant | Mutations or genotype | Parent | Approach | Measured change | Conditions & scale | Source |
|---|---|---|---|---|---|---|
| M84 | multi-point, substitutions not listed | wild-type protease (not further identified) | Rational design ([[alphafold2]] + virtual mutagenesis) | thermal denaturation limit 85 → 92 °C | thermal shift assay; in vitro. Fruit pulp and juice trials: scale not stated | [[wu-2026-food-enzymes]] Table 1, p. 2 |

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Thermal denaturation limit of M84 | 85 → 92 | °C | not stated | in vitro | thermal shift assay | [[wu-2026-food-enzymes]] Table 1, p. 2 |

## Relationships

- **uses** [[alphafold2]] (structure for virtual mutagenesis)
- **is-a** example of [[rational-design]]
- **used-in-process** [[food-matrix-effects]] (high-acid fruit pulp and juice)
- **measured-by** [[melting-temperature]] (thermal shift assay)

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): Table 1, p. 2; §3.3.1, p. 9;
  Table 3, p. 7
