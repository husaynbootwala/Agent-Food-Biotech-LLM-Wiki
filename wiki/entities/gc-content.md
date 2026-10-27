---
title: "GC content"
type: entity
category: metric
aliases: ["CG content", "GC%"]
sources: [du-2024-synthetic-promoter]
created: 2026-10-27
updated: 2026-10-27
---

# GC content

**Definition:** "the occurrence of nucleotide G and C" in a DNA sequence, expressed as a percentage
([[du-2024-synthetic-promoter]] §Comparisons of GC content, p. 14). In this wiki it appears as a
**data-driven evaluation criterion** for generative DNA models: not a target to hit, but a
distribution that generated sequences should match in the natural set they were trained on.

## Key Details

### Why a generative model is held to it ([[du-2024-synthetic-promoter]] §Comparisons of GC content, p. 14)

The reason given is downstream processing, not biology: "The maintenance of GC content … is
significant for downstream analysis, as too high or too low GC content can harm the assembly, gel
electrophoresis, and PCR processes." A designed promoter has to be synthesised, assembled and
amplified before it can be tested, and GC extremes make each of those harder.

### How it is scored — a distribution, not a mean

This is the part worth copying. The metric is **not** "does the generated set have the right average GC
content"; it is the divergence between two whole distributions
([[du-2024-synthetic-promoter]] §Comparisons of GC content, p. 14):

- For each of three random seeds *i*, sample *n* = min(len(*P*), len(*Q*)) sequences from the natural
  GC-content list *P* and from the model's list *Q*, giving P_i and Q_i (p. 14).
- Compute the Jensen–Shannon divergence
  `js_div(i) = ½ KL(P_i ‖ M_i) + ½ KL(Q_i ‖ M_i)`, where M_i is the average of P_i and Q_i (p. 14).
- Average over the three seeds: `avg_js = (1/K) Σ js_div(i)` with K = 3 (p. 14).

(Equations E11 and E12 in
[[extracted/du-2024-synthetic-promoter/equations.md|equations]]; KL divergence computed with SciPy.)
Lower is better. 10,000 sequences were sampled per model per benchmark.

### What it separates, and what it does not

- **It is the one metric where [[multinomial-diffusion-model]] loses.** MDM "demonstrates the best
  performance on the data source with sequence lengths ranging from 50 to 165, but it performed
  slightly less than the DDSM on the dataset with sequence lengths equal to 1,000"
  ([[du-2024-synthetic-promoter]] p. 4; Fig. 2D, p. 5).
- **A position-independent model passes it easily.** [[position-specific-scoring-matrix]] sampling
  "can maintain a high level of GC content" while failing badly on fragment statistics (p. 14) — so GC
  content alone cannot tell a deep generative model from a base-frequency table. That is why the paper
  pairs it with [[k-mer-frequency]] (ingest inference, from the two metric definitions read together).
- **[[generative-adversarial-network|WGAN]] fails it worst**, and by a wide margin on the 1,000 bp yeast
  benchmark (Fig. 2D, p. 5). No bar in that panel is labelled, so the wiki records the ranking and not
  the values ([[extracted/du-2024-synthetic-promoter/figures/fig-2.md|Fig. 2D description]]).

### As a stability measure over training

GC content is also one of the three quantities tracked at every one of 60 training epochs in the
robustness sweep, alongside inner [[edit-distance]] and poly-A/T frequency: "MDM also maintains a
higher level of stability in both CG content and poly A/T frequency between consecutive epochs"
([[du-2024-synthetic-promoter]] p. 6; the supporting panels are Figures S4 and S5, which are not in
`raw/`).

### As a control-sequence specification

The random controls in the *in vivo* assay were defined by their GC content: "completely random
sequences with CG content at 50% are named as C1–C4" (Fig. 4 caption, p. 8), and the body's definition
of a functional promoter is one beating "a 45 bp random DNA sequences that GC content controlled at
50%" (p. 7). The length given there disagrees with the 50 bp used everywhere else in the study
([[extracted/du-2024-synthetic-promoter/gaps.md|gaps]] item 8).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| GC content of the random control sequences in the reporter assay | 50 | % | *Escherichia coli* NEB 5-alpha, sfGFP on pMDM-P15A-DT5-RiboJ-B0034-SFGFP-B0015 | microplate | four controls, C1–C4; length given as 45 bp in the body and not stated in the caption | [[du-2024-synthetic-promoter]] p. 7; Fig. 4 caption, p. 8 |
| Random seeds averaged for one JS-divergence score | 3 | seeds | n/a (metric definition) | in silico | 10,000 sequences sampled per model; n = min(len(P), len(Q)) drawn per seed | [[du-2024-synthetic-promoter]] §Comparisons of GC content, p. 14 |
| MDM's rank on GC-content JS divergence | best of four at 50 and 165 bp; second at 1,000 bp | rank | *Escherichia coli* and *Saccharomyces cerevisiae* promoter benchmarks | in silico | four benchmarks at 50, 80, 165 and 1,000 bp; bar values not labelled | [[du-2024-synthetic-promoter]] p. 4; Fig. 2D, p. 5 |

## Relationships

- **measured-by** Jensen–Shannon divergence between the natural and generated GC-content distributions
- **used-in-process** evaluation of [[multinomial-diffusion-model]], [[dirichlet-diffusion-score-model]], [[generative-adversarial-network|WGAN]] and [[position-specific-scoring-matrix]]
- **contrasts-with** [[k-mer-frequency]] (a marginal statistic against a joint one)
- **part-of** the evaluation criteria set of [[du-2024-synthetic-promoter]]

## Sources

- [[du-2024-synthetic-promoter]] (`15 synthetic promoter e.coli.pdf`): §MDM generates sequences capturing essential biological features of high quality, p. 4; §MDM ensures robustness in sequence generation, p. 6; §MDM-generated promoters show high in vivo validation rate, p. 7; Fig. 4 caption, p. 8; §Comparisons of GC content, p. 14; Fig. 2D, p. 5; equations E11–E12
