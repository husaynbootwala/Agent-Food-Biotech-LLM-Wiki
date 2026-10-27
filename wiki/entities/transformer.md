---
title: "Transformer"
type: entity
category: computational-model
aliases: ["transformers", "seq2seq transformer", "encoder-decoder transformer"]
sources: [kim-2026-genai-synbio, wu-2026-food-enzymes, steuer-2026-bitter-peptides, guo-2026-milk-proteins, shi-2026-ai-enzyme-engineering, ren-2026-protein-generation]
model_class: [Deep Learning, GenAI]
validation: both
code_or_weights_available: Not stated
created: 2026-10-22
updated: 2026-10-26
---

# Transformer

**Definition:** The attention-based neural architecture underlying the autoregressive and masked language
models used for biological design; in its sequence-to-sequence form it pairs an encoder stack with a
decoder stack joined by cross attention ([[kim-2026-genai-synbio]] Fig. 2, p. 3; image).

## Profile

| Field | Value |
|---|---|
| Architecture | encoder: embedding + positional encoding → "Multi-Head Attention" → "Feed Forward", repeated × L; decoder: embedding + positional encoding → "Masked Multi-Head Attention" → "Multi-Head Attention" → "Feed Forward", repeated × N, then "Linear-Softmax (LSM)" → output probabilities; "Cross attention" carries encoder output into the decoder ([[kim-2026-genai-synbio]] Fig. 2, p. 3; image) |
| Task | sequence representation and generation across biological alphabets: proteins ([[protein-language-model]]s), RNA ([[rna-foundation-model]]s), DNA and genomes ([[genomic-foundation-model]]s); [[shi-2026-ai-enzyme-engineering]] states the "sequence-as-language" analogy as the reason for the architecture, with distal mutations as the payoff (§4.2, p. 9), and [[ren-2026-protein-generation]] uses it in three roles in one pipeline — representation, first-stage generator and decoder-only head (§Introduction, p. 2; §Method, pp. 4–5) ([kim-2026-genai-synbio]] pp. 3, 5, 9); representation learning for enzyme sequences, where attention captures long-range co-evolutionary signals ([[wu-2026-food-enzymes]] §2.3.2, pp. 5–6); conditional generation of peptide sequences ([[steuer-2026-bitter-peptides]] §Results and discussion, p. 2); host-specific coding sequence generation and codon-preference modelling ([[guo-2026-milk-proteins]] §6.1, p. 18) |
| Inputs | tokenized biological sequences, and in multimodal form also structure and function tracks ([[esm]]) or protein sequences as conditioning input ([[gemorna]]) ([[kim-2026-genai-synbio]] pp. 3, 6); raw protein sequences ([[wu-2026-food-enzymes]] §2.3.2, p. 5); "host identity, amino-acid sequence, and codon context" jointly encoded for CodonTransformer, and paired amino-acid and codon sequences for CodonBERT ([[guo-2026-milk-proteins]] §6.1, p. 18) |
| Outputs | token probabilities, from which sequences are sampled, or learned representations used by downstream modules ([[kim-2026-genai-synbio]] Fig. 2, p. 3; p. 4); "high-dimensional embedding vectors" ([[wu-2026-food-enzymes]] §2.3.2, p. 6); generated peptide sequences ([[steuer-2026-bitter-peptides]] §Results and discussion, p. 2); host-appropriate coding sequences ([[guo-2026-milk-proteins]] §6.1, p. 18; Table 2, pp. 17–18) |
| Training data | "extensive corpora of biological sequences and structures", used "through self-supervised learning without labels" ([[kim-2026-genai-synbio]] p. 1); "large-scale databases such as UniRef50", without manual labeling ([[wu-2026-food-enzymes]] §2.3.2, p. 6); for CodonTransformer, "more than one million DNA–protein sequence pairs spanning 164 species" ([[guo-2026-milk-proteins]] §6.1, p. 18). Not stated in [[steuer-2026-bitter-peptides]] (§Results and discussion, p. 2) |
| Performance | not quantified for the architecture itself in [[kim-2026-genai-synbio]] (pp. 1, 3–9), [[wu-2026-food-enzymes]] (§2.3.2, pp. 5–6) or [[steuer-2026-bitter-peptides]] (p. 2). [[guo-2026-milk-proteins]] reports no number for CodonTransformer either, only that it "Produced host-appropriate, natural-like codon usage patterns" (Table 2, pp. 17–18), and that CodonBERT captures codon preference "with near-complete accuracy" (§6.1, p. 18) |
| Validation details | both, through the models built on it. [[kim-2026-genai-synbio]]: [[gemorna]] mRNAs validated in mice and cells (p. 6) and [[progen2]]-derived effectors in human cells (p. 8), while many transformer-based RNA and DNA models remain computationally validated (pp. 5, 7). [[wu-2026-food-enzymes]]: PLM-based classifiers and discovery tools with reported accuracies (§2.3.2, pp. 5–6). [[steuer-2026-bitter-peptides]]: generated peptides taken forward to sensory testing (§Results and discussion, p. 2). [[guo-2026-milk-proteins]]: the codon models' claims are reported as prediction performance, with no expression experiment attributed to CodonTransformer itself (§6.1, p. 18) |
| Code or weights | not stated in any of the six sources |
| Source wording | "Common pretraining strategies include bidirectional transformer encoders (BERTs) with masked language modeling (MLM) objectives that learn to recover masked amino acids" ([[kim-2026-genai-synbio]] p. 3). "The core of this architecture is the multi-head attention mechanism" ([[wu-2026-food-enzymes]] §2.3.2, p. 6). "internal transformer architecture, specifically its attention mechanism, is highly effective at capturing sequence motifs" ([[steuer-2026-bitter-peptides]] §Results and discussion, p. 2). "CodonTransformer employs a Transformer architecture trained on more than one million DNA–protein sequence pairs spanning 164 species" ([[guo-2026-milk-proteins]] §6.1, p. 18) |
| Classification rationale | `Deep Learning` as the architecture, and `GenAI` in its autoregressive and masked-diffusion uses, where it samples new sequences rather than only embedding them ([[kim-2026-genai-synbio]] pp. 3, 4, 6; [[steuer-2026-bitter-peptides]] p. 2; [[guo-2026-milk-proteins]] §6.1, p. 18, where CodonTransformer "enables host-specific coding sequence generation"). [[wu-2026-food-enzymes]] uses it only for representation learning, which supports `Deep Learning` alone (§2.3.2, pp. 5–6) (ingest inference). `validation: both` because downstream designs were tested in cells, mice and sensory panels while much transformer-based work is reported computationally (ingest inference). `code_or_weights_available: Not stated` because no source mentions code, weights or a server (synthesis of the citations above) |
| Sources reviewed | [[kim-2026-genai-synbio]], [[wu-2026-food-enzymes]], [[steuer-2026-bitter-peptides]], [[guo-2026-milk-proteins]], [[shi-2026-ai-enzyme-engineering]], [[ren-2026-protein-generation]] |

## Key Details

### In [[kim-2026-genai-synbio]] (pp. 1, 3–9)

- The article treats the transformer as the common substrate of every foundation model it discusses: PLMs
  (p. 3), RNA foundation models, where "BERT-based architectures with MLM objectives have been developed
  to learn RNA representations" (p. 5), and genomic foundation models, where "most GFMs adopt
  transformer-based BERT architectures trained with MLM objectives, exemplified by DNABERT and related
  models" (p. 9).
- Two pretraining objectives are distinguished: bidirectional encoders with masked language modelling,
  and autoregressive decoders, "such as those based on generative pre-trained transformer (GPT)
  architectures", which "sequentially predict amino acids to produce coherent, functional sequences"
  (pp. 3–4). See [[generative-pre-trained-transformer]].
- Scale limits are explicit at genome level: architectures such as Enformer, Hyena, StripedHyena and Mamba
  "further enhance scalability for genome-wide modeling of long-range dependencies while mitigating
  computational constraints" (p. 9) — i.e. the transformer's context length is the constraint those
  models are designed to relieve. The four are named without further description and have no page.
- Multimodal and hybrid uses: [[rhodesign]] employs "geometric representation learning with transformer
  architectures" for RNA tertiary structure (p. 5), and [[gemorna]] "introduced a multimodal transformer
  framework for de novo mRNA design" combining an encoder-decoder for coding sequences with a
  decoder-only model for UTRs (p. 6).

### In the earlier sources

- [[wu-2026-food-enzymes]] makes the mechanistic case for the architecture in enzyme engineering:
  multi-head attention "identifies co-evolutionary signals between residues that are close in 3D but
  distant in the primary sequence, which CNNs cannot capture", and it calls attention "the core of this
  architecture" (§2.3.2, p. 6 there; see [[protein-language-model]]).
- [[steuer-2026-bitter-peptides]] reports the same mechanism in a generative setting: ZymCTRL's
  "internal transformer architecture, specifically its attention mechanism, is highly effective at
  capturing sequence motifs" (§Results and discussion, p. 2 there; see [[zymctrl]]).
### In [[guo-2026-milk-proteins]] (§6.1, p. 18; Table 2, pp. 17–18)

- A fourth source, which applies the architecture to the **codon** alphabet rather than to amino acids:
  "CodonTransformer employs a Transformer architecture trained on more than one million DNA–protein
  sequence pairs spanning 164 species; by jointly encoding host identity, amino-acid sequence, and codon
  context, it enables host-specific coding sequence generation" (§6.1, p. 18). Table 2 records the
  bottleneck it answers — "Codon optimization must generalize across host species" — and the outcome,
  "host-appropriate, natural-like codon usage patterns" that "could be fine-tuned for specific expression
  hosts" (pp. 17–18). CodonTransformer is mentioned without a page.
- A second transformer-based model is named in the same paragraph: "Ren et al.'s CodonBERT uses
  cross-attention between amino-acid and codon sequences to capture context-dependent codon preference
  with near-complete accuracy" (§6.1, p. 18). No accuracy value is given. CodonBERT is mentioned without
  a page.
- Host conditioning is the new element: in the other three sources the transformer is conditioned on
  sequence (and in [[esm]] on structure and function), while here host identity is itself an input
  (synthesis of the citations above).

- All four sources agree on what attention contributes; they differ in the alphabet and the task —
  amino acids for enzyme representation and peptide generation, nucleotides and genomes for design, and
  codons conditioned on the expression host (synthesis of the citations above).

### In [[shi-2026-ai-enzyme-engineering]] (§4.2, p. 9; §4.6, p. 10; Table 4, p. 10)

- **The linguistic analogy, stated as the reason for the architecture:** "The 'sequence-as-language'
  analogy has led to the adaptation of Transformer architectures for biological data. PLMs treat amino
  acid sequences as 'sentences' and individual residues as 'words', using self-attention mechanisms to
  capture long-range dependencies-essential for understanding how distal mutations affect the catalytic
  center" (§4.2, p. 9). The engineering payoff named is distal mutations — see
  [[distal-site-engineering]].
- **[[alphafold2]] is classed as one:** Table 4 gives its core architecture as "transformer/evoformer"
  (p. 10), and §2.1 calls it "an end-to-end attention-based architecture" (p. 3) — so in this review
  the architecture spans prediction and generation alike (ingest observation).
- **Attention appears in generative models too:** [[proteingan]] is "a self-attention-based GAN"
  (§4.3, p. 9), and cross-attention GNNs model enzyme-substrate interaction (§4.1, p. 9).
- **The cost is stated:** large Transformer and diffusion models present "a duality of computational
  demands: the prohibitive cost of training versus the increasing democratization of inference",
  with VRAM as "the critical bottleneck" and quantization and knowledge distillation as the mitigations
  (§4.6, p. 10).

### In [[ren-2026-protein-generation]] (§Introduction, p. 2; §Method, pp. 4–5; §Comparative analysis, pp. 7–8)

- **Three different transformer roles appear in one pipeline**, which is unusual among this wiki's
  sources (ingest observation): [[esm|ESM-2]] "leverages transformer architectures to capture
  evolutionary patterns in protein sequences" as the representation model (§Introduction, p. 2);
  the first-stage generator uses "a denoising diffusion probabilistic model (DDPM, [7]) and a
  transformer-based network" (§Method, p. 4); and within it "The function Rθ is a decoder-only
  transformer [26] designed to generate the latent representation of a protein sequence, conditioned on
  the given annotation y" (§Method, p. 5).
- **A transformer baseline is also benchmarked:** ProGen, "a language model leveraging a
  state-of-the-art Transformer architecture. Conditional information is integrated by prefixing label
  tokens to the sequence" (§Comparative analysis, pp. 7–8). See [[progen2]].
- **Self-attention is drawn as the shared mechanism** of the natural-language and protein models the
  paper sets side by side: both "utilize multiple self-attention encoder blocks from the transformer
  architecture" (Fig. 1 caption, p. 3).

## Relationships

- **is-a** deep learning architecture; the basis of [[protein-language-model]]s,
  [[rna-foundation-model]]s and [[genomic-foundation-model]]s
- **used-by** [[esm]], [[progen2]], [[gemorna]], [[rhodesign]], [[utr-lm]], [[zymctrl]], [[deepgh]]
- **extends** to [[generative-pre-trained-transformer]] in its autoregressive form
- **contrasts-with** [[convolutional-neural-network]] (local motifs only, per
  [[wu-2026-food-enzymes]])
- **part-of** [[biological-foundation-model]]s

## Sources

- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): pp. 1, 3, 4, 5, 6, 9; Fig. 2, p. 3
- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §2.3.2, pp. 5–6
- [[steuer-2026-bitter-peptides]] (`de novo bitter peptides.pdf`): §Results and discussion, p. 2
- [[guo-2026-milk-proteins]] (`rational design milk proteins.pdf`): §6.1, p. 18; Table 2, pp. 17–18
- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §2.1, p. 3; §4.1, p. 9;
  §4.2, p. 9; §4.3, p. 9; §4.6, p. 10; Table 4, p. 10
- [[ren-2026-protein-generation]] (`11 data scarcity in LLMs.pdf`): §Introduction, p. 2;
  §Method, pp. 4–5; §Comparative analysis, pp. 7–8; Fig. 1, p. 3
