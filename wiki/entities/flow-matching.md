---
title: "Flow matching"
type: entity
category: computational-model
aliases: ["discrete flow matching"]
sources: [kim-2026-genai-synbio]
model_class: [GenAI, Deep Learning]
validation: computational only
code_or_weights_available: Not stated
created: 2026-10-22
updated: 2026-10-23
---

# Flow matching

**Definition:** A generative modelling framework the source pairs with diffusion throughout, used for
protein structure and sequence generation and for conditional design of DNA regulatory elements
([[kim-2026-genai-synbio]] pp. 3, 4, 7).

## Profile

| Field | Value |
|---|---|
| Architecture | not stated; the article names flow matching only as a framework class alongside diffusion, and refers readers to reviews for the architectures themselves (pp. 3, 4; Fig. 1 box 2, p. 2; image). Fig. 2, which draws the four generative families, has no flow-matching panel `(ingest observation)` |
| Task | protein backbone and binder generation (p. 3); sequence-structure co-design (p. 4); guided, context-aware design of cis-regulatory elements (p. 7) |
| Inputs | not stated beyond the conditioning signals shared with diffusion — symmetries, binding sites, functional motifs, functional properties (pp. 3, 7) |
| Outputs | protein structures and sequences; DNA regulatory sequences (pp. 3, 4, 7) |
| Training data | not stated |
| Performance | not stated; no flow-matching result is quantified in this source |
| Validation details | computational only as reported here: the frameworks that use it "remain primarily computationally validated", and sequence-structure co-design approaches "remain early in development, with limited experimental validation and narrow biological scope" (pp. 4, 7) |
| Code or weights | not stated |
| Source wording | "A major technical leap has emerged with generative diffusion and flow matching frameworks"; "Sequence-centric and emerging sequence-structure co-design frameworks are rapidly evolving through integration with discrete diffusion and discrete flow matching" (pp. 3, 4) |
| Classification rationale | `GenAI` and `Deep Learning`: Fig. 1 lists "Diffusion and flow matching models" together as one of the four "Deep generative models" in its box 2 (Fig. 1, p. 2; image), and the text calls them a generative framework class (pp. 3, 4) |

## Key Details

### In [[kim-2026-genai-synbio]] (pp. 3, 4, 7)

- Flow matching is introduced as part of the same "major technical leap" as diffusion, in the sentence
  that names [[rfdiffusion]], ProteinSGM and [[chroma]] (p. 3).
- In sequence design it appears as "discrete flow matching", one of the two routes beyond autoregressive
  generation, the other being discrete diffusion (p. 4).
- For DNA it is credited, with diffusion, for the move "beyond unconditional generation toward guided,
  context-aware CRE design conditioned on functional properties" — "a significant architectural advance
  toward programmable DNA regulatory element design", though "most remain primarily computationally
  validated" (p. 7).
- The article never separates flow matching from diffusion in its assessments, so no claim here is about
  flow matching alone `(ingest observation)`.

## Relationships

- **is-a** deep generative model, grouped with [[diffusion-model]] throughout this source
- **contrasts-with** autoregressive generation ([[generative-pre-trained-transformer]])
- **used-in-process** [[de-novo-protein-design]] and [[cis-regulatory-element]] design
- **contrasts-with** [[rfdiffusion]]: the source names it inside the "generative diffusion … and flow
  matching … frameworks such as RFdiffusion, ProteinSGM, and Chroma" sentence (p. 3), but describes
  RFdiffusion's own mechanism only as diffusion — denoising a fine-tuned [[rosettafold]] — so no
  flow-matching use by RFdiffusion is stated `(ingest observation)`
- **contrasts-with** [[chroma]]: named in the same sentence (p. 3), but the source describes it only as
  "the modular generative framework Chroma", controlled through structural, semantic and natural-language
  constraints, and never says which of the two mechanisms it uses `(ingest observation)`

## Sources

- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): pp. 3, 4, 7; Fig. 1, p. 2
