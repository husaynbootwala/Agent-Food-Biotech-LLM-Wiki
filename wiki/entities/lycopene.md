---
title: "Lycopene"
type: entity
category: compound-metabolite
aliases: []
sources: [chen-2020-terpenoid-flavor]
created: 2026-10-27
updated: 2026-10-27
---

# Lycopene

**Definition:** A C40 carotenoid made from [[geranylgeranyl-pyrophosphate]] by CrtE, CrtB and CrtI, and
the product with the most Table 2 rows, five, each by a different strategy — tied with [[limonene]],
which also has five (count of Table 2 rows by product; ingest observation)
([[chen-2020-terpenoid-flavor]] Table 2, p. 3; Fig. 2, p. 4).

## Key Details

### In [[chen-2020-terpenoid-flavor]]

- **It is the standing example of carotenoid storage as the limit.** Carotenoids "are hydrophobic
  tetraterpenoids that are usually sequestered in the cell membrane", so the two strategies that raised
  lycopene most are about where it goes, not how fast it is made: [[lipid-engineering]], which created
  lipid droplets in yeast and improved specific yield from 56.2 to 73.5 mg/g dcw and gave "∼2.4 g/L
  lycopene in a 5-day fed-batch process", and [[membrane-engineering]] (§Genomic…, p. 8).
- **Enzyme screening across hosts was worth 22-fold.** Screening CrtE, CrtB and CrtI "from three hosts"
  identified more active variants and "improved lycopene production by 22-fold in *S. cerevisiae*";
  expanding the search to 9, 5 and 7 hosts respectively gave a new combination worth 118 mg/L in
  *E. coli* (§Translational…, p. 6).
- **Co-localizing the enzymes was worth 58%.** Peptide tags fused Idi and CrtE "in a 1:2
  stoichiometry, allowing efficient substrate transfer to CrtE" (§Translational…, p. 7). See
  [[enzyme-fusion]].
- **It is also the product made from a fed alcohol.** The artificial route converted 5 mM prenyl
  alcohol to ∼200 mg/L lycopene, "which is approximately 60% conversion rate" (§Pathway Design, p. 2).
- **Colour makes it screenable**, which is why the review says proof-of-concept high-throughput work is
  "limited to products such as colored carotenoids that can be easily screened" (§OUTLOOK, p. 8). See
  [[high-throughput-screening]].

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Titer, artificial pathway from fed prenyl alcohol | 200 | mg/L | [[escherichia-coli]] | not stated | LB media; 5 mM alcohol precursor; ∼60% conversion | [[chen-2020-terpenoid-flavor]] Table 2, p. 3; §Pathway Design, p. 2 |
| Titer, multidimensional heuristic process | 1500 | mg/L | [[escherichia-coli]] | not stated | glucose | [[chen-2020-terpenoid-flavor]] Table 2, p. 3 |
| Titer, lipid body engineering | 2.37 | g/L | [[saccharomyces-cerevisiae]] | not stated | glucose; text gives ∼2.4 g/L in a 5-day fed-batch | [[chen-2020-terpenoid-flavor]] Table 2, p. 3; §Genomic…, p. 8 |
| Titer, Idi and CrtE fused with peptide tags | 2.3 | g/L | [[saccharomyces-cerevisiae]] | not stated | glucose | [[chen-2020-terpenoid-flavor]] Table 2, p. 3 |
| Titer, transcriptional control plus enzyme screening | 3.28 | g/L | [[saccharomyces-cerevisiae]] | not stated | glucose; CrtE, CrtB, CrtI from various hosts | [[chen-2020-terpenoid-flavor]] Table 2, p. 3 |
| Titer, three-host enzyme combination | 118 | mg/L | not stated (the review names no host; Table 2's reference-70 row is *S. cerevisiae*) | not stated | batch; CrtE *P. ananatis*, CrtB *P. agglomerans*, CrtI *B. trispora* | [[chen-2020-terpenoid-flavor]] §Translational…, p. 6 |
| Specific yield, before and after lipid body engineering | 56.2 → 73.5 | mg/g dcw | [[saccharomyces-cerevisiae]] | not stated | lipid droplets created for storage | [[chen-2020-terpenoid-flavor]] §Genomic…, p. 8 |
| Titer improvement from CrtE/CrtB/CrtI screening across three hosts | 22 | -fold | [[saccharomyces-cerevisiae]] | not stated | more active enzyme variants | [[chen-2020-terpenoid-flavor]] §Translational…, p. 6 |
| Titer increase from Idi–CrtE peptide-tag fusion | 58 | % | [[saccharomyces-cerevisiae]] | not stated | 1:2 stoichiometry | [[chen-2020-terpenoid-flavor]] §Translational…, p. 7 |

## Relationships

- **produced-by** [[escherichia-coli]], [[saccharomyces-cerevisiae]]
- **is-a** carotenoid, from [[geranylgeranyl-pyrophosphate]]
- **part-of** [[terpenoid]]
- **used-by** [[lipid-engineering]], [[membrane-engineering]] (the products these were developed for)

## Sources

- [[chen-2020-terpenoid-flavor]] (`12 terpenoid flavor and fragrance.pdf`): §Pathway Design, p. 2;
  §Translational and Post-Translational Control…, pp. 6–7; §Genomic and Strain Optimization, p. 8;
  §OUTLOOK, p. 8; Table 2, p. 3; Fig. 2, p. 4
