---
title: "Massively parallel reporter assay"
type: entity
category: analytical-method
aliases: ["MPRA"]
sources: [kim-2026-genai-synbio]
created: 2026-10-22
updated: 2026-10-23
---

# Massively parallel reporter assay

**Definition:** A high-throughput reporter assay whose datasets supply the sequence-to-function
training data for AI-guided regulatory design; the article refers to it only as "massively parallel
reporter assay (MPRA) datasets" paired with a predictor of activity
([[kim-2026-genai-synbio]] p. 5).

## Key Details

### In [[kim-2026-genai-synbio]] (pp. 5, 7, 10)

- **Training data for RNA element design.** "In mammalian systems, [a study] used massively parallel
  reporter assay (MPRA) datasets with a CNN-based activity predictor in a GAN-based iterative
  framework to produce short fragments (25 or 50 nt) within 5′ UTRs that enhanced translation of a
  gene-editing enzyme in human cells" (p. 5; see the table below). See [[untranslated-region]],
  [[convolutional-neural-network]], [[generative-adversarial-network]].
- **Training data for DNA element design.** "Building on CNN-based sequence-to-transcriptional
  efficiency prediction derived from MPRA datasets, CODA implements evolutionary, probabilistic, and
  gradient-based optimization strategies to engineer cell-type-specific enhancers experimentally
  validated to drive transgene expression across multiple human cell lines" (p. 7). See [[coda]],
  [[enhancer]].
- **What it is used to measure, in this article.** Only two read-outs are named for MPRA data:
  element "activity" (p. 5) and "transcriptional efficiency" (p. 7). The article gives no protocol,
  library size, barcode or sequencing detail, no cell types and no values `(ingest observation)`.
- **Its role in the article's framing.** MPRA data is the reason the article can call these
  frameworks "function-guided": "Functionally annotated high-throughput datasets have advanced
  sequence-to-function-guided RNA design, enabling the creation of RNA elements within synthetic
  biological systems" (p. 5). The same point is made for DNA, where "high-throughput functional
  assays" are listed among the resources that "generated detailed maps of regulatory landscapes
  across diverse biological contexts" (p. 6).
- **Proposed as a validation platform.** Among the article's "promising directions" for scalable,
  programmable experimental validation are "high-throughput functional assays", with [[cell-free-protein-synthesis|cell-free]]
  systems and automated or semi-automated experimental platforms (p. 10). The article does not name
  MPRA in that sentence; MPRA is the instance of such an assay it names elsewhere
  `(ingest inference)`.
- **The bottleneck it is meant to relieve.** "In silico evaluation typically provides preliminary
  guidance, but high model scores often correlate poorly with in vitro or in vivo performance in
  biological contexts. Experimental validation therefore remains indispensable" (p. 10).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Length of 5′ UTR fragments designed from MPRA data | 25 or 50 | nt | not stated (human cells) | not stated | MPRA-derived training data; gene-editing enzyme as reporter; no other conditions stated | [[kim-2026-genai-synbio]] p. 5 |

## Relationships

- **used-by** [[coda]] and the GAN-based 5′ UTR framework, as their source of functional training
  data (pp. 5, 7)
- **used-in-process** design of [[untranslated-region]]s and [[enhancer]]s (pp. 5, 7)
- **measured-by** — it is itself the measurement; the read-outs named are element activity and
  transcriptional efficiency (pp. 5, 7)
- **part-of** the scalable validation platforms the article proposes, alongside cell-free systems and
  automated experimental platforms (p. 10)
- **contrasts-with** in silico evaluation, whose scores "often correlate poorly with in vitro or in
  vivo performance" (p. 10)

## Sources

- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): pp. 5–7; p. 10
