---
title: "α-Galactosidase"
type: entity
category: enzyme
aliases: []
sources: [wu-2026-food-enzymes]
engineering_approach: [Rational design]
created: 2026-10-16
updated: 2026-10-23
---

# α-Galactosidase

**Definition:** An enzyme that degrades soybean oligosaccharides in food processing; the review's example of
combining an AlphaFold structure with molecular dynamics to screen stabilising mutants
([[wu-2026-food-enzymes]] §3.3.1, p. 9).

## Profile

| Field | Value |
|---|---|
| EC number | not stated |
| Source organism | not stated (§3.3.1, p. 9) |
| Mutations | three mutants screened out: E429I, N380L and T64P (§3.3.1, p. 9) |
| Screening or selection method | high-precision structure from [[alphafold2]], then [[molecular-dynamics]] simulation to select stable mutants (§3.3.1, p. 9) |
| Library size | not stated |
| Rounds | not stated |
| Measured improvements | "significantly enhance the enzyme's efficiency and heat resistance in degrading soybean oligosaccharides"; no values given (§3.3.1, p. 9) |
| Approach combination | predicted structure as the starting point, MD as the filter, then experimental confirmation; the review presents this as the standard remedy for static prediction missing conformational flexibility (§3.3.1, p. 9) |
| Source wording | "obtained the high-precision structure of α-galactosidase using AlphaFold. Combined with molecular dynamics simulation, three stable mutants E429I, N380L and T64P were screened out" (§3.3.1, p. 9) |
| Classification rationale | `Rational design`: specific substitutions chosen from structure and simulation, with no library screen or learned predictor (ingest inference) |

## Key Details

### In [[wu-2026-food-enzymes]] (§3.3.1, p. 9)

- The review uses this case to make a methodological point: static prediction models often miss cryptic
  binding pockets and the conformational flexibility needed for substrate entry, so predicted structures work
  best as starting points for MD rather than as final answers (§3.3.1, p. 9).
- The food application is specific — degrading soybean oligosaccharides, which cause flatulence in soy
  products — but the review states only the degradation role (§3.3.1, p. 9).
- No numbers are given for the improvement, unlike most other enzyme cases in the review
  (ingest observation).

## Variants

| Variant | Mutations or genotype | Parent | Approach | Measured change | Conditions & scale | Source |
|---|---|---|---|---|---|---|
| E429I | E429I | wild-type α-galactosidase | Rational design (AlphaFold + MD) | efficiency and heat resistance enhanced (not quantified) | not stated | [[wu-2026-food-enzymes]] §3.3.1, p. 9 |
| N380L | N380L | wild-type α-galactosidase | Rational design (AlphaFold + MD) | efficiency and heat resistance enhanced (not quantified) | not stated | [[wu-2026-food-enzymes]] §3.3.1, p. 9 |
| T64P | T64P | wild-type α-galactosidase | Rational design (AlphaFold + MD) | efficiency and heat resistance enhanced (not quantified) | not stated | [[wu-2026-food-enzymes]] §3.3.1, p. 9 |

## Relationships

- **uses** [[alphafold2]]
- **validated-by** [[molecular-dynamics]]
- **substrate-of** soybean oligosaccharides — see [[food-matrix-effects]]
- **is-a** example of [[rational-design]]

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §3.3.1, p. 9
