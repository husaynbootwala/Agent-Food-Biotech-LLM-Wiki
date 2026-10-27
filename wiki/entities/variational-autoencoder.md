---
title: "Variational autoencoder"
type: entity
category: computational-model
aliases: ["VAE", "VAEs"]
sources: [kim-2026-genai-synbio, ullah-2026-enzyme-engineering, ren-2026-protein-generation]
model_class: [GenAI, Deep Learning]
validation: computational only
code_or_weights_available: Not stated
created: 2026-10-22
updated: 2026-10-26
---

# Variational autoencoder

**Definition:** A deep generative model that encodes an input into a latent space and decodes a sample
from it back into an output, listed by this source as one of the four deep generative model families
underpinning generative biological design ([[kim-2026-genai-synbio]] Fig. 2, p. 3; image).

## Profile

| Field | Value |
|---|---|
| Architecture | [[kim-2026-genai-synbio]]: input **X** → "Encoder" → latent space **Z** → "Decoder" → output **X'**, drawn as a symmetric encoder-decoder pair around a latent code (Fig. 2, p. 3; image) |
| Task | [[kim-2026-genai-synbio]]: not stated for VAEs specifically; the figure caption gives the shared task of the family — generating "de novo synthetic biological sequences, structures, and compositions within higher-order systems designed for context-specific functionality and modularity" (Fig. 2, p. 3) |
| Inputs | not stated beyond the schematic's **X** ([[kim-2026-genai-synbio]] Fig. 2, p. 3); enzyme sequence libraries in [[ullah-2026-enzyme-engineering]] (Table 2, p. 11) |
| Outputs | not stated beyond the schematic's **X'** ([[kim-2026-genai-synbio]]); "diverse enzyme variants with tailored properties" in [[ullah-2026-enzyme-engineering]] (Table 2, p. 11) |
| Training data | not stated by [[kim-2026-genai-synbio]] or [[ullah-2026-enzyme-engineering]]. [[ren-2026-protein-generation]] trained its conditional VAE baseline on 157 890 protein sequences with 50 GO labels (§Comparative analysis, p. 8; Table 1, p. 10) |
| Performance | not stated by [[kim-2026-genai-synbio]], which names no VAE-based biological design result, nor by [[ullah-2026-enzyme-engineering]], which gives the tool class capabilities without a metric (Table 2, p. 11). [[ren-2026-protein-generation]] is the only source that measures one (ingest observation): its CVAE baseline came last of five on every metric, MMD 0.232 and MRR 0.301 (Table 1, p. 10) |
| Validation details | no VAE application is described in [[kim-2026-genai-synbio]], and [[ullah-2026-enzyme-engineering]] reports none either (Table 2, p. 11). [[ren-2026-protein-generation]] validates computationally only, by distributional metrics on generated sequences (Table 1, p. 10) |
| Code or weights | not stated in any of the three sources |
| Source wording | [[kim-2026-genai-synbio]]: "Deep generative models encompass variational autoencoders (VAEs), generative adversarial networks (GANs), autoregressive models such as sequence-to-sequence (seq2seq) encoder-decoder transformers, and diffusion models" (Fig. 2 caption, p. 3) |
| Classification rationale | `GenAI` and `Deep Learning`: [[kim-2026-genai-synbio]] groups VAEs with GANs, autoregressive transformers and diffusion models as the deep generative families, and the schematic is a trained neural encoder-decoder (Fig. 2, p. 3) |
| Sources reviewed | [[kim-2026-genai-synbio]], [[ullah-2026-enzyme-engineering]], [[ren-2026-protein-generation]] |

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

### In [[ullah-2026-enzyme-engineering]] (§4, p. 9; §4.2, p. 10; Table 1, p. 4; Table 2, p. 11)

- **Tabulated together with GANs as one tool class**, "GANs & Variational Autoencoders (VAEs)", for
  "De novo generation of enzyme sequence libraries; latent-space exploration of structure−function
  relationships; generating diverse enzyme variants with tailored properties", by a
  "Generator−discriminator adversarial training (GANs) or encoder−decoder probabilistic framework
  (VAEs); learn coevolutionary patterns" (Table 2, p. 11). See [[generative-adversarial-network]].
- **Named among the generative families used in enzyme design:** "Generative AI modeling approaches,
  comprising variational autoencoders (VAEs), generative adversarial networks (GANs), and diffusion
  models, are used in enzyme design and development" (§4, p. 9).
- Table 1 lists VAEs among the key tools of ML-guided engineering (p. 4), and Fig. 5 puts
  "Generative AI Model (VAE / GAN / Diffusion)" at the head of its de novo pipeline — a pipeline that
  differs from the one §4.2 describes ([[extracted/ullah-2026-enzyme-engineering/gaps.md|gaps]] item 7).

### In [[ren-2026-protein-generation]] (§Comparative analysis, pp. 7–8; Table 1, p. 10)

- **A conditional VAE as benchmark baseline:** "CVAE [33]: This model is a Conditional VAE designed for
  protein sequences. We adapted the model to accommodate the 50 labels pertinent to our problem setting
  and conducted a Bayesian optimization search for the best hyperparameters"
  (§Comparative analysis, p. 7). See [[bayesian-optimization]].
- **It came last of the five models compared**, on similarity (MMD 0.232 against 0.034–0.048 for the
  others), on conditional consistency (MRR 0.301) and on distance (0.145) (Table 1, p. 10).
- **Its failure mode is named as excess, not deficit.** Where the GAN and language-model baselines
  "produce sequences with significantly lower diversity", the CVAE gives "excessively high diversity
  (CAVE), which may indicate inferior performance in terms of similarity and conditional consistency" —
  its average entropy difference, +0.247, is the only large positive value in the table
  (§Comparative analysis, p. 8; Table 1, p. 10). "CAVE" is a misspelling of CVAE in that sentence
  ([[extracted/ren-2026-protein-generation/gaps.md|gaps]] item 10; ingest observation).
- This is the only quantitative comparison of a VAE against other generative families anywhere in the
  wiki (ingest observation).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| MMD (similarity); MRR (conditional consistency), CVAE baseline | 0.232; 0.301 | dimensionless | n/a (sequence datasets) | in silico | 157 890 sequences, 50 GO labels; Bayesian hyperparameter search; lower MMD and higher MRR are better | [[ren-2026-protein-generation]] Table 1, p. 10 |
| AED (diversity); distance, CVAE baseline | 0.247; 0.145 | dimensionless | n/a (sequence datasets) | in silico | as above; read by the authors as excessively high diversity | [[ren-2026-protein-generation]] Table 1, p. 10 |

## Relationships

- **is-a** deep generative model, alongside [[generative-adversarial-network]], [[diffusion-model]] and
  autoregressive [[transformer]] models
- **extends** [[autoencoder]] (the non-generative encoder-decoder already in this wiki)
- **used-in-process** [[generative-ai]]-driven design, as part of the article's taxonomy
- **contrasts-with** [[proteinrg]], [[proteogan]], [[oplgan]] and [[progen2]], against which a
  conditional VAE is benchmarked in [[ren-2026-protein-generation]] (Table 1, p. 10)
- **measured-by** [[maximum-mean-discrepancy]] and [[mean-reciprocal-rank]] in that benchmark

## Sources

- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): Fig. 1, p. 2; Fig. 2, p. 3
- [[ullah-2026-enzyme-engineering]] (`10 AI driven biocatalyst design.pdf`): §4, p. 9; §4.2, p. 10; Table 1, p. 4; Table 2, p. 11; Fig. 5, p. 9
- [[ren-2026-protein-generation]] (`11 data scarcity in LLMs.pdf`): §Comparative analysis, pp. 7–8;
  Table 1, p. 10
