---
title: "Allergen database"
type: entity
category: dataset
aliases: ["ALLERGOME", "COMPARE", "ALLERGEN ONLINE", "IUIS allergen nomenclature"]
sources: [du-2024-plm4alg]
created: 2026-10-27
updated: 2026-10-27
---

# Allergen database

**Definition:** The curated public collections of known allergen sequences that an
[[allergenicity-assessment]] is run against, and from which [[plm4alg]]'s positive class was built:
ALLERGOME, COMPARE, ALLERGEN ONLINE, the IUIS allergen nomenclature list and
[[uniprot]] ([[du-2024-plm4alg]] Fig. 1a, p. 2; §Data Set Construction, pp. 3–4).

## Key Details

### In [[du-2024-plm4alg]]

- **Five sources, pooled.** Fig. 1a draws the five logos feeding the "Allergen collection", which
  yielded **22 330 sequences**, reduced to **8029** after removing duplicates and sequences longer
  than 900 residues (Fig. 1a, p. 2).
- **The negative class came from elsewhere, and deliberately so.** 557 590 UniProt sequences were
  screened and 8029 selected "based on the length distribution of allergenic sequences", so the two
  classes match in length and the classifier cannot learn length as a shortcut (Fig. 1a, p. 2;
  Fig. 2, p. 3; ingest inference).
- **Swiss-Prot is the quality argument for the negatives**: "The Swiss-Prot (reviewed) database is a
  high-quality, manually annotated, and nonredundant protein sequence database, which consolidates
  experimental results, computed features, and scientific conclusions" (§Data Set Construction, p. 4).
  UniProt as a whole "is not solely dedicated to allergens, but is one of the largest databases for
  general protein annotations".
- **Absence from these databases is not evidence of non-allergenicity**, a limitation the design
  carries implicitly: the negatives are UniProt proteins not listed as allergens, not proteins shown
  to be non-allergenic (ingest inference).
- **The resulting set is the paper's claim to scale**: "the data set constructed in our study is the
  largest and the most up-to-date, except for the study of Sharma et al., where 10 075 sequences were
  collected by compiling public databases and data sets from previous studies" (§, p. 4).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Allergen sequences retrieved from the five databases | 22 330 | sequences | n/a | in silico | before deduplication and the length filter | [[du-2024-plm4alg]] Fig. 1a, p. 2 |
| Allergen sequences retained | 8029 | sequences | n/a | in silico | duplicates and sequences > 900 residues removed | [[du-2024-plm4alg]] Fig. 1a, p. 2 |
| UniProt sequences screened for the negative class | 557 590 | sequences | n/a | in silico | Swiss-Prot reviewed set | [[du-2024-plm4alg]] Fig. 1a, p. 2 |
| Non-allergen sequences selected | 8029 | sequences | n/a | in silico | length-distribution matched to the allergens | [[du-2024-plm4alg]] Fig. 1a, p. 2 |
| Largest competing data set named | 10 075 | sequences | n/a | in silico | Sharma et al., compiled from public databases and earlier data sets | [[du-2024-plm4alg]] §Data Set Construction, p. 4 |

## Relationships

- **used-by** [[plm4alg]], [[algpred]], [[allertop]], [[allergenfp]], [[allerstat]]
- **part-of** [[allergenicity-assessment]]
- **contrasts-with** [[uniprot]], which supplies the negative class rather than the positive one

## Sources

- [[du-2024-plm4alg]] (`14 pLM4alg allergenic proteins.pdf`): §Data Set Construction, pp. 3–4; Fig. 1a, p. 2; Fig. 2, p. 3
