---
title: "RNA foundation model"
type: entity
category: concept
aliases: ["RFM", "RFMs"]
sources: [kim-2026-genai-synbio]
created: 2026-10-22
updated: 2026-10-23
---

# RNA foundation model

**Definition:** A [[biological-foundation-model]] for RNA: "Pre-trained on massive transcriptomic
datasets, RFMs capture sequence, structural, and evolutionary grammars embedded in large-scale RNA data"
([[kim-2026-genai-synbio]] p. 5).

## Key Details

### In [[kim-2026-genai-synbio]] (pp. 5–6)

- The article calls their emergence "a major advance in RNA synthetic biology" (p. 5), and splits them
  into predictive and generative.
- **Predictive RFMs.** "BERT-based architectures with MLM objectives have been developed to learn RNA
  representations, supporting applications primarily in structure and function prediction. Although not
  explicitly generative, predictive RFMs have demonstrated design-guiding potential" (p. 5). The worked
  example is [[utr-lm]] (p. 5).
- **Generative RFMs.** "More recently, generative RFMs have progressed toward de novo RNA element design.
  These platforms employ transformer and diffusion architectures to model diverse RNA classes of growing
  relevance to synthetic biology" (pp. 5–6):
  - autoregressive, GPT-style frameworks generate RNA "token by token", enabling design of rRNAs and
    protein-binding RNAs (p. 6);
  - "Masked discrete diffusion model-based RFMs further enable unconditional and conditional generation
    of regulatory RNAs, including computationally validated tRNAs" (p. 6);
  - [[gemorna]] is the multimodal case, for mRNA (p. 6).
- A diffusion-based RFM also produced "structurally constrained single gRNAs with improved performance
  across CRISPR-Cas9, base editing, and prime editing systems, validated in human cells" (p. 8); the body
  text does not name it, and its reference entry titles it [[rnagenesis]] (ref. 160). The masked-diffusion
  tRNA work is titled EvoFlow-RNA in its reference entry (ref. 163); that one stays a plain-text mention
  because the article describes it only through a single sentence `(ingest observation)`.
- The constraint on the whole class is data, not architecture: progress "remains limited to a few
  well-characterized contexts, such as bacterial RBSs and human UTRs", and the article calls for
  "well-characterized, functionally annotated datasets encompassing underexplored regulatory RNA classes,
  such as internal ribosome entry sites (IRESs), pre-mRNAs, and long non-coding RNAs" (p. 6).
- Its curated training resources are named as RNAcentral and Rfam, plus transcriptome-scale functional
  datasets from high-throughput sequencing (p. 5).

## Relationships

- **is-a** [[biological-foundation-model]], the RNA case
- **uses** [[transformer]], [[generative-pre-trained-transformer]] and [[diffusion-model]] architectures
- **used-by** [[utr-lm]], [[gemorna]], [[rnagenesis]]
- **produces** [[messenger-rna]]s, [[ribosome-binding-site]]s, [[untranslated-region]]s, [[ribozyme]]s
  and guide RNAs
- **contrasts-with** [[protein-language-model]]s, which the article says are further ahead

## Sources

- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): pp. 5, 6, 8
