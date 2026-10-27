---
title: "gapseq"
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

# gapseq

**Definition:** A bottom-up genome-scale model reconstruction tool whose gap-filling, in
[[khan-2026-water-kefir]]'s survey, is the most elaborate of the nine: "Yes, using network and sequence homology to
reference database and proprietary Linear Programming-based algorithm" (Table 3, p. 9).

## Profile

| Field | Value |
|---|---|
| Architecture | not described. Table 3 records approach `Bottom-up` and a gap-filling step combining network and sequence homology with a linear-programming algorithm (Table 3, p. 9) |
| Task | reconstruct a [[genome-scale-metabolic-model]] from a genome, with gap-filling and community modelling |
| Inputs | a genome; `Genome Annotation: No`, so annotation is expected to be done beforehand (Table 3, p. 9) |
| Outputs | a gap-filled GEM supporting community modelling (`Yes`) |
| Training data | n/a |
| Performance | not reported |
| Validation details | not stated |
| Code or weights | not stated; databases are given as "Own databases, built on UniProt219 and TCDB220 as well as the ModelSEED database215" (Table 3, p. 9). See [[uniprot]] |
| Source wording | as quoted in the Definition above (Table 3, p. 9) |
| Classification rationale | `Constraint-based/Systems Biology`, as for the other reconstruction tools (unambiguous) |

## Key Details

### In [[khan-2026-water-kefir]]

- **Gap-filling is where the reconstruction tools differ most**, and this row is the longest in that
  column: most of the nine answer `Yes` or `Yes, via <tool>`, while gapseq describes a method
  (Table 3, p. 9; ingest observation).
- **It is one of the three tools supporting community modelling directly** (with CarveMe and Pathway
  Tools), which matters because the review's whole target is a community rather than a single
  organism (count of the Community modelling column of Table 3; ingest observation).
- **Its database is its own, assembled from others** — [[uniprot]], TCDB and the ModelSEED database —
  which is the only one of the nine Database cells that names a database of the tool's own rather than only external ones — three others name several external resources, but none names its own (scan of the Database column of Table 3; ingest observation)
  (Table 3, p. 9).

## Quantitative Data

No quantitative value is reported for this tool in [[khan-2026-water-kefir]].

## Relationships

- **produces** [[genome-scale-metabolic-model]]s
- **uses** [[uniprot]], [[modelseed]] (its database)
- **part-of** [[synthetic-microbial-community]] design
- **contrasts-with** [[carveme]] (top-down)

## Sources

- [[khan-2026-water-kefir]] (`13 water kefir multi omics.pdf`): §Genome annotation and GEM reconstruction, p. 8; Table 3, p. 9
