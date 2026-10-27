---
title: "Melting temperature"
type: entity
category: metric
aliases: ["Tm"]
sources: [wu-2026-food-enzymes, shi-2026-ai-enzyme-engineering]
created: 2026-10-16
updated: 2026-10-26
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

### In [[shi-2026-ai-enzyme-engineering]] (§3.1.3, pp. 5–6; §3.5.1, pp. 8–9)

- **The review's headline comparison is stated in Tm:** "Unlike the incremental 2−5 °C Tm gains of
  traditional mutagenesis, AI-driven global redesign leverages multimodal data and graph neural networks
  (GNNs) to achieve 20−25 °C increases in a single cycle" (§3.5.1, pp. 8–9). No enzyme, baseline or
  measurement method is attached to either range (ingest observation).
- **[[ancestral-sequence-reconstruction]] on [[d-amino-acid-oxidase]]** gave "a variant with a
  significant increase in both half-life and Tm", without a value (§3.1.3, pp. 5–6).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Tm gain, mannanase mut5 | 2 | °C increase | [[aspergillus-niger]] CBS513.8 | in vitro | not stated | [[wu-2026-food-enzymes]] §3.1.1, p. 7 |
| Tm gain, pullulanase G692M | 3.8 | °C increase | not stated | in vitro | not stated | [[wu-2026-food-enzymes]] §3.1.1, p. 7 |
| Thermal denaturation limit, protease M84 | 85 → 92 | °C | not stated | in vitro | thermal shift assay | [[wu-2026-food-enzymes]] Table 1, p. 2 |
| T50^10 gain, Anc216_M5 | 16.3 | °C increase | not stated | in vitro | not stated | [[wu-2026-food-enzymes]] §2.2, p. 4 |
| Tm gain, traditional mutagenesis | 2−5 | °C | not stated | not stated | per cycle; enzymes not specified | [[shi-2026-ai-enzyme-engineering]] §3.5.1, pp. 8–9 |
| Tm gain, AI-driven global redesign | 20−25 | °C | not stated | not stated | single cycle; multimodal data and GNNs | [[shi-2026-ai-enzyme-engineering]] §3.5.1, pp. 8–9 |

> [!tension] Three different thermostability measures
> [[wu-2026-food-enzymes]] reports Tm, a thermal denaturation limit and T50^10 without relating them,
> and does not define T50^10 (§2.2, p. 4; §3.1.1, p. 7; Table 1, p. 2).
> See [[contradictions#t50-superscript-definition-unstated]].

> [!tension] The 20−25 °C claim against the Tm gains actually reported
> The two rows above come from [[shi-2026-ai-enzyme-engineering]] with no enzyme, baseline or assay
> attached, while every computation-assisted Tm gain [[wu-2026-food-enzymes]] reports is below that
> band and two fall inside the 2−5 °C range shi calls traditional mutagenesis: [[mannanase]] mut5
> +2 °C and [[lipase]] G692M +3.8 °C (§3.2.3, p. 7), with Anc216_M5's +16.3 °C measured as T50^10
> (§2.2, p. 4). Different enzymes, methods and measures, so not directly comparable (§7.7).
> See [[contradictions#ai-tm-gain-claim-versus-reported-values]].


## Agreements & Contradictions

Register entries that involve this page:
- [[contradictions#t50-superscript-definition-unstated]]: tension (minor, uncertain); status open
- [[contradictions#ai-tm-gain-claim-versus-reported-values]]: tension; status open

## Relationships

- **measured-by** thermal shift assay (protease M84) and unstated methods elsewhere
- **improves** through [[distal-site-engineering]], [[disulfide-bond-engineering]] and
  [[ancestral-sequence-reconstruction]]
- **contrasts-with** [[half-life]] (equilibrium unfolding versus kinetic inactivation)
- **part-of** [[stability-activity-tradeoff]]

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §2.2, p. 4; §3.1.1, p. 7;
  Table 1, p. 2
- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §3.1.3, pp. 5–6; §3.5.1, pp. 8–9
