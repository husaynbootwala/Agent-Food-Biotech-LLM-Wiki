---
title: "Pectin lyase"
type: entity
category: enzyme
aliases: []
sources: [wu-2026-food-enzymes]
engineering_approach: [Rational design]
created: 2026-10-16
updated: 2026-10-26
---

# Pectin lyase

**Definition:** A pectin-degrading enzyme redesigned for acid tolerance and used to clarify orange and apple
juice ([[wu-2026-food-enzymes]] Table 1, p. 2).

The wiki also has a page for [[pectinase]], recorded from another source that names only "pectinase"
without saying which pectin-acting activity it means, so the two pages are kept apart and no
relationship between them is asserted here (ingest observation).

## Profile

| Field | Value |
|---|---|
| EC number | not stated |
| Source organism | not stated (Table 1, p. 2) |
| Mutations | S514D/S538E (Table 1, p. 2) |
| Screening or selection method | computational: structure prediction with [[alphafold2]], design with [[rosetta]], dynamics with GROMACS; wet-lab screening not described (Table 1, p. 2) |
| Library size | not stated |
| Rounds | not stated |
| Measured improvements | optimal pH shifted to 4.0; > 90% activity retained after 2 h at pH 3.0–5.0; orange juice transmittance 8.39-fold and yield 3.73-fold; 99.2% transmittance in apple juice (Table 1, p. 2) |
| Approach combination | structure prediction → energy-based design → MD validation, run as one computational pipeline ([[alphafold2]], [[rosetta]], GROMACS); no ML-guided or evolutionary step is named (Table 1, p. 2) |
| Source wording | "AlphaFold2, Rosetta and GROMACS" (Table 1, p. 2) |
| Classification rationale | `Rational design`: a structure-guided, two-point substitution designed with physics-based tools; the review files such work under structure-based rational design (§3, p. 6) (ingest inference) |

## Key Details

### In [[wu-2026-food-enzymes]] (Table 1, p. 2)

- Acid tolerance is the point of the design: fruit juices are acidic, and the variant's optimum moves to
  pH 4.0 while keeping over 90% activity across pH 3.0–5.0 (Table 1, p. 2).
- The matrix results are the largest relative gains reported anywhere in the review's Table 1 (8.39-fold
  transmittance, 3.73-fold yield), though the table gives no juice processing conditions
  (ingest observation).
- The case is cited as evidence for performance surviving transfer to a real matrix (§1, p. 2).

## Variants

| Variant | Mutations or genotype | Parent | Approach | Measured change | Conditions & scale | Source |
|---|---|---|---|---|---|---|
| S514D/S538E | S514D, S538E | wild-type pectin lyase (not further identified) | Rational design ([[alphafold2]], [[rosetta]], GROMACS) | optimal pH → 4.0; > 90% activity retained; juice transmittance and yield increased | 2 h in pH 3.0–5.0 purified buffer (in vitro); orange/apple juice (scale not stated) | [[wu-2026-food-enzymes]] Table 1, p. 2 |

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Optimal pH after design | 4.0 | pH | not stated | in vitro | purified buffer | [[wu-2026-food-enzymes]] Table 1, p. 2 |
| Residual activity | > 90 | % | not stated | in vitro | 2-h incubation, pH 3.0–5.0 purified buffer | [[wu-2026-food-enzymes]] Table 1, p. 2 |
| Orange juice transmittance | 8.39 | -fold | not stated | not stated | orange juice; not stated | [[wu-2026-food-enzymes]] Table 1, p. 2 |
| Orange juice yield | 3.73 | -fold | not stated | not stated | orange juice; not stated | [[wu-2026-food-enzymes]] Table 1, p. 2 |
| Apple juice transmittance | 99.2 | % | not stated | not stated | apple juice; not stated | [[wu-2026-food-enzymes]] Table 1, p. 2 |

## Relationships

- **uses** [[alphafold2]] (structure prediction for the design)
- **uses** [[rosetta]] (energy-based design)
- **validated-by** [[molecular-dynamics]] (GROMACS)
- **used-in-process** [[food-matrix-effects]] (orange and apple juice clarification)
- **is-a** example of [[rational-design]]

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): Table 1, p. 2; §1, p. 2; §3, p. 6
