---
title: "KEGG"
type: entity
category: dataset
aliases: ["Kyoto Encyclopedia of Genes and Genomes", "KEGG Orthology"]
sources: [khan-2026-water-kefir]
created: 2026-10-27
updated: 2026-10-27
---

# KEGG

**Definition:** A reference database of pathways and orthology groups, used in [[khan-2026-water-kefir]] both as
the database behind two GEM reconstruction tools and as the unit in which water and milk kefir were
compared (Table 3, p. 9; Table 1, p. 3).

## Key Details

### In [[khan-2026-water-kefir]]

- **It is the shared reference of the reconstruction tools.** Table 3 names it as the database of
  RAVEN Toolbox 2.0 ("MetaCyc212 and KEGG221"), Merlin 4.0 and AuReMe (Table 3, p. 9).
- **It is also a unit of comparison.** The metatranscriptomic comparison of water and milk kefir found
  that "70% of KEGG Orthology entries for yeast genes and 36% for bacterial genes were shared between
  the two systems", despite notable differences in community composition (Table 1, p. 3) — the
  review's evidence that function is conserved where membership is not.
- No version or access date is given for it, as for every resource in Tables 2–4
  ([[extracted/khan-2026-water-kefir/gaps.md|gaps]] item 4).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| KEGG Orthology entries shared between water and milk kefir | 70 (yeast genes); 36 (bacterial genes) | % | n/a (two fermentations) | not stated | metatranscriptomics; community composition differed | [[khan-2026-water-kefir]] Table 1, p. 3 |

## Relationships

- **used-by** [[genome-scale-metabolic-model]] reconstruction tools (RAVEN Toolbox 2.0, Merlin 4.0,
  AuReMe)
- **measured-by** [[transcriptomics]] (as the unit of the water/milk kefir comparison)
- **contrasts-with** [[bigg]], [[uniprot]] (the other reference databases in Table 3)

## Sources

- [[khan-2026-water-kefir]] (`13 water kefir multi omics.pdf`): Table 1, p. 3; Table 3, p. 9
