---
title: "Maximum mean discrepancy (MMD)"
type: entity
category: metric
aliases: ["MMD"]
sources: [ren-2026-protein-generation]
created: 2026-10-26
updated: 2026-10-26
---

# Maximum mean discrepancy (MMD)

**Definition:** A two-sample statistic used to test whether generated data match the training
distribution: "The MMD [23] serves as a test statistic for this purpose, comparing the mean embeddings
within a reproducing kernel Hilbert space (RKHS)"
([[ren-2026-protein-generation]] §Evaluation metrics, p. 2).

## Key Details

### In [[ren-2026-protein-generation]] (§Evaluation metrics, p. 2; Table 1, p. 10)

- **Why a two-sample statistic at all:** "Since the primary objective of generative models is to
  accurately replicate the distribution of target data, it is logical to evaluate their performance
  using a two-sample statistic that compares the distributions of both the generated data and the
  training data" (§Evaluation metrics, p. 2).
- **It is computed on features, not sequences.** "For protein sequence data, which pose challenges for
  direct analysis, this evaluation can be effectively conducted on extracted feature vectors"
  (§Evaluation metrics, p. 2).
- **Direction:** Table 1 labels it "MMD (Similarity)" and the best model carries the smallest value, so
  lower is better (Table 1, p. 10; ingest inference).
- **It is the base for the conditional metric.** [[mean-reciprocal-rank]] "enhances the MMD metric by
  calculating the MMD between subsets of sequences corresponding to each label"
  (§Evaluation metrics, p. 2).
- **The formal definition is not in the article:** "The detailed definition of evaluation metrics is
  proposed in the supplementary" (§Evaluation metrics, p. 2), and the supplement is not in `raw/`
  ([[extracted/ren-2026-protein-generation/gaps.md|gaps]] item 11).
- The metric is dimensionless and no units column is printed with it (Table 1, p. 10; ingest
  observation).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| MMD, ProteinRG | 0.034 | dimensionless | n/a (sequence datasets) | in silico | 157 890 sequences, 50 GO labels; best of the five | [[ren-2026-protein-generation]] Table 1, p. 10 |
| MMD, OpLGAN | 0.036 | dimensionless | n/a (sequence datasets) | in silico | as above | [[ren-2026-protein-generation]] Table 1, p. 10 |
| MMD, ProteoGAN | 0.043 | dimensionless | n/a (sequence datasets) | in silico | as above | [[ren-2026-protein-generation]] Table 1, p. 10 |
| MMD, ProGen | 0.048 | dimensionless | n/a (sequence datasets) | in silico | scaled down and retrained on this dataset | [[ren-2026-protein-generation]] Table 1, p. 10 |
| MMD, CVAE | 0.232 | dimensionless | n/a (sequence datasets) | in silico | conditional VAE, 50 labels, Bayesian hyperparameter search | [[ren-2026-protein-generation]] Table 1, p. 10 |

All five values come from one table and one dataset, so they are comparable with each other and with
nothing else in the wiki (§7.7; ingest observation).

## Relationships

- **measured-by** — it measures [[proteinrg]], [[proteogan]], [[oplgan]], [[progen2]] and a conditional
  [[variational-autoencoder]] in this paper's benchmark
- **used-by** [[mean-reciprocal-rank]], which is built on per-label MMD
- **contrasts-with** [[mean-reciprocal-rank]] (distributional similarity against conditional
  consistency)
- **used-in-process** evaluation of [[de-novo-protein-design]]

## Sources

- [[ren-2026-protein-generation]] (`11 data scarcity in LLMs.pdf`): §Evaluation metrics, p. 2;
  §Comparative analysis, pp. 7–8; Table 1, p. 10
