---
title: "DeepSEED"
type: entity
category: computational-model
aliases: []
sources: [kim-2026-genai-synbio]
model_class: [GenAI]
validation: experimentally validated
code_or_weights_available: Not stated
created: 2026-10-22
updated: 2026-10-22
---

# DeepSEED

**Definition:** A conditional [[generative-adversarial-network]] that designs synthetic [[promoter]]s
"by optimizing flanking sequences around transcription factor binding sites conditioned on user-defined
seed elements" ([[kim-2026-genai-synbio]] p. 6).

## Profile

| Field | Value |
|---|---|
| Architecture | a conditional GAN; the perspective gives no further architectural detail (p. 6) |
| Task | design synthetic promoters by optimizing the flanking sequence around transcription factor binding sites, conditioned on user-defined seed elements (p. 6) |
| Inputs | user-defined seed elements, including transcription factor binding sites (p. 6) |
| Outputs | synthetic prokaryotic and eukaryotic small-molecule-inducible promoter sequences (p. 6) |
| Training data | not stated |
| Performance | not quantified; the perspective reports only that the approach "captures promoter regulatory grammar" and enables inducible promoter design (p. 6) |
| Validation details | experimental in the cited primary study: "validated in E. coli and human cells" (p. 6). Inducer, expression readout, number of designs and success rate are not stated; the human cell lines are not named |
| Code or weights | not stated in this source |
| Source wording | "Conditional GANs represented an early step in this direction. DeepSEED, for example, designs synthetic promoters by optimizing flanking sequences around transcription factor binding sites conditioned on user-defined seed elements. This approach captures promoter regulatory grammar and enables the design of prokaryotic and eukaryotic small-molecule-inducible synthetic promoters, validated in E. coli and human cells." (p. 6; quoted with the superscript reference marker removed) |
| Classification rationale | `GenAI`: a conditional GAN that generates new promoter sequence rather than scoring existing ones (p. 6). `experimentally validated`: the source states validation in [[escherichia-coli]] and human cells (p. 6) |

## Key Details

### In [[kim-2026-genai-synbio]] (§AI-guided design of de novo DNA elements, p. 6)

- The perspective places DeepSEED at the transition from generating merely plausible
  [[cis-regulatory-element]] variants to "the guided design of functional DNA regulatory elements
  conditioned on specific objectives in synthetic biology", with conditional GANs as "an early step in
  this direction" ([[kim-2026-genai-synbio]] p. 6).
- The design unit is the flanking sequence: binding sites are supplied as seeds and the model optimizes
  the surrounding context, which the perspective describes as capturing "promoter regulatory grammar"
  (p. 6).
- Scope claimed: both prokaryotic and eukaryotic small-molecule-inducible promoters, i.e. a single
  framework spanning bacterial and mammalian hosts (p. 6).
- The perspective frames earlier GAN work on native *E. coli* promoters and on enhancers as "confined to
  functional plausibility within isolated elements without capturing long-range or combinatorial
  dependencies"; DeepSEED is presented after that limitation (p. 6).
- All of the above is reported second-hand: this is a Perspective citing a primary study, and it gives no
  experimental conditions, no replicate counts and no quantitative results for DeepSEED (p. 6).

## Relationships

- **is-a** [[generative-adversarial-network]] (conditional)
- **uses** [[generative-ai]] for [[cis-regulatory-element]] design
- **produces** synthetic [[promoter]]s
- **validated-by** experiments in [[escherichia-coli]] and human cells (p. 6)
- **used-in-process** [[synthetic-biology]] regulatory-element design
- **contrasts-with** [[coda]] (generative conditioning vs. predictive-model-guided optimization)
- **predecessor-of** [[promodgde]] (within this source's narrative of conditioned DNA design)

## Sources

- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): §AI-guided design of de novo DNA elements, p. 6
