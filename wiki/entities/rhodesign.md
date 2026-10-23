---
title: "RhoDesign"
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

# RhoDesign

**Definition:** A generative RNA design framework that the review calls "a key advance toward tertiary
structure-aware RNA design, employing geometric representation learning with transformer architectures
trained on large-scale structural datasets and DL-predicted tertiary structures"
([[kim-2026-genai-synbio]] p. 5).

## Profile

| Field | Value |
|---|---|
| Architecture | "geometric representation learning with transformer architectures"; no layer counts, parameter counts or further detail given (p. 5) |
| Task | tertiary structure-aware de novo RNA design; demonstrated on de novo generation of fluorescent [[aptamer]] sequences (p. 5) |
| Inputs | not stated; the model is described only as "tertiary structure-aware", so the conditioning input is not spelled out in this source (p. 5) |
| Outputs | de novo RNA sequences; in the reported demonstration, fluorescent aptamers "that maintained fold integrity and ligand responsiveness" (p. 5) |
| Training data | "large-scale structural datasets" plus "DL-predicted tertiary structures"; no dataset name, size or split is given (p. 5) |
| Performance | not stated; no benchmark, accuracy, affinity or fluorescence number is reported in this source (p. 5) |
| Validation details | experimental: "experimental validation confirming activity" of the generated fluorescent aptamers; assay, organism, scale and conditions are not stated (p. 5) |
| Code or weights | not stated in this source |
| Source wording | "RhoDesign represented a key advance toward tertiary structure-aware RNA design, employing geometric representation learning with transformer architectures trained on large-scale structural datasets and DL-predicted tertiary structures. This approach enabled de novo generation of fluorescent aptamers that maintained fold integrity and ligand responsiveness, with experimental validation confirming activity." (p. 5) |
| Classification rationale | `GenAI`: the review places it among "structure-driven generative RNA frameworks" and credits it with "de novo generation" of new aptamer sequences, i.e. a generative model rather than a predictor (p. 5). `experimentally validated` follows the review's own phrase "with experimental validation confirming activity" (p. 5) |

## Key Details

### In [[kim-2026-genai-synbio]] (p. 5)

- The review introduces it as the leading example of "structure-driven generative RNA frameworks", which
  it says "have advanced by leveraging the structural basis of regulatory function", on the grounds that
  regulatory RNA elements "are often defined by their structural conformations, which determine
  functional specificity" (p. 5).
- Two kinds of structural input are named for training: experimentally derived "large-scale structural
  datasets" and deep-learning-predicted tertiary structures (p. 5).
- The demonstrated application is de novo fluorescent [[aptamer]] generation, with the generated
  sequences retaining both fold integrity and ligand responsiveness (p. 5).
- The review frames it against the field's general state: "most advances to date remain computational and
  validated primarily in silico" — RhoDesign is one of the cases where validation went further (p. 5).
- The primary study is cited as reference 140, titled "Deep generative design of RNA aptamers using
  structural predictions" (ref. 140, p. 15) `(ingest observation)`: the review itself gives no further
  detail than the sentences quoted above, so everything else about the model is outside this source.
- No numbers of any kind are reported for RhoDesign in this source — no training-set size, no benchmark
  score, no number of designs tested and no measured activity — so this page has no
  `## Quantitative Data` table `(ingest observation)`.

## Relationships

- **is-a** [[generative-ai]] framework for RNA design
- **uses** [[transformer]] architectures, combined with geometric representation learning (p. 5)
- **produces** [[aptamer]] sequences (de novo fluorescent aptamers, p. 5)
- **contrasts-with** [[ribodiffusion]] (both are structure-conditioned generative RNA models, but
  RiboDiffusion's validation is in silico only)
- **contrasts-with** [[raptgen]] (structure-driven versus sequence-centric generative aptamer design)
- **part-of** [[synthetic-biology]] (presented as a tool for de novo RNA elements in synthetic
  biological systems)

## Sources

- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): "AI-guided design of de novo RNA elements", p. 5;
  reference 140, p. 15
