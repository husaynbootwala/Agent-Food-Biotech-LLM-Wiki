---
title: "Autoencoder"
type: entity
category: computational-model
aliases: ["AE", "AEs", "autoencoders"]
sources: [xiao-2025-ml-omics, kim-2026-genai-synbio]
model_class: [Deep Learning]
validation: computational only
code_or_weights_available: Not stated
created: 2026-10-22
updated: 2026-10-23
---

# Autoencoder

**Definition:** A [[deep-learning|deep learning]] model used for "dimensionality reduction and integration of multiomics
data", which "effectively compresses high-dimensional data while preserving biological information"
([[xiao-2025-ml-omics]] Table 1, p. 6), and for anomaly detection "through reconstruction error analysis"
(§5.2, p. 12).

## Profile

| Field | Value |
|---|---|
| Architecture | [[xiao-2025-ml-omics]] describes it only as compression and reconstruction, with one variant using orthogonal constraints (JISAE-O1) (Table 1, p. 6; §5.2, p. 12). [[kim-2026-genai-synbio]] draws the variational form as **X** ("Input") → "Encoder" → **Z** ("Latent space") → "Decoder" → **X'** ("Output") (Fig. 2, p. 3; image) |
| Task | multiomics dimensionality reduction and integration for food origin traceability or biomarker discovery, and anomaly detection in supply chains ([[xiao-2025-ml-omics]] Table 1, p. 6; §5.2, p. 12). In [[kim-2026-genai-synbio]] the variational form is listed as one of the deep generative model families used to "generate de novo synthetic biological sequences, structures, and compositions" (Fig. 2, p. 3) |
| Inputs | transcriptomics (e.g. mRNA), proteomics and metabolomics data; dairy supply-chain data ([[xiao-2025-ml-omics]] Table 1, p. 6; §5.2, p. 12). [[kim-2026-genai-synbio]] names no input type beyond the generic "Input" **X** of the schematic (Fig. 2, p. 3) |
| Outputs | compressed representations and reconstruction errors flagging unqualified products ([[xiao-2025-ml-omics]] Table 1, p. 6; §5.2, p. 12); a reconstructed output **X'**, and in the generative framing de novo biological sequences, structures and compositions ([[kim-2026-genai-synbio]] Fig. 2, p. 3) |
| Training data | not stated in either source |
| Performance | not reported as a number in either source; "enables visualization and reveals hidden patterns" ([[xiao-2025-ml-omics]] Table 1, p. 6) |
| Validation details | computational only. [[xiao-2025-ml-omics]] reports no experimental test (Table 1, p. 6; §5.2, p. 12), and [[kim-2026-genai-synbio]] describes no VAE-based biological design result anywhere in its text (ingest observation on Fig. 2, p. 3) |
| Code or weights | not stated in either source |
| Source wording | "Autoencoder (AE) networks, using anomaly detection techniques, help identify unqualified products in the dairy supply chain through reconstruction error analysis" ([[xiao-2025-ml-omics]] §5.2, p. 12). "Deep generative models encompass variational autoencoders (VAEs), generative adversarial networks (GANs), autoregressive models … and diffusion models" ([[kim-2026-genai-synbio]] Fig. 2 caption, p. 3) |
| Classification rationale | `Deep Learning`: [[xiao-2025-ml-omics]] files autoencoders under DL (Table 1, p. 6). [[kim-2026-genai-synbio]] would place the *variational* form under `GenAI` (Fig. 2, p. 3), but that page is [[variational-autoencoder]]; this page keeps the plain-autoencoder classification its sources give it (ingest inference). `validation: computational only` because neither source reports an experiment (synthesis of the citations above) |
| Sources reviewed | [[xiao-2025-ml-omics]], [[kim-2026-genai-synbio]] |

## Key Details

### In [[xiao-2025-ml-omics]]

- First row of Table 1: autoencoders, "e.g., with orthogonal constraints (JISAE-O1)", integrate
  transcriptomics, proteomics and metabolomics for food origin traceability or biomarker discovery (p. 6;
  cited as reference 49). JISAE-O1 is not expanded anywhere in the article.
- In dairy quality control, reconstruction error flags unqualified products (§5.2, p. 12) ([[milk]]).


### In [[kim-2026-genai-synbio]] (Fig. 2, p. 3)

- A second source, which names the generative variant of this architecture: variational autoencoders are
  listed first among the deep generative model families and given their own schematic — input **X** →
  "Encoder" → latent space **Z** → "Decoder" → output **X'** (Fig. 2, p. 3; image). See
  [[variational-autoencoder]].
- The article describes no VAE-based biological design result anywhere in its text, which makes VAEs the
  only one of its four generative families without a worked example `(ingest observation)`.

## Relationships

- **is-a** [[artificial-neural-network]] architecture (deep learning)
- **used-in-process** [[multiomics-integration]], [[food-authentication]]
- **contrasts-with** [[principal-component-analysis]] (nonlinear vs. linear dimensionality reduction;
  ingest inference)

## Sources

- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §5.2, p. 12; Table 1, p. 6
- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): Fig. 2, p. 3
