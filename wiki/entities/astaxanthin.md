---
title: "Astaxanthin"
type: entity
category: compound-metabolite
aliases: []
sources: [chen-2020-terpenoid-flavor]
created: 2026-10-27
updated: 2026-10-27
---

# Astaxanthin

**Definition:** A C40 ketocarotenoid made from [[beta-carotene]] by the hydroxylase CrtZ and the
ketolase CrtW, with three results in the review and the only one of its 15 tabulated products
whose strategy is a process variable rather than a genetic one (scan of the strategy column of all 34
Table 2 rows; ingest observation) ([[chen-2020-terpenoid-flavor]] Fig. 2, p. 4; Table 2, p. 3).

## Key Details

### In [[chen-2020-terpenoid-flavor]]

- **Getting the two modifying enzymes to their substrate was the lever.** Because carotenoids sit in
  the membrane, "targeting the carotenoid modifying enzymes, such as CrtZ and CrtW, to the cellular
  membrane is an interesting idea to increase the substrate availability"; fusing the membrane-bound
  glycerol transporter GlpF to the N-terminus of CrtW and CrtZ (GlpF-CrtW-CrtZ) "improved the yield of
  astaxanthin by more than 2-fold" (§Translational…, p. 7). See [[enzyme-fusion]].
- **Decoupling growth from production is the third strategy.** The 235 mg/L yeast result is attributed
  to "temperature control to decouple growth and production" — the only Table 2 row whose strategy is a
  process variable rather than a genetic one, and the review prints no temperature with it (Table 2,
  p. 3; ingest observation).
- **Its two *E. coli* results came from different carbon sources and different strategies**: 320 mg/L
  from glucose by a [[multidimensional-heuristic-process]], and 432.82 mg/L from glycerol by "genome
  modification, enzyme engineering and improve plasmid stability" (Table 2, p. 3).
- **Figure 2 prints its name as "astaxathin" twice** ([[extracted/chen-2020-terpenoid-flavor/gaps.md|gaps]]
  item 4); the text and Table 2 spell it correctly.

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Titer, multidimensional heuristic process | 320 | mg/L | [[escherichia-coli]] | not stated | glucose; transcription and translation control | [[chen-2020-terpenoid-flavor]] Table 2, p. 3 |
| Titer, genome modification and plasmid stability | 432.82 | mg/L | [[escherichia-coli]] | not stated | glycerol; enzyme engineering | [[chen-2020-terpenoid-flavor]] Table 2, p. 3 |
| Titer, temperature-controlled decoupling | 235 | mg/L | [[saccharomyces-cerevisiae]] | not stated | glucose; no temperature printed | [[chen-2020-terpenoid-flavor]] Table 2, p. 3 |
| Yield improvement from the GlpF–CrtW–CrtZ fusion | more than 2 | -fold | not stated | not stated | glycerol transporter fused to the N-terminus of CrtW and CrtZ | [[chen-2020-terpenoid-flavor]] §Translational…, p. 7 |

## Relationships

- **produced-by** [[escherichia-coli]], [[saccharomyces-cerevisiae]]
- **engineered-from** [[beta-carotene]] (by CrtZ and CrtW)
- **is-a** carotenoid, from [[geranylgeranyl-pyrophosphate]]
- **part-of** [[terpenoid]]
- **used-by** [[enzyme-fusion]] (the GlpF-CrtW-CrtZ example)

## Sources

- [[chen-2020-terpenoid-flavor]] (`12 terpenoid flavor and fragrance.pdf`): §Translational and
  Post-Translational Control…, p. 7; Table 2, p. 3; Fig. 2, p. 4
