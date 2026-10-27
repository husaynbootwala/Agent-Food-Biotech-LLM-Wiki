---
title: "SMETANA"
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

# SMETANA

**Definition:** A constraint-based tool for scoring interactions between community members:
"Mixed-integer linear programming; Evaluates possible interspecies interactions between community
members via interaction scores for metabolic exchanges" ([[khan-2026-water-kefir]] Table 4, p. 10).

## Profile

| Field | Value |
|---|---|
| Architecture | mixed-integer linear programming over the community's combined models (Table 4, p. 10). No formulation is given |
| Task | score the metabolic exchanges between species — the "cooperation potential" of the workflow's Step 3 (§Step 3, p. 9; Table 4, p. 10) |
| Inputs | a set of [[genome-scale-metabolic-model]]s and a medium |
| Outputs | interaction scores for metabolic exchanges between members (Table 4, p. 10) |
| Training data | n/a |
| Performance | not reported |
| Validation details | not stated |
| Code or weights | not stated |
| Source wording | as quoted in the Definition above (Table 4, p. 10) |
| Classification rationale | `Constraint-based/Systems Biology`: the review groups it with the COBRA tools, and mixed-integer linear programming over a stoichiometric model is constraint-based (unambiguous) |

## Key Details

### In [[khan-2026-water-kefir]]

- **It computes the quantity the design rests on.** The workflow's aim at Step 3 is "to understand the
  individual and collective metabolic potential of species and gain insights into the complementarity
  of metabolic pathways within the community, which ultimately aids the SynCom design" (§Step 3,
  p. 9); SMETANA's interaction scores are that complementarity made numeric. See [[cross-feeding]].
- **The ten-member ceiling applies to it by class.** The review puts that limit on COBRA-based
  methods without naming SMETANA in the sentence, so the page carries it as a class property (ingest
  inference) (§Step 3,
  p. 9).
- It is one of eight constraint-based tools in Table 4, against three graph-based ones (count of the
  Approach column; ingest observation).

## Quantitative Data

No quantitative value is reported for this tool in [[khan-2026-water-kefir]]; no interaction score appears anywhere in
the review.

## Relationships

- **uses** [[genome-scale-metabolic-model]], [[flux-balance-analysis]]
- **measured-by** n/a
- **part-of** [[synthetic-microbial-community]] design
- **measures** [[cross-feeding]]

## Sources

- [[khan-2026-water-kefir]] (`13 water kefir multi omics.pdf`): §Step 3, p. 9; Table 4, p. 10
