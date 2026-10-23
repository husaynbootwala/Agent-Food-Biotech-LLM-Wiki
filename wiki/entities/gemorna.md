---
title: "GEMORNA"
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

# GEMORNA

**Definition:** "A multimodal transformer framework for de novo mRNA design, combining an
encoder-decoder model that generates coding sequences (CDSs) from protein inputs with a decoder-only
model producing UTRs fine-tuned using experimental metrics of translational efficiency and stability"
([[kim-2026-genai-synbio]] p. 6).

## Profile

| Field | Value |
|---|---|
| Architecture | "a multimodal transformer framework" with two components: an encoder-decoder model for coding sequences and a decoder-only model for UTRs. No layer, parameter or tokenisation detail is given (p. 6) |
| Task | de novo [[messenger-rna]] design: generate a CDS for a target protein, and generate the flanking [[untranslated-region]]s (p. 6) |
| Inputs | protein inputs for the CDS generator (p. 6); the inputs to the UTR decoder are not stated. Fine-tuning used "experimental metrics of translational efficiency and stability" (p. 6) |
| Outputs | coding sequences and UTRs, assembled into full-length and circular mRNAs (p. 6) |
| Training data | not stated; the review names no pre-training corpus or size. Only the fine-tuning signal is described, as "experimental metrics of translational efficiency and stability" (p. 6) |
| Performance | not stated numerically: "improved durability and protein expression" and "robust antibody responses" are reported qualitatively, with no titres, fold-changes or dose figures (p. 6) |
| Validation details | experimental, two stages: (i) in vivo immunisation — "robust antibody responses in mice vaccinated with COVID-19 mRNAs incorporating the designed CDSs"; (ii) cellular — "cellular validation of full-length and circular mRNAs exhibiting improved durability and protein expression". Cell type, dose, schedule, assay and all conditions are not stated (p. 6) |
| Code or weights | not stated in this source |
| Source wording | "GEMORNA introduced a multimodal transformer framework for de novo mRNA design, combining an encoder-decoder model that generates coding sequences (CDSs) from protein inputs with a decoder-only model producing UTRs fine-tuned using experimental metrics of translational efficiency and stability. Experimental validation demonstrated robust antibody responses in mice vaccinated with COVID-19 mRNAs incorporating the designed CDSs, along with cellular validation of full-length and circular mRNAs exhibiting improved durability and protein expression." (p. 6) |
| Classification rationale | `GenAI`: an explicitly generative framework — the review uses "generates", "producing" and "de novo mRNA design" — and places it among "generative RFMs" that "have progressed toward de novo RNA element design" (pp. 5–6). `experimentally validated`: both animal and cellular validation are reported (p. 6) |

## Key Details

### In [[kim-2026-genai-synbio]] (pp. 5–6)

- The review reaches GEMORNA through its account of generative RNA foundation models, which it says
  "employ transformer and diffusion architectures to model diverse RNA classes of growing relevance to
  synthetic biology", with GPT-style autoregressive frameworks generating "RNA sequences token by token"
  (p. 5). GEMORNA is then given as the case where RFMs expand in biological scope (p. 6).
- The framework is split by sequence region: an encoder-decoder maps a protein to its CDS, while a
  separate decoder-only model writes the UTRs (p. 6). The two model types are stated for the two
  components, so the split is not an inference.
- The fine-tuning objective is experimental rather than purely in silico: "experimental metrics of
  translational efficiency and stability" (p. 6).
- Validation spans two systems and both mRNA topologies. Mice vaccinated with COVID-19 mRNAs carrying the
  designed CDSs gave "robust antibody responses"; separately, full-length and circular mRNAs showed
  "improved durability and protein expression" in cells (p. 6).
- The comparator for "improved" durability and expression is not stated `(ingest observation)`: the
  review does not say what the designed mRNAs were compared against, nor by how much.
- The primary study is cited as reference 164, "Deep generative models design mRNA sequences with
  enhanced translational capacity and stability" (ref. 164, p. 15).
- The review's own caveat on this frontier, in the paragraph that follows: "Deep generative RNA design is
  emerging as a promising yet nascent frontier in synthetic biology", with "data scarcity" as "a central
  bottleneck" (p. 6).
- No numbers of any kind are reported for GEMORNA in this source — no training-set size, no expression or
  antibody-titre value and no mouse or cell counts — so this page has no `## Quantitative Data` table
  `(ingest observation)`.

## Relationships

- **is-a** [[generative-ai]] framework for RNA design
- **is-a** [[rna-foundation-model]] (generative RFM, pp. 5–6)
- **is-a** [[biological-foundation-model]]
- **uses** [[transformer]] architectures: one encoder-decoder and one decoder-only model (p. 6)
- **uses** [[transfer-learning]] — the UTR decoder is "fine-tuned using experimental metrics of
  translational efficiency and stability"; the review does not use the term (p. 6) `(ingest inference)`
- **produces** [[messenger-rna]] sequences, both full-length and circular (p. 6)
- **produces** [[untranslated-region]] sequences, from the decoder-only component (p. 6)
- **improves** protein expression and mRNA durability (qualitative only, p. 6)
- **contrasts-with** [[utr-lm]] (explicitly generative, versus a predictive RFM used to guide design)
- **part-of** [[synthetic-biology]] (presented as expanding the biological scope of RFMs in synthetic
  biology)

## Sources

- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): "AI-guided design of de novo RNA elements", pp. 5–6;
  reference 164, p. 15
