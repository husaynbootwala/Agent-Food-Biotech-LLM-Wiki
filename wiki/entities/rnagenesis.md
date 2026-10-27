---
title: "RNAGenesis"
type: entity
category: computational-model
aliases: []
sources: [kim-2026-genai-synbio]
model_class: [GenAI, Deep Learning]
validation: experimentally validated
code_or_weights_available: Not stated
created: 2026-10-23
updated: 2026-10-26
---

# RNAGenesis

**Definition:** A generative [[rna-foundation-model]] described in [[kim-2026-genai-synbio]] only through
its results: "a diffusion-based RFM enabled the de novo design of structurally constrained single gRNAs
with improved performance across CRISPR-Cas9, base editing, and prime editing systems, validated in human
cells" (p. 8). The body text does not name the model; its reference entry is titled "RNAGenesis: A
Generalist Foundation Model for Functional RNA Therapeutics" (ref. 160, p. 15) (ingest inference).

## Profile

| Field | Value |
|---|---|
| Architecture | "diffusion-based RFM" (p. 8); the same reference is also cited among the "GPT-style autoregressive frameworks" that "generate RNA sequences token by token" (pp. 5–6), so the review attributes both a diffusion and an autoregressive character to ref. 160 without describing either (ingest observation). See [[diffusion-model]], [[generative-pre-trained-transformer]] |
| Task | de novo design of structurally constrained single guide RNAs (sgRNAs) for gene-editing modules (p. 8); more broadly, de novo RNA element design (pp. 5–6) |
| Inputs | not stated; the review says only that the designed gRNAs were "structurally constrained" (p. 8) |
| Outputs | de novo single gRNA sequences (p. 8) |
| Training data | not stated in the body text; the reference title calls it "A Generalist Foundation Model for Functional RNA Therapeutics" (ref. 160, p. 15). The review's named RNA training resources for RFMs generally are RNAcentral and Rfam (p. 5) |
| Performance | "improved performance across CRISPR-Cas9, base editing, and prime editing systems" (p. 8); no numbers are given (ingest observation) |
| Validation details | "validated in human cells" (p. 8); no assay, cell line or metric is named |
| Code or weights | not stated; the reference is a bioRxiv preprint (ref. 160, p. 15) |
| Source wording | "For instance, a diffusion-based RFM enabled the de novo design of structurally constrained single gRNAs with improved performance across CRISPR-Cas9, base editing, and prime editing systems, validated in human cells" (p. 8). Earlier: "GPT-style autoregressive frameworks generate RNA sequences token by token, enabling the design of functional RNAs" (p. 6) |
| Classification rationale | `GenAI` and `Deep Learning`: a generative foundation model for de novo sequence design, described as diffusion-based (p. 8) (ingest inference). `experimentally validated` because the designs were "validated in human cells" (p. 8), although no measurement is reported |

## Key Details

### In [[kim-2026-genai-synbio]] (pp. 5–6, 8; ref. 160, p. 15)

- **Where it is cited.** Reference 160 is cited three times (count over the article; ingest
  observation): once among the "generative RFMs [that]
  have progressed toward de novo RNA element design" (p. 5), within the group of "GPT-style autoregressive
  frameworks [that] generate RNA sequences token by token" (p. 6), and as the "diffusion-based RFM" behind
  the gRNA result (p. 8).
- **The gRNA result** sits in the gene-editing-module paragraph, alongside "de novo generation of … CRISPR
  systems" by a protein language model, which produced [[opencrispr-1]] (p. 8). See [[crispr-cas9]].
- **Naming.** The article never prints "RNAGenesis" in its text; the name appears only in the reference
  list (ref. 160, p. 15). [[rna-foundation-model]] therefore records the same sentence as an unnamed
  model, and the source page [[kim-2026-genai-synbio]] lists "RNAGenesis (ref. 160)" among items mentioned
  without a page (ingest observation).

  > [!uncertain] Model identity rests on the reference list
  > The body text attributes the gRNA designs to an unnamed "diffusion-based RFM" (p. 8) while describing
  > the same reference as a GPT-style autoregressive framework (p. 6). The name RNAGenesis and the
  > "generalist foundation model" framing come from the reference entry (ref. 160, p. 15), not from the
  > article's own description, so the architecture attributed here is only as specific as those two
  > sentences allow (ingest observation).

## Relationships

- **is-a** [[rna-foundation-model]]
- **uses** [[diffusion-model]] (p. 8)
- **used-in-process** gene-editing module design with [[crispr-cas9]], base editing and prime editing
  (p. 8)
- **contrasts-with** [[opencrispr-1]] (protein-side de novo CRISPR design in the same paragraph, p. 8)
- **introduced-in** ref. 160 of [[kim-2026-genai-synbio]], a bioRxiv preprint (p. 15)

## Sources

- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): pp. 5–6; p. 8; ref. 160, p. 15
