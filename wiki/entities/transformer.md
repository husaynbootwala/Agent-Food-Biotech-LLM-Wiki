---
title: "Transformer"
type: entity
category: computational-model
aliases: ["transformers", "seq2seq transformer", "encoder-decoder transformer"]
sources: [kim-2026-genai-synbio, wu-2026-food-enzymes, steuer-2026-bitter-peptides, guo-2026-milk-proteins, shi-2026-ai-enzyme-engineering, ren-2026-protein-generation, du-2024-synthetic-promoter]
model_class: [Deep Learning, GenAI]
validation: both
code_or_weights_available: code only
created: 2026-10-22
updated: 2026-10-27
---

# Transformer

**Definition:** The attention-based neural architecture underlying the autoregressive and masked language
models used for biological design; in its sequence-to-sequence form it pairs an encoder stack with a
decoder stack joined by cross attention ([[kim-2026-genai-synbio]] Fig. 2, p. 3; image).

## Profile

| Field | Value |
|---|---|
| Architecture | encoder: embedding + positional encoding → "Multi-Head Attention" → "Feed Forward", repeated × L; decoder: embedding + positional encoding → "Masked Multi-Head Attention" → "Multi-Head Attention" → "Feed Forward", repeated × N, then "Linear-Softmax (LSM)" → output probabilities; "Cross attention" carries encoder output into the decoder ([[kim-2026-genai-synbio]] Fig. 2, p. 3; image). [[du-2024-synthetic-promoter]] gives a small, fully specified instance used as a diffusion denoiser: token + positional + timestep embeddings summed, then 12 blocks of MHA → Add & Norm → Dense → Add & Norm with 16 heads each and a local attention size of 25 for 50 bp input, then a classifier head over the four DNA bases (§MDM training process, p. 12; Fig. 1, p. 3) |
| Task | sequence representation and generation across biological alphabets: proteins ([[protein-language-model]]s), RNA ([[rna-foundation-model]]s), DNA and genomes ([[genomic-foundation-model]]s); [[shi-2026-ai-enzyme-engineering]] states the "sequence-as-language" analogy as the reason for the architecture, with distal mutations as the payoff (§4.2, p. 9), and [[ren-2026-protein-generation]] uses it in three roles in one pipeline — representation, first-stage generator and decoder-only head (§Introduction, p. 2; §Method, pp. 4–5) ([kim-2026-genai-synbio]] pp. 3, 5, 9); representation learning for enzyme sequences, where attention captures long-range co-evolutionary signals ([[wu-2026-food-enzymes]] §2.3.2, pp. 5–6); conditional generation of peptide sequences ([[steuer-2026-bitter-peptides]] §Results and discussion, p. 2); host-specific coding sequence generation and codon-preference modelling ([[guo-2026-milk-proteins]] §6.1, p. 18). [[du-2024-synthetic-promoter]] adds denoising inside a [[diffusion-model]]: predict the clean DNA sequence x̂₀ from a noisy x̂_t and a timestep (p. 12) |
| Inputs | tokenized biological sequences, and in multimodal form also structure and function tracks ([[esm]]) or protein sequences as conditioning input ([[gemorna]]) ([[kim-2026-genai-synbio]] pp. 3, 6); raw protein sequences ([[wu-2026-food-enzymes]] §2.3.2, p. 5); "host identity, amino-acid sequence, and codon context" jointly encoded for CodonTransformer, and paired amino-acid and codon sequences for CodonBERT ([[guo-2026-milk-proteins]] §6.1, p. 18). [[du-2024-synthetic-promoter]] feeds it a one-hot DNA tensor of shape (N × L × 4) plus a timestep embedding (p. 12) |
| Outputs | token probabilities, from which sequences are sampled, or learned representations used by downstream modules ([[kim-2026-genai-synbio]] Fig. 2, p. 3; p. 4); "high-dimensional embedding vectors" ([[wu-2026-food-enzymes]] §2.3.2, p. 6); generated peptide sequences ([[steuer-2026-bitter-peptides]] §Results and discussion, p. 2); host-appropriate coding sequences ([[guo-2026-milk-proteins]] §6.1, p. 18; Table 2, pp. 17–18). [[du-2024-synthetic-promoter]] takes a full sequence at once from a classifier head, not token-by-token (Fig. 1, p. 3) |
| Training data | "extensive corpora of biological sequences and structures", used "through self-supervised learning without labels" ([[kim-2026-genai-synbio]] p. 1); "large-scale databases such as UniRef50", without manual labeling ([[wu-2026-food-enzymes]] §2.3.2, p. 6); for CodonTransformer, "more than one million DNA–protein sequence pairs spanning 164 species" ([[guo-2026-milk-proteins]] §6.1, p. 18). Not stated in [[steuer-2026-bitter-peptides]] (§Results and discussion, p. 2). [[du-2024-synthetic-promoter]] trains from scratch on one task-specific corpus — 14,098 *E. coli* 50 bp promoters, 90% for training — with no pretraining of any kind (pp. 3, 12) |
| Performance | not quantified for the architecture itself in [[kim-2026-genai-synbio]] (pp. 1, 3–9), [[wu-2026-food-enzymes]] (§2.3.2, pp. 5–6) or [[steuer-2026-bitter-peptides]] (p. 2). [[guo-2026-milk-proteins]] reports no number for CodonTransformer either, only that it "Produced host-appropriate, natural-like codon usage patterns" (Table 2, pp. 17–18), and that CodonBERT captures codon preference "with near-complete accuracy" (§6.1, p. 18). [[du-2024-synthetic-promoter]] reports results for the diffusion model as a whole, not for the denoiser separately; see [[multinomial-diffusion-model]] (ingest observation) |
| Validation details | both, through the models built on it. [[kim-2026-genai-synbio]]: [[gemorna]] mRNAs validated in mice and cells (p. 6) and [[progen2]]-derived effectors in human cells (p. 8), while many transformer-based RNA and DNA models remain computationally validated (pp. 5, 7). [[wu-2026-food-enzymes]]: PLM-based classifiers and discovery tools with reported accuracies (§2.3.2, pp. 5–6). [[steuer-2026-bitter-peptides]]: generated peptides taken forward to sensory testing (§Results and discussion, p. 2). [[guo-2026-milk-proteins]]: the codon models' claims are reported as prediction performance, with no expression experiment attributed to CodonTransformer itself (§6.1, p. 18). [[du-2024-synthetic-promoter]] adds an experimental validation at one remove: the transformer is the denoiser of the model whose 24 designs were built and measured in *E. coli* (p. 7) |
| Code or weights | not stated in six of the seven sources. [[du-2024-synthetic-promoter]] releases its denoiser as part of [[multinomial-diffusion-model]] in [[gpro]] and at WangLabTHU/MDM, code without weights (key resources table, p. 11) |
| Source wording | "Common pretraining strategies include bidirectional transformer encoders (BERTs) with masked language modeling (MLM) objectives that learn to recover masked amino acids" ([[kim-2026-genai-synbio]] p. 3). "The core of this architecture is the multi-head attention mechanism" ([[wu-2026-food-enzymes]] §2.3.2, p. 6). "internal transformer architecture, specifically its attention mechanism, is highly effective at capturing sequence motifs" ([[steuer-2026-bitter-peptides]] §Results and discussion, p. 2). "CodonTransformer employs a Transformer architecture trained on more than one million DNA–protein sequence pairs spanning 164 species" ([[guo-2026-milk-proteins]] §6.1, p. 18). "We employ a 12-layer transformer with 16 heads per layer" ([[du-2024-synthetic-promoter]] §MDM training process, p. 12) |
| Classification rationale | `Deep Learning` as the architecture, and `GenAI` in its autoregressive and masked-diffusion uses, where it samples new sequences rather than only embedding them ([[kim-2026-genai-synbio]] pp. 3, 4, 6; [[steuer-2026-bitter-peptides]] p. 2; [[guo-2026-milk-proteins]] §6.1, p. 18, where CodonTransformer "enables host-specific coding sequence generation"). [[wu-2026-food-enzymes]] uses it only for representation learning, which supports `Deep Learning` alone (§2.3.2, pp. 5–6) (ingest inference). `validation: both` because downstream designs were tested in cells, mice and sensory panels while much transformer-based work is reported computationally (ingest inference). `code_or_weights_available: code only` since [[du-2024-synthetic-promoter]] releases its denoiser at WangLabTHU/MDM and inside [[gpro]], code without weights (key resources table, p. 11); the six earlier sources mention none (synthesis of the citations above). [[du-2024-synthetic-promoter]] is a `GenAI` use of the architecture, but through diffusion rather than autoregression or masked language modelling — the transformer predicts a whole sequence per denoising step (ingest inference, from the stated x̂₀ = μ(x_t, t) parameterisation, p. 12) |
| Sources reviewed | [[kim-2026-genai-synbio]], [[wu-2026-food-enzymes]], [[steuer-2026-bitter-peptides]], [[guo-2026-milk-proteins]], [[shi-2026-ai-enzyme-engineering]], [[ren-2026-protein-generation]], [[du-2024-synthetic-promoter]] |

## Key Details

Seven sources use the transformer for different jobs, over different alphabets and at very different
scales. Grouped by theme rather than by source (§6.3); every bullet cites the source it comes from.

### Why attention

- [[wu-2026-food-enzymes]] makes the mechanistic case for the architecture in enzyme engineering:
  multi-head attention "identifies co-evolutionary signals between residues that are close in 3D but
  distant in the primary sequence, which CNNs cannot capture", and it calls attention "the core of this
  architecture" (§2.3.2, p. 6 there; see [[protein-language-model]]).
- **The linguistic analogy, stated as the reason for the architecture:** "The 'sequence-as-language'
  analogy has led to the adaptation of Transformer architectures for biological data. PLMs treat amino
  acid sequences as 'sentences' and individual residues as 'words', using self-attention mechanisms to
  capture long-range dependencies-essential for understanding how distal mutations affect the catalytic
  center" ([[shi-2026-ai-enzyme-engineering]] §4.2, p. 9). The engineering payoff named is distal
  mutations — see [[distal-site-engineering]].
- **Self-attention is drawn as the shared mechanism** of the natural-language and protein models
  [[ren-2026-protein-generation]] sets side by side: both "utilize multiple self-attention encoder
  blocks from the transformer architecture" (Fig. 1 caption, p. 3).
- [[steuer-2026-bitter-peptides]] reports the same mechanism in a generative setting: ZymCTRL's
  "internal transformer architecture, specifically its attention mechanism, is highly effective at
  capturing sequence motifs" (§Results and discussion, p. 2 there; see [[zymctrl]]).

All seven sources agree on what attention contributes. What they differ on is the alphabet and the
task — amino acids for enzyme representation and peptide generation, nucleotides and genomes for
design, codons conditioned on the expression host, and DNA inside a diffusion denoiser — and on the
training objective and the scale, which is how the rest of this section is organised (scan of the
seven sources on this page; synthesis of the citations below).

### Pretraining objectives: masked encoders and autoregressive decoders

- Two pretraining objectives are distinguished: bidirectional encoders with masked language modelling,
  and autoregressive decoders, "such as those based on generative pre-trained transformer (GPT)
  architectures", which "sequentially predict amino acids to produce coherent, functional sequences"
  ([[kim-2026-genai-synbio]] pp. 3–4). See [[generative-pre-trained-transformer]].
- **Three different transformer roles appear in one pipeline** in [[ren-2026-protein-generation]],
  which is unusual among this wiki's sources (ingest observation): [[esm|ESM-2]] "leverages transformer
  architectures to capture evolutionary patterns in protein sequences" as the representation model
  (§Introduction, p. 2); the first-stage generator uses "a denoising diffusion probabilistic model
  (DDPM, [7]) and a transformer-based network" (§Method, p. 4); and within it "The function Rθ is a
  decoder-only transformer [26] designed to generate the latent representation of a protein sequence,
  conditioned on the given annotation y" (§Method, p. 5).
- **A transformer baseline is also benchmarked:** ProGen, "a language model leveraging a
  state-of-the-art Transformer architecture. Conditional information is integrated by prefixing label
  tokens to the sequence" ([[ren-2026-protein-generation]] §Comparative analysis, pp. 7–8). See
  [[progen2]].

### The alphabets it is applied to

- [[kim-2026-genai-synbio]] treats the transformer as the common substrate of every foundation model it
  discusses: PLMs (p. 3), RNA foundation models, where "BERT-based architectures with MLM objectives
  have been developed to learn RNA representations" (p. 5), and genomic foundation models, where "most
  GFMs adopt transformer-based BERT architectures trained with MLM objectives, exemplified by DNABERT
  and related models" (p. 9).
- **Codons, not amino acids,** in [[guo-2026-milk-proteins]]: "CodonTransformer employs a Transformer
  architecture trained on more than one million DNA–protein sequence pairs spanning 164 species; by
  jointly encoding host identity, amino-acid sequence, and codon context, it enables host-specific
  coding sequence generation" (§6.1, p. 18). Table 2 records the bottleneck it answers — "Codon
  optimization must generalize across host species" — and the outcome, "host-appropriate, natural-like
  codon usage patterns" that "could be fine-tuned for specific expression hosts" (pp. 17–18).
  CodonTransformer is mentioned without a page.
- A second transformer-based model is named in the same paragraph: "Ren et al.'s CodonBERT uses
  cross-attention between amino-acid and codon sequences to capture context-dependent codon preference
  with near-complete accuracy" ([[guo-2026-milk-proteins]] §6.1, p. 18). No accuracy value is given.
  CodonBERT is mentioned without a page.
- **Host conditioning is what is new there:** elsewhere on this page the transformer is conditioned on
  sequence (and in [[esm]] on structure and function), while in [[guo-2026-milk-proteins]] host identity
  is itself an input (synthesis of the citations in this subsection).

### Inside other architectures

- Multimodal and hybrid uses: [[rhodesign]] employs "geometric representation learning with transformer
  architectures" for RNA tertiary structure ([[kim-2026-genai-synbio]] p. 5), and [[gemorna]]
  "introduced a multimodal transformer framework for de novo mRNA design" combining an encoder-decoder
  for coding sequences with a decoder-only model for UTRs (p. 6).
- **[[alphafold2]] is classed as one:** Table 4 of [[shi-2026-ai-enzyme-engineering]] gives its core
  architecture as "transformer/evoformer" (p. 10), and §2.1 calls it "an end-to-end attention-based
  architecture" (p. 3) — so in that review the architecture spans prediction and generation alike
  (ingest observation).
- **Attention appears in generative models too:** [[proteingan]] is "a self-attention-based GAN"
  ([[shi-2026-ai-enzyme-engineering]] §4.3, p. 9), and cross-attention GNNs model enzyme-substrate
  interaction (§4.1, p. 9).

### As the denoiser inside a diffusion model

[[du-2024-synthetic-promoter]] is the one source on this page that uses a transformer this way rather
than as a language model over sequences (the other six all use it autoregressively or as a masked
encoder; ingest observation). Citations below are to §MDM training process, p. 12 and Fig. 1, p. 3.

- **What it is given and what it returns.** It receives the noisy one-hot sequence x̂_t and the
  timestep *t*, and predicts the clean sequence: "we employed transformer-based models to predict x̂₀
  from x̂_t and timestep t, through x̂₀ = μ(x_t, t). This prediction is used to parameterize
  p_θ(x_{t−1}|x_t)" (p. 12). There is no autoregression and no masking objective; the whole sequence
  is emitted at once, by a classifier head over the four bases at every position (Fig. 1, p. 3).
- **The timestep is injected as an embedding, summed with the others.** "we utilized positional
  embedding for all time steps t, ultimately obtaining the embedding of n(t)", giving
  `h_t = ψ(h_{t−1} + n(t))`, with `h_0 = m(x_0)` from one-hot tokenisation plus positional embedding
  (p. 12, equation E10). Fig. 1 draws three embedding stacks — Token, Position and Time — added before
  the blocks.
- **Size, stated exactly:** 12 layers, 16 heads per layer, with a **local** attention size "configured
  to be divisible by the sequence length (e.g., 25 for 50 bp *E. coli* dataset)" (p. 12). Local
  attention at half the sequence length is a small model by the standards of the language models
  elsewhere on this page, and the source does not say why that size was chosen (ingest observation).
- **The blocks are the standard ones**, drawn in Fig. 1 as MHA → Add & Norm → Dense → Add & Norm,
  repeated × 12.
- **What this use is worth noting for:** the transformer here is not pretrained, not self-supervised
  on a large corpus, and not reused across tasks. It is trained from scratch on 14,098 promoters for
  100 epochs (p. 12) — the opposite end of the scale from the foundation models that dominate this
  page (ingest observation).

### Context length, scale and cost

- Scale limits are explicit at genome level: architectures such as Enformer, Hyena, StripedHyena and Mamba
  "further enhance scalability for genome-wide modeling of long-range dependencies while mitigating
  computational constraints" ([[kim-2026-genai-synbio]] p. 9) — i.e. the transformer's context length is
  the constraint those models are designed to relieve. The four are named without further description
  and have no page.
- **The cost is stated:** large Transformer and diffusion models present "a duality of computational
  demands: the prohibitive cost of training versus the increasing democratization of inference",
  with VRAM as "the critical bottleneck" and quantization and knowledge distillation as the mitigations
  ([[shi-2026-ai-enzyme-engineering]] §4.6, p. 10).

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
- [[du-2024-synthetic-promoter]] (`15 synthetic promoter e.coli.pdf`): §AI-assisted promoter design process…, p. 3; §MDM training process, p. 12; Fig. 1, p. 3; equations E3–E10
