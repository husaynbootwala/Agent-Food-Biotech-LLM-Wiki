---
title: "Protein inpainting"
type: entity
category: engineering-method
aliases: ["inpainting"]
sources: [kim-2026-genai-synbio]
created: 2026-10-22
updated: 2026-10-23
---

# Protein inpainting

**Definition:** The "reconstruction of masked backbone regions around predefined motifs to create
functional scaffolds (inpainting)" ([[kim-2026-genai-synbio]] p. 2).

## Key Details

### In [[kim-2026-genai-synbio]] (pp. 2–3)

- **One of two founding developments.** The article names inpainting and hallucination as the "key
  developments" of the early structure-centric frameworks, contrasting them in one sentence:
  hallucination is "the generation of new protein backbones from minimal functional or geometric
  constraints", inpainting the "reconstruction of masked backbone regions around predefined motifs to
  create functional scaffolds" (p. 2). So the two differ in their starting point — minimal constraints
  versus a motif that must be kept. See [[protein-hallucination]].
- **What it was built on.** These frameworks "were supported by DL-based sequence-to-structure
  prediction models and structure-to-sequence inverse folding frameworks such as ProteinMPNN and
  LigandMPNN" (p. 2). See [[inverse-folding]], [[proteinmpnn]]; LigandMPNN is mentioned without a
  page.
- **A complementary strategy.** "Protein surface fingerprint-based frameworks complement
  backbone-centered strategies by leveraging geometric and chemical features of molecular surfaces to
  capture recognition interfaces" (p. 2).
- **What the early frameworks delivered.** They "laid the foundation for de novo generation of
  structurally complex and functionally robust proteins, with growing promise for synthetic biology
  applications" (p. 2). No experimental result is attributed to inpainting itself.
- **Not an inpainting result.** The validated human-cell binders in the same paragraph belong to the
  surface fingerprint strategy, not to inpainting: "Protein surface fingerprint-based frameworks
  complement backbone-centered strategies … These approaches have enabled the design of protein binders
  targeting complex molecules such as immune checkpoint receptors, with validated binding demonstrated in
  human cells" (pp. 2–3). "These approaches" and the trailing reference (60) point to the surface
  fingerprint frameworks (refs 58–60) `(ingest observation)`. See [[protein-binder]].
- **Hallucination reappears later, inpainting does not.** An "automated one-shot protein binder design
  framework" integrates "hallucination-based backbone generation" with optimization for stability and
  solubility (p. 3); the article names no later framework built on inpainting
  `(ingest observation)`.
- **What is not stated.** The article gives no masking strategy, model, motif class, success rate or
  any other detail of inpainting beyond the definition sentence, and reports no numbers for it, so
  this page carries no `## Quantitative Data` table.

## Relationships

- **part-of** [[de-novo-protein-design]], as one of its two founding structure-centric methods (p. 2)
- **contrasts-with** [[protein-hallucination]]: inpainting starts from predefined motifs and masked
  backbone regions, hallucination from minimal functional or geometric constraints (p. 2)
- **uses** [[inverse-folding]] frameworks such as [[proteinmpnn]] to convert generated backbones into
  sequences (p. 2)
- **part-of** the early structure-centric frameworks that "laid the foundation for de novo generation of
  structurally complex and functionally robust proteins" (p. 2); the article reports no experimental
  validation for inpainting itself

## Sources

- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): pp. 2–3
