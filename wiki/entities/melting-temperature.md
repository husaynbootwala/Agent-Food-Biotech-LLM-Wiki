---
title: "Melting temperature"
type: entity
category: metric
aliases: ["Tm"]
sources: [wu-2026-food-enzymes]
created: 2026-10-16
updated: 2026-10-23
---

# Melting temperature

**Definition:** The temperature at which an enzyme unfolds, reported in the review as Tm, as a thermal
denaturation limit, or as T50^10 ([[wu-2026-food-enzymes]] §3.1.1, p. 7; §2.2, p. 4; Table 1, p. 2).

## Key Details

### In [[wu-2026-food-enzymes]]

- Three different measures are used for thermal stability without being reconciled: Tm
  ([[mannanase]] +2 °C, [[pullulanase]] +3.8 °C), thermal denaturation limit by thermal shift assay
  ([[protease]] M84, 85 → 92 °C) and T50^10 ([[deoxynivalenol-degrading-enzyme]] Anc216_M5, +16.3 °C)
  (§3.1.1, p. 7; §2.2, p. 4; Table 1, p. 2; ingest observation).
- T50^10 is printed with a superscript and subscript that text extraction garbles; it was read visually at
  300 dpi and is recorded in the extraction's equations file (ingest observation).
- The review does not define T50^10; by convention it is the temperature at which 10 min of incubation
  leaves 50% residual activity (background, not from sources).
- Because the three measures differ in method and in what they measure, the values are not comparable across
  enzymes (ingest observation).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Tm gain, mannanase mut5 | 2 | °C increase | [[aspergillus-niger]] CBS513.8 | in vitro | not stated | [[wu-2026-food-enzymes]] §3.1.1, p. 7 |
| Tm gain, pullulanase G692M | 3.8 | °C increase | not stated | in vitro | not stated | [[wu-2026-food-enzymes]] §3.1.1, p. 7 |
| Thermal denaturation limit, protease M84 | 85 → 92 | °C | not stated | in vitro | thermal shift assay | [[wu-2026-food-enzymes]] Table 1, p. 2 |
| T50^10 gain, Anc216_M5 | 16.3 | °C increase | not stated | in vitro | not stated | [[wu-2026-food-enzymes]] §2.2, p. 4 |

> [!tension] Three different thermostability measures
> [[wu-2026-food-enzymes]] reports Tm, a thermal denaturation limit and T50^10 without relating them,
> and does not define T50^10 (§2.2, p. 4; §3.1.1, p. 7; Table 1, p. 2).
> See [[contradictions#t50-superscript-definition-unstated]].


## Agreements & Contradictions

Register entries that involve this page:
- [[contradictions#t50-superscript-definition-unstated]]: tension (minor, uncertain); status open

## Relationships

- **measured-by** thermal shift assay (protease M84) and unstated methods elsewhere
- **improves** through [[distal-site-engineering]], [[disulfide-bond-engineering]] and
  [[ancestral-sequence-reconstruction]]
- **contrasts-with** [[half-life]] (equilibrium unfolding versus kinetic inactivation)
- **part-of** [[stability-activity-tradeoff]]

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §2.2, p. 4; §3.1.1, p. 7;
  Table 1, p. 2
