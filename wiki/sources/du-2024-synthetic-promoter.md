---
title: "Synthetic promoter design in Escherichia coli based on multinomial diffusion model"
type: source
source_type: paper
aliases: ["Du et al. 2024 (MDM)", "MDM promoter paper"]
sources: [du-2024-synthetic-promoter]
raw_file: "15 synthetic promoter e.coli.pdf"
authors: [Qixiu Du, May Nee Poon, Xiaocheng Zeng, Pengcheng Zhang, Zheng Wei, Haochen Wang, Ye Wang, Lei Wei, Xiaowo Wang]
year: 2024
venue: "iScience 27, 111207"
doi: "10.1016/j.isci.2024.111207"
article_type: "Research paper"
created: 2026-10-27
updated: 2026-10-27
---

# Synthetic promoter design in Escherichia coli based on multinomial diffusion model

**One-line summary:** A [[multinomial-diffusion-model]] is trained to generate *de novo*
[[escherichia-coli]] [[promoter]] sequences and is compared against three other deep generative
models on a structured set of evaluation criteria; 24 of its 50 bp designs were built and measured in
*E. coli*, all 24 drove the reporter, and the paper reports 119% of the activity of [[bba-j23119]] for its
strongest design
(Abstract, p. 2; §MDM-generated promoters show high *in vivo* validation rate, p. 7).

**Extraction:** [[extracted/du-2024-synthetic-promoter/fulltext.md|full text]] ·
[[extracted/du-2024-synthetic-promoter/audit.md|audit]] ·
[[extracted/du-2024-synthetic-promoter/gaps.md|gaps]]

## Overview

The paper makes two claims, and they are of different kinds. The first is about a model: the
[[multinomial-diffusion-model]] (MDM) generates promoters better than the
[[generative-adversarial-network|WGAN]] the same group published in 2020 and better than two other diffusion models,
[[dirichlet-diffusion-score-model]] and [[promodiff]] (Abstract, p. 2). The second is about
*how you would know*: the authors "propose a structured set of criteria for effectively comparing the
performance of generative models" (Abstract, p. 2), and most of the article is that criteria set being
applied — three knowledge-based measures ([[sequence-logo]] conservation, inter-motif spacing,
[[blast]] dissimilarity) and three data-driven ones ([[gc-content]], [[k-mer-frequency]],
[[edit-distance]] diversity), plus a robustness sweep over training epochs and a signal-decoupling
simulation.

The motivation given for leaving GANs behind is [[mode-collapse]]: the group's own WGAN "still
encountered mode collapse during the training process, where every sequence resembled a same pattern
like "AAA … AAA"" (§MDM ensures robustness, p. 6). The diffusion formulation is offered as the cure,
because it "has converted the estimation process into a transformation from x_t to x̂₀, which
eliminates the risk of being trapped in local minima" (p. 6).

What was read: all 16 PDF pages, all four figures panel by panel, the key resources table, all 15
display equations and the 37 references. **The supplemental information is not in `raw/`** — Figures
S1–S7 and Tables S1 and S2 are cited and could not be read, so the numbers behind Figure 4, the
MDM-versus-WGAN motif comparison and the t-SNE embedding are taken as reported and could not be
checked ([[extracted/du-2024-synthetic-promoter/gaps.md|gaps]] item 1).

## Key Contributions

- **MDM applied to promoter design**, with a 12-layer transformer denoiser over one-hot DNA and 100
  diffusion steps (§MDM training process, p. 12; Fig. 1, p. 3).
- **A six-metric evaluation set for generative DNA models**, split into knowledge-based and
  data-driven halves, with every metric defined operationally in STAR Methods (pp. 13–14) and two of
  them given explicit formulas ([[gc-content]], equations E11–E12; [[edit-distance]] diversity,
  E13–E14).
- **A robustness protocol:** sample 10,000 sequences at each of 60 training epochs and watch diversity,
  GC content and poly-A/T frequency, rather than judging a model by one checkpoint
  (§MDM ensures robustness, p. 6).
- **A signal-decoupling benchmark built from scratch:** 36,000 pseudo-sequences carrying all 36 pairs
  of six JASPAR fungal motifs separated by a 13 bp spacer, used to test whether a model reproduces the
  spacer distribution of each pair (§MDM decouples the weak signal mixing, p. 6; Fig. 3B, p. 7).
- **An *in vivo* validation at 100% hit rate:** 24 designs, 24 functional, two at or above [[bba-j23119]], which the paper calls "the strongest
  wild-type constitutive promoter that has been reported in *E. coli*" (p. 7; Fig. 4, p. 8).
- **An open implementation:** MDM, the WGAN and the predictor are all in the group's
  [[gpro]] package, with code and benchmarks deposited (key resources table, p. 11).

## Experimental System

- **Organisms and strains:** [[escherichia-coli]] — K12 MG1655 as the source of the two promoter
  benchmarks and the BLAST reference genome (p. 4), and NEB 5-alpha as the cloning and assay host
  (§Construction of recombinant plasmid, p. 15). [[saccharomyces-cerevisiae]] — only as the source of
  two of the four computational benchmarks (count over the four the paper defines; ingest observation:
  80 bp core promoters and 1,000 bp regulatory sequences,
  p. 4); no yeast experiment was done.
- **Enzymes and proteins:** none engineered. sfGFP is the reporter, measured at excitation 485 nm and
  emission 510 nm (§Intensity measurement, p. 15).
- **Computational models:** [[multinomial-diffusion-model]] (introduced here),
  [[dirichlet-diffusion-score-model]], [[promodiff]], [[generative-adversarial-network|WGAN]] and
  [[position-specific-scoring-matrix]] sampling as the control (p. 4);
  [[convolutional-neural-network]] as the expression predictor (§Predictor training process, p. 13);
  [[blast]] for the dissimilarity check (p. 14); [[gpro]] as the implementation of MDM, WGAN and the
  predictor (p. 11).
- **Substrates and products:** n/a (no bioprocess). The product of the work is DNA: 50 bp synthetic
  *E. coli* promoters, plus generated sequences at 80, 165 and 1,000 bp for the computational
  benchmarks only.
- **Genetic parts:** the test plasmid is
  pMDM-P15A-DT5-RiboJ-B0034-SFGFP-B0015 — a p15A low-copy origin, a DT5 terminator upstream of the
  promoter, the RiboJ insulator between promoter and ribosome binding site, B0034 as the RBS, sfGFP
  and the B0015 terminator (key resources table, p. 11; p. 7). [[bba-j23119]] is the reference
  promoter.

## Conditions & Scale

| Experiment | `scale` | Conditions as stated |
|---|---|---|
| MDM, DDSM, WGAN, PromoDiff and PSSM generation and all six evaluation metrics | `in silico` | 10,000 sequences sampled per model per comparison; MDM and DDSM trained 100 epochs, WGAN 12 epochs, PromoDiff loaded from the authors' pretrained weights (p. 4). MDM: batch 64, learning rate 1e-4, 12-layer transformer, 16 heads, 100 diffusion steps, local size 25 for 50 bp, 90%/10% train/eval split (p. 12) |
| Robustness sweep | `in silico` | 60 training epochs, 10,000 sequences sampled at each epoch, for MDM, DDSM and WGAN on the 50 bp *E. coli* benchmark (p. 6) |
| Diversity across seeds | `in silico` | 100 random seeds per model, 10,000 sequences per seed, 50 bp *E. coli* benchmark (p. 4; §Comparisons of data diversity, p. 14) |
| Signal-decoupling simulation | `in silico` | 36,000 pseudo-sequences of 50 bp; six JASPAR fungal motifs of 6–9 nt in all 36 pairs, 1,000 sequences per pair, 13 bp spacer; MDM and DDSM 100 epochs, WGAN 12 (p. 6; p. 14) |
| Expression predictor | `in silico` | 11,000 deduplicated 50 bp sequences split 0.56 : 0.24 : 0.2; batch 64, 200 epochs, learning rate 1e-5, early stopping after 50 epochs without improvement (§Predictor training process, p. 13) |
| Cloning | `n/a (construction step)` | Q5 endpoint PCR at T_m = 70 °C, Gibson assembly, transformation into NEB 5-alpha, selection on chloramphenicol, Sanger verification (p. 15) |
| Reporter assay | `microplate` | Luria-Bertani medium with 50 µg/mL chloramphenicol; overnight culture diluted 1:100 and shaken 8 h; 200 µl per well of a 96-well flat clear-bottom microplate; three biological replicates; fluorescence at 485/510 nm and OD₆₀₀ on a Varioskan FLASH (pp. 15–16) |
| Compute | `n/a (hardware)` | NVIDIA GeForce RTX 3090; maximum sampling batch 10,000 at 50 bp and 8 at 1,000 bp (p. 13; p. 16) |

Temperature and shaking speed for the cultures are **not stated**; the paper gives only "shake
overnight" and "shake for 8 h" (p. 15).

## Methods

**The model.** MDM treats a DNA sequence as a one-hot tensor of shape (N × L × 4) and corrupts it by a
categorical Markov chain, each step replacing a base with a uniform draw with probability β_t
(equation E3, p. 12). Denoising is learned by a transformer that predicts the clean sequence x̂₀ from
the noisy x̂_t and the timestep, parameterising the reverse step; the loss is the usual variational
bound, written out as equations E6–E9 (p. 12). The architecture is drawn in Fig. 1 (p. 3): token,
position and time embeddings summed, twelve transformer blocks, a classifier head, and a trajectory in
which gray "N" positions resolve into bases as denoising proceeds. All of this is
[[diffusion-model|diffusion]] in a discrete state space, which is the paper's argument against
[[promodiff]], a continuous diffusion model transferred to discrete data (p. 5).

**The criteria set** (STAR Methods, pp. 13–14) is the part most reusable beyond this paper:

- **[[sequence-logo]] conservation** — 10,000 natural and 10,000 generated sequences uploaded to
  WebLogo 3, logo range −50 to −1 (p. 13).
- **Inter-motif distance** — the −10 and −35 motifs located with their published positional frequency
  matrices through Biopython, background A 0.266 / C 0.218 / G 0.225 / T 0.291, detection threshold
  −1,000, and the spacer distribution smoothed with a Gaussian kernel at covariance factor 0.5
  (p. 13).
- **[[blast]] dissimilarity** — blastn against the "nucleotide collection" for *E. coli* MG1655,
  "somewhat similar sequences", expect threshold 1,000, and the distribution of E-values plotted
  (p. 14).
- **[[gc-content]]** — Jensen–Shannon divergence between the GC-content distributions of natural and
  generated sets, averaged over three random seeds (equations E11–E12, p. 14).
- **[[k-mer-frequency]]** — [[pearson-correlation-coefficient]] between the 6-mer frequency vectors of
  natural and generated sets, with PSSM sampling as the negative control (p. 14).
- **[[edit-distance]] diversity** — for each sequence the minimum Levenshtein distance to any other in
  the sample, averaged; 100 seeds per model, compared by Wilcoxon signed-rank test (equations E13–E14,
  p. 14).

**The predictor** is four 1D convolutional layers (kernel 5, stride 1, padding 2; output channels 100,
200, 200, 10), each followed by batch normalisation and ReLU, then max-pooling, flattening and a fully
connected layer to one value (§Predictor training process, p. 13). It is used only to choose which
generated promoters to build.

**The assay.** Relative promoter activity is the background-corrected fluorescence-per-OD of the clone
divided by that of [[bba-j23119]] (equation E15, p. 15), so every *in vivo* number in the paper is a
ratio to that one reference part.

## Results

- **Knowledge-based metrics.** MDM-generated promoters reproduce the −10 (TATAAT) and −35
  conservation of natural sequences (Fig. 2A), peak at 16–18 bp inter-motif spacing against the ~17 bp
  optimum (Fig. 2B), and are as dissimilar from the genome as random sequences by BLAST E-value
  (Fig. 2C) (p. 4). PromoDiff appears in only one of the three panels, the inter-motif comparison, where its curve is the
  lowest and broadest of the six plotted (comparison of the six legend entries of Fig. 2B; ingest
  observation); it was dropped before the data-driven comparison, the paper's own reason being that it "has
  shown relatively poor results under knowledge-driven metrics" (p. 4).
- **Data-driven metrics.** MDM's GC-content divergence is the smallest of the four models at 50 and
  165 bp but is beaten by DDSM at 1,000 bp, and its 6-mer Pearson correlation bar is the tallest in
  every group (comparison of the bars within each group of Figs 2D and 2E, neither of which labels a
  value; ingest observation) (p. 5). Its intra-sample edit distance box also sits above the other two
  across 100 seeds (Fig. 2F).
- **Robustness.** Over 60 epochs MDM's diversity trace is the highest and flattest of the three plotted,
  DDSM sits just below it, and WGAN starts far lower and oscillates (read off the three traces of
  Fig. 3A; ingest observation). The paper reports that "MDM did not experience
  mode collapse even once across experiments on multiple datasets and various sampling scales" (p. 6).
- **Signal decoupling.** On the 36-pair simulation MDM beats WGAN on 34/36 pairs and DDSM on 24/36
  (p. 6). Figure 3D, which shows the MDM−DDSM comparison, draws only 35 of the 36 cells; see
  Limitations.
- **In vivo.** All 24 designs selected for high predicted expression were functional; L7 and L6 matched
  or exceeded [[bba-j23119]], with the paper reporting 119% for its highest design; the four low-prediction controls behaved
  like the four random controls (p. 7; Fig. 4, p. 8).

## Quantitative Results

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Highest activity of an MDM-generated promoter, relative to [[bba-j23119]] | 119 | % | *Escherichia coli* NEB 5-alpha, sfGFP on pMDM-P15A-DT5-RiboJ-B0034-SFGFP-B0015 | microplate | LB + 50 µg/mL chloramphenicol, 1:100 dilution, 8 h shaking, 200 µl/well in a 96-well plate, three biological replicates, sfGFP 485/510 nm over OD₆₀₀; temperature not stated | §MDM-generated promoters…, p. 7 |
| MDM designs predicted to be highly expressed that were functional in vivo | 24 of 24 (100) | % | *Escherichia coli* NEB 5-alpha, sfGFP on pMDM-P15A-DT5-RiboJ-B0034-SFGFP-B0015 | microplate | "functional" defined as exceeding a random 45 bp sequence at 50% GC; see gaps item 8 | p. 7 |
| Motif pairs on which MDM's spacer distribution beats the WGAN's | 34 of 36 (94.4) | % | n/a (simulated JASPAR fungal-motif sequences) | in silico | 36,000 training sequences of 50 bp, 13 bp spacer, 1,000 per pair; MDM 100 epochs, WGAN 12; 36,000 sampled per model | §MDM decouples…, p. 6 |
| Motif pairs on which MDM beats [[dirichlet-diffusion-score-model]] | 24 of 36 (66.7) | % | n/a (simulated JASPAR fungal-motif sequences) | in silico | as above, DDSM 100 epochs; Fig. 3D draws 35 cells, of which 23 are positive | §MDM decouples…, p. 6; Fig. 3D, p. 7 |
| Inter-motif spacing at which MDM output is most enriched | 16–18 | bp | *Escherichia coli* 50 bp benchmark against MDM output | in silico | 10,000 sequences per model; motifs found by PFM scan at threshold −1,000 | §MDM generates sequences…, p. 4; Fig. 2B, p. 5 |
| Spacing said to be optimal for RNA polymerase binding | around 17 | bp | *Escherichia coli* | not stated | background value from the cited literature (refs 29, 30), not measured here | p. 4; p. 13 |
| Significance of MDM's diversity advantage over DDSM | 1.7 × 10⁻¹⁶ | p value | *Escherichia coli* 50 bp benchmark | in silico | Wilcoxon signed-rank over 100 random seeds, 10,000 sequences per seed, mean nearest-neighbour Levenshtein distance per sample | Fig. 2F, p. 5 |
| Sequences in the 50 bp *E. coli* benchmark | 14,098 | sequences | *Escherichia coli* K12 MG1655, σ70 promoters, from Thomason et al. (ref 26) | in silico | dRNA-seq expression levels; "most were unique in at least 15 of 50 bp" | p. 3 |
| Sequences in the 165 bp *E. coli* benchmark | 13,972 | sequences | *Escherichia coli*, from Johns et al. (ref 27) | in silico | RNA-seq expression, 165 bp upstream of annotated start codons | p. 4 |
| Sequences in the 80 bp yeast core-promoter benchmark | 102,954 | sequences | *Saccharomyces cerevisiae*, from Vaishnav et al. (ref 15) | in silico | YPD medium, gigantic parallel reporter assay; 110 bp trimmed by 30 bp flanks | p. 4 |
| Sequences in the 1,000 bp yeast regulatory benchmark | 4,238 | sequences | *Saccharomyces cerevisiae*, from Zrimec et al. (ref 7) | in silico | RNA-seq; promoters, coding regions, terminators and UTRs | p. 4 |
| Deduplicated sequences used to train the CNN predictor | 11,000 | sequences | *Escherichia coli* 50 bp benchmark | in silico | split 0.56 : 0.24 : 0.2; batch 64, 200 epochs, learning rate 1e-5, early stopping at 50 epochs | §Predictor training process, p. 13 |
| Maximum sampling batch, 50 bp | 10,000 | sequences per batch | n/a (model on one GPU) | in silico | single node, NVIDIA GeForce RTX 3090 | p. 13; p. 16 |
| Maximum sampling batch, 1,000 bp | 8 | sequences per batch | n/a (model on one GPU) | in silico | as above; the stated bottleneck is sampling, not training | p. 13 |
| Size of the sequence space the design problem is set in | 4⁵⁰ | sequences | n/a (combinatorial count for a 50 bp promoter) | not stated | as printed | §INTRODUCTION, p. 2 |

Every number above is a ratio, a count or a p value; the paper reports no titer, yield or rate, and no
food product is made. Comparison with the quantitative pages of enzyme-engineering sources in this wiki
is not meaningful (§7.7).

## Figures & Tables

- **Fig. 1** (p. 3): the MDM architecture and the noising/denoising trajectory, as a schematic.
  Read via: `visual` (caption `text-layer`). → [[extracted/du-2024-synthetic-promoter/figures/fig-1.md|description]]
- **Fig. 2** (p. 5): the six evaluation metrics, panels A–F. Read via: `visual`.
  → [[extracted/du-2024-synthetic-promoter/figures/fig-2.md|description]]
- **Fig. 3** (p. 7): robustness over 60 epochs (A), the simulation design (B), the comparison pipeline
  and spacer distributions (C), and the MDM−DDSM heat map, 35 of whose 36 cells are drawn and labelled (D). Read via:
  `visual`. → [[extracted/du-2024-synthetic-promoter/figures/fig-3.md|description]]
- **Fig. 4** (p. 8): the *in vivo* activities of 24 MDM promoters, BBa_J23119, four random controls and
  four low-prediction controls, as fold change to BBa_J23119. Read via: `visual`.
  → [[extracted/du-2024-synthetic-promoter/figures/fig-4.md|description]]
- **Key resources table** (p. 11): strains, kits, deposited data, the plasmid and every piece of
  software with its repository. Read via: `visual` (the text layer returns its cells out of order).
  → [[extracted/du-2024-synthetic-promoter/tables/table-1.md|table]]
- **Equations E1–E15** (pp. 3, 6, 12, 14, 15): the training objective, the heat-map value, the
  diffusion chain and loss, the GC and diversity metrics, and relative promoter activity. Only the
  first is numbered in the source. Read via: `visual`.
  → [[extracted/du-2024-synthetic-promoter/equations.md|equations]]

![[extracted/du-2024-synthetic-promoter/figures/fig-4.png]]

## Limitations & Open Questions

**Stated by the paper** (§Limitations of the study, p. 8): generating kilobase-scale DNA "requires
considerable computational resources and time", which "restricts its application to the *de novo*
generation of genome-scale sequences"; and although MDM was benchmarked across lengths, regions and
species, "the key model structures or data features fundamentally affecting its performance across
different benchmarks have not yet been identified". The compute limit is quantified on p. 13: the
maximum sampling batch falls from 10,000 at 50 bp to 8 at 1,000 bp on one RTX 3090, and "the major
computational bottleneck lies in the sampling process rather than in training".

**Found during ingest.** Each is also in [[extracted/du-2024-synthetic-promoter/gaps.md|gaps]], numbered there; the item numbers are given
below so that every one of the thirteen can be traced.

- **The 24/36 claim is not fully shown.** Figure 3D draws 35 of the 36 motif pairs — the (306, 306)
  cell is blank — and 23 of the 35 drawn cells are positive. The text's 24/36 holds only if the
  undrawn cell is positive (ingest observation; counted from the labelled cells transcribed in
  [[extracted/du-2024-synthetic-promoter/figures/fig-3.md|the figure description]]) ([[extracted/du-2024-synthetic-promoter/gaps.md|gaps]] item 3).
- **The training length of MDM and DDSM is given as both 100 and 200 epochs** on the same page (p. 4),
  with 100 stated twice elsewhere (p. 6, p. 14). Which run Figures 2D and 2E rest on is undecidable
  (ingest observation) ([[extracted/du-2024-synthetic-promoter/gaps.md|gaps]] item 12).
- **The random controls have two names and one disputed length.** The body calls them R1–R4, the figure
  C1–C4; the body gives their length as 45 bp where every other sequence in the study is 50 bp, and the
  caption gives no length (ingest observation) ([[extracted/du-2024-synthetic-promoter/gaps.md|gaps]] items 7 and 8).
- **The BLAST search is described against two different taxon ids** — 83333 (*E. coli* K-12, species
  level) in Results, 511145 (MG1655, strain level) in STAR Methods (ingest observation) ([[extracted/du-2024-synthetic-promoter/gaps.md|gaps]]
  item 10).
- **Figure 3C's colour bars run 0–12 while the method fixes the heat-map range at 5.5–18** (p. 14)
  (ingest observation) ([[extracted/du-2024-synthetic-promoter/gaps.md|gaps]] item 4).
- **Figure 3A's caption and its axis label disagree**: the caption says "the intra class diversity of
  the sampled sequence", the axis reads "Inner Distance", and the method calls it "the inner edit
  distance" (p. 14), which favours the axis (ingest observation) ([[extracted/du-2024-synthetic-promoter/gaps.md|gaps]] item 5).
- **The second display equation on p. 12 contradicts the sentence that introduces it:** the sentence
  defines the distribution of x_t by x₀, the equation prints `q(x_t | x_{t−1})`, identical to the
  equation above it. Transcribed as printed ([[extracted/du-2024-synthetic-promoter/gaps.md|gaps]] item 6).
- **A table cross-reference is truncated in print:** "detailed primer sequences for all sample were
  listed in T." (p. 15). The key resources table points the primers to Table S2, which is the likely
  intended target, but the sentence does not say so (ingest observation) ([[extracted/du-2024-synthetic-promoter/gaps.md|gaps]] item 9).
- **A sentence is printed twice, in two versions, on p. 6** — both saying the same thing about 60
  epochs and 10,000 sequences per epoch. Verified against a render as a printing in the published
  text, not an extraction artefact (ingest observation) ([[extracted/du-2024-synthetic-promoter/gaps.md|gaps]] item 13).
- **Two printed misspellings, kept verbatim:** "Dirichlet diffusion **sore** model" in the key
  resources table and the Figure 2 panel title "**Seuqence** logos" ([[extracted/du-2024-synthetic-promoter/gaps.md|gaps]] item 11).
- **No comparison against a non-generative baseline for the *in vivo* result.** The 24 built promoters
  were selected by the CNN predictor from MDM output; no WGAN- or DDSM-designed promoter was built, so
  the 100% hit rate is a property of the MDM-plus-predictor pipeline and not evidence that MDM beats
  the other generators *in vivo* (ingest inference, from the absence of any other designed construct in
  Fig. 4 and in §Construction of recombinant plasmid).
- **The key resources table cites eight works by a reference numbering that is not the article's own**
  (p. 11 against pp. 9–10); the body text uses the reference list's numbers. This wiki cites those works
  through the reference list (ingest observation) ([[extracted/du-2024-synthetic-promoter/gaps.md|gaps]] item 2).
- **Supplemental information is not in `raw/`.** Figures S1–S7 and Tables S1–S2 are cited; Table S1
  holds "all measurements" behind Figure 4, so no individual promoter activity could be recorded here
  ([[extracted/du-2024-synthetic-promoter/gaps.md|gaps]] item 1).

## Entities

- [[multinomial-diffusion-model]]: computational-model, introduced and benchmarked here
- [[dirichlet-diffusion-score-model]]: computational-model, benchmarked here as the closest competitor
- [[promodiff]]: computational-model, benchmarked here and found weakest on knowledge-based metrics
- [[position-specific-scoring-matrix]]: computational-model, the control generator and the motif representation
- [[convolutional-neural-network]]: computational-model, the expression predictor that chose which designs to build
- [[gpro]]: computational-model, the package that implements MDM, WGAN and the predictor
- [[blast]]: computational-model, the dissimilarity check
- [[diffusion-model]]: computational-model, the class MDM belongs to
- [[transformer]]: computational-model, the denoiser inside MDM
- [[generative-adversarial-network]]: computational-model, both the class the paper argues against and, as the group's own WGAN, the baseline it is replacing
- [[escherichia-coli]]: organism-strain, benchmark source, BLAST reference and assay host
- [[saccharomyces-cerevisiae]]: organism-strain, source of two computational benchmarks only
- [[promoter]]: gene-protein, the object designed
- [[bba-j23119]]: gene-protein, the reference promoter every *in vivo* number is relative to
- [[sequence-logo]]: analytical-method, one of the three knowledge-based criteria
- [[gc-content]]: metric, data-driven criterion
- [[k-mer-frequency]]: metric, data-driven criterion
- [[edit-distance]]: metric, the diversity and robustness criterion
- [[pearson-correlation-coefficient]]: metric, how the k-mer criterion is scored
- [[mode-collapse]]: concept, the failure mode the paper is built around

Mentioned without a page: JASPAR (the motif database the simulation motifs came from), WebLogo 3,
Biopython, PyTorch, SciPy, Seaborn, Anaconda, SnapGene, the Python Levenshtein package, sfGFP, RiboJ,
B0034, B0015, DT5, the p15A origin, Gibson assembly, NEB 5-alpha, Varioskan FLASH, t-SNE, contrastive
learning, the Wilcoxon signed-rank test, poly-A/T frequency, variational autoencoder, *E. coli* K12
MG1655.

## Relation to Other Sources

- **It is the primary study behind a claim [[kim-2026-genai-synbio]] makes in passing.** That review
  writes that "A pioneering study employed a Wasserstein GAN (WGAN) trained on native *E. coli*
  promoters to generate synthetic variants with tunable expression strengths, which were validated in
  *E. coli*" and places it among the early generative promoter work, whose verdict it gives as "established the
  feasibility of generative AI-guided synthetic CRE variant designs but remained confined to functional
  plausibility within isolated elements" (that review, p. 6). This source is by the same
  group and cites that WGAN work as its own reference 6 — and its whole argument is that the WGAN
  approach the review credits suffers [[mode-collapse]] in practice. The review's framing and this
  paper's result are compatible; the paper supplies the limitation the review's one-line summary does
  not carry. Recorded on [[promoter]] and [[generative-adversarial-network|WGAN]].
- **It gives [[diffusion-model]] its first promoter-scale benchmark in this wiki.** Earlier sources
  describe diffusion models for protein backbones ([[rfdiffusion]]) and RNA, with the class's
  performance "not quantified" on the [[diffusion-model]] page. This source quantifies it for DNA
  against three named competitors on four datasets.
- **It is the wiki's first source with an *in vivo* validation of fully *de novo* generated DNA.**
  Earlier generative work on the [[promoter]] and [[cis-regulatory-element]] pages is computational or
  validated only for individual elements.
- **No contradiction with an ingested source was found.** The disagreements this ingest recorded are
  all within this source (figure against text, page 4 against itself) and are listed under Limitations
  and in [[extracted/du-2024-synthetic-promoter/gaps.md|gaps]]; one of them, the Figure 3D count, is
  also in the register because it changes what the wiki can state.
- **Register entries involving this source:** [[contradictions#mdm-vs-ddsm-motif-pair-count]], [[contradictions#gan-limitations-versus-proteingan-success]]
