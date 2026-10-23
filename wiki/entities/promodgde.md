---
title: "PromoDGDE"
type: entity
category: computational-model
aliases: []
sources: [kim-2026-genai-synbio]
model_class: [GenAI, Hybrid]
validation: experimentally validated
code_or_weights_available: Not stated
created: 2026-10-22
updated: 2026-10-22
---

# PromoDGDE

**Definition:** An iterative [[promoter]] design framework "combining diffusion-GAN-based generation with
reinforcement learning and evolutionary optimization", which "enabled the design of promoters with
targeted expression strengths in E. coli and Saccharomyces cerevisiae, achieving over 60% experimental
success" ([[kim-2026-genai-synbio]] p. 7).

## Profile

| Field | Value |
|---|---|
| Architecture | diffusion-GAN-based generation coupled with reinforcement learning and evolutionary optimization; no further architectural detail is given (p. 7) |
| Task | de novo design of promoters with targeted (user-defined) expression strengths (p. 7) |
| Inputs | not stated; the perspective says only that such frameworks pursue "user-defined design objectives" (p. 7) |
| Outputs | synthetic promoter sequences with targeted expression strengths (p. 7) |
| Training data | not stated |
| Performance | "over 60% experimental success" for designed promoters in [[escherichia-coli]] and [[saccharomyces-cerevisiae]]; the success criterion is not defined (p. 7) — see Quantitative Data |
| Validation details | experimental in the cited primary study, in *E. coli* and *S. cerevisiae*; the number of designs tested, the expression readout, the target strengths and the conditions are not stated (p. 7) |
| Code or weights | not stated in this source |
| Source wording | "PromoDGDE exemplifies this approach, combining diffusion-GAN-based generation with reinforcement learning and evolutionary optimization. This framework enabled the design of promoters with targeted expression strengths in E. coli and Saccharomyces cerevisiae, achieving over 60% experimental success." (p. 7; quoted with the superscript reference marker removed) |
| Classification rationale | `GenAI` and `Hybrid`: the generative core is a diffusion–GAN that produces new sequence, but the framework as described is explicitly a combination of generative modelling with reinforcement learning and evolutionary optimization, so no single class covers it (p. 7). `experimentally validated`: the source reports an experimental success rate in two hosts (p. 7) |

## Key Details

### In [[kim-2026-genai-synbio]] (§AI-guided design of de novo DNA elements, p. 7)

- The perspective introduces PromoDGDE as the exemplar of a newer class of "iterative evolutionary
  frameworks … coupling generative modeling with optimization strategies, integrating de novo sequence
  generation and iterative refinement to achieve user-defined design objectives"
  ([[kim-2026-genai-synbio]] p. 7).
- It therefore sits between two neighbours in the same section: the purely generative conditional-GAN
  route ([[deepseed]], p. 6) and purely predictive-model-guided optimization ([[coda]], p. 7).
- Both a prokaryotic and a eukaryotic host are covered by the same framework: *E. coli* and
  *S. cerevisiae* (p. 7).
- The reported "over 60% experimental success" is the only quantitative claim the perspective makes about
  any [[cis-regulatory-element]] design framework in this section (p. 7); what counts as a success is not
  defined (ingest observation).
- All of the above is reported second-hand: this is a Perspective citing a primary study, and it gives no
  experimental conditions and no replicate counts (p. 7).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Experimental success rate of designed [[promoter]]s | over 60 | % | [[escherichia-coli]]; [[saccharomyces-cerevisiae]] | not stated | success criterion, target expression strengths, readout and n not stated; reported second-hand from a cited primary study | [[kim-2026-genai-synbio]] p. 7 |

## Relationships

- **is-a** [[diffusion-model]]–[[generative-adversarial-network]] hybrid generator with iterative
  optimization
- **uses** [[machine-learning]] (reinforcement learning) and evolutionary optimization for refinement
- **produces** synthetic [[promoter]]s with targeted expression strengths
- **validated-by** experiments in [[escherichia-coli]] and [[saccharomyces-cerevisiae]]
- **used-in-process** [[cis-regulatory-element]] design in [[synthetic-biology]]
- **extends** the conditioned-generation route exemplified by [[deepseed]]
- **contrasts-with** [[coda]] (generative plus optimization vs. predictive-model-guided optimization)

## Sources

- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): §AI-guided design of de novo DNA elements, p. 7
