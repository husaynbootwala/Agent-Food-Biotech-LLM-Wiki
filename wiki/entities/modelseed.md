---
title: "ModelSEED"
type: entity
category: computational-model
aliases: ["ModelSEED 2.0", "KBase"]
sources: [khan-2026-water-kefir]
model_class: [Constraint-based/Systems Biology]
validation: [Not stated]
code_or_weights_available: [Not stated]
created: 2026-10-27
updated: 2026-10-27
---

# ModelSEED

**Definition:** A bottom-up reconstruction tool and the reference database several others build on;
[[khan-2026-water-kefir]] lists it twice, as ModelSEED and as "ModelSEED 2.0 (available through KBase)"
(Table 3, p. 9).

## Profile

| Field | Value |
|---|---|
| Architecture | not described. Both rows record approach `Bottom-up`; version 2.0's gap-filling is "Yes, highly conservative and limited by organism-specific templates" (Table 3, p. 9) |
| Task | reconstruct a [[genome-scale-metabolic-model]]; also serve as the reference database for other tools |
| Inputs | a genome; both rows record `Genome Annotation: Yes, via RAST214`, so annotation is built in (Table 3, p. 9) |
| Outputs | a draft GEM; community modelling is "Not directly" for both versions (Table 3, p. 9) |
| Training data | n/a |
| Performance | not reported; the "highly conservative" characterisation of 2.0's gap-filling is the nearest the review comes to a quality judgement (Table 3, p. 9) |
| Validation details | not stated |
| Code or weights | not stated; version 2.0 is "available through KBase". Its database is named as the base for Reconstructor ("Modified ModelSEED215 database"), for [[gapseq]] and in Merlin 4.0's and AuReMe's database lists (Table 3, p. 9) |
| Source wording | the Table 3 row records approach "Bottom-up", annotation "Yes, via RAST", gap-filling "Yes, highly conservative and limited by organism-specific templates" and community modelling "Not directly" (Table 3, p. 9) |
| Classification rationale | `Constraint-based/Systems Biology` (unambiguous) |

## Key Details

### In [[khan-2026-water-kefir]]

- **It is the most-reused resource in Table 3**: its database appears in the Database column of six
  of the nine reconstruction tools — ModelSEED, ModelSEED 2.0, gapseq, Merlin 4.0, Reconstructor and
  AuReMe (count of rows naming ModelSEED in that column; ingest observation) (Table 3, p. 9).
- **It is one of four tools whose Genome Annotation cell reads `Yes`**, and the only approach named
  twice: ModelSEED and ModelSEED 2.0 both annotate "via RAST214", while Merlin 4.0 does it "via
  plugins" and AuReMe "via Pathway Tools outputs" — so of the four, only the two ModelSEED rows
  annotate with a tool of their own (count of the Genome Annotation column; ingest observation).
- **Neither version models communities directly**, which is the capability the review needs; both are
  recorded "Not directly" (Table 3, p. 9).

## Quantitative Data

No quantitative value is reported for this tool in [[khan-2026-water-kefir]].

## Relationships

- **produces** [[genome-scale-metabolic-model]]s
- **used-by** [[gapseq]] and the other tools whose databases are built on it
- **part-of** [[synthetic-microbial-community]] design

## Sources

- [[khan-2026-water-kefir]] (`13 water kefir multi omics.pdf`): §Genome annotation and GEM reconstruction, p. 8; Table 3, p. 9
