---
title: "BiGG"
type: entity
category: dataset
aliases: ["BIGG", "BiGG Models"]
sources: [khan-2026-water-kefir]
created: 2026-10-27
updated: 2026-10-27
---

# BiGG

**Definition:** A reference database of genome-scale metabolic models, named in [[khan-2026-water-kefir]] as the
database behind [[carveme]] and among those behind AuReMe and Reconstructor (Table 3, p. 9).

## Key Details

### In [[khan-2026-water-kefir]]

- **It is the resource a top-down reconstruction carves from.** [[carveme]] is the only top-down
  tool in Table 3, and BiGG is its database — the universal model from which a species model is cut
  (Table 3, p. 9; ingest inference).
- **It also appears in two bottom-up tools' database lists**, AuReMe ("BiGG218, ModelSEED215,
  MetaCyc212, KEGG221") and Reconstructor ("Modified ModelSEED215 database"), which is how the review
  shows that reconstruction tools differ less in their sources than in how they use them (Table 3,
  p. 9).
- No version or access date is given for it, as for every resource in Tables 2–4 (Table 3, p. 9;
  [[extracted/khan-2026-water-kefir/gaps.md|gaps]] item 4).

## Quantitative Data

No quantitative value is reported for this database in [[khan-2026-water-kefir]].

## Relationships

- **used-by** [[carveme]], and in the database lists of AuReMe and Reconstructor
- **part-of** [[genome-scale-metabolic-model]] reconstruction
- **contrasts-with** [[kegg]], [[uniprot]]

## Sources

- [[khan-2026-water-kefir]] (`13 water kefir multi omics.pdf`): Table 3, p. 9
