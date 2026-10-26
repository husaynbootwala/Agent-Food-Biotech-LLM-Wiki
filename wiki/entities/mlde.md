---
title: "ML-guided directed evolution"
type: entity
category: engineering-method
aliases: ["MLDE", "ML-guided Directed Evolution"]
sources: [ullah-2026-enzyme-engineering]
created: 2026-10-26
updated: 2026-10-26
---

# ML-guided directed evolution

**Definition:** [[directed-evolution]] in which a model, not chance, proposes the variants: MLDE is used
for "Navigating enzyme fitness landscapes; predicting activity, stability, and substrate specificity of
variants; reducing experimental burden in directed evolution campaigns"
([[ullah-2026-enzyme-engineering]] Table 2, p. 11).

## Key Details

### In [[ullah-2026-enzyme-engineering]] (Table 2, p. 11; Table 1, p. 4; §3.3, p. 7)

- **How it is built:** it "Combines sequence encodings or PLM embeddings with supervised models (Ridge,
  RF, GBM, CNN); active learning loop alternates wet-lab assays with computational predictions"
  (Table 2, p. 11). See [[protein-language-model]], [[random-forest]], [[gradient-boosting]],
  [[convolutional-neural-network]], [[active-learning]].
- **Its reported result:** "demonstrated up to 42-fold improvement in pharmaceutical synthesis"
  (Table 2, p. 11). The review gives no enzyme, substrate or reaction conditions for that figure
  (ingest observation).
- **Why it exists.** The review ties it to a specific classical failing: "the mechanistic opacity of
  directed evolution motivated ML-guided fitness landscape modeling" (§2.1, p. 3). Its hoped-for form is
  "a universally applicable, cost-effective ML-guided directed evolution (MLDE) process for biocatalysis
  researchers in their routine investigations" (§3.3, p. 7).
- **Its library economics** are what distinguish it in Table 1: the ML-guided row needs "Virtual: 10⁶;
  Experimental: 10²−10³" against directed evolution's 10⁶−10⁹ experimental variants, on "Moderate
  (sequence data/labeled assay measurements)" prior knowledge (Table 1, p. 4). Its listed advantages are
  "Data-driven; uncovers epistatic landscapes; greatly reduces wet-lab burden; scalable to any
  measurable phenotype".
- **Its stated limits:** "Requires labeled training data; model generalization limited across protein
  families; interpretability challenges; overfitting risk with small data sets" (Table 1, p. 4). §3.3
  expands the generalization problem: models "are frequently trained on data derived from a single
  protein family under specific substrates and reaction conditions, which may not be broadly applicable
  across different contexts", with [[transfer-learning]] proposed as the remedy (§3.3, p. 7).
- **Zero-shot scores feed it:** EVmutation and ESM-1v are "used as ZS scores in MLDE pipelines to guide
  library design" (Table 2, p. 11). See [[zero-shot-prediction]].
- Table 1's representative application for the ML-guided row is "MLDE for pharmaceutical synthesis
  (Yang et al., 2019)" (Table 1, p. 4).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Improvement in pharmaceutical synthesis | up to 42 | -fold | not stated | not stated | enzyme, substrate and conditions not stated | [[ullah-2026-enzyme-engineering]] Table 2, p. 11 |
| Library size, virtual | 10⁶ | variants | n/a | in silico | as tabulated for the ML-guided strategy | [[ullah-2026-enzyme-engineering]] Table 1, p. 4 |
| Library size, experimental | 10²−10³ | variants | n/a | in vitro | as tabulated for the ML-guided strategy | [[ullah-2026-enzyme-engineering]] Table 1, p. 4 |

## Relationships

- **extends** [[directed-evolution]] by replacing random proposal with model prediction
- **uses** [[protein-language-model]] embeddings, [[random-forest]], [[gradient-boosting]],
  [[convolutional-neural-network]], [[active-learning]] and [[zero-shot-prediction]] scores
- **used-by** [[high-throughput-screening]] campaigns, whose burden it is meant to cut
- **contrasts-with** [[semi-rational-design]], the pre-AI way of shrinking the same libraries
- **part-of** the [[design-build-test-learn-cycle]]

## Sources

- [[ullah-2026-enzyme-engineering]] (`10 AI driven biocatalyst design.pdf`): §2.1, p. 3; §3.3, p. 7;
  Table 1, p. 4; Table 2, p. 11
