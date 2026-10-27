---
title: "Myoglobin"
type: entity
category: gene-protein
aliases: ["Mb"]
sources: [lu-2026-microbial-proteins]
created: 2026-10-23
updated: 2026-10-26
---

# Myoglobin

**Definition:** "A monomeric heme protein belonging to the globin superfamily", which "plays a crucial
role in oxygen storage in muscle tissues" and is produced by [[precision-fermentation]] as a coloring
[[alternative-protein]] for plant-based meat ([[lu-2026-microbial-proteins]] §2.1.2, p. 4).

## Key Details

### Production ([[lu-2026-microbial-proteins]] §2.1.2, p. 4; Table 1, p. 5)

- In [[saccharomyces-cerevisiae]], codon-optimized porcine and bovine myoglobin genes under the GAL1
  promoter gave 85.9 mg/L and 68.9 mg/L. The route was cofactor-side: "δ-aminolevulinic acid
  supplementation and HEM1 gene overexpression to enhance heme biosynthesis". "The recombinant proteins
  demonstrated functional oxygen-binding capacity and meat-like coloration properties." See
  [[codon-optimization]], [[heme-biosynthesis-pathway]].
- Engineered [[corynebacterium-glutamicum]] reached 1140 mg/L (porcine) and 560 mg/L (bovine) "through
  optimized heme biosynthesis pathways" — roughly an order of magnitude above the yeast figures of 85.9 and 68.9 mg/L (ingest observation), though the
  review gives no conditions for either and the bacterium offers "simplified PTMs" rather than
  equivalent ones (§2.1.3, p. 4). The porcine value comes from the HEME3-ΔhrtBA strain in shake flasks
  (§3.3.2, p. 15).

### Application and approval ([[lu-2026-microbial-proteins]] §2.1.2, p. 4)

- Motif FoodWorks obtained GRAS status (GRAS Notice (GRN) No. 1001) in 2021 for its
  [[komagataella-phaffii]]-derived bovine myoglobin. Table 1 does not list that host for myoglobin; the
  GRAS product is named only in the text (ingest observation).
- In plant-based beef patties the recombinant protein gave "a 3.5-fold increase in color intensity and
  improved flavor profiles comparable to conventional meat products". The review states no baseline for
  the fold-change.
- Beyond colour it "serves as a natural alternative to synthetic colorants and nitrites", and its
  oxygen-binding properties contribute bioavailable iron for fortified foods.

## Variants

| Variant | Mutations or genotype | Parent | Approach | Measured change | Conditions & scale | Source |
|---|---|---|---|---|---|---|
| Porcine myoglobin | codon-optimized gene, GAL1 promoter | n/a | Heterologous expression, Rational metabolic engineering | 85.9 mg/L | not stated; [[saccharomyces-cerevisiae]] | [[lu-2026-microbial-proteins]] §2.1.2, p. 4; Table 1, p. 5 |
| Porcine myoglobin | HEME3-ΔhrtBA background | n/a | Rational metabolic engineering | 1140 mg/L | shake flask; [[corynebacterium-glutamicum]] | [[lu-2026-microbial-proteins]] §3.3.2, p. 15; Table 1, p. 5 |
| Bovine myoglobin | codon-optimized gene, GAL1 promoter | n/a | Heterologous expression, Rational metabolic engineering | 68.9 mg/L | not stated; [[saccharomyces-cerevisiae]] | [[lu-2026-microbial-proteins]] §2.1.2, p. 4; Table 1, p. 5 |
| Bovine myoglobin | not stated | n/a | Rational metabolic engineering | 560 mg/L | not stated; [[corynebacterium-glutamicum]] | [[lu-2026-microbial-proteins]] Table 1, p. 5 |

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Titer of porcine myoglobin | 85.9 | mg/L | [[saccharomyces-cerevisiae]] | not stated | GAL1 promoter; δ-aminolevulinic acid supplementation; HEM1 overexpression | [[lu-2026-microbial-proteins]] §2.1.2, p. 4; Table 1, p. 5 |
| Titer of bovine myoglobin | 68.9 | mg/L | [[saccharomyces-cerevisiae]] | not stated | as above | [[lu-2026-microbial-proteins]] §2.1.2, p. 4; Table 1, p. 5 |
| Titer of porcine myoglobin | 1140 | mg/L | [[corynebacterium-glutamicum]] HEME3-ΔhrtBA | flask | shake flasks; optimized heme biosynthesis | [[lu-2026-microbial-proteins]] §2.1.2, p. 4; §3.3.2, p. 15; Table 1, p. 5 |
| Titer of bovine myoglobin | 560 | mg/L | [[corynebacterium-glutamicum]] | not stated | optimized heme biosynthesis pathways | [[lu-2026-microbial-proteins]] §2.1.2, p. 4; Table 1, p. 5 |
| Color intensity of plant-based beef patties | 3.5 | -fold increase | n/a (formulated product) | not stated | *P. pastoris*-derived bovine myoglobin; baseline not stated | [[lu-2026-microbial-proteins]] §2.1.2, p. 4 |

Table 1 gives one secretion value ("No") against the two hosts in each myoglobin row, so it cannot be
read off the table whether it applies to both
([[extracted/lu-2026-microbial-proteins/gaps.md|gaps]] item 6).

## Relationships

- **produced-by** [[saccharomyces-cerevisiae]], [[corynebacterium-glutamicum]], [[komagataella-phaffii]]
- **part-of** the coloring-protein class of [[alternative-protein]]
- **uses** [[heme-biosynthesis-pathway]]
- **improves** colour of [[plant-based-meat]]
- **contrasts-with** [[hemoglobin]] (monomeric, muscle oxygen storage, rather than the multimeric
  carrier)
- **regulated-by** [[gras]]

## Sources

- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §2.1.2, p. 4; §2.1.3, p. 4;
  §3.3.2, p. 15; Table 1, p. 5
