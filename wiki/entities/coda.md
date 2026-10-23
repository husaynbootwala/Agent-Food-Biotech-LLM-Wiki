---
title: "CODA"
type: entity
category: computational-model
aliases: []
sources: [kim-2026-genai-synbio]
model_class: [Deep Learning]
validation: experimentally validated
code_or_weights_available: Not stated
created: 2026-10-22
updated: 2026-10-22
---

# CODA

**Definition:** A mammalian regulatory-DNA design platform that builds on "CNN-based
sequence-to-transcriptional efficiency prediction derived from MPRA datasets" — a
[[convolutional-neural-network]] trained on [[massively-parallel-reporter-assay]] data — and applies
evolutionary, probabilistic and gradient-based optimization to engineer cell-type-specific
[[enhancer]]s ([[kim-2026-genai-synbio]] p. 7).

## Profile

| Field | Value |
|---|---|
| Architecture | a CNN-based sequence-to-transcriptional-efficiency predictor wrapped in evolutionary, probabilistic and gradient-based optimization strategies; no further architectural detail is given (p. 7) |
| Task | engineer cell-type-specific enhancers that drive transgene expression in mammalian systems (p. 7) |
| Inputs | DNA sequence (the predictor maps sequence to transcriptional efficiency); starting sequences for iterative optimization (p. 7) |
| Outputs | optimized cell-type-specific enhancer sequences (p. 7) |
| Training data | MPRA datasets; the perspective names no specific dataset, size or cell type (p. 7) |
| Performance | not quantified; the perspective reports only that the designed enhancers drive transgene expression "across multiple human cell lines" (p. 7) |
| Validation details | experimental in the cited primary study: enhancers "experimentally validated to drive transgene expression across multiple human cell lines" (p. 7). The cell lines are not named and no expression values, specificity measures or replicate counts are given |
| Code or weights | not stated in this source |
| Source wording | "In mammalian systems, the CODA platform represents a further advance. Building on CNN-based sequence-to-transcriptional efficiency prediction derived from MPRA datasets, CODA implements evolutionary, probabilistic, and gradient-based optimization strategies to engineer cell-type-specific enhancers experimentally validated to drive transgene expression across multiple human cell lines." (p. 7; quoted with the superscript reference markers removed and the PDF line-break hyphenation of "cell-type-specific" restored) |
| Classification rationale | `Deep Learning`, not `GenAI`: the perspective groups CODA under "predictive DL-guided optimization" and says of that class, "Although not explicitly generative, these methods have proven effective in producing functional CREs within synthetic biological systems." The learned component is a predictor used to select and improve sequences; novelty comes from the optimizer, not from a generative model (p. 7). `experimentally validated`: the source states experimental validation in human cell lines (p. 7) |

## Key Details

### In [[kim-2026-genai-synbio]] (§AI-guided design of de novo DNA elements, p. 7)

- The perspective's framing: "predictive DL-guided optimization remains one of the most widely adopted
  approaches for context-specific regulatory DNA design in synthetic biology", with such frameworks
  iteratively refining sequences "through optimization strategies guided by predictive DL models for
  selection and improvement" ([[kim-2026-genai-synbio]] p. 7).
- It states explicitly: "Although not explicitly generative, these methods have proven effective in
  producing functional CREs within synthetic biological systems." (p. 7). CODA therefore sits beside
  rather than inside the generative frameworks the perspective otherwise surveys.
- CODA is presented as "a further advance" in mammalian systems over earlier predictive-DL-guided work on
  yeast promoters (screening, in silico evolution and gradient-based optimization; and simulated
  evolutionary regimes for promoters with targeted expression levels) (p. 7).
- Three optimization strategies are named — evolutionary, probabilistic and gradient-based — each cited
  to a separate primary reference; the perspective does not say how they compare or how they are combined
  (p. 7).
- All of the above is reported second-hand: this is a Perspective citing a primary study, and it gives no
  experimental conditions, no replicate counts and no numeric results for CODA (p. 7).

## Relationships

- **is-a** [[convolutional-neural-network]]-based sequence-to-function predictor used for design
- **trained-on** [[massively-parallel-reporter-assay]] datasets
- **produces** cell-type-specific [[enhancer]]s
- **uses** [[machine-learning]]-guided iterative optimization (evolutionary, probabilistic,
  gradient-based)
- **used-in-process** [[cis-regulatory-element]] design in [[synthetic-biology]]
- **contrasts-with** [[generative-ai]] frameworks such as [[deepseed]] and [[promodgde]]
  ("not explicitly generative", p. 7)

## Sources

- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): §AI-guided design of de novo DNA elements, p. 7
