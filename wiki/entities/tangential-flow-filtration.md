---
title: "Tangential flow filtration"
type: entity
category: process
aliases: ["TFF", "vibro membrane filtration", "hollow fiber filtration"]
sources: [lu-2026-microbial-proteins]
approach: [Empirical/trial-and-error]
created: 2026-10-23
updated: 2026-10-23
---

# Tangential flow filtration

**Definition:** "A standard industry technique for protein separation from cellular debris"
([[lu-2026-microbial-proteins]] §3.5, p. 17), used at the clarification step of
[[downstream-processing]].

## Profile

| Field | Value |
|---|---|
| Steps or unit operations | clarification of a crude lysate: feed flows tangentially across a membrane while permeate passes through, separating recombinant protein from cells and debris. Three modalities are compared — hollow fiber (HF), flat-sheet cassette, and vibro membrane filtration (VMF) ([[lu-2026-microbial-proteins]] §3.5, p. 17) |
| Key parameters | the review names only protein loading, cell density and lysate protein load as the variables the comparison held or varied; no transmembrane pressure, crossflow rate, membrane cut-off or temperature is given (§3.5, p. 17) |
| Scale | not stated. The cited comparison is of "recombinant protein clarification" from *E. coli* culture and lysate, with no vessel or batch size given (§3.5, p. 17) |
| Approach combination | an empirical head-to-head comparison of three modalities at equivalent loading, with recovery as the outcome; no model-based or designed-experiment optimization is described (§3.5, p. 17) |
| Source wording | "VMF achieved uniformly higher target protein recovery than HF at equivalent loading, while HF and VMF performed comparably in cell density and lysate protein load. Both VMF and HF were identified as easily optimized and operated TFF modalities for efficient clarification of recombinant proteins from complex crude bacterial matrices" ([[lu-2026-microbial-proteins]] §3.5, p. 17) |
| Classification rationale | `Empirical/trial-and-error`: the evidence offered is a direct comparison of alternatives under matched loading, not an optimization under a model or a design of experiments (ingest inference) |

## Key Details

### Why it matters in this review ([[lu-2026-microbial-proteins]] §3.5, p. 17)

Downstream processing is "a major cost driver in AP production", and the trade-off the review draws is
exactly where TFF sits: "chromatography achieves high purity but sacrifices yield and requires costly
resins, while membrane-based techniques like TFF offer higher throughput with moderate purity". Its
recommended architecture follows from that — "adopting membrane-based technologies for initial
clarification, and reserving chromatography for final polishing can reduce downstream complexity and
achieve cost-competitive biomanufacturing".

### The modality comparison

The one comparative result the review reports for TFF: vibro membrane filtration recovered uniformly
more target protein than hollow fiber at equivalent loading, with the two comparable on cell density
and lysate protein load; both were judged "easily optimized and operated". No recovery percentages are
given for either modality (ingest observation), so the comparison is directional only.

### Where it sits in the workflow

The review's purification workflow is "pretreatment (cell disruption, solid–liquid separation), crude
isolation (precipitation, dialysis, ultrafiltration), and fine purification via chromatography (ion
exchange, affinity, size exclusion, hydrophobic interaction…)" (§3.5, p. 17). TFF belongs to the first
two stages; see [[ultrafiltration]], [[isoelectric-precipitation]],
[[ion-exchange-chromatography]].

## Quantitative Data

The review gives no number for TFF: the modality comparison is reported qualitatively ("uniformly
higher target protein recovery", "performed comparably"), with no recovery, flux or purity value
(ingest observation; [[lu-2026-microbial-proteins]] §3.5, p. 17).

## Relationships

- **part-of** [[downstream-processing]]
- **contrasts-with** [[ion-exchange-chromatography]] (purity at the cost of yield and resin), and
  complements it as the clarification step before polishing
- **is-a** membrane process, with [[ultrafiltration]]
- **used-in-process** [[precision-fermentation]]
- **used-by** [[escherichia-coli]] processes (the cited comparison clarified *E. coli* lysate)

## Sources

- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §3.5, p. 17
