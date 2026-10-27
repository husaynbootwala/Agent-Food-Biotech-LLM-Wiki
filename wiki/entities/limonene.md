---
title: "Limonene"
type: entity
category: compound-metabolite
aliases: ["(R)-limonene", "d-limonene"]
sources: [chen-2020-terpenoid-flavor]
created: 2026-10-27
updated: 2026-10-27
---

# Limonene

**Definition:** A C10 monoterpene, "a citrus-flavored monoterpene" and the review's most-reported
flavour terpenoid, with four whole-cell results and one cell-free result among Table 2's five
limonene rows — tied with [[lycopene]], which also has five (count of Table 2 rows by product; ingest
observation)
([[chen-2020-terpenoid-flavor]] §Genomic and Strain Optimization, p. 7; Table 2, p. 3).

## Key Details

### In [[chen-2020-terpenoid-flavor]]

- **It is the review's worked example of [[product-toxicity]].** It "inhibits *S. cerevisiae* growth at
  60 mg/L" — below every whole-cell limonene titer in the same table, which run 166 mg/L, 600 mg/L, 0.9 g/L and 2.7 g/L, a factor of 2.8 to 45 above it (comparison with the four whole-cell limonene rows of Table 2; ingest observation) — which is why the review treats
  tolerance, not flux, as the limiting problem for monoterpenoids (§Genomic…, p. 7).
- **Tolerance was engineered by evolution, then explained by sequencing.** After "200-generations of
  evolution, fitness of *S. cerevisiae* improved by 9-fold", and reverse engineering showed that
  "truncating Tcb3p protein, involving lipid transport, was attributed to the improvement in fitness".
  In *E. coli* a mutation in ahpC, coding alkyl hydroperoxidase, did the equivalent job (§Genomic…,
  p. 7). See [[adaptive-laboratory-evolution]].
- **The orthogonal [[neryl-pyrophosphate]] route raised it 6-fold "to nearly 1 g/L"** by removing
  competition from FPP synthase (§Diversification…, p. 3) — the 0.9 g/L Table 2 row.
- **Its best result is not from a cell at all.** The highest limonene figure in Table 2 is 12.5 g/L from
  cell-free biosynthesis with balanced cofactor regeneration, part of the 27-enzyme system that made
  ">15 g/L monoterpenes, limonene, pinene, and sabinene, in 5 days" (Table 2, p. 3; §Genomic…, p. 8).
  Cell-free and whole-cell numbers are not comparable (§7.7).
- **The organic overlay gave the largest whole-cell figure**, 2.7 g/L (next is 0.9 g/L; comparison over the four whole-cell limonene rows of Table 2, excluding the cell-free row; ingest observation), "in organic layer" from glycerol,
  with the strategy recorded only as "glycerol media may improve cofactor supply" (Table 2, p. 3). See
  [[in-situ-product-recovery]].

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Titer, organic overlay | 2.7 | g/L in organic layer | [[escherichia-coli]] | not stated | glycerol | [[chen-2020-terpenoid-flavor]] Table 2, p. 3 |
| Titer, bottleneck found by PCA of proteomics | 600 | mg/L | [[escherichia-coli]] | not stated | glucose | [[chen-2020-terpenoid-flavor]] Table 2, p. 3 |
| Titer, orthogonal NPP pathway | 0.9 | g/L | [[saccharomyces-cerevisiae]] | not stated | glucose | [[chen-2020-terpenoid-flavor]] Table 2, p. 3 |
| Titer, NPP pathway with synthase engineering and dynamic promoter | 166 | mg/L | [[saccharomyces-cerevisiae]] | not stated | glucose | [[chen-2020-terpenoid-flavor]] Table 2, p. 3 |
| Titer, cell-free | 12.5 | g/L | n/a (cell-free) | in vitro | glucose; balanced cofactor regeneration | [[chen-2020-terpenoid-flavor]] Table 2, p. 3 |
| Titer improvement from the orthogonal NPP route | 6 | -fold, to nearly 1 g/L | [[saccharomyces-cerevisiae]] | not stated | FPP synthase cannot metabolize NPP | [[chen-2020-terpenoid-flavor]] §Diversification…, p. 3 |
| Production increase from an additional limonene synthase gene | ∼40 | % | not stated | not stated | target from PCA of targeted proteomics | [[chen-2020-terpenoid-flavor]] §Diversification…, p. 4 |
| Growth-inhibiting concentration | 60 | mg/L | [[saccharomyces-cerevisiae]] | not stated | growth inhibition threshold | [[chen-2020-terpenoid-flavor]] §Genomic…, p. 7 |
| Fitness improvement after evolution to limonene | 9 | -fold | [[saccharomyces-cerevisiae]] | not stated | 200 generations; Tcb3p truncation | [[chen-2020-terpenoid-flavor]] §Genomic…, p. 7 |


## Agreements & Contradictions

Register entries that involve this page:
- [[contradictions#yeast-robustness-to-product-toxicity]]: tension; status open

## Relationships

- **produced-by** [[terpene-synthase]] (limonene synthase; ClLimS H570Y accepts NPP)
- **produced-by** [[escherichia-coli]], [[saccharomyces-cerevisiae]]
- **part-of** [[terpenoid]]
- **inhibits** [[saccharomyces-cerevisiae]] (growth, at 60 mg/L)
- **is-a** monoterpenoid, from [[geranyl-pyrophosphate]] or [[neryl-pyrophosphate]]

## Sources

- [[chen-2020-terpenoid-flavor]] (`12 terpenoid flavor and fragrance.pdf`): §Diversification of
  Terpenoid Structures, pp. 3–4; §Genomic and Strain Optimization, pp. 7–8; Table 2, p. 3; Fig. 2, p. 4
