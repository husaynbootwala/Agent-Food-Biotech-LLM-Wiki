---
title: "Dirichlet diffusion score model (DDSM)"
type: entity
category: computational-model
aliases: ["DDSM", "Dirichlet diffusion sore model"]
sources: [du-2024-synthetic-promoter]
model_class: [GenAI, Deep Learning]
validation: computational only
code_or_weights_available: code only
created: 2026-10-27
updated: 2026-10-27
---

# Dirichlet diffusion score model (DDSM)

**Definition:** A diffusion model for biological sequence generation that runs its diffusion on the
probability simplex via a Dirichlet process, introduced by Avdeyev et al. and named by
[[du-2024-synthetic-promoter]] as one of the "advanced diffusion models" the field had proposed for
DNA design before this work (§INTRODUCTION, p. 2).

## Profile

| Field | Value |
|---|---|
| Architecture | not described in this source beyond its name and its family — "diffusion model based on Dirichlet process" ([[du-2024-synthetic-promoter]] p. 5). The implementation used was "from their original publication" (p. 4), not reimplemented here |
| Task | *de novo* DNA sequence generation; here, promoter generation on four benchmarks at 50, 80, 165 and 1,000 bp ([[du-2024-synthetic-promoter]] pp. 4–5) |
| Inputs | noise, as for any diffusion model; the training input is the one-hot benchmark sequences ([[du-2024-synthetic-promoter]] p. 4) |
| Outputs | generated DNA sequences; 10,000 per sampling in every comparison here ([[du-2024-synthetic-promoter]] p. 4) |
| Training data | the same four benchmarks as [[multinomial-diffusion-model]]: 14,098 *E. coli* 50 bp σ70 promoters, 13,972 *E. coli* 165 bp regions, 102,954 *S. cerevisiae* 80 bp core promoters, 4,238 *S. cerevisiae* 1,000 bp regulatory sequences ([[du-2024-synthetic-promoter]] pp. 3–4). Nothing is said about what the original authors trained it on |
| Performance | second to MDM on almost everything, and better on one thing. It loses on 6-mer [[pearson-correlation-coefficient]] at all four lengths, on intra-sample [[edit-distance]] (p = 1.7 × 10⁻¹⁶ against it) and on 24 of 36 motif pairs in the decoupling simulation; it **wins on [[gc-content]] divergence at 1,000 bp**, the one place MDM is beaten ([[du-2024-synthetic-promoter]] pp. 4–6; Figs 2D–2F, p. 5). On robustness it tracks MDM closely across 60 epochs and is far above [[generative-adversarial-network|WGAN]] (Fig. 3A, p. 7) |
| Validation details | computational only in this source. No DDSM-designed sequence was built or measured; only MDM output went into the reporter assay ([[du-2024-synthetic-promoter]] p. 7; ingest observation) |
| Code or weights | code only: https://github.com/jzhoulab/ddsm, cited in the key resources table as "Dirichlet diffusion sore model (DDSM)" — printed with that misspelling ([[du-2024-synthetic-promoter]] p. 11) |
| Source wording | "advanced diffusion models like Dirichlet diffusion score model (DDSM) and continuous diffusion model with UNet (PromoDiff) have been proposed"; "both MDM and DDSM demonstrated superior performance across multiple biological criteria, with MDM performs slightly better than diffusion model based on Dirichlet process" ([[du-2024-synthetic-promoter]] §INTRODUCTION, p. 2; p. 5) |
| Classification rationale | `GenAI` and `Deep Learning` by family: it is a diffusion generative model and this source treats it as a peer of [[multinomial-diffusion-model]] throughout (unambiguous). `validation: computational only` is a statement about **this source**, which never built a DDSM design; the original DDSM paper is not in `raw/` (ingest inference) |

## Key Details

### As the benchmark MDM is measured against ([[du-2024-synthetic-promoter]])

- **It is the honest competitor.** The paper's own summary gives DDSM the second place rather than
  dismissing it: "both MDM and DDSM demonstrated superior performance across multiple biological
  criteria, with MDM performs slightly better than diffusion model based on Dirichlet process,
  highlighting the superiority of multinomial diffusion architectures in sequence design scenarios"
  (p. 5). The same sentence is the paper's argument that the *discreteness* of MDM, not diffusion in
  general, is what helps — the contrast being [[promodiff]], a continuous model that did worse than
  both.
- **It beats MDM once, and on the hardest benchmark.** "In the GC content metrics (Figure 2D), the MDM
  demonstrates the best performance on the data source with sequence lengths ranging from 50 to 165,
  but it performed slightly less than the DDSM on the dataset with sequence lengths equal to 1,000"
  (p. 4). Since MDM's own stated limitation is kilobase-scale generation (§Limitations, p. 8), DDSM
  is better exactly where MDM is weakest (ingest observation, from the two statements together).
- **Training settings here:** 100 epochs, default learning rate, "parameters both vary slightly
  differently for each benchmark" (p. 4); 12 epochs were used for WGAN and 100 for DDSM in the
  decoupling simulation (p. 6) and the diversity comparison (p. 14).
- **The decoupling margin is narrow and incompletely shown.** 24/36 pairs is 66.7%, against 94.4%
  versus WGAN — and Figure 3D, the panel that shows it, draws only 35 of the 36 cells
  ([[contradictions#mdm-vs-ddsm-motif-pair-count]]).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Rank on GC-content JS divergence, 1,000 bp benchmark | best of four | rank | *Saccharomyces cerevisiae*; 1,000 bp regulatory sequences | in silico | 10,000 sequences sampled; divergence averaged over three random seeds; bar values are not labelled on the figure | [[du-2024-synthetic-promoter]] p. 4; Fig. 2D, p. 5 |
| Motif pairs where DDSM beats MDM on spacer distribution | 12 of 36 | pairs | n/a (simulated JASPAR fungal-motif sequences) | in silico | complement of the stated 24/36 (36 − 24; ingest observation); 36,000 sequences of 50 bp, 13 bp spacer, DDSM 100 epochs | [[du-2024-synthetic-promoter]] p. 6 |
| Significance of MDM's higher diversity over DDSM | 1.7 × 10⁻¹⁶ | p value | *Escherichia coli* K12 MG1655; 50 bp σ70 promoter benchmark | in silico | Wilcoxon signed-rank, 100 seeds, 10,000 sequences per seed | [[du-2024-synthetic-promoter]] Fig. 2F, p. 5 |
| Training epochs used here | 100 | epochs | all four promoter benchmarks | in silico | default learning rate; per-benchmark parameters "vary slightly differently" | [[du-2024-synthetic-promoter]] p. 4 |

## Agreements & Contradictions

Register entries that involve this page:
- [[contradictions#mdm-vs-ddsm-motif-pair-count]]: contradiction (within one source); status open

## Relationships

- **is-a** [[diffusion-model]]
- **contrasts-with** [[multinomial-diffusion-model]]
- **contrasts-with** [[promodiff]]
- **used-in-process** the evaluation of [[multinomial-diffusion-model]] in [[du-2024-synthetic-promoter]]
- **trained-on** the four promoter benchmarks of [[escherichia-coli]] and [[saccharomyces-cerevisiae]]
- **measured-by** [[gc-content]], [[k-mer-frequency]], [[edit-distance]]

## Sources

- [[du-2024-synthetic-promoter]] (`15 synthetic promoter e.coli.pdf`): §INTRODUCTION, p. 2; §MDM generates sequences capturing essential biological features of high quality, pp. 4–5; §MDM ensures robustness in sequence generation, p. 6; §MDM decouples the weak signal mixing, p. 6; key resources table, p. 11; §Comparisons of data diversity, p. 14; Figs 2D–2F, p. 5; Fig. 3A and 3D, p. 7
