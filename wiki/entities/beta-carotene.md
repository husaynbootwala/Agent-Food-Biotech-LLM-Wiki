---
title: "beta-Carotene"
type: entity
category: compound-metabolite
aliases: ["β-carotene"]
sources: [chen-2020-terpenoid-flavor]
created: 2026-10-27
updated: 2026-10-27
---

# beta-Carotene

**Definition:** A C40 carotenoid, the substrate [[carotenoid-cleavage-dioxygenase]] cleaves to
[[beta-ionone]] and the precursor CrtZ and CrtW convert to [[astaxanthin]]
([[chen-2020-terpenoid-flavor]] Fig. 2, p. 4; Table 2, p. 3).

## Key Details

### In [[chen-2020-terpenoid-flavor]]

- **It is the review's demonstration of multiplex genome editing.** An optimized CRISPR-Cas9 system
  could "knock out 12 kb gene, integrate 8 kb gene into the genome, and introduce mutations in up to
  three genes simultaneously", which let the authors "systematically test 33 genomic targets and >100
  combinations of genome modifications"; iterative strain engineering then improved β-carotene "from
  7.5 mg/L to 212 mg/L in batch processes, and the optimized strain produced 2.0 g/L β-carotene in a
  fed-batch process" (§Genomic…, p. 7). See [[crispr-cas9]].
- **Its membrane toxicity is documented, not inferred.** "Transmission electron microscopy (TEM) images
  of carotene-overproducing *E. coli* showed irregular cell shape and ruptured cell membranes,
  indicating a toxic effect of carotenoids in *E. coli* membranes" (§Genomic…, p. 8). See
  [[product-toxicity]].
- **Membrane engineering raised its content 2.7-fold**, by overexpressing the glycosyltransferase Almgs
  to induce intracellular membrane vesicles together with the membrane lipid pathways; knocking out
  tolR and nlpI then let outer membrane vesicles carry it out of the cell (§Genomic…, p. 8). See
  [[membrane-engineering]].
- **A trifunctional CRISPR system beat single-gene edits.** CRISPR-AID, using "three orthogonal CRISPR
  proteins to control transcriptional activation, transcriptional interference, and gene deletion",
  showed that doing all three at once "led to higher improvement in the β-carotene production than
  modulating one gene at a time" (§Genomic…, p. 7).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Cellular content, extracellular membrane engineering | 44.8 | mg/g DCW | [[escherichia-coli]] | not stated | glycerol | [[chen-2020-terpenoid-flavor]] Table 2, p. 3 |
| Titer, CRISPR-Cas9 genome editing | 2 | g/L | [[escherichia-coli]] | not stated | glucose; text says fed-batch | [[chen-2020-terpenoid-flavor]] Table 2, p. 3; §Genomic…, p. 7 |
| Titer, sequential pathway control | 1.156 | g/L | [[saccharomyces-cerevisiae]] | not stated | glucose; upstream, downstream and competitive pathways | [[chen-2020-terpenoid-flavor]] Table 2, p. 3 |
| Titer improvement by iterative CRISPR-Cas9 engineering | 7.5 → 212 | mg/L | [[escherichia-coli]] | not stated | batch; 33 genomic targets, >100 modification combinations | [[chen-2020-terpenoid-flavor]] §Genomic…, p. 7 |
| Content increase from Almgs plus membrane lipid pathway overexpression | 2.7 | -fold | [[escherichia-coli]] | not stated | intracellular membrane vesicles induced | [[chen-2020-terpenoid-flavor]] §Genomic…, p. 8 |

## Relationships

- **produced-by** [[escherichia-coli]], [[saccharomyces-cerevisiae]]
- **is-a** carotenoid, from [[geranylgeranyl-pyrophosphate]]
- **substrate-of** [[carotenoid-cleavage-dioxygenase]] (to β-ionone) and of CrtZ/CrtW (to astaxanthin)
- **part-of** [[terpenoid]]

## Sources

- [[chen-2020-terpenoid-flavor]] (`12 terpenoid flavor and fragrance.pdf`): §Genomic and Strain
  Optimization, pp. 7–8; Table 2, p. 3; Fig. 2, p. 4
