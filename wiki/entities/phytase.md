---
title: "Phytase"
type: entity
category: enzyme
aliases: ["LpPH"]
sources: [wu-2026-food-enzymes, ullah-2026-enzyme-engineering]
engineering_approach: [Rational design, Semi-rational design]
created: 2026-10-16
updated: 2026-10-26
---

# Phytase

**Definition:** An enzyme that improves bread texture during dough fermentation but suffers from poor thermal
stability and low catalytic activity; the review's example adds predicted disulfide bonds to the *Lactobacillus
plantarum* gene LpPH ([[wu-2026-food-enzymes]] §3.1.2, p. 8).

## Profile

| Field | Value |
|---|---|
| EC number | not stated by either source |
| Source organism | gene LpPH cloned from [[lactobacillus-plantarum]] ([[wu-2026-food-enzymes]] §3.1.2, p. 8); not stated in [[ullah-2026-enzyme-engineering]] (§2.3, p. 5) |
| Mutations | not stated; the review reports only that disulfide bond positions were simulated and predicted, without listing residues (§3.1.2, p. 8) |
| Screening or selection method | DbDv2.0 used to simulate and predict disulfide bond positions ([[wu-2026-food-enzymes]] §3.1.2, p. 8); [[ullah-2026-enzyme-engineering]] names only the strategy class, semirational engineering, with no screen described (§2.3, p. 5) |
| Library size | not stated |
| Rounds | not stated |
| Measured improvements | "significantly improved structural stability"; optimal reaction temperature increased by 15 °C ([[wu-2026-food-enzymes]] §3.1.2, p. 8). [[ullah-2026-enzyme-engineering]] reports the objective — "improving phosphate liberation in the application of phytases in animal feed" — but no value (§2.3, p. 5) |
| Approach combination | [[wu-2026-food-enzymes]]: a single approach, computational disulfide prediction followed by characterisation (§3.1.2, p. 8). [[ullah-2026-enzyme-engineering]] places phytase engineering under [[semi-rational-design]], where structural or homology knowledge defines a focused library rather than individual substitutions (§2.3, p. 5) |
| Source wording | "utilized DbDv2.0 to simulate and predict disulfide bond positions in the phytase gene LpPH cloned from *Lactobacillus plantarum*" (§3.1.2, p. 8) |
| Classification rationale | `Rational design` for [[wu-2026-food-enzymes]]: a targeted structural modification from an explicit structural hypothesis (ingest inference). `Semi-rational design` is added for [[ullah-2026-enzyme-engineering]], which names phytases as an application of that strategy by name (§2.3, p. 5) |
| Sources reviewed | [[wu-2026-food-enzymes]], [[ullah-2026-enzyme-engineering]] |

## Key Details

### In [[wu-2026-food-enzymes]] (§3.1.2, p. 8)

- The stated food role is improving bread texture during dough fermentation, which is why its thermal
  weakness matters (§3.1.2, p. 8).
- The 15 °C shift in optimal reaction temperature is the largest temperature-optimum change the review
  reports for any enzyme (ingest observation).
- The review gives no residue positions, no Tm and no half-life for this case, so the improvement cannot be
  compared with the other disulfide cases on equal terms (ingest observation).

### In [[ullah-2026-enzyme-engineering]] (§2.3, p. 5)

- **A one-line case, but a feed one.** Semirational engineering "has been employed for improving
  phosphate liberation in the application of phytases in animal feed and for improving enantioselectivity
  in the synthesis of flavor esters using lipases" (§2.3, p. 5). See [[lipase]].
- No enzyme, organism, mutation, library or measured value is given for the phytase case — it is named as
  an application of the strategy, not described (ingest observation).
- The two sources therefore describe different work on the same enzyme class: a disulfide-engineered
  *L. plantarum* phytase with a 15 °C shift in optimum ([[wu-2026-food-enzymes]] §3.1.2, p. 8) against an
  unquantified feed application here. The numbers are not comparable, and only the first is a result
  (ingest observation).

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
- **used-in-process** animal feed, to liberate phosphate ([[ullah-2026-enzyme-engineering]] §2.3, p. 5)
- **is-a** worked application of [[semi-rational-design]] in that source

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §3.1.2, p. 8
- [[ullah-2026-enzyme-engineering]] (`10 AI driven biocatalyst design.pdf`): §2.3, p. 5
