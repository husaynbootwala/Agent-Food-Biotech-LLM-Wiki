---
title: "Pearson correlation coefficient"
type: entity
category: metric
aliases: ["PCC", "Pearson correlation", "Pearson r"]
sources: [du-2024-synthetic-promoter, shi-2026-ai-enzyme-engineering]
created: 2026-10-27
updated: 2026-10-27
---

# Pearson correlation coefficient

**Definition:** The linear correlation between two paired lists of numbers, running from −1 to 1. In
this wiki it does two jobs: it is how a **sequence-level predictor** is reported to agree with measured
values ([[dlkcat]], [[prekcat]], and the expression predictor of
[[du-2024-synthetic-promoter]]), and it is how a **generated sequence set** is scored against a natural
one on [[k-mer-frequency]].

## Key Details

### As the score of a distributional criterion ([[du-2024-synthetic-promoter]] §Comparisons of k-mer frequency, p. 14)

- The two lists correlated are not predictions and labels but **frequency vectors**: "We measure this
  maintenance ability by comparing the Pearson correlation coefficient between two lists of k-mer
  frequencies from natural and model-designed sequences." With *k* = 6 there are 4⁶ = 4,096 entries in
  each list (4 bases to the sixth power; ingest observation).
- Scored this way, [[multinomial-diffusion-model]] is best on all four benchmarks and
  [[position-specific-scoring-matrix]] sampling is the negative control that fails
  ([[du-2024-synthetic-promoter]] p. 5; p. 14).
- Figure 2E's y axis is labelled "PCC of 6-mer frequency with natural benchmarks" and runs 0.0 to 1.0,
  with every bar high in the Yeast_1000 group; **no bar is labelled**, so no value is recorded here
  ([[extracted/du-2024-synthetic-promoter/figures/fig-2.md|Fig. 2E description]]).
- Computed with `scipy.stats.pearsonr` ([[du-2024-synthetic-promoter]] §Statistical analyses, p. 16).

### As the accuracy of an expression predictor ([[du-2024-synthetic-promoter]] §Predictor training process, p. 13)

- The [[convolutional-neural-network]] that chose which MDM designs to build is reported only against
  its predecessor, and only through this coefficient: it "primarily aligns with that of Wang et al.,
  with a slight improvements in model architecture but the same Pearson correlation value on the 50 bp
  *E. coli* benchmark."
- **The value itself is never given.** The paper states that the new predictor matches the old one
  without printing either number, and refers comparisons against other predictors to the [[gpro]]
  package wiki, which is not in `raw/` (ingest observation).
- It is also the early-stopping criterion: training stops "if the model does not improve its Pearson
  correlation in the long term", with a patience of 50 epochs (p. 13).

### Elsewhere in the wiki

- [[shi-2026-ai-enzyme-engineering]] reports it as the headline accuracy of kinetic-parameter
  prediction: Table 5 gives "Pearson's r: 0.71 (test set)" with RMSE 1.06, and "strong correlation
  (r:0.94) with experimental data for enzyme mutants" — but for the pair "DLKcat/PreKcat" rather than
  for either model alone (Table 5, p. 11; see [[dlkcat]] and [[prekcat]]).
- **These values and this source's are not comparable.** Shi's coefficients relate predicted to
  measured kcat for individual enzymes; this source's relate a generated set's 6-mer frequency vector
  to a natural set's. Same statistic, different objects, different data (ingest observation, §7.7).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| CNN expression predictor's correlation on the 50 bp benchmark | not stated | dimensionless | *Escherichia coli* K12 MG1655; 50 bp σ70 promoter benchmark | in silico | 11,000 deduplicated sequences split 0.56 : 0.24 : 0.2; stated only to equal the predecessor model's value, which is also not printed | [[du-2024-synthetic-promoter]] §Predictor training process, p. 13 |
| MDM's rank on 6-mer frequency correlation | best of four on 4 of 4 benchmarks | rank | *Escherichia coli* 50 and 165 bp; *Saccharomyces cerevisiae* 80 and 1,000 bp | in silico | 10,000 sequences per model; `scipy.stats.pearsonr`; bar values not labelled | [[du-2024-synthetic-promoter]] p. 5; Fig. 2E, p. 5 |
| Early-stopping patience, measured on this coefficient | 50 | epochs | *Escherichia coli* K12 MG1655; 50 bp σ70 promoter benchmark | in silico | batch 64, 200 epochs maximum, learning rate 1e-5 | [[du-2024-synthetic-promoter]] §Predictor training process, p. 13 |

## Relationships

- **measured-by** `scipy.stats.pearsonr` in [[du-2024-synthetic-promoter]]
- **used-in-process** scoring of [[k-mer-frequency]]
- **used-in-process** evaluation of [[convolutional-neural-network]] expression predictors
- **contrasts-with** [[coefficient-of-determination]] (the other goodness-of-fit measure used in this wiki)
- **part-of** the evaluation criteria set of [[du-2024-synthetic-promoter]]

## Sources

- [[du-2024-synthetic-promoter]] (`15 synthetic promoter e.coli.pdf`): §MDM generates sequences capturing essential biological features of high quality, p. 5; §Predictor training process, p. 13; §Comparisons of k-mer frequency, p. 14; §Statistical analyses, p. 16; Fig. 2E, p. 5
- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): Table 5, p. 11, via [[dlkcat]] and [[prekcat]]
