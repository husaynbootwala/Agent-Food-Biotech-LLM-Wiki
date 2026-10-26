---
title: "Zero-shot prediction"
type: entity
category: concept
aliases: ["zero-shot predictors", "ZS scores"]
sources: [ullah-2026-enzyme-engineering]
created: 2026-10-26
updated: 2026-10-26
---

# Zero-shot prediction

**Definition:** Ranking mutations without having measured any: zero-shot predictors are used for
"Predicting mutational fitness effects without labeled experimental data; prioritizing variants for
screening; functional annotation of sequence variants"
([[ullah-2026-enzyme-engineering]] Table 2, p. 11).

## Key Details

### In [[ullah-2026-enzyme-engineering]] (§4.1, pp. 9–10; Table 2, p. 11)

- **Where the signal comes from.** Two sources are named: evolutionary covariation and language-model
  likelihood — "Unsupervised models exploiting evolutionary covariation (EVmutation) or pretrained PLM
  log-likelihoods (ESM-1v); zero-shot ΔΔG and activity predictions" (Table 2, p. 11). See
  [[protein-language-model]], [[esm]].
- **It is a property of PLMs generally,** not of one tool: protein language models "have learned
  evolutionary signals from large amounts of protein sequence data, which predict mutational fitness in
  a zero-shot manner" (§4.1, p. 9).
- **One reported correlation:** "ESM-1v zero-shot PLM scores correlate with stability modifications in
  different protein families", placed beside supervised regression models trained on melting-temperature
  data for single point mutations and [[rosettafold]] structural embeddings for harder structural cases
  (§4.1, pp. 9–10). No coefficient is given (ingest observation). See [[melting-temperature]].
- **Its practical role is triage before the bench:** the scores are "used as ZS scores in MLDE pipelines
  to guide library design" (Table 2, p. 11), which is what makes it the cheap complement to
  [[high-throughput-screening]]. See [[mlde]].
- **Why it matters here:** the review's recurring constraint is labeled data — models need them, and
  food-relevant data are "skewed toward common enzyme families" (§5, p. 12). A predictor that needs none
  sidesteps that constraint for the ranking step, though not for validation (ingest inference).
- Table 1 lists ESM-1v first among the ML-guided strategy's key methods, and gives that strategy a
  prior-knowledge requirement of only "Moderate (sequence data/labeled assay measurements)" (Table 1,
  p. 4).

## Relationships

- **uses** [[protein-language-model]] log-likelihoods and evolutionary covariation
- **used-by** [[mlde]] to prioritise library members
- **contrasts-with** supervised prediction and [[high-throughput-screening]], both of which need
  measured data
- **part-of** the ML/fitness tool category of this review's Table 2

## Sources

- [[ullah-2026-enzyme-engineering]] (`10 AI driven biocatalyst design.pdf`): §4.1, pp. 9–10; §5, p. 12;
  Table 1, p. 4; Table 2, p. 11
