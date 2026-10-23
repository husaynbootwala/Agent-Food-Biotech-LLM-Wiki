---
title: "Phytase"
type: entity
category: enzyme
aliases: ["LpPH"]
sources: [wu-2026-food-enzymes]
engineering_approach: [Rational design]
created: 2026-10-16
updated: 2026-10-16
---

# Phytase

**Definition:** An enzyme that improves bread texture during dough fermentation but suffers from poor thermal
stability and low catalytic activity; the review's example adds predicted disulfide bonds to the *Lactobacillus
plantarum* gene LpPH ([[wu-2026-food-enzymes]] §3.1.2, p. 8).

## Profile

| Field | Value |
|---|---|
| EC number | not stated |
| Source organism | gene LpPH cloned from [[lactobacillus-plantarum]] (§3.1.2, p. 8) |
| Mutations | not stated; the review reports only that disulfide bond positions were simulated and predicted, without listing residues (§3.1.2, p. 8) |
| Screening or selection method | DbDv2.0 used to simulate and predict disulfide bond positions (§3.1.2, p. 8) |
| Library size | not stated |
| Rounds | not stated |
| Measured improvements | "significantly improved structural stability"; optimal reaction temperature increased by 15 °C (§3.1.2, p. 8) |
| Approach combination | single approach: computational disulfide prediction followed by characterisation (§3.1.2, p. 8) |
| Source wording | "utilized DbDv2.0 to simulate and predict disulfide bond positions in the phytase gene LpPH cloned from *Lactobacillus plantarum*" (§3.1.2, p. 8) |
| Classification rationale | `Rational design`: a targeted structural modification from an explicit structural hypothesis (ingest inference) |

## Key Details

### In [[wu-2026-food-enzymes]] (§3.1.2, p. 8)

- The stated food role is improving bread texture during dough fermentation, which is why its thermal
  weakness matters (§3.1.2, p. 8).
- The 15 °C shift in optimal reaction temperature is the largest temperature-optimum change the review
  reports for any enzyme (ingest observation).
- The review gives no residue positions, no Tm and no half-life for this case, so the improvement cannot be
  compared with the other disulfide cases on equal terms (ingest observation).

## Variants

| Variant | Mutations or genotype | Parent | Approach | Measured change | Conditions & scale | Source |
|---|---|---|---|---|---|---|
| not named | added disulfide bond(s), positions not stated | phytase LpPH from [[lactobacillus-plantarum]] | Rational design (DbDv2.0 prediction) | optimal reaction temperature +15 °C; structural stability improved | not stated; in vitro | [[wu-2026-food-enzymes]] §3.1.2, p. 8 |

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Optimal reaction temperature | 15 | °C increase | [[lactobacillus-plantarum]] (gene source) | in vitro | not stated | [[wu-2026-food-enzymes]] §3.1.2, p. 8 |

## Relationships

- **produced-by** [[lactobacillus-plantarum]] (gene source)
- **is-a** example of [[disulfide-bond-engineering]]
- **used-in-process** [[food-matrix-effects]] (dough fermentation, bread texture)
- **measured-by** [[optimal-temperature]]

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §3.1.2, p. 8
