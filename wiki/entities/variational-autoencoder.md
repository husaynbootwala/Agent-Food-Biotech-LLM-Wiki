---
title: "Variational autoencoder"
type: entity
category: computational-model
aliases: ["VAE", "VAEs"]
sources: [kim-2026-genai-synbio]
model_class: [GenAI, Deep Learning]
validation: Not stated
code_or_weights_available: Not stated
created: 2026-10-22
updated: 2026-10-22
---

# Variational autoencoder

**Definition:** A deep generative model that encodes an input into a latent space and decodes a sample
from it back into an output, listed by this source as one of the four deep generative model families
underpinning generative biological design ([[kim-2026-genai-synbio]] Fig. 2, p. 3; image).

## Profile

| Field | Value |
|---|---|
| Architecture | input **X** → "Encoder" → latent space **Z** → "Decoder" → output **X'**, drawn as a symmetric encoder-decoder pair around a latent code (Fig. 2, p. 3; image) |
| Task | not stated for VAEs specifically; the figure caption gives the shared task of the family — generating "de novo synthetic biological sequences, structures, and compositions within higher-order systems designed for context-specific functionality and modularity" (Fig. 2, p. 3) |
| Inputs | not stated beyond the schematic's **X** |
| Outputs | not stated beyond the schematic's **X'** |
| Training data | not stated |
| Performance | not stated — this source names no VAE-based biological design result |
| Validation details | n/a (no VAE application is described in this source) |
| Code or weights | not stated |
| Source wording | "Deep generative models encompass variational autoencoders (VAEs), generative adversarial networks (GANs), autoregressive models such as sequence-to-sequence (seq2seq) encoder-decoder transformers, and diffusion models" (Fig. 2 caption, p. 3) |
| Classification rationale | `GenAI` and `Deep Learning`: the source groups VAEs with GANs, autoregressive transformers and diffusion models as the deep generative families, and the schematic is a trained neural encoder-decoder (Fig. 2, p. 3) |

## Key Details

### In [[kim-2026-genai-synbio]] (Fig. 2, p. 3)

- VAEs appear only in the taxonomy: they head the list of deep generative models in the Fig. 1 panel
  ("Variational autoencoders") and get their own schematic in Fig. 2, but the body text describes no
  VAE-based design of a protein, RNA or DNA element anywhere in the article `(ingest observation)`.
- The article directs readers elsewhere for the architectures themselves: "For in-depth discussion of
  these architectures and their strengths and limitations, we direct readers to several comprehensive
  reviews" (Fig. 2 caption, p. 3).
- This is a notable absence rather than a claim: of the four families, VAEs are the only one with no
  worked example in the article, while GANs, diffusion models and autoregressive transformers each carry
  several `(ingest inference)`.

## Relationships

- **is-a** deep generative model, alongside [[generative-adversarial-network]], [[diffusion-model]] and
  autoregressive [[transformer]] models
- **extends** [[autoencoder]] (the non-generative encoder-decoder already in this wiki)
- **used-in-process** [[generative-ai]]-driven design, as part of the article's taxonomy

## Sources

- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): Fig. 1, p. 2; Fig. 2, p. 3
