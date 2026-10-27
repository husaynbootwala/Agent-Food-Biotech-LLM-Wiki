---
title: "Phenolic acid"
type: entity
category: concept
aliases: ["phenolic acids"]
sources: [li-2024-phenolic-acids]
created: 2026-10-25
updated: 2026-10-26
---

# Phenolic acid

**Definition:** "a large group of natural compounds, contain aromatic rings with a carboxyl group and one
or more hydroxyl groups attached"; as "secondary metabolites of plants and fungi, [they] have been
developed as food additives, pharmaceutical components, cosmeceutical ingredients, and flavoring
products" ([[li-2024-phenolic-acids]] §1, p. 1).

## Key Details

### The three families ([[li-2024-phenolic-acids]] §2, p. 1; Table 1, p. 2)

Classified "according to the types of carboxyl groups", differing in "the positions and numbers of
methoxy and hydroxy groups" on a shared skeleton:

| Family | Members with a page |
|---|---|
| Hydroxybenzoic acid | [[4-hydroxybenzoic-acid]], [[protocatechuic-acid]], [[3-hydroxybenzoic-acid]], [[gallic-acid]], [[salicylic-acid]], [[vanillic-acid]], [[gentisate]] |
| Hydroxycinnamic acid | [[cinnamic-acid]], [[p-coumaric-acid]], [[caffeic-acid]], [[ferulic-acid]] |
| Hydroxyphenylacetic acid | [[phenylacetic-acid]], [[4-hydroxyphenylacetic-acid]], [[3-4-dihydroxyphenylacetic-acid]] |

### Why make them microbially

- The incumbent routes are plant extraction, which "occupy[s] large areas of valuable land resources and
  ha[s] long growth cycles" with low yields, and chemical synthesis, with "toxic organic solvents",
  "harsh reaction conditions (high pressure and temperature)", petroleum dependence and "concerns
  regarding safety for human consumption" (§1, p. 1).
- Microbial production is argued for on "a short production cycle, low organic solvent consumption,
  simple separation and purification, low environmental pollution, ease [of] scaling up production, low
  cost, and reducing the occupation of land resources" (§1, p. 1). The phrase is printed as "ease in of
  scaling up production" ([[extracted/li-2024-phenolic-acids/gaps.md|gaps]] item 2).
- Market framing: ferulic acid demand is expected to exceed 750 tons by 2025, and the salicylic acid
  market grows at 8.6 % a year (§1, p. 1; §4.5, p. 7).

### What limits microbial production

- **Cytotoxicity.** "Phenolic acids are cytotoxic to the growth of the producing strains, which
  significantly limits large-scale production" (§7, p. 10). The named counter-measures are
  solvent-tolerant hosts, efflux transporters, conversion to glucoside derivatives,
  [[dynamic-regulation]], resting-cell biocatalysis and two-phase cultivation (§8, p. 11).
- **Precursor balance** in the [[shikimate-pathway]] and the [[pentose-phosphate-pathway]] (§3,
  pp. 2–5).
- **Cofactor supply**, chiefly [[s-adenosylmethionine]] for the methylated members (§5.4, p. 8).
- **Unknown pathways.** "numerous phenolic acids and derivatives still cannot be biosynthesized by
  engineered microbes" (§8, pp. 10–11).

### Food relevance as the review states it

Every subsection opens with the acid's uses, which include food additives, flavouring, preservatives and
antioxidants (§4–§6, pp. 5–9); [[ferulic-acid]] is singled out as "the only precursor for
nature-identical 'safe' [[vanillin]] production that meets European Union and United States regulatory
requirements" (§5.4, p. 8). No sensory, stability or food-matrix measurement appears anywhere in the
review; its evidence is fermentation titres (ingest observation).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Phenolic acids given their own subsection | 14 | count | n/a | not stated | three families | [[li-2024-phenolic-acids]] §2, p. 1; Table 1, p. 2 |
| Engineered production results tabulated | 29 | count | various hosts | not stated | Table 2 rows | [[li-2024-phenolic-acids]] Table 2, p. 3 |
| Highest titer in the review | 82.7 | g/L | [[corynebacterium-glutamicum]] PCA3 | not stated | [[protocatechuic-acid]]; growth-arrested cells | [[li-2024-phenolic-acids]] §4.2, p. 6 |

## Relationships

- **produced-by** [[shikimate-pathway]] (all three families start there)
- **produced-by** [[escherichia-coli]], [[pseudomonas-putida]], [[corynebacterium-glutamicum]],
  [[saccharomyces-cerevisiae]] as engineered hosts
- **uses** [[metabolic-engineering]], [[dynamic-regulation]]
- **substrate-of** — [[p-coumaric-acid]] and [[ferulic-acid]] are themselves feedstocks for other
  members, from [[lignin]]
- **contrasts-with** [[bitter-peptide]] (the wiki's other class of small food-relevant molecules, reached
  by design rather than by pathway engineering)

## Sources

- [[li-2024-phenolic-acids]] (`08 metabolic engineering phenolic acids.pdf`): §1, p. 1; §2, p. 1;
  §3, pp. 2–5; §4–§6, pp. 5–9; §7, p. 10; §8, pp. 10–11; Table 1, p. 2; Table 2, p. 3
