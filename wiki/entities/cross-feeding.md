---
title: "Cross-feeding"
type: entity
category: concept
aliases: ["metabolic cross-feeding", "cooperation potential"]
sources: [khan-2026-water-kefir]
created: 2026-10-27
updated: 2026-10-27
---

# Cross-feeding

**Definition:** The exchange of metabolites between members of a microbial community, where one
species supplies what another cannot make. In [[khan-2026-water-kefir]] it is the mechanism a designed
community is meant to exploit, and the quantity its models compute as "cooperation potential"
(§Insights from omics studies, p. 2; §Step 3, p. 9).

## Key Details

### In [[khan-2026-water-kefir]]

- **The evidence that it matters here is genomic.** Metagenomic analysis "suggested that most
  WK-associated species are auxotrophic for at least one essential amino acid, indicating a high
  potential for metabolic cross-feeding and symbiotic interactions" (§Insights from omics studies,
  p. 2) — the community is interdependent by construction, not by choice.
- **A worked instance between kingdoms**: metagenomics "revealed the evidence of metabolic
  cross-feeding between bacteria and yeast due to the bacterial dependence on yeast or
  substrate-derived amino acids and cofactors" (p. 2).
- **It is what the modelling is for.** Step 3 analyses the reconstructed models "to predict the
  metabolic behaviour of individual microbes and their potential interaction(s) in the community",
  aiming "to understand the individual and collective metabolic potential of species and gain
  insights into the complementarity of metabolic pathways within the community, which ultimately
  aids the SynCom design" (§Step 3, p. 9). [[smetana]] scores exactly these exchanges.
- **Dynamic FBA is the method that sees it over time**, "accounting for temporal changes in
  metabolite concentration as occur in batch systems, which allow understanding of microbial
  interactions such as cross-feeding, competition, and succession within the community under dynamic
  conditions" (§Step 3, p. 9).
- **It is also the review's reason for optimism about prediction**: "existing metagenomic datasets can
  be further utilised to predict specific cross-feeding and other symbiotic interactions, which can
  provide insights into key species identification" (§Insights from omics studies, p. 2).

## Quantitative Data

No quantitative value is reported for cross-feeding in [[khan-2026-water-kefir]]: the auxotrophy
finding, the bacteria–yeast dependence and the cooperation-potential step are all described without
numbers (ingest observation).

## Relationships

- **part-of** [[synthetic-microbial-community]] design
- **measured-by** [[smetana]], [[metage2metabo]], [[flux-balance-analysis]]
- **measured-by** [[metagenomics]]
- **used-in-process** [[water-kefir]] fermentation

## Sources

- [[khan-2026-water-kefir]] (`13 water kefir multi omics.pdf`): §Insights from omics studies, p. 2;
  §Step 3, p. 9; §Step 4, p. 9
