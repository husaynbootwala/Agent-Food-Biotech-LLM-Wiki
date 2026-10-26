---
title: "Mean reciprocal rank (MRR)"
type: entity
category: metric
aliases: ["MRR"]
sources: [ren-2026-protein-generation]
created: 2026-10-26
updated: 2026-10-26
---

# Mean reciprocal rank (MRR)

**Definition:** A measure of whether a conditional generative model produces sequences that match the
label it was given: "the MRR [10] enhances the MMD metric by calculating the MMD between subsets of
sequences corresponding to each label"
([[ren-2026-protein-generation]] §Evaluation metrics, p. 2).

## Key Details

### In [[ren-2026-protein-generation]] (§Evaluation metrics, p. 2; Table 1, p. 10)

- **What it ranks.** "This involves ranking the RKHS distance between generated samples and their
  designated target label in comparison with distances from off-target labels"
  (§Evaluation metrics, p. 2).
- **What a poor score means.** "Essentially, this metric evaluates how frequently sets of real sequences
  with off-target labels are distributionally closer to the generated sequences than the real sequences
  bearing the target label" (§Evaluation metrics, p. 2).
- **Why it is needed alongside [[maximum-mean-discrepancy]]:** "In the context of conditional
  generation, it is crucial to evaluate the model's ability to produce sequences that align with
  specific target labels" — a model could match the overall distribution while ignoring the condition
  (§Evaluation metrics, p. 2; ingest inference).
- **Direction:** Table 1 labels it "MRR (Conditional consistency)" and the best model carries the
  largest value, so higher is better (Table 1, p. 10; ingest inference).
- **It separates the field more sharply than MMD does.** Across the five models MMD spans 0.034–0.232
  while MRR spans 0.301–0.603, and the two rankings do not agree in the middle: [[oplgan]] is second on
  both, but ProGen is fourth on MMD and last on MRR (Table 1, p. 10; ingest observation).
- **The formal definition is in the supplement**, which is not in `raw/`
  (§Evaluation metrics, p. 2; [[extracted/ren-2026-protein-generation/gaps.md|gaps]] item 11).
- It was also used as the y-axis of the ablation plots, "the MRR values as a function of the training
  steps" (§Discussion, p. 8; Fig. 7, p. 10).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| MRR, ProteinRG | 0.603 | dimensionless | n/a (sequence datasets) | in silico | 157 890 sequences, 50 GO labels; best of the five | [[ren-2026-protein-generation]] Table 1, p. 10 |
| MRR, OpLGAN | 0.597 | dimensionless | n/a (sequence datasets) | in silico | as above | [[ren-2026-protein-generation]] Table 1, p. 10 |
| MRR, ProteoGAN | 0.554 | dimensionless | n/a (sequence datasets) | in silico | as above | [[ren-2026-protein-generation]] Table 1, p. 10 |
| MRR, ProGen | 0.394 | dimensionless | n/a (sequence datasets) | in silico | scaled down and retrained on this dataset | [[ren-2026-protein-generation]] Table 1, p. 10 |
| MRR, CVAE | 0.301 | dimensionless | n/a (sequence datasets) | in silico | conditional VAE, 50 labels, Bayesian hyperparameter search | [[ren-2026-protein-generation]] Table 1, p. 10 |

All five values come from one table and one dataset, so they are comparable with each other and with
nothing else in the wiki (§7.7; ingest observation).

## Relationships

- **uses** [[maximum-mean-discrepancy]], computed per label
- **measured-by** — it measures [[proteinrg]], [[proteogan]], [[oplgan]], [[progen2]] and a conditional
  [[variational-autoencoder]]
- **contrasts-with** [[maximum-mean-discrepancy]] (conditional consistency against overall
  distributional similarity)
- **used-in-process** evaluation of [[de-novo-protein-design]]

## Sources

- [[ren-2026-protein-generation]] (`11 data scarcity in LLMs.pdf`): §Evaluation metrics, p. 2;
  §Comparative analysis, pp. 7–8; §Discussion, p. 8; Table 1, p. 10; Fig. 7, p. 10
