---
title: "Maltogenic amylase"
type: entity
category: enzyme
aliases: ["maltogenic α-amylase"]
sources: [wu-2026-food-enzymes, lu-2026-microbial-proteins]
engineering_approach: [ML-guided engineering]
created: 2026-10-16
updated: 2026-10-26
---

# Maltogenic amylase

**Definition:** A starch-acting enzyme engineered with a protein language model and used as an anti-staling
agent in a wheat flour rheological system ([[wu-2026-food-enzymes]] Table 1, p. 2).

## Profile

| Field | Value |
|---|---|
| EC number | not stated |
| Source organism | not stated for the engineered variant ([[wu-2026-food-enzymes]] Table 1, p. 2); the GRAS-notified maltogenic amylase is from *Geobacillus stearothermophilus* expressed in *Escherichia coli* ([[lu-2026-microbial-proteins]] GRN No. 1097, reference list, p. 25) |
| Mutations | V296F/K418I (Table 1, p. 2) |
| Screening or selection method | guided by the language model [[pro-prime]]; wet-lab screening not described (Table 1, p. 2) |
| Library size | not stated |
| Rounds | not stated |
| Measured improvements | in the food matrix the variant delayed staling at a lower dose than the wild type, reducing crumb hardness and improving elasticity, which is why [[wu-2026-food-enzymes]] uses the case as evidence that designed enzymes keep their performance outside purified buffer (§1, p. 2; Table 1, p. 2). In buffer: 2.16-fold specific activity; optimal temperature 60 → 65 °C; > 60% residual activity after 30 min at 55–80 °C; effective at 45 ppm vs. 60 ppm wild type (Table 1, p. 2) |
| Approach combination | single approach: the variant is attributed to the language model [[pro-prime]], with no second method named (Table 1, p. 2) |
| Source wording | "Language model Pro-PRIME" (Table 1, p. 2) |
| Classification rationale | `ML-guided engineering`: a language model proposed the variant, and the review places the case under AI-guided molecular modification rather than de novo design (ingest inference) |
| Sources reviewed | [[wu-2026-food-enzymes]], [[lu-2026-microbial-proteins]] |

## Key Details

### In [[wu-2026-food-enzymes]] (Table 1, p. 2)

- The review uses this case as evidence that computationally designed enzymes keep their performance in real
  food systems, not only in purified buffer (§1, p. 2; Table 1, p. 2).
- In the complex matrix the variant delayed staling at a lower dose than the wild type, reducing crumb
  hardness and improving elasticity (Table 1, p. 2).
- The reported gain in optimal temperature (5 °C) matters because dough and baking processes run hot; see
  [[food-matrix-effects]] (Table 1, p. 2).

### In [[lu-2026-microbial-proteins]]: the approved maltogenic enzyme (§2.5.2, p. 11; reference list, p. 25)

- This review does not engineer the enzyme; it records that the class is approved. Among the amylase
  GRAS notices it cites is GRN No. 1097, "Maltogenic Alpha-Amylase Enzyme Preparation Produced by
  *Escherichia coli* Expressing a Gene Encoding a Maltogenic Alpha-Amylase From *Geobacillus
  stearothermophilus*" (reference list, p. 25), given in the body as evidence that "the regulatory
  pathway for these enzymes is well-established" (§2.5.2, p. 11).
- The source organism and the production host are therefore both named here, which
  [[wu-2026-food-enzymes]] leaves unstated for its own variant (ingest observation). See
  [[alpha-amylase]], [[escherichia-coli]], [[gras]].

## Variants

| Variant | Mutations or genotype | Parent | Approach | Measured change | Conditions & scale | Source |
|---|---|---|---|---|---|---|
| V296F/K418I | V296F, K418I | wild-type maltogenic amylase (not further identified) | ML-guided engineering ([[pro-prime]]) | specific activity 2.16-fold; Topt 60 → 65 °C; > 60% residual activity | purified laboratory conditions, 30 min at 55–80 °C; in vitro | [[wu-2026-food-enzymes]] Table 1, p. 2 |

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Specific activity vs. wild type | 2.16 | -fold vs. wild type | not stated | in vitro | purified laboratory conditions; not stated | [[wu-2026-food-enzymes]] Table 1, p. 2 |
| Optimal temperature | 60 → 65 | °C | not stated | in vitro | purified laboratory conditions | [[wu-2026-food-enzymes]] Table 1, p. 2 |
| Residual activity | > 60 | % | not stated | in vitro | 30 min at 55–80 °C | [[wu-2026-food-enzymes]] Table 1, p. 2 |
| Anti-staling dose vs. wild type | 45 vs. 60 | ppm | not stated | not stated | wheat flour rheological system | [[wu-2026-food-enzymes]] Table 1, p. 2 |

## Relationships

- **engineered-by** [[pro-prime]]
- **used-in-process** [[food-matrix-effects]] (wheat flour rheological system)
- **improves** [[optimal-temperature|optimal temperature]] and specific activity — see [[catalytic-efficiency]]
- **contrasts-with** [[xylanase]] (the other baking-related case in Table 1)

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): Table 1, p. 2; §1, p. 2
- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §2.5.2, p. 11; reference list, p. 25
