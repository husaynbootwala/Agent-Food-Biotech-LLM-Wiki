---
title: "PromoDiff"
type: entity
category: computational-model
aliases: ["continuous diffusion model with UNet"]
sources: [du-2024-synthetic-promoter]
model_class: [GenAI, Deep Learning]
validation: computational only
code_or_weights_available: code only
created: 2026-10-27
updated: 2026-10-27
---

# PromoDiff

**Definition:** A "continuous diffusion model with UNet" for promoter design, by Wang et al., named in
[[du-2024-synthetic-promoter]] alongside [[dirichlet-diffusion-score-model]] as one of the advanced
diffusion models already proposed for DNA (§INTRODUCTION, p. 2). It is the comparison that lets this
source argue the difference is not diffusion but *discrete* diffusion.

## Profile

| Field | Value |
|---|---|
| Architecture | a continuous diffusion model with a UNet denoiser; no further detail is given in this source ([[du-2024-synthetic-promoter]] §INTRODUCTION, p. 2) |
| Task | promoter sequence generation ([[du-2024-synthetic-promoter]] p. 2) |
| Inputs | noise in a continuous space, then mapped to discrete sequence — the mapping is the thing this source criticises, but it does not describe it (ingest observation) |
| Outputs | generated promoter sequences; 10,000 sampled for the inter-motif comparison here ([[du-2024-synthetic-promoter]] §Analysis of inter-motif distance, p. 13) |
| Training data | **not retrained here.** "The PromoDiff model is directly loaded from the pretrained model weights provided by Wang et al." ([[du-2024-synthetic-promoter]] p. 4), so what it was trained on is not stated and may differ from the benchmark the others were trained on — a caveat the comparison does not address (ingest observation) |
| Performance | the weakest of the generative models tested on knowledge-based metrics. Its inter-motif spacing distribution is the lowest and broadest of the six curves plotted (comparison of the six legend entries of Fig. 2B; ingest observation), and "the outputs of MDM show the highest enrichments in these regions, while those of PromoDiff show the poorest" ([[du-2024-synthetic-promoter]] §Analysis of inter-motif distance, p. 13; Fig. 2B, p. 5). On that basis it was **excluded** from the data-driven comparison: "Given that PromoDiff has shown relatively poor results under knowledge-driven metrics, we have chosen WGAN and DDSM for comparison" (p. 4) |
| Validation details | computational only in this source; no PromoDiff design was built or measured ([[du-2024-synthetic-promoter]] p. 7; ingest observation) |
| Code or weights | code only in the key resources table — https://github.com/wangxinglong1990/Promoter_design/ — although in practice this source used pretrained weights obtained from that work, so weights exist somewhere ([[du-2024-synthetic-promoter]] p. 11; p. 4; ingest observation) |
| Source wording | "advanced diffusion models like Dirichlet diffusion score model (DDSM) and continuous diffusion model with UNet (PromoDiff) have been proposed"; "We also found that PromoDiff yields relatively modest results, indicating that directly utilizing discrete diffusion models may be more suitable for DNA sequences, compared to transferring the continuous diffusion models to discrete space" ([[du-2024-synthetic-promoter]] §INTRODUCTION, p. 2; p. 5) |
| Classification rationale | `GenAI` and `Deep Learning`: a diffusion generative model with a convolutional (UNet) denoiser (unambiguous). `validation: computational only` is a statement about this source, which neither retrained nor built from it (ingest inference) |

## Key Details

### What this source uses it to argue ([[du-2024-synthetic-promoter]])

- **The point of including it is the discrete/continuous split.** MDM and DDSM both diffuse in a
  discrete or simplex space; PromoDiff diffuses in a continuous one and is then mapped to bases. Its
  poor result is read as evidence for the former: "directly utilizing discrete diffusion models may be
  more suitable for DNA sequences, compared to transferring the continuous diffusion models to discrete
  space" (p. 5).
- **It appears in only one of the six criteria** (count over the six comparisons the paper runs, named
  in this bullet; ingest observation)**.** PromoDiff is in the inter-motif comparison (Fig. 2B)
  and is listed among the models whose pretrained weights were used for that comparison (p. 13); it was
  dropped before GC content, 6-mer frequency, diversity, robustness and the decoupling simulation
  (p. 4). The conclusion about continuous diffusion therefore rests on one knowledge-based metric
  (ingest observation).
- **It was not retrained on the benchmark.** Unlike MDM, DDSM and WGAN, which were trained here on the
  same data, PromoDiff ran from the original authors' weights (p. 4). A model evaluated on a dataset it
  was not trained on is being asked a different question from the others, which the comparison does not
  note (ingest inference).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Inter-motif spacing enrichment | lowest and broadest of six curves | rank | *Escherichia coli* K12 MG1655; 50 bp σ70 promoter benchmark | in silico | 10,000 sequences from the original authors' pretrained weights; PFM scan at threshold −1,000, Gaussian kernel at covariance factor 0.5; no peak height is labelled on the figure | [[du-2024-synthetic-promoter]] §Analysis of inter-motif distance, p. 13; Fig. 2B, p. 5 |

No numeric value is printed for PromoDiff anywhere in this source; its result is given only as a rank
and as the shape of a curve (ingest observation).

## Relationships

- **is-a** [[diffusion-model]]
- **contrasts-with** [[multinomial-diffusion-model]] (discrete against continuous diffusion)
- **contrasts-with** [[dirichlet-diffusion-score-model]]
- **used-in-process** the evaluation in [[du-2024-synthetic-promoter]]
- **produces** [[promoter]] sequences

## Sources

- [[du-2024-synthetic-promoter]] (`15 synthetic promoter e.coli.pdf`): §INTRODUCTION, p. 2; §MDM generates sequences capturing essential biological features of high quality, pp. 4–5; key resources table, p. 11; §Analysis of inter-motif distance, p. 13; Fig. 2B, p. 5
