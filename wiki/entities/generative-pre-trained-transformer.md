---
title: "Generative pre-trained transformer"
type: entity
category: computational-model
aliases: ["GPT", "GPTs"]
sources: [kim-2026-genai-synbio]
model_class: [GenAI, Deep Learning]
validation: both
code_or_weights_available: Not stated
created: 2026-10-22
updated: 2026-10-26
---

# Generative pre-trained transformer

**Definition:** The autoregressive form of the [[transformer]]: a masked transformer stack that predicts
each token from the ones before it, so that sequences are generated one token at a time
([[kim-2026-genai-synbio]] Fig. 2, p. 3; image).

## Profile

| Field | Value |
|---|---|
| Architecture | input tokens `<start>`, x₁ … x_N → "Embedding" with positional encoding → a "Masked transformer layer" stack (× M) → per-position "LSM" (Linear-Softmax) → output tokens y₁ … y_{N+1} (Fig. 2, p. 3; image) |
| Task | generate biological sequences token by token: amino acids (p. 4) and RNA (p. 6). The article does not describe DNA regulatory element design or genome generation as GPT-style `(ingest observation)` |
| Inputs | a token prefix; in conditioned use, a fine-tuning corpus defining the target family (e.g. CRISPR operons for [[progen2]], p. 8) |
| Outputs | sequences sampled autoregressively (Fig. 2, p. 3) |
| Training data | "large-scale pretraining" corpora, which "give rise to generative foundation models" (Fig. 2 caption, p. 3) |
| Performance | not quantified for the architecture itself |
| Validation details | both: [[progen2]]-generated Cas9-like effectors "functioned effectively in human cells" (p. 8), while GPT-style RNA generation is partly computational (p. 6) |
| Code or weights | not stated |
| Source wording | "Autoregressive PLMs, such as those based on generative pre-trained transformer (GPT) architectures, sequentially predict amino acids to produce coherent, functional sequences" ([[kim-2026-genai-synbio]] pp. 3–4) |
| Classification rationale | `GenAI` (sampling new sequences is its only purpose here) and `Deep Learning`; the source names "autoregressive language models such as generative pre-trained transformers (GPTs)" as one kind of generative foundation model, so GPTs are a subset of autoregressive language models rather than the same thing (Fig. 1 box 2, p. 2; Fig. 2 caption, p. 3) |

## Key Details

### In [[kim-2026-genai-synbio]] (pp. 2–8)

- GPT-style models are the article's main *sequence*-generating architecture, opposite diffusion for
  structures: autoregressive PLMs "sequentially predict amino acids to produce coherent, functional
  sequences, exemplified by the ProGen family" (p. 4; see [[progen2]]).
- The same architecture is applied to RNA: "GPT-style autoregressive frameworks generate RNA sequences
  token by token, enabling the design of functional RNAs such as rRNAs and protein-binding RNAs, with
  potential applications in engineered RNA-protein interaction modules" (p. 6).
- **Not extended to DNA or genomes by the article.** The regulatory-DNA frontier is described as
  "genomic language models trained on large-scale genomic corpora to generate de novo regulatory DNA
  sequences with defined functional profiles" (p. 7), and the [[genomic-foundation-model]] section
  describes [[evo]] and [[evo-2]] without calling either GPT-style (p. 9). Nothing on this page claims
  those models are GPTs `(ingest observation)`.
- Fig. 1 places "Autoregressive language models" among the three types of generative foundation model,
  beside "Masked language models (via transfer learning)" and "Diffusion-based language models"
  (Fig. 1 box 2, p. 2; image). GPTs are the article's example *within* that class — "autoregressive
  language models such as generative pre-trained transformers (GPTs)" (Fig. 2 caption, p. 3) — not a
  synonym for it, which is why "autoregressive language model" is not an alias of this page
  `(ingest observation)`.
- The strongest validated result built on this architecture in the article is [[opencrispr-1]], from a
  fine-tuned [[progen2]] — the only one the article reports as tested in cells (p. 8; ingest
  observation).

## Relationships

- **is-a** [[transformer]] in its autoregressive, decoder-only form
- **used-by** [[progen2]] (named as the exemplar of GPT-architecture PLMs, p. 4) and [[gemorna]], whose
  decoder-only UTR model falls inside the reference group (160–164) the article calls "GPT-style
  autoregressive frameworks" (p. 6). [[evo]] and [[evo-2]] are **not** listed: the article never
  describes either as GPT-style `(ingest observation)`
- **part-of** [[biological-foundation-model]]s
- **contrasts-with** masked language modelling ([[esm]]) and [[diffusion-model]]-based generation
- **produces** protein, RNA and DNA sequences

## Sources

- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): pp. 3, 4, 6, 7, 8; Figs. 1–2, pp. 2–3
