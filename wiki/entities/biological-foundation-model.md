---
title: "Biological foundation model"
type: entity
category: concept
aliases: ["biological foundational model", "generative biological foundation model"]
sources: [kim-2026-genai-synbio]
created: 2026-10-22
updated: 2026-10-22
---

# Biological foundation model

**Definition:** A model "pre-trained on extensive corpora of biological sequences and structures through
self-supervised learning without labels", which thereby captures "the generalizable regulatory,
biophysical, chemical, and evolutionary 'grammar' underlying the biological language of living systems,
providing increasingly powerful priors for generative AI" ([[kim-2026-genai-synbio]] §Introduction, p. 1).

## Key Details

### In [[kim-2026-genai-synbio]] (pp. 1–9)

- The defining move is the transfer of the large-language-model recipe to biology: these models are
  "Inspired by large language models (LLMs) in natural-language processing" and have "further accelerated
  this transition" from inference to creation (p. 1).
- What they contribute to generative design is a *prior*, not a design: "Generative biological foundation
  models leverage these learned representations to provide strong priors for generative design tasks"
  (Fig. 1 caption, p. 2).
- Three families are treated separately in the article, one per alphabet:
  - [[protein-language-model]]s, including [[esm]] and [[progen2]] (pp. 3–4);
  - [[rna-foundation-model]]s, "Pre-trained on massive transcriptomic datasets", which "capture sequence,
    structural, and evolutionary grammars embedded in large-scale RNA data" (p. 5);
  - [[genomic-foundation-model]]s, which "enable long-range sequence modeling at single-nucleotide
    resolution" (p. 9).
- Not all of them generate. The article repeatedly separates predictive from generative foundation
  models: predictive RNA foundation models are "Although not explicitly generative … demonstrated
  design-guiding potential" (p. 5), and "most GFMs focus on predictive and annotation tasks rather than
  the generative objectives central to this perspective", though "they establish the representational
  foundations upon which genome-scale generative modeling is being built" (p. 9).
- Fig. 1 distinguishes "Deep generative models" from "Generative foundation models", the latter split
  into masked language models (via [[transfer-learning]]), autoregressive language models and
  diffusion-based language models (Fig. 1, p. 2; image).
- Their limits are the data they are pre-trained on: genomic corpora carry "bias toward reference species
  and overrepresentation of non-coding or repetitive regions that obscure rare yet functionally important
  signals", so that "many synthetic sequences, while statistically coherent, still lack complete
  biological functionality" (pp. 9–10).

## Relationships

- **is-a** pre-trained model class within [[generative-ai]]
- **uses** [[transformer]] architectures and self-supervised pre-training
- **part-of** [[protein-language-model]]s, [[rna-foundation-model]]s, [[genomic-foundation-model]]s
- **used-in-process** [[de-novo-protein-design]] and [[cis-regulatory-element]] design
- **uses** [[transfer-learning]] to reach specific biological contexts

## Sources

- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): §Introduction, p. 1; pp. 3, 4, 5, 9, 10;
  Fig. 1, p. 2
