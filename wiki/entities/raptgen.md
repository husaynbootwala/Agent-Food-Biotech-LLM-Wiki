---
title: "RaptGen"
type: entity
category: computational-model
aliases: []
sources: [kim-2026-genai-synbio]
model_class: [GenAI]
validation: experimentally validated
code_or_weights_available: Not stated
created: 2026-10-22
updated: 2026-10-22
---

# RaptGen

**Definition:** A sequence-centric generative model for aptamer discovery, cited by the review as an
early demonstration that "generated novel aptamers by interpolating across functional sequence space
from SELEX (systematic evolution of ligands by eponential enrichment) enriched libraries, retaining high
target affinity in vitro" ([[kim-2026-genai-synbio]] p. 5).

**Note on the quotation** `(ingest observation)`: the review misprints "exponential" as "eponential"
when it expands SELEX (p. 5; checked against a 400 dpi rendering of the page). Quotations on this page
keep the misprint verbatim.

## Profile

| Field | Value |
|---|---|
| Architecture | not stated; described only as a sequence-centric framework that leverages "learned representations from large RNA sequence datasets" and that works "by interpolating across functional sequence space" (p. 5) |
| Task | generative [[aptamer]] discovery: proposing novel aptamer sequences from an enriched selection library (p. 5) |
| Inputs | SELEX-enriched aptamer libraries (p. 5); no detail on encoding, target or library preparation is given |
| Outputs | "novel aptamers" — new aptamer sequences drawn from the interpolated functional sequence space (p. 5) |
| Training data | SELEX-enriched libraries; neither the library, its target nor its size is named (p. 5). The review's framing is that such frameworks "leveraged learned representations from large RNA sequence datasets" (p. 5) |
| Performance | not stated numerically; reported only as "retaining high target affinity in vitro" (p. 5). No Kd, fold-change or hit rate is given |
| Validation details | experimental, in vitro: the generated aptamers retained "high target affinity in vitro". Target, assay, binding metric, temperature, buffer and all other conditions are not stated (p. 5) |
| Code or weights | not stated in this source |
| Source wording | "Early demonstrations include RaptGen, which generated novel aptamers by interpolating across functional sequence space from SELEX (systematic evolution of ligands by eponential enrichment) enriched libraries, retaining high target affinity in vitro." (p. 5) — "eponential" is the article's misprint for "exponential" `(ingest observation)` |
| Classification rationale | `GenAI`: the review says it "generated novel aptamers", by interpolation in a learned sequence space rather than by scoring candidates, and groups it with generative rather than predictive frameworks (p. 5). The cited primary study is titled "Generative aptamer discovery using RaptGen" (ref. 148, p. 15). `experimentally validated`: affinity was retained "in vitro" (p. 5) |

## Key Details

### In [[kim-2026-genai-synbio]] (p. 5)

- The review uses it to open the sequence-centric branch of generative RNA design, as against the
  structure-driven branch represented by [[rhodesign]] and [[ribodiffusion]]: "In parallel,
  sequence-centric frameworks have leveraged learned representations from large RNA sequence datasets to
  infer design principles linking sequence to function" (p. 5).
- The design mechanism is stated as interpolation across a functional sequence space learned from an
  already-enriched selection library, rather than generation from structure (p. 5).
- It is labelled an "early demonstration" of the approach; the review then moves to later
  "family-spanning frameworks" that "captured motif, activity, and phylogenetic relationships across
  diverse RNA families", enabling design of rRNAs, tRNAs and [[ribozyme]]s, with de novo ribozymes
  "exhibiting experimentally validated catalytic and aminoacylation activity" (p. 5). The review does not
  name those later frameworks.
- The experimental claim is deliberately narrow: affinity was retained in vitro. No cellular or in vivo
  validation is reported for RaptGen in this source (p. 5).
- The primary study is cited as reference 148, "Generative aptamer discovery using RaptGen"
  (ref. 148, p. 15).
- No numbers of any kind are reported for RaptGen in this source — no library size, no number of designed
  aptamers and no affinity value — so this page has no `## Quantitative Data` table
  `(ingest observation)`.

## Relationships

- **is-a** [[generative-ai]] framework for RNA design
- **produces** [[aptamer]] sequences (p. 5)
- **trained-on** SELEX-enriched aptamer libraries (not named in this source, p. 5)
- **contrasts-with** [[rhodesign]] (sequence-centric interpolation versus tertiary-structure-aware
  generation, both demonstrated on aptamers)
- **contrasts-with** [[ribodiffusion]] (no structural conditioning; validated in vitro rather than in
  silico)
- **part-of** [[synthetic-biology]] (presented as part of the generative toolkit for de novo RNA
  elements)

## Sources

- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): "AI-guided design of de novo RNA elements", p. 5;
  reference 148, p. 15
