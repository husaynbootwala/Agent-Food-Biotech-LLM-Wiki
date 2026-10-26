---
title: "Ferulic acid"
type: entity
category: compound-metabolite
aliases: ["FA"]
sources: [li-2024-phenolic-acids]
created: 2026-10-25
updated: 2026-10-25
---

# Ferulic acid

**Definition:** A hydroxycinnamic-family [[phenolic-acid]] with a hydroxyl at R3 and a methoxy at R4,
"a common constituent in traditional Chinese medicinal herbs and cereal bran" whose "remarkable
antioxidant activity" has made it "a promising antioxidant with wide applications in the cosmetics
industry" ([[li-2024-phenolic-acids]] §5.4, p. 8; Table 1, p. 2).

## Key Details

### The regulatory hook for vanillin ([[li-2024-phenolic-acids]] §5.4, p. 8)

"FA was identified as the only precursor for nature-identical 'safe' [[vanillin]] production that meets
European Union and United States regulatory requirements." This is the review's sharpest food claim: the
choice of precursor, not the process, decides whether the resulting flavour compound may be sold as
natural (ingest inference from the sentence and its context).

### Supply and route

- Commercial ferulic acid is extracted from cereal bran, which "cannot meet the increasing market
  demand"; the global market was expected to exceed 750 tons by 2025 (§1, p. 1).
- **Route:** [[caffeic-acid]] →(caffeic acid O-methyltransferase, COMT) ferulic acid, "which consumes one
  molecule of [[s-adenosylmethionine]] (SAM) as a methyl donor" (§5.4, p. 8).
- **SAM is the bottleneck:** "The efficiency of most biological methylation reactions in microbial cells
  is limited by the low cellular SAM concentration. Increasing the applicability of intracellular SAM is
  considered the critical rate-limiting step for improving the titer of FA." A heterologous
  betaine−homocysteine methyltransferase gave 12.6-fold titer and 15.9-fold productivity increases;
  activating the SAM cycle through luxS and mtn, with byproducts cut and cofactor regeneration improved,
  reached 5.1 g/L (§5.4, p. 8).
- **As a feedstock:** with [[p-coumaric-acid]], it is one of the two lignin-derived substrates used for
  [[protocatechuic-acid]] (12.7 g/L from the mixture), [[gallic-acid]] (97.9 % yield) and
  [[vanillic-acid]] (more than 95 % yield) (§4.2–4.4, pp. 6–7).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Titer | 5.1 | g/L | [[escherichia-coli]] | not stated | fed-batch, glucose; SAM cycle activated via luxS and mtn | [[li-2024-phenolic-acids]] §5.4, p. 8; Table 2, p. 3 |
| Titer, de novo | 0.21 | g/L | not stated | not stated | tal-sam5-comt cassette; methionine kinase overexpressed | [[li-2024-phenolic-acids]] §5.4, p. 8 |
| Titer; productivity increase from a methyl-supply system | 12.6; 15.9 | -fold | [[escherichia-coli]] | not stated | betaine−homocysteine methyltransferase expressed; baseline not described | [[li-2024-phenolic-acids]] §5.4, p. 8 |
| Global market, expected by 2025 | exceed 750 | tons | n/a (market figure) | not stated | as stated | [[li-2024-phenolic-acids]] §1, p. 1 |

## Relationships

- **produced-by** [[caffeic-acid]] through caffeic acid O-methyltransferase
- **produced-by** [[escherichia-coli]]
- **uses** [[s-adenosylmethionine]] as methyl donor
- **substrate-of** the routes to [[vanillin]], [[vanillic-acid]], [[protocatechuic-acid]] and
  [[gallic-acid]]
- **part-of** [[lignin]]-derived feedstock streams
- **is-a** [[phenolic-acid]] of the hydroxycinnamic acid family

## Sources

- [[li-2024-phenolic-acids]] (`08 metabolic engineering phenolic acids.pdf`): §1, p. 1; §4.2, p. 6;
  §4.3, p. 6; §4.4, pp. 6-7; §5.4, p. 8; Table 1, p. 2; Table 2, p. 3; Fig. 1, p. 4; Fig. 2, p. 5
