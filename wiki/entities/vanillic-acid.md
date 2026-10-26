---
title: "Vanillic acid"
type: entity
category: compound-metabolite
aliases: ["VA"]
sources: [li-2024-phenolic-acids]
created: 2026-10-25
updated: 2026-10-25
---

# Vanillic acid

**Definition:** A hydroxybenzoic-family [[phenolic-acid]] carrying a hydroxyl at R3 and a methoxy at R4,
"developed as an additive, flavor ingredient, and preservative in the food industry", as a drug and as a
chemical intermediate ([[li-2024-phenolic-acids]] §4.4, pp. 6-7; Table 1, p. 2).

## Key Details

### In [[li-2024-phenolic-acids]] (§4.4, pp. 6-7)

- **Food role:** besides its own use as a flavour ingredient and preservative, "VA is a precursor for the
  biosynthesis of [[vanillin]], a major flavoring agent used worldwide, with a … global market demand of
  approximately 20,000 tons annually".
- **Also a polymer monomer:** "owing to its excellent thermal stability and degradability compared with
  commercial poly(ethylene terephthalate)".
- **From ferulic acid:** deleting the vanillate-O-demethylase genes vanAB in [[pseudomonas-putida]]
  KT2440 stopped the degradation step, and the strain "produced VA with yields more than 95 and 87%
  those of standard FA and corn bran derived FA, respectively" — [[ferulic-acid]] being "a lignin-derived
  compound … [and] inexpensive natural feedstock". Table 2 lists only the 95 % figure
  ([[extracted/li-2024-phenolic-acids/gaps.md|gaps]] item 5).
- **De novo:** a codon-optimized O-methyltransferase in [[escherichia-coli]] gave 0.42 g/L, after
  "enhancement of metabolic flux, improved regeneration of the [[s-adenosylmethionine]] cofactor, and
  supplementation with methionine as a methyl donor".
- **Verdict:** "the inefficient catalytic activity of OMT and limited supply of S-adenosylmethionine
  limit product synthesis … its yield has not reached levels relevant for industrialization."

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Yield from standard ferulic acid; from corn-bran ferulic acid | more than 95; 87 | % | [[pseudomonas-putida]] KT2440 ΔvanAB | not stated | batch; no titer printed | [[li-2024-phenolic-acids]] §4.4, pp. 6-7; Table 2, p. 3 |
| Titer, de novo | 0.42 | g/L | [[escherichia-coli]] | not stated | codon-optimized OMT; SAM regeneration; methionine fed | [[li-2024-phenolic-acids]] §4.4, pp. 6-7; Table 2, p. 3 |
| Global vanillin market demand (context for VA) | approximately 20,000 | tons/year | n/a (market figure) | not stated | as stated | [[li-2024-phenolic-acids]] §4.4, pp. 6-7 |

## Relationships

- **produced-by** [[ferulic-acid]] (via vanillin and vanillin dehydrogenase) and from
  [[protocatechuic-acid]] by O-methyltransferase
- **produced-by** [[pseudomonas-putida]], [[escherichia-coli]]
- **substrate-of** vanillate-O-demethylase (VanAB), which degrades it to protocatechuic acid — the step
  deleted to accumulate it
- **uses** [[s-adenosylmethionine]] as methyl donor in the de novo route
- **is-a** [[phenolic-acid]] of the hydroxybenzoic acid family

## Sources

- [[li-2024-phenolic-acids]] (`08 metabolic engineering phenolic acids.pdf`): §4.4, pp. 6-7; Table 1, p. 2;
  Table 2, p. 3; Fig. 1, p. 4
