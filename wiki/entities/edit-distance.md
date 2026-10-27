---
title: "Edit distance"
type: entity
category: metric
aliases: ["Levenshtein distance", "inner edit distance", "intra-sample edit distance"]
sources: [du-2024-synthetic-promoter]
created: 2026-10-27
updated: 2026-10-27
---

# Edit distance

**Definition:** The Levenshtein distance between two sequences — the minimum number of single-character
insertions, deletions and substitutions that turns one into the other. In
[[du-2024-synthetic-promoter]] it is the operational definition of **diversity** for a set of generated
sequences, and therefore the quantity that detects [[mode-collapse]]
(§Comparisons of data diversity, p. 14).

## Key Details

### How a set's diversity is computed from it ([[du-2024-synthetic-promoter]] §Comparisons of data diversity, p. 14)

For a sample of *N* sequences:

- for each sequence *i*, take the distance to its nearest neighbour in the set:
  `min_dist(i) = min_{j≠i} Levenshtein(seq_i, seq_j)`;
- average over the set: `avg_dis(model, seed = k) = (1/N) Σ min_dist(i)`.

(Equations E13 and E14 in
[[extracted/du-2024-synthetic-promoter/equations.md|equations]]; computed with "the Python package
Levenshtein".) Using the *nearest* neighbour rather than the mean pairwise distance is what makes the
measure sensitive to a collapsed mode: a model that emits many near-duplicates scores low even if the
set spans a wide range overall (ingest inference, from the definition).

### Why it matters here

"Sampling with high data diversity enables more efficient exploration of the biological landscape and
helps to select a smaller pool of promising candidates for validation, thus saving time and expense"
(p. 14). Diversity is treated as a practical property of a design campaign, not an aesthetic one.

### The two experiments it carries

- **Across random seeds.** MDM, DDSM and WGAN were trained on the 50 bp *E. coli* benchmark (100, 100
  and 12 epochs), and each generated 10,000 sequences for each of **100 distinct random seeds**; the
  100 average distances per model were boxplotted (Fig. 2F, p. 5). MDM is highest, DDSM just below it,
  WGAN far below and not overlapping. The MDM-versus-DDSM gap is small but significant:
  **p = 1.7 × 10⁻¹⁶** by Wilcoxon signed-rank test (Fig. 2F; §Statistical analyses, p. 16).
- **Across training epochs.** In the robustness sweep, "we use the inner edit distance for each sample
  as a measure of data diversity" at each of 60 epochs (p. 6). MDM's trace is the highest and flattest of
  the three plotted; WGAN starts below 18, climbs steeply to about epoch 6, then oscillates well below
  the others (read off the three plotted traces of Fig. 3A, p. 7; ingest observation). This is the panel that shows [[mode-collapse]] as a time series rather than as an
  anecdote.
- **Caption and axis disagree** on Figure 3A: the caption calls the vertical axis "the intra class
  diversity of the sampled sequence", the axis itself is labelled "Inner Distance", and the method
  calls the quantity "the inner edit distance" (ingest observation;
  [[extracted/du-2024-synthetic-promoter/gaps.md|gaps]] item 5).

### What the numbers are, and are not

The diversity axis of Figure 2F runs 19.6 to 20.8 and of Figure 3A from below 18 to above 21, for 50 bp
sequences — so every model plotted sits between roughly 35% and 43% of the maximum edit distance two
50 bp sequences could have (axis ranges divided by the 50 bp sequence length; ingest observation), and
the whole MDM-versus-DDSM comparison happens inside the 19.6–20.8 window. **No value is labelled on
either figure**, so the wiki records the axis ranges and the ordering, not the values
([[extracted/du-2024-synthetic-promoter/figures/fig-2.md|Fig. 2F]],
[[extracted/du-2024-synthetic-promoter/figures/fig-3.md|Fig. 3A]]). The practical weight of a gap that
small is not discussed in the source (ingest observation).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Significance of MDM's diversity advantage over DDSM | 1.7 × 10⁻¹⁶ | p value | *Escherichia coli* K12 MG1655; 50 bp σ70 promoter benchmark | in silico | Wilcoxon signed-rank over 100 random seeds; 10,000 sequences per seed; mean nearest-neighbour Levenshtein distance per sample | [[du-2024-synthetic-promoter]] Fig. 2F, p. 5; §Statistical analyses, p. 16 |
| Sampling behind each model's diversity distribution | 100 × 10,000 | seeds × sequences | *Escherichia coli* K12 MG1655; 50 bp σ70 promoter benchmark | in silico | MDM and DDSM trained 100 epochs, WGAN 12 | [[du-2024-synthetic-promoter]] §Comparisons of data diversity, p. 14 |
| Axis range of the plotted diversity values | 19.6–20.8 | edit distance | *Escherichia coli* K12 MG1655; 50 bp σ70 promoter benchmark | in silico | box plot for MDM, DDSM and WGAN; no median or quartile is labelled, so no value is taken from it | [[du-2024-synthetic-promoter]] Fig. 2F, p. 5 |
| Training epochs over which diversity was tracked | 60 | epochs | *Escherichia coli* K12 MG1655; 50 bp σ70 promoter benchmark | in silico | 10,000 sequences sampled at each epoch, per model | [[du-2024-synthetic-promoter]] §MDM ensures robustness, p. 6 |

## Relationships

- **measured-by** the Levenshtein distance, nearest-neighbour then averaged
- **used-in-process** evaluation of [[multinomial-diffusion-model]], [[dirichlet-diffusion-score-model]] and [[generative-adversarial-network|WGAN]]
- **measured-by** the Wilcoxon signed-rank test, for the comparison between models
- **part-of** the evaluation criteria set of [[du-2024-synthetic-promoter]]
- **contrasts-with** [[mode-collapse]] (the failure this metric is designed to detect)

## Sources

- [[du-2024-synthetic-promoter]] (`15 synthetic promoter e.coli.pdf`): §MDM generates sequences capturing essential biological features of high quality, pp. 4–5; §MDM ensures robustness in sequence generation, p. 6; §Comparisons of data diversity, p. 14; §Statistical analyses, p. 16; Fig. 2F, p. 5; Fig. 3A, p. 7; equations E13–E14
