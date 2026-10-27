---
title: "k-mer frequency"
type: entity
category: metric
aliases: ["6-mer frequency", "k-mer similarity"]
sources: [du-2024-synthetic-promoter]
created: 2026-10-27
updated: 2026-10-27
---

# k-mer frequency

**Definition:** The frequency, across a sequence set, of every possible fragment of length *k* — "all
possible fragments with a length of k" ([[du-2024-synthetic-promoter]] §Comparisons of k-mer
frequency, p. 14). As an evaluation criterion for a generative DNA model, the question is whether the
generated set reproduces the natural set's frequency vector.

## Key Details

### What it is for ([[du-2024-synthetic-promoter]] §Comparisons of k-mer frequency, p. 14)

- The stated purpose is grammatical: "Ensuring that k-mer fragments … in natural sequences have the
  same occurrence opportunity in model-designed sequences is crucial for maintaining the biological
  grammars."
- **It is the joint statistic that [[gc-content]] is not.** A 6-mer is a co-occurrence of six bases, so
  a model that draws positions independently cannot match it even when it matches base composition
  exactly. The paper demonstrates this with its own control: "although PSSM sampling can maintain a
  high level of GC content, it lacks the ability to capture significant fragments" (p. 14). Pairing the
  two metrics is what makes the evaluation able to distinguish a deep generative model from a
  [[position-specific-scoring-matrix]] (ingest inference, from the two metric definitions and the PSSM
  result read together).

### How it is scored

- *k* = 6 throughout: "We quantify the 6-mer frequency list for each sampling, and compare these lists
  with the natural frequency list to calculate the [[pearson-correlation-coefficient]]" (p. 14).
  Higher is better; the scale runs to 1.0.
- 10,000 sequences sampled per model per benchmark, with PSSM sampling as the negative control (p. 14).
- Results are shown twice, "with both a scatterplot with a regression line (supplementary) and a bar
  plot" (p. 14) — the scatterplot is Figure S2, which is not in `raw/`
  ([[extracted/du-2024-synthetic-promoter/gaps.md|gaps]] item 1).

### The result

- "the MDM achieved the best performance across all four benchmarks"
  ([[du-2024-synthetic-promoter]] p. 4), and in the methods' own summary, "Both diffusion models
  outperform the WGAN model, while MDM demonstrates higher performance across benchmarks of all
  sequence lengths" (p. 14).
- This is the only one of the six criteria that MDM wins on **every** benchmark; GC content is lost at
  1,000 bp and the knowledge-based criteria are run on the 50 bp benchmark alone (ingest observation,
  from the per-metric results on pp. 4–5).
- Figure 2E labels no bar, so the margins are not recorded here
  ([[extracted/du-2024-synthetic-promoter/figures/fig-2.md|Fig. 2E description]]).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Fragment length used | 6 | nucleotides (k) | all four promoter benchmarks | in silico | 10,000 sequences per model; PSSM sampling as the negative control | [[du-2024-synthetic-promoter]] §Comparisons of k-mer frequency, p. 14 |
| MDM's rank on 6-mer Pearson correlation | best of four on 4 of 4 benchmarks | rank | *Escherichia coli* 50 and 165 bp; *Saccharomyces cerevisiae* 80 and 1,000 bp | in silico | as above; bar values not labelled on Fig. 2E | [[du-2024-synthetic-promoter]] p. 5; p. 14; Fig. 2E, p. 5 |

## Relationships

- **measured-by** [[pearson-correlation-coefficient]]
- **used-in-process** evaluation of [[multinomial-diffusion-model]], [[dirichlet-diffusion-score-model]] and [[generative-adversarial-network|WGAN]]
- **contrasts-with** [[gc-content]] (a joint statistic against a marginal one)
- **part-of** the evaluation criteria set of [[du-2024-synthetic-promoter]]
- **used-by** [[gpro]] (which implements the k-mer evaluation)

## Sources

- [[du-2024-synthetic-promoter]] (`15 synthetic promoter e.coli.pdf`): §MDM generates sequences capturing essential biological features of high quality, p. 5; §Comparisons of k-mer frequency, p. 14; §GPro package for efficient replications, p. 16; Fig. 2E, p. 5
