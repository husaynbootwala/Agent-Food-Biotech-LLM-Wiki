---
title: "Chroma"
type: entity
category: computational-model
aliases: []
sources: [kim-2026-genai-synbio]
model_class: [GenAI]
validation: Not stated
code_or_weights_available: Not stated
created: 2026-10-22
updated: 2026-10-22
---

# Chroma

**Definition:** A "modular generative framework" for [[de-novo-protein-design]] that "allows precise
user-defined control over designs through constraints such as structural features, semantic context, and
natural-language prompts" ([[kim-2026-genai-synbio]] p. 3).

## Profile

| Field | Value |
|---|---|
| Architecture | not stated beyond "modular generative framework", grouped with generative [[diffusion-model]] and [[flow-matching]] frameworks (p. 3) |
| Task | de novo protein design under user-defined control (p. 3) |
| Inputs | user-supplied constraints: structural features, semantic context, and natural-language prompts (p. 3) |
| Outputs | protein designs; the source does not say whether backbones, sequences or both (p. 3) |
| Training data | not stated (p. 3) |
| Performance | not stated; no benchmark, success rate or comparison is reported (p. 3) |
| Validation details | not stated for Chroma itself. The in vitro validated folding and binding reported on p. 3 is attributed to designs from this framework class rather than to Chroma specifically (p. 3) (ingest observation) |
| Code or weights | not stated in this source |
| Source wording | "The modular generative framework Chroma … allows precise user-defined control over designs through constraints such as structural features, semantic context, and natural-language prompts." (p. 3) |
| Classification rationale | `GenAI`: the source calls it a generative framework and lists it among generative diffusion and flow matching frameworks; no architecture is given, so no narrower class can be claimed (p. 3) (ingest inference) |

## Key Details

### In [[kim-2026-genai-synbio]] (p. 3)

- It appears in the same sentence as [[rfdiffusion]] and ProteinSGM, as one of the generative
  [[diffusion-model]] and [[flow-matching]] frameworks behind the "major technical leap" in de novo
  protein design (p. 3).
- Its distinguishing feature in this source is the control interface, not the generator: control is
  exercised through constraints that include natural-language prompts, which makes it the only protein
  framework in the de novo protein section described as prompt-controllable (p. 3; ingest observation).
- The source's framing is that higher controllability and programmability are the critical next step for
  de novo protein design in synthetic biological systems; Chroma is cited as evidence of progress on the
  control side (p. 3).
- Continued fine-tuning is said to have extended the applicability of "these frameworks" to structurally
  and functionally complex proteins, including antibodies — a statement about the class, not about
  Chroma alone (p. 3).
- The source separately notes that zero-shot text-to-protein generation from natural-language prompts
  "without supervised training or class-specific labeled examples has demonstrated early potential"
  (p. 4), a related but separately cited line of work (ingest observation).

## Relationships

- **is-a** generative framework for [[de-novo-protein-design]]
- **contrasts-with** [[rfdiffusion]] (constraint-and-prompt control rather than frame-based steering of a
  fine-tuned [[rosettafold]] denoiser)
- **used-by** [[de-novo-protein-design]]
- **uses** natural-language prompting as a control interface, linking it to
  [[generative-ai]] text-conditioned generation

## Sources

- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): p. 3; p. 4; ref. 67, p. 12
