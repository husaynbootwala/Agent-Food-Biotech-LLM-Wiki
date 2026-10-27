---
title: "CarveMe"
type: entity
category: computational-model
aliases: []
sources: [khan-2026-water-kefir]
model_class: [Constraint-based/Systems Biology]
validation: [Not stated]
code_or_weights_available: [Not stated]
created: 2026-10-27
updated: 2026-10-27
---

# CarveMe

**Definition:** A genome-scale metabolic model reconstruction tool, and the only **top-down** one of the nine in
[[khan-2026-water-kefir]]'s survey (count of the Approach column of Table 3; ingest observation): it carves a species model out of a universal model rather than building one up
from annotations (Table 3, p. 9).

## Profile

| Field | Value |
|---|---|
| Architecture | not described beyond its approach, which Table 3 records as `Top-down` — the only such entry among the nine reconstruction tools (Table 3, p. 9) |
| Task | reconstruct a [[genome-scale-metabolic-model]] from a genome |
| Inputs | a genome; the review records `Genome Annotation: No`, so an already-annotated genome is expected (Table 3, p. 9) |
| Outputs | a draft GEM, with gap-filling (`Yes`) and community modelling (`Yes`) supported (Table 3, p. 9) |
| Training data | n/a (the universal model it carves from is a curated reconstruction, not training data) |
| Performance | not reported |
| Validation details | not stated |
| Code or weights | not stated; its database is given as BIGG (Table 3, p. 9). See [[bigg]] |
| Source wording | the Table 3 row reads: Top-down · Genome Annotation No · Gap-filling Yes · Community modelling Yes · Database BIGG218 (Table 3, p. 9) |
| Classification rationale | `Constraint-based/Systems Biology`: it produces the constraint-based models the review's analysis step consumes (unambiguous) |

## Key Details

### In [[khan-2026-water-kefir]]

- **Top-down against bottom-up is the one axis the review uses to sort reconstruction tools**, and
  CarveMe is alone on its side: the other eight — Pathway Tools, ModelSEED, ModelSEED 2.0, gapseq,
  RAVEN Toolbox 2.0, Merlin 4.0, Reconstructor and AuReMe — are all recorded as bottom-up (count of
  the Approach column of Table 3; ingest observation) (Table 3, p. 9).
- **Four of the nine Community modelling cells read `Yes`** — Pathway Tools, CarveMe, [[gapseq]] and
  AuReMe — but AuReMe's reads "Yes, via Metage2Metabo126", so three support it in the tool itself and
  the rest are "Not directly" or "No" (count of the Community modelling column; ingest observation).
- It does its own annotation nowhere: Table 3 records `No`, so annotation quality is inherited from
  whatever produced the genome (Table 3, p. 9). See [[metagenome-assembled-genome]].

## Quantitative Data

No quantitative value is reported for this tool in [[khan-2026-water-kefir]].

## Relationships

- **produces** [[genome-scale-metabolic-model]]s
- **trained-on** n/a; **uses** [[bigg]]
- **part-of** [[synthetic-microbial-community]] design
- **contrasts-with** [[gapseq]], [[modelseed]] (bottom-up reconstruction)

## Sources

- [[khan-2026-water-kefir]] (`13 water kefir multi omics.pdf`): §Genome annotation and GEM reconstruction, p. 8; Table 3, p. 9
