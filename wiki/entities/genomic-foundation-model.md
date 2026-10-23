---
title: "Genomic foundation model"
type: entity
category: concept
aliases: ["GFM", "GFMs", "genomic language model"]
sources: [kim-2026-genai-synbio]
created: 2026-10-22
updated: 2026-10-23
---

# Genomic foundation model

**Definition:** "genomic language models, or genomic foundation models (GFMs), pre-trained on massive
genomic datasets"; they "enable long-range sequence modeling at single-nucleotide resolution, capturing
high-dimensional dependencies and the evolutionary grammars that govern genome function"
([[kim-2026-genai-synbio]] p. 9).

## Key Details

### In [[kim-2026-genai-synbio]] (pp. 9–10)

- Why the genome needs them: regulatory interactions "are highly nonlinear and often long range —
  enhancers, repressors, and insulators can influence gene expression across distances of up to 100 kb",
  and vary "across environmental conditions, developmental stages, and cell types", giving "a multimodal
  and multiscale" information space that "conventional approaches struggle to model" (p. 9).
- **Predictive GFMs.** "most GFMs adopt transformer-based BERT architectures trained with MLM objectives,
  exemplified by DNABERT and related models", extended "through multi-species training and joint learning
  of nucleotide and amino acid sequences" (p. 9). Architectures named as scaling solutions — Enformer,
  Hyena and StripedHyena, Mamba — "further enhance scalability for genome-wide modeling of long-range
  dependencies while mitigating computational constraints" (p. 9). All stay plain-text mentions.
- The article is explicit that most of the class is not generative: "Although most GFMs focus on
  predictive and annotation tasks rather than the generative objectives central to this perspective, they
  establish the representational foundations upon which genome-scale generative modeling is being built"
  (p. 9).
- **Generative GFMs** "represent a major advance for synthetic biology by enabling the de novo
  construction of genomes with coherent architecture and functional potential", the representative
  examples being [[evo]] and [[evo-2]] (p. 9).
- Training resources named: sequence repositories, genome-based taxonomy databases and consortia —
  NCBI-Genome, ENCODE and the Genome Taxonomy Database (p. 9).
- The limits are stated twice and sharply: current models "have yet to reconcile fine-grained regulatory
  codes with long-range interactions or to fully capture the context-dependent constraints that shape
  genome function across cell types and developmental stages"; expanding datasets bring "bias toward
  reference species and overrepresentation of non-coding or repetitive regions"; and consequently "many
  synthetic sequences, while statistically coherent, still lack complete biological functionality"
  (pp. 9–10).
- Validation is the other limit: "While short synthetic bacteriophage genomes have been successfully
  designed and validated, comparable success with larger and more complex prokaryotic or eukaryotic
  genomes has yet to be achieved" (p. 10).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Range over which enhancers, repressors and insulators influence gene expression | up to 100 | kb | not stated | not stated | the article notes these interactions vary with environmental conditions, developmental stages and cell types | [[kim-2026-genai-synbio]] p. 9 |

## Relationships

- **is-a** [[biological-foundation-model]], the genome case
- **uses** [[transformer]] architectures with masked language modelling, "exemplified by DNABERT and
  related models" (p. 9). The article names no generation mechanism for the generative GFMs
  [[evo]] and [[evo-2]] and never calls either GPT-style, so no
  [[generative-pre-trained-transformer]] relation is recorded `(ingest observation)`
- **used-by** [[evo]], [[evo-2]]
- **produces** [[synthetic-genome]]s and [[cis-regulatory-element]]s
- **trained-on** large genomic corpora (NCBI-Genome, ENCODE, the Genome Taxonomy Database)

## Sources

- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): pp. 7, 9, 10
