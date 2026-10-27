---
title: "Diffusion model"
type: entity
category: computational-model
aliases: ["diffusion models", "denoising diffusion", "discrete diffusion"]
sources: [kim-2026-genai-synbio, wu-2026-food-enzymes, shi-2026-ai-enzyme-engineering]
model_class: [GenAI, Deep Learning]
validation: both
code_or_weights_available: Not stated
created: 2026-10-22
updated: 2026-10-26
---

# Diffusion model

**Definition:** A class of deep generative models that learn to invert a noising process: observed data
are corrupted step by step into latent variables, and the model is trained to denoise back to new samples
([[kim-2026-genai-synbio]] Fig. 2, p. 3; image).

## Profile

| Field | Value |
|---|---|
| Architecture | a chain of states X₀ → X₁ → … → X_T, with solid "Noising" steps forward and dashed "Denoising" steps back; X₀ is the observed variable and X₁…X_T are latent ([[kim-2026-genai-synbio]] Fig. 2, p. 3; image), with discrete variants for sequence data (p. 4). [[wu-2026-food-enzymes]] describes the same idea on coordinates: the model learns "to systematically reverse a noise diffusion process over protein coordinates" (§3.3.2, p. 10) |
| Task | in [[kim-2026-genai-synbio]], generate de novo biological designs: protein backbones (p. 3), amino acid sequences (p. 4), regulatory RNAs (p. 5), guide RNAs (p. 8) and cell-type-specific regulatory DNA (p. 7). In [[wu-2026-food-enzymes]], generate physically plausible protein backbones for food-enzyme design, especially under conditional geometric constraints such as the Ser-His-Asp protease triad (§3.3.2, p. 10; §4, p. 12) |
| Inputs | noise, optionally conditioned on symmetries, binding sites, functional motifs, tertiary structure or cell type ([[kim-2026-genai-synbio]] pp. 3, 5, 7); noise over protein coordinates with "predefined continuous geometric constraints" ([[wu-2026-food-enzymes]] §3.3.2, p. 10) |
| Outputs | structures, sequences or sequence-structure pairs ([[kim-2026-genai-synbio]] pp. 3, 4); "a robust global skeleton that is intrinsically aligned with the required active-site geometry" ([[wu-2026-food-enzymes]] §3.3.2, p. 10) |
| Training data | not stated as a general property in any of the three sources; per model it varies (e.g. tertiary structures for [[ribodiffusion]], [[kim-2026-genai-synbio]] p. 5). [[wu-2026-food-enzymes]] names none (§3.3.2, p. 10) |
| Performance | not quantified for the class in [[kim-2026-genai-synbio]] (pp. 3–8) or [[wu-2026-food-enzymes]] (§3.3.2, p. 10). [[shi-2026-ai-enzyme-engineering]] quantifies it through [[rfdiffusion]]: 42.5% and 54.1% in-silico success for two fold families, 18−44% experimental binder success, and a foldability-versus-catalysis split of >60% against <1−5% (Table 5, p. 11; §3.3, p. 7) |
| Validation details | mixed. [[kim-2026-genai-synbio]]: [[rfdiffusion]] designs have "in vitro validated folding and binding" (p. 3) and a diffusion-designed single guide RNA was "validated in human cells" (p. 8), while sequence- and RNA-level diffusion work is often "primarily computationally validated" (pp. 4, 5, 7). [[wu-2026-food-enzymes]] reports no experimental result for a diffusion model itself, arguing only that diffusion gives "a more robust framework for generating physically plausible structures" than GANs (§3.3.2, p. 10) |
| Code or weights | not stated in any of the three sources |
| Source wording | "A major technical leap has emerged with generative diffusion and flow matching frameworks such as RFdiffusion, ProteinSGM, and Chroma"; "Discrete diffusion-based PLMs such as EvoDiff and DPLM extend generative capabilities beyond autoregressive approaches" ([[kim-2026-genai-synbio]] pp. 3, 4). "This limitation was largely overcome by the advent of diffusion models. By learning to systematically reverse a noise diffusion process over protein coordinates, diffusion models provide a more robust framework for generating physically plausible structures" (inline citation to Wu et al., 2024a omitted). ([[wu-2026-food-enzymes]] §3.3.2, p. 10) |
| Classification rationale | `GenAI` because the model samples new designs, and `Deep Learning` because the denoiser is a trained neural network. [[kim-2026-genai-synbio]] lists diffusion among the four deep generative model families (Fig. 2, p. 3) and [[wu-2026-food-enzymes]] groups it with PLMs as the generative tools of de novo design (Fig. 1, p. 3; §3.3.2, p. 10) (unambiguous). `validation: both` rests on [[kim-2026-genai-synbio]] alone (pp. 3, 8); [[wu-2026-food-enzymes]] supports only the computational side (§3.3.2, p. 10) (ingest inference) |
| Sources reviewed | [[kim-2026-genai-synbio]], [[wu-2026-food-enzymes]], [[shi-2026-ai-enzyme-engineering]] |

## Key Details

### In [[kim-2026-genai-synbio]] (pp. 3–8)

- Diffusion is the architecture behind the article's most-validated protein results: [[rfdiffusion]]
  "fine-tunes RoseTTAFold as a denoising network to iteratively reconstruct protein backbones from
  randomized residue frames, either unconditionally or steered toward desired symmetries, binding sites,
  or functional motifs" (p. 3).
- Discrete diffusion extends the idea to sequences, in protein language models (EvoDiff, DPLM; p. 4) and
  in sequence-structure co-design (p. 4). Both are named without further description and have no page.
- In RNA, [[ribodiffusion]] "applies discrete diffusion with tertiary structure conditioning to generate
  diverse regulatory RNA classes", though "validation is currently limited to in silico folding
  analyses" (p. 5); a masked discrete diffusion RNA foundation model generates computationally validated
  tRNAs (p. 6); and a diffusion-based model designed structurally constrained single guide RNAs validated
  in human cells (p. 8).
- In DNA, "a discrete diffusion-based framework … enables guided de novo generation of cell-type-specific
  DNA regulatory sequences within chromatin-accessible DNase I hypersensitive sites", validated primarily
  in silico (p. 7).
- A diffusion-based framework also produced "a protease-activated pore-forming peptide suitable for
  incorporation into synthetic biological circuits" (p. 8).
- The article pairs diffusion with [[flow-matching]] throughout as the two architectures that moved the
  field "beyond unconditional generation toward guided, context-aware" design (pp. 3, 7).

### In [[wu-2026-food-enzymes]]

- The earlier review places diffusion models historically: it says they overcame the mode collapse of
  [[generative-adversarial-network]]s ("mode collapse and the inherent difficulty of modeling
  high-dimensional physical constraints") and were "particularly well-suited for conditional generation"
  (§3.3.2, p. 10), and names them with [[protein-language-model]]s as the generative
  tools enabling custom backbone generation and motif embedding for food-enzyme design
  (Fig. 1, p. 3; §4, p. 12).
- The two sources agree on the architecture's role and differ only in application domain: food enzymes
  there, general synthetic biology parts here (synthesis of the citations above).

### In [[shi-2026-ai-enzyme-engineering]] (§3.2.1, p. 6; §4.3, p. 9; §6.1, p. 12)

- **"The current state-of-the-art for backbone generation"** (§4.3, p. 9). The mechanism is given twice:
  [[rfdiffusion]] "leverages a denoising diffusion probabilistic model to generate structures that
  satisfy complex functional constraints" (§3.2.1, p. 6) and "works by gradually removing noise from a
  disordered distribution of residues to converge on a stable protein structure" (§4.3, p. 9).
- **What it displaced:** "Unlike previous hallucination-based methods, RFdiffusion can generate highly
  diverse and experimentally foldable scaffolds in a single forward pass" (§3.2.1, p. 6) — the same
  succession [[wu-2026-food-enzymes]] describes against GANs, here stated against hallucination. See
  [[protein-hallucination]].
- **A refinement of the class:** SCUBA-D "incorporat[es] adversarial losses to minimize
  data-out-of-distribution errors, enabling the generation of novel folds not observed in nature"
  (§4.3, p. 9) — diffusion borrowing the adversarial objective of
  [[generative-adversarial-network]]s. See [[out-of-distribution]].
- **The class's limit, stated plainly:** foldable scaffolds are now routine but catalytically useful
  ones are not (§3.3, p. 7; §6.1, p. 12), which is why this review pairs diffusion with
  [[directed-evolution]] rather than treating it as sufficient.

## Relationships

- **is-a** deep generative model, alongside [[variational-autoencoder]],
  [[generative-adversarial-network]] and autoregressive [[transformer]] models
- **used-by** [[rfdiffusion]], [[chroma]], [[ribodiffusion]], [[promodgde]]
- **contrasts-with** [[generative-adversarial-network]] (which it is said to have displaced) and
  autoregressive generation
- **extends** to [[flow-matching]] as the related continuous and discrete formulation
- **used-in-process** [[de-novo-protein-design]]

## Sources

- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): pp. 3, 4, 5, 6, 7, 8; Fig. 2, p. 3
- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §3.2.1, p. 6; §3.3, p. 7;
  §4.3, p. 9; §4.6, p. 10; §6.1, p. 12; Table 4, p. 10; Table 5, p. 11
- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §3.3.2, p. 10; §4, pp. 11–12;
  Fig. 1, p. 3
