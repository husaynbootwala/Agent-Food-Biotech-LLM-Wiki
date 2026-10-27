---
title: "GPro"
type: entity
category: computational-model
aliases: ["GPro package", "GPro toolkit"]
sources: [du-2024-synthetic-promoter]
model_class: [GenAI, Deep Learning, Other]
validation: both
code_or_weights_available: code only
created: 2026-10-27
updated: 2026-10-27
---

# GPro

**Definition:** "a user-friendly Python package that systematically encapsulates a collection of
cutting-edge, GenAI-empowered models for promoter design", offering "a standardized pipeline that
covers the essential processes of promoter design, including training, optimization, and evaluation"
([[du-2024-synthetic-promoter]] §GPro package for efficient replications, p. 16). It is not itself a
model but the software through which this source's models are run, which is why it carries
`model_class: Other` alongside the families it ships.

## Profile

| Field | Value |
|---|---|
| Architecture | a Python package wrapping several generators, predictors and evaluation routines behind one interface; a model is instantiated, trained and sampled in two or three lines (e.g. `Diffusion_language(length = 50, transformer_local_size = 25, epochs = 100, …)`, then `.train(...)` and `.generate(sample_model_path, sample_number = 10000, seed = 0)`) ([[du-2024-synthetic-promoter]] pp. 12–13, 16) |
| Task | train, sample from and evaluate generative models for promoter design, reproducibly. "GPro enables the replication of MDM, WGAN, predictors, evaluates k-mer frequency, and provides all benchmark datasets along with performance comparisons of various models" ([[du-2024-synthetic-promoter]] p. 16) |
| Inputs | a benchmark dataset path and hyperparameters for training; a checkpoint, a sample count and a seed for generation; sequences and labels for the predictor ([[du-2024-synthetic-promoter]] pp. 12–13) |
| Outputs | trained checkpoints, generated sequence sets, predicted expression values, and the evaluation metrics ([[du-2024-synthetic-promoter]] pp. 12–13, 16) |
| Training data | n/a (a package, not a trained model). It ships the four benchmarks this source uses ([[du-2024-synthetic-promoter]] p. 16) |
| Performance | not measured as a package. Its practical claim is coverage and reproducibility: it holds "all benchmark datasets along with performance comparisons of various models", and extended analyses that did not fit the article — the sampling-limit simulations and the predictor comparisons across all four benchmarks — "have been published in the wiki of our toolkit GPro" ([[du-2024-synthetic-promoter]] pp. 13, 16). **Those analyses are therefore outside `raw/` and could not be read** (ingest observation) |
| Validation details | both, indirectly: every result in [[du-2024-synthetic-promoter]] that involves MDM, [[generative-adversarial-network|WGAN]] or the CNN predictor was produced through GPro ("the implementations of MDM and WGAN are directly by the GPro package", p. 4), including the designs that were built and measured *in vivo* (p. 7) |
| Code or weights | code only: https://github.com/WangLabTHU/GPro, cited in the key resources table to Wang et al. The environment is installable through Anaconda, and "the environment installation archive for offline machine access has been uploaded to Google Drive" with guidance in the package wiki ([[du-2024-synthetic-promoter]] p. 11; §Compute environment, p. 16) |
| Source wording | "we use the GPro package28 to efficiently replicate this model"; "GPro is a user-friendly Python package that systematically encapsulates a collection of cutting-edge, GenAI-empowered models for promoter design" ([[du-2024-synthetic-promoter]] p. 12; p. 16) |
| Classification rationale | `Other` is the primary class: GPro is a toolkit, not a model, and nothing is trained or predicted by GPro itself. `GenAI` and `Deep Learning` are carried because the package's own description is of the model families it ships and because the wiki reaches those models through this page (ingest inference) |

## Key Details

### What it is for ([[du-2024-synthetic-promoter]] §GPro package for efficient replications, p. 16)

- The package predates this paper — it is reference 28, Wang et al. 2024, *Bioinformatics* — and this
  source uses it as its own implementation layer rather than writing new code: "the implementations of
  DDSM and PromoDiff are from their original publications, while the implementations of MDM and WGAN
  are directly by the GPro package" (p. 4).
- **It is where the paper puts what did not fit.** Two sets of results are referred to the package's
  wiki rather than reported: the sampling-scale limits across all benchmarks ("To assess these
  performance limits, we conducted more detailed simulations on all benchmarks discussed in this paper.
  These performance analyses have been published in the wiki of our toolkit GPro", p. 13) and the
  comparison of the CNN predictor against "other previously proposed predictive models on all four
  benchmarks" (p. 13). Neither is in `raw/`, so the wiki records the claims and not the numbers.
- **Reproducibility is argued through environment, not just code.** "All codes are written in Python,
  using Anaconda as the environment manager. Virtual environments can be directly configured by
  installing the GPro package. The environment installation archive for offline machine access has been
  uploaded to Google Drive" (§Compute environment, p. 16).

### The published call signatures ([[du-2024-synthetic-promoter]] pp. 12–13)

- Generator: `Diffusion_language(length = 50, transformer_local_size = 25, epochs = 100,
  model_name = "mdm", batch_size = 64)`, then `.train(dataset = dataset_path, savepath = checkpoint_path)`
  and `.generate(sample_model_path, sample_number = 10000, seed = 0)`.
- Predictor: `CNN_K15_language(length = 50, epoch = 200, patience = 50)`, then
  `.train(dataset = dataset, labels = labels, savepath = save_path)` and
  `.predict_input(model_path = model_path, inputs = data_path)`.

## Relationships

- **used-by** [[du-2024-synthetic-promoter]] for every MDM, WGAN and predictor run
- **uses** [[multinomial-diffusion-model]], [[generative-adversarial-network]], [[convolutional-neural-network]]
- **used-in-process** [[promoter]] design
- **measured-by** [[k-mer-frequency]] (one of the evaluations it implements)

## Sources

- [[du-2024-synthetic-promoter]] (`15 synthetic promoter e.coli.pdf`): §MDM generates sequences capturing essential biological features of high quality, p. 4; key resources table, p. 11; §MDM training process, pp. 12–13; §Predictor training process, p. 13; §GPro package for efficient replications and §Compute environment, p. 16
