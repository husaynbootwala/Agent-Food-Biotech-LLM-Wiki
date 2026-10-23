---
title: "Mannanase"
type: entity
category: enzyme
aliases: []
sources: [wu-2026-food-enzymes]
engineering_approach: [Semi-rational design]
created: 2026-10-16
updated: 2026-10-23
---

# Mannanase

**Definition:** A mannan-degrading enzyme from *Aspergillus niger* CBS513.8, stabilised by virtual saturation
mutagenesis that optimised hydrogen bonding ([[wu-2026-food-enzymes]] §3.1.1, p. 7).

## Profile

| Field | Value |
|---|---|
| EC number | not stated |
| Source organism | [[aspergillus-niger]] CBS513.8 (§3.1.1, p. 7) |
| Mutations | mut5: E15C/S65P/A84P/A195P/T298P (five substitutions) (§3.1.1, p. 7) |
| Screening or selection method | virtual saturation mutagenesis in [[discovery-studio]], scored by ΔΔG calculation of hydrogen-bonding interactions (§3.1.1, p. 7) |
| Library size | not stated; saturation mutagenesis was virtual, so no physical library is reported (§3.1.1, p. 7) |
| Rounds | not stated |
| Measured improvements | 70% increase in thermal stability at 70 °C; melting temperature +2 °C; half-life 7.8-fold (§3.1.1, p. 7) |
| Approach combination | single computational workflow: exhaustive in-silico substitution followed by energy scoring, then characterisation of the selected combination (§3.1.1, p. 7) |
| Source wording | "employed Discovery Studio to conduct virtual saturation mutagenesis on mannanase from *Aspergillus niger* CBS513.8" (§3.1.1, p. 7) |
| Classification rationale | `Semi-rational design`: saturation mutagenesis is exhaustive rather than hypothesis-driven, but it was run in silico and filtered by an explicit energy criterion instead of experimental screening (ingest inference) |

## Key Details

### In [[wu-2026-food-enzymes]] (§3.1.1, p. 7)

- The case supports the review's general claim that enhancing non-covalent interactions — hydrophobic
  contacts, hydrogen bonds, salt bridges and aromatic ring interactions — is central to thermostability
  (§3.1.1, p. 7; Fig. 4, p. 7).
- Four of the five substitutions introduce proline, consistent with rigidifying the backbone, though the
  review does not comment on this pattern (ingest observation).
- Mannanase also appears as an MD application for Amber (Table 3, p. 7).

## Variants

| Variant | Mutations or genotype | Parent | Approach | Measured change | Conditions & scale | Source |
|---|---|---|---|---|---|---|
| mut5 | E15C/S65P/A84P/A195P/T298P | wild-type mannanase from [[aspergillus-niger]] CBS513.8 | Semi-rational: virtual saturation mutagenesis + ΔΔG scoring | thermal stability +70%; Tm +2 °C; half-life 7.8-fold | 70 °C; in vitro | [[wu-2026-food-enzymes]] §3.1.1, p. 7 |

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Thermal stability of mut5 | 70 | % increase | [[aspergillus-niger]] CBS513.8 | in vitro | 70 °C; not stated | [[wu-2026-food-enzymes]] §3.1.1, p. 7 |
| Melting temperature (Tm) of mut5 | 2 | °C increase | [[aspergillus-niger]] CBS513.8 | in vitro | not stated | [[wu-2026-food-enzymes]] §3.1.1, p. 7 |
| Half-life of mut5 | 7.8 | -fold increase | [[aspergillus-niger]] CBS513.8 | in vitro | not stated | [[wu-2026-food-enzymes]] §3.1.1, p. 7 |

## Relationships

- **expressed-in** n/a (not stated); **produced-by** [[aspergillus-niger]] (source organism)
- **uses** [[discovery-studio]] (virtual saturation mutagenesis)
- **is-a** example of [[distal-site-engineering]]
- **measured-by** [[melting-temperature]], [[half-life]]

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §3.1.1, p. 7; Table 3, p. 7
