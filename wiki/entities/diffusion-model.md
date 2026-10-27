---
title: "Diffusion model"
type: entity
category: computational-model
aliases: ["diffusion models", "denoising diffusion", "discrete diffusion"]
sources: [kim-2026-genai-synbio, wu-2026-food-enzymes, shi-2026-ai-enzyme-engineering, du-2024-synthetic-promoter]
model_class: [GenAI, Deep Learning]
validation: both
code_or_weights_available: Not stated
created: 2026-10-22
updated: 2026-10-27
---

# Diffusion model

**Definition:** A class of deep generative models that learn to invert a noising process: observed data
are corrupted step by step into latent variables, and the model is trained to denoise back to new samples
([[kim-2026-genai-synbio]] Fig. 2, p. 3; image).

## Profile

| Field | Value |
|---|---|
| Architecture | a chain of states X₀ → X₁ → … → X_T, with solid "Noising" steps forward and dashed "Denoising" steps back; X₀ is the observed variable and X₁…X_T are latent ([[kim-2026-genai-synbio]] Fig. 2, p. 3; image), with discrete variants for sequence data (p. 4). [[wu-2026-food-enzymes]] describes the same idea on coordinates: the model learns "to systematically reverse a noise diffusion process over protein coordinates" (§3.3.2, p. 10) |
| Task | in [[kim-2026-genai-synbio]], generate de novo biological designs: protein backbones (p. 3), amino acid sequences (p. 4), regulatory RNAs (p. 5), guide RNAs (p. 8) and cell-type-specific regulatory DNA (p. 7). In [[wu-2026-food-enzymes]], generate physically plausible protein backbones for food-enzyme design, especially under conditional geometric constraints such as the Ser-His-Asp protease triad (§3.3.2, p. 10; §4, p. 12). [[du-2024-synthetic-promoter]] adds DNA regulatory sequence: *de novo* [[promoter]] design for [[escherichia-coli]], plus yeast benchmarks at 80 and 1,000 bp (pp. 4–5) |
| Inputs | noise, optionally conditioned on symmetries, binding sites, functional motifs, tertiary structure or cell type ([[kim-2026-genai-synbio]] pp. 3, 5, 7); noise over protein coordinates with "predefined continuous geometric constraints" ([[wu-2026-food-enzymes]] §3.3.2, p. 10) |
| Outputs | structures, sequences or sequence-structure pairs ([[kim-2026-genai-synbio]] pp. 3, 4); "a robust global skeleton that is intrinsically aligned with the required active-site geometry" ([[wu-2026-food-enzymes]] §3.3.2, p. 10) |
| Training data | not stated as a general property in any of the four sources; per model it varies (e.g. tertiary structures for [[ribodiffusion]], [[kim-2026-genai-synbio]] p. 5). [[wu-2026-food-enzymes]] names none (§3.3.2, p. 10). [[du-2024-synthetic-promoter]] names four promoter benchmarks — 14,098 and 13,972 *E. coli* sequences at 50 and 165 bp, 102,954 and 4,238 *S. cerevisiae* sequences at 80 and 1,000 bp (pp. 3–4) |
| Performance | not quantified for the class in [[kim-2026-genai-synbio]] (pp. 3–8) or [[wu-2026-food-enzymes]] (§3.3.2, p. 10). [[shi-2026-ai-enzyme-engineering]] quantifies it through [[rfdiffusion]]: 42.5% and 54.1% in-silico success for two fold families, 18−44% experimental binder success, and a foldability-versus-catalysis split of >60% against <1−5% (Table 5, p. 11; §3.3, p. 7). [[du-2024-synthetic-promoter]] quantifies the class for DNA, which no earlier source on this page does (none of the three reports a metric for a diffusion model on DNA; ingest observation): its discrete member wins five of six criteria against a GAN, a second diffusion model and a PSSM control, loses [[gc-content]] at 1,000 bp to [[dirichlet-diffusion-score-model]], and produced 24 of 24 functional promoters *in vivo*, the best at 119% of [[bba-j23119]] (pp. 4–7) |
| Validation details | mixed. [[kim-2026-genai-synbio]]: [[rfdiffusion]] designs have "in vitro validated folding and binding" (p. 3) and a diffusion-designed single guide RNA was "validated in human cells" (p. 8), while sequence- and RNA-level diffusion work is often "primarily computationally validated" (pp. 4, 5, 7). [[wu-2026-food-enzymes]] reports no experimental result for a diffusion model itself, arguing only that diffusion gives "a more robust framework for generating physically plausible structures" than GANs (§3.3.2, p. 10). [[du-2024-synthetic-promoter]] adds the wiki's first *in vivo* test of fully *de novo* diffusion-generated DNA: 24 designs cloned and assayed in *E. coli*, all functional (p. 7). Its two competitor diffusion models were evaluated computationally only (ingest observation) |
| Code or weights | not stated in three of the four sources. [[du-2024-synthetic-promoter]] releases code for all three: MDM at WangLabTHU/MDM and inside [[gpro]], DDSM at jzhoulab/ddsm, PromoDiff at wangxinglong1990/Promoter_design (key resources table, p. 11) |
| Source wording | "A major technical leap has emerged with generative diffusion and flow matching frameworks such as RFdiffusion, ProteinSGM, and Chroma"; "Discrete diffusion-based PLMs such as EvoDiff and DPLM extend generative capabilities beyond autoregressive approaches" ([[kim-2026-genai-synbio]] pp. 3, 4). "This limitation was largely overcome by the advent of diffusion models. By learning to systematically reverse a noise diffusion process over protein coordinates, diffusion models provide a more robust framework for generating physically plausible structures" (inline citation to Wu et al., 2024a omitted). ([[wu-2026-food-enzymes]] §3.3.2, p. 10). "directly utilizing discrete diffusion models may be more suitable for DNA sequences, compared to transferring the continuous diffusion models to discrete space" ([[du-2024-synthetic-promoter]] p. 5) |
| Classification rationale | `GenAI` because the model samples new designs, and `Deep Learning` because the denoiser is a trained neural network. [[kim-2026-genai-synbio]] lists diffusion among the four deep generative model families (Fig. 2, p. 3) and [[wu-2026-food-enzymes]] groups it with PLMs as the generative tools of de novo design (Fig. 1, p. 3; §3.3.2, p. 10) (unambiguous). `validation: both` rests on [[kim-2026-genai-synbio]] alone (pp. 3, 8); [[wu-2026-food-enzymes]] supports only the computational side (§3.3.2, p. 10) (ingest inference). [[du-2024-synthetic-promoter]] supports `validation: both` directly rather than by inference: the same model was scored computationally and then built and measured (pp. 4–7) |
| Sources reviewed | [[kim-2026-genai-synbio]], [[wu-2026-food-enzymes]], [[shi-2026-ai-enzyme-engineering]], [[du-2024-synthetic-promoter]] |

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

### In [[du-2024-synthetic-promoter]] (pp. 2, 5, 6, 12–13)

The one source on this page that **benchmarks** diffusion models against each other and against a
non-diffusion baseline, rather than describing the class (the other three report no head-to-head
comparison; ingest observation).

- **Three diffusion models, one task, one dataset family.** [[multinomial-diffusion-model]] (discrete,
  categorical), [[dirichlet-diffusion-score-model]] (on the probability simplex) and [[promodiff]]
  (continuous, with a UNet) were all applied to promoter generation and scored on six criteria across
  four benchmarks at 50, 80, 165 and 1,000 bp (pp. 4–5).
- **The result splits the class by state space, not by diffusion.** The two discrete or simplex models
  came first and second on nearly everything, and the continuous one came last: "We also found that
  PromoDiff yields relatively modest results, indicating that directly utilizing discrete diffusion
  models may be more suitable for DNA sequences, compared to transferring the continuous diffusion
  models to discrete space" (p. 5). For sequence data, this source's claim is that the alphabet
  belongs in the noise process.
- **What diffusion is said to buy, concretely.** Not sample quality but training behaviour: "Unlike
  traditional generative models, which often require predetermined experimental training
  hyperparameters, MDM allows us to set a considerably high number of training epochs without
  concerning about [[mode-collapse]] or non-replicable results" (p. 6). The quantitative form of that
  claim is the 60-epoch robustness sweep, where the two diffusion models hold a flat diversity trace
  and the GAN oscillates (Fig. 3A, p. 7).
- **The cost is sampling, and it scales badly with length.** "The major computational bottleneck lies
  in the sampling process rather than in training"; on one RTX 3090 the maximum batch is 10,000 at
  50 bp and 8 at 1,000 bp (p. 13). No other source on this page states a sampling cost at all, so this is the
  wiki's only figure for what kilobase-scale diffusion generation costs (ingest observation).
- **The denoiser here is a [[transformer]]**, 12 layers and 16 heads, predicting the clean sequence
  rather than the noise (p. 12) — a different instantiation from the structure-space diffusion models
  on this page.

## Agreements & Contradictions

Register entries that involve this page:
- [[contradictions#gan-limitations-versus-proteingan-success]]: tension (within one source); status open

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
- [[du-2024-synthetic-promoter]] (`15 synthetic promoter e.coli.pdf`): §INTRODUCTION, p. 2; §MDM generates sequences capturing essential biological features of high quality, pp. 4–5; §MDM ensures robustness in sequence generation, p. 6; §MDM training process, pp. 12–13; Figs 2–3, pp. 5, 7
