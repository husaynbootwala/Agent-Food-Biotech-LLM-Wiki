---
title: "RiboDiffusion"
type: entity
category: computational-model
aliases: []
sources: [kim-2026-genai-synbio]
model_class: [GenAI]
validation: computational only
code_or_weights_available: Not stated
created: 2026-10-22
updated: 2026-10-22
---

# RiboDiffusion

**Definition:** A generative RNA design model that "applies discrete diffusion with tertiary structure
conditioning to generate diverse regulatory RNA classes, including rRNAs, tRNAs, small RNAs, and
ribozymes, though validation is currently limited to in silico folding analyses"
([[kim-2026-genai-synbio]] p. 5).

## Profile

| Field | Value |
|---|---|
| Architecture | discrete [[diffusion-model]] with tertiary structure conditioning; no further architectural detail given (p. 5) |
| Task | structure-conditioned generation of regulatory RNA sequences across several RNA classes (p. 5). The cited primary study is titled "tertiary structure-based RNA inverse folding with generative diffusion models" (ref. 144, p. 15) |
| Inputs | an RNA tertiary structure, used as the conditioning signal; the representation is not stated (p. 5) |
| Outputs | regulatory RNA sequences in "diverse regulatory RNA classes, including rRNAs, tRNAs, small RNAs, and ribozymes" (p. 5) |
| Training data | not stated; this source names no training corpus, size or split (p. 5) |
| Performance | not stated; no recovery rate, diversity measure or other benchmark number is reported (p. 5) |
| Validation details | computational only: "validation is currently limited to in silico folding analyses"; the folding tool, metrics and thresholds are not stated (p. 5) |
| Code or weights | not stated in this source |
| Source wording | "A representative example, RiboDiffusion, applies discrete diffusion with tertiary structure conditioning to generate diverse regulatory RNA classes, including rRNAs, tRNAs, small RNAs, and ribozymes, though validation is currently limited to in silico folding analyses." (p. 5) |
| Classification rationale | `GenAI`: a discrete diffusion model whose purpose is to "generate" new sequences, offered by the review as a "representative example" of generative RNA design (p. 5). `computational only`: the review states explicitly that validation "is currently limited to in silico folding analyses" (p. 5) |

## Key Details

### In [[kim-2026-genai-synbio]] (p. 5)

- It is presented as the "representative example" of the work that followed [[rhodesign]], in a sentence
  about "ongoing efforts" that "aim to incorporate richer biophysical and functional context through
  increasingly sophisticated models, broadening the scope of generative RNA design within synthetic
  biological systems" (p. 5).
- The same sentence carries the review's caveat for that whole body of work: "most advances to date
  remain computational and validated primarily in silico" (p. 5). RiboDiffusion is the named instance of
  that limitation.
- Four output RNA classes are listed by name: rRNAs, tRNAs, small RNAs and [[ribozyme]]s (p. 5).
- The cited primary study (reference 144) is titled "RiboDiffusion: tertiary structure-based RNA inverse
  folding with generative diffusion models" (ref. 144, p. 15), which is this source's only statement
  that the task is an [[inverse-folding]] task `(ingest observation)`: the body text calls it only
  "discrete diffusion with tertiary structure conditioning" (p. 5).
- No numbers of any kind are reported for RiboDiffusion in this source — no training-set size, no number
  of designs, no folding-agreement score — so this page has no `## Quantitative Data` table
  `(ingest observation)`.

## Relationships

- **is-a** [[diffusion-model]] (discrete diffusion)
- **is-a** [[generative-ai]] framework for RNA design
- **is-a** [[inverse-folding]] model for RNA — stated as such only in the cited reference title
  (ref. 144, p. 15)
- **produces** [[ribozyme]] sequences, and rRNA, tRNA and small-RNA sequences (p. 5)
- **contrasts-with** [[rhodesign]] (diffusion rather than transformer-based geometric design, and in
  silico rather than experimental validation)
- **part-of** [[synthetic-biology]] (presented as a route to de novo regulatory RNA elements for
  synthetic biological systems)

## Sources

- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): "AI-guided design of de novo RNA elements", p. 5;
  reference 144, p. 15
