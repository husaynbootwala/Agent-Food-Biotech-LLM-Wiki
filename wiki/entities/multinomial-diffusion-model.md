---
title: "Multinomial diffusion model (MDM)"
type: entity
category: computational-model
aliases: ["MDM", "multinomial diffusion"]
sources: [du-2024-synthetic-promoter]
model_class: [GenAI, Deep Learning]
validation: both
code_or_weights_available: code only
created: 2026-10-27
updated: 2026-10-27
---

# Multinomial diffusion model (MDM)

**Definition:** A [[diffusion-model]] whose forward process is a categorical Markov chain over a
discrete alphabet rather than Gaussian noise over continuous coordinates: "at each time step *t*, a
vector x_t is represented in a one-hot encoded format", and noise is added by resampling a category
uniformly with probability β_t ([[du-2024-synthetic-promoter]] §MDM training process, p. 12). Applied
here to DNA, where the alphabet is the four bases, to design [[escherichia-coli]] [[promoter]]s *de
novo*.

## Profile

| Field | Value |
|---|---|
| Architecture | a discrete denoising diffusion chain with a transformer denoiser: token, positional and timestep embeddings summed, then 12 transformer blocks of 16 heads each (MHA → Add & Norm → Dense → Add & Norm), then a classifier head emitting the next, less noisy sequence. 100 diffusion steps; local attention size divisible by the sequence length (25 for 50 bp) ([[du-2024-synthetic-promoter]] §MDM training process, p. 12; Fig. 1, p. 3) |
| Task | *de novo* generation of DNA regulatory sequences — in this source, 50 bp *E. coli* promoters for validation and 80, 165 and 1,000 bp sequences for the computational benchmarks ([[du-2024-synthetic-promoter]] pp. 4, 7) |
| Inputs | for generation, random sequences drawn from a 0-order Markov chain as x̂_T, plus a seed; for training, one-hot encoded natural sequences as a tensor of shape (N × L × 4) ([[du-2024-synthetic-promoter]] pp. 12–13) |
| Outputs | denoised sequences x̂₀, "the required novel samples" ([[du-2024-synthetic-promoter]] p. 13). The architecture is a classifier over the four bases at every position, so the output is a sequence, not a score |
| Training data | four benchmarks: 14,098 *E. coli* K12 MG1655 50 bp σ70 promoters (Thomason et al.), 13,972 *E. coli* 165 bp regions (Johns et al.), 102,954 *S. cerevisiae* 80 bp core promoters (Vaishnav et al.) and 4,238 *S. cerevisiae* 1,000 bp regulatory sequences (Zrimec et al.); 90% used for training and 10% held out ([[du-2024-synthetic-promoter]] pp. 3–4, 12) |
| Performance | leads the four generative models on the criteria that rank them — lowest GC-content JS divergence at 50 and 165 bp (beaten by [[dirichlet-diffusion-score-model]] at 1,000 bp), highest 6-mer [[pearson-correlation-coefficient]] on all four benchmarks, highest intra-sample [[edit-distance]] across 100 seeds (p = 1.7 × 10⁻¹⁶ against DDSM), highest inter-motif enrichment at 16–18 bp, and signal decoupling better than [[generative-adversarial-network|WGAN]] on 34/36 motif pairs and than DDSM on 24/36. *In vivo*, 24 of 24 designs functional, best at 119% of [[bba-j23119]] ([[du-2024-synthetic-promoter]] pp. 4–7) |
| Validation details | both. Computational: the six-metric criteria set plus a 60-epoch robustness sweep and a 36-pair signal-decoupling simulation ([[du-2024-synthetic-promoter]] pp. 4–6). Experimental: 24 designs cloned into pMDM-P15A-DT5-RiboJ-B0034-SFGFP-B0015 and measured as sfGFP fluorescence per OD₆₀₀ in *E. coli* NEB 5-alpha, in triplicate (p. 7; §Intensity measurement, p. 15). **The designs built were chosen by a [[convolutional-neural-network]] predictor from MDM output, and no competitor's designs were built**, so the *in vivo* result validates the MDM-plus-predictor pipeline, not MDM against DDSM or WGAN (ingest inference, from the absence of any other designed construct in Fig. 4 and in §Construction of recombinant plasmid) |
| Code or weights | code only, in two places: a dedicated repository, https://github.com/WangLabTHU/MDM, "including all codes needed for replication", and inside the [[gpro]] package, https://github.com/WangLabTHU/GPro. Processed benchmarks are at https://doi.org/10.5281/zenodo.13847934. No trained weights are offered; the raw data for the robustness and decoupling analyses "cannot be deposited in a public repository due to its large size" ([[du-2024-synthetic-promoter]] key resources table, p. 11; §Data and code availability, p. 9) |
| Source wording | "we introduce the multinomial diffusion model (MDM) for promoter sequence design"; "Multinomial diffusion model is a type of generative model that reconstructs samples from completely random initial sequence" ([[du-2024-synthetic-promoter]] Abstract, p. 2; §MDM training process, p. 12) |
| Classification rationale | `GenAI` because it samples new sequences rather than scoring given ones, and `Deep Learning` because the denoiser is a 12-layer transformer (unambiguous). `validation: both` because the same designs were evaluated computationally and then built and measured. `code_or_weights_available: code only` because two repositories and the benchmarks are deposited while no checkpoint is (ingest inference from the key resources table and the availability statement, p. 9, p. 11) |

## Key Details

### How the model is defined ([[du-2024-synthetic-promoter]] §MDM training process, p. 12)

- **The forward chain is categorical.** `q(x_t|x_{t−1}) = C(x_t | (1−β_t)x_{t−1} + β_t/K)`, where "the
  parameter β_t determines the probability of uniformly resampling a category" and K is "the number of
  categories, which in this case is 4 bases for DNA (A, T, C, G)". The full set is in
  [[extracted/du-2024-synthetic-promoter/equations.md|equations]] E3–E9.
- **The network predicts the clean sequence, not the noise.** "Rather than directly training θ, we
  employed transformer-based models to predict x̂₀ from x̂_t and timestep *t*, through x̂₀ = μ(x_t, t).
  This prediction is used to parameterize p_θ(x_{t−1}|x_t)." The loss is the usual variational bound,
  and the authors note that its t = 0 term "also works" in closed form because the categorical
  posterior is available (E9).
- **Hyperparameters, as given:** batch size 64, learning rate 1e-4, 12 transformer layers, 16 heads per
  layer, 100 diffusion steps, local size 25 for the 50 bp benchmark, 100 training epochs, 90%/10%
  train/eval split.
- **The published training call is one line:**
  `mdm = Diffusion_language(length = 50, transformer_local_size = 25, epochs = 100, model_name = "mdm", batch_size = 64)`
  followed by `mdm.train(...)`, and generation is `mdm.generate(sample_model_path, sample_number = 10000, seed = 0)`
  (pp. 12–13).

### What it is claimed to fix ([[du-2024-synthetic-promoter]] §MDM ensures robustness, p. 6)

- The problem is [[mode-collapse]] in [[generative-adversarial-network]]s, which the authors met in
  their own [[generative-adversarial-network|WGAN]]: "we still encountered mode collapse during the training process, where
  every sequence resembled a same pattern like "AAA … AAA"".
- The stated mechanism of the fix: "MDM has converted the estimation process into a transformation from
  x_t to x̂₀, which eliminates the risk of being trapped in local minima."
- The claimed outcome: "MDM did not experience mode collapse even once across experiments on multiple
  datasets and various sampling scales", which they argue buys practical freedom — "MDM allows us to
  set a considerably high number of training epochs without concerning about mode collapse or
  non-replicable results" (p. 6).

### Where it is weakest ([[du-2024-synthetic-promoter]] §Limitations of the study, p. 8; p. 13)

- **Long sequences.** "Applying MDM to generate kilobase-level DNA sequences requires considerable
  computational resources and time", and the cost is in sampling, not training: "the major
  computational bottleneck lies in the sampling process rather than in training." On one GeForce RTX
  3090 the maximum sampling batch is 10,000 at 50 bp and 8 at 1,000 bp — a drop by a factor of 1,250
  in batch size for a twentyfold increase in length (10,000 ÷ 8 against 1,000 ÷ 50; ingest observation).
- **It loses at 1,000 bp.** GC-content divergence is the one metric where DDSM is better, and it is
  better exactly on the longest benchmark (Fig. 2D, p. 5).
- **Why it works is not established.** "the key model structures or data features fundamentally
  affecting its performance across different benchmarks have not yet been identified."

### The *in vivo* result, with its conditions ([[du-2024-synthetic-promoter]] p. 7; Fig. 4, p. 8)

- 24 designs predicted to be highly expressed were built; "all of them were experimentally demonstrated
  to be functional", functional meaning above a random control sequence at 50% GC.
- Two, L7 and L6, matched or exceeded [[bba-j23119]], "the strongest wild-type constitutive promoter
  that has been reported in *E. coli*", and the paper reports "119% activity of BBa_J23119" for its
  highest design.
- Four sequences the predictor scored low were also built and "exhibited low activities similar to
  random sequences", which the authors read as evidence for the predictor rather than for MDM.
- Conditions: *E. coli* NEB 5-alpha, LB with 50 µg/mL chloramphenicol, 1:100 dilution and 8 h shaking,
  200 µl per well in a 96-well plate, three biological replicates, sfGFP at 485/510 nm over OD₆₀₀
  (§Sample preparation and §Intensity measurement, pp. 15–16). Temperature is not stated.

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Highest activity of an MDM-generated promoter, relative to [[bba-j23119]] | 119 | % | *Escherichia coli* NEB 5-alpha, sfGFP on pMDM-P15A-DT5-RiboJ-B0034-SFGFP-B0015 | microplate | LB + 50 µg/mL chloramphenicol, 1:100 dilution, 8 h shaking, 200 µl/well in 96-well plate, three biological replicates, sfGFP 485/510 nm over OD₆₀₀; temperature not stated | [[du-2024-synthetic-promoter]] p. 7 |
| MDM designs functional in vivo | 24 of 24 (100) | % | *Escherichia coli* NEB 5-alpha, sfGFP on pMDM-P15A-DT5-RiboJ-B0034-SFGFP-B0015 | microplate | designs pre-ranked by the CNN expression predictor; "functional" = above a random control at 50% GC | [[du-2024-synthetic-promoter]] p. 7 |
| Motif pairs where MDM beats the WGAN of [[generative-adversarial-network]] on spacer distribution | 34 of 36 (94.4) | % | n/a (simulated JASPAR fungal-motif sequences) | in silico | 36,000 training sequences of 50 bp, 13 bp spacer, 1,000 per pair; MDM 100 epochs, WGAN 12; 36,000 sampled per model | [[du-2024-synthetic-promoter]] p. 6 |
| Motif pairs where MDM beats [[dirichlet-diffusion-score-model]] | 24 of 36 (66.7) | % | n/a (simulated JASPAR fungal-motif sequences) | in silico | as above, DDSM 100 epochs; Fig. 3D draws 35 cells, of which 23 are positive | [[du-2024-synthetic-promoter]] p. 6 |
| Significance of MDM's diversity advantage over DDSM | 1.7 × 10⁻¹⁶ | p value | *Escherichia coli* K12 MG1655; 50 bp σ70 promoter benchmark | in silico | Wilcoxon signed-rank over 100 random seeds, 10,000 sequences per seed, mean nearest-neighbour Levenshtein distance | [[du-2024-synthetic-promoter]] Fig. 2F, p. 5 |
| Inter-motif spacing at which MDM output is most enriched | 16–18 | bp | *Escherichia coli* K12 MG1655; 50 bp σ70 promoter benchmark | in silico | 10,000 sequences; PFM scan at threshold −1,000; the stated optimum is ~17 bp | [[du-2024-synthetic-promoter]] p. 4 |
| Maximum sampling batch, 50 bp | 10,000 | sequences per batch | n/a (model on one GPU) | in silico | single node, NVIDIA GeForce RTX 3090 | [[du-2024-synthetic-promoter]] p. 13 |
| Maximum sampling batch, 1,000 bp | 8 | sequences per batch | n/a (model on one GPU) | in silico | as above; the paper's stated bottleneck is sampling, not training | [[du-2024-synthetic-promoter]] p. 13 |
| Diffusion steps | 100 | steps | n/a (model hyperparameter) | in silico | default; batch 64, learning rate 1e-4, 12 transformer layers, 16 heads, local size 25 at 50 bp | [[du-2024-synthetic-promoter]] p. 12 |

## Agreements & Contradictions

Register entries that involve this page:
- [[contradictions#mdm-vs-ddsm-motif-pair-count]]: contradiction (within one source); status open

## Relationships

- **is-a** [[diffusion-model]] (the discrete-state member of the class)
- **uses** [[transformer]] (the 12-layer, 16-head denoiser)
- **contrasts-with** [[generative-adversarial-network|WGAN]] (the baseline it replaces; same research group)
- **contrasts-with** [[dirichlet-diffusion-score-model]] (the closest competitor, and the one that beats it at 1,000 bp)
- **contrasts-with** [[promodiff]] (continuous diffusion transferred to discrete data)
- **introduced-in** [[du-2024-synthetic-promoter]] as a promoter-design method; the multinomial diffusion formulation itself is credited there to Hoogeboom et al. (reference 22)
- **used-by** [[gpro]] (the package that ships it)
- **produces** [[promoter]] sequences for [[escherichia-coli]] and [[saccharomyces-cerevisiae]]
- **validated-by** [[convolutional-neural-network]] (the predictor that ranked its output before building)
- **trained-on** the four promoter benchmarks of [[escherichia-coli]] and [[saccharomyces-cerevisiae]]
- **measured-by** [[gc-content]], [[k-mer-frequency]], [[edit-distance]], [[sequence-logo]], [[blast]]

## Sources

- [[du-2024-synthetic-promoter]] (`15 synthetic promoter e.coli.pdf`): Abstract, p. 2; §MDM generates sequences capturing essential biological features of high quality, pp. 4–5; §MDM ensures robustness in sequence generation, p. 6; §MDM decouples the weak signal mixing, p. 6; §MDM-generated promoters show high in vivo validation rate, p. 7; §Limitations of the study, p. 8; key resources table, p. 11; §MDM training process, pp. 12–13; §Intensity measurement, pp. 15–16; Figs 1–4, pp. 3, 5, 7, 8; equations E3–E9
