---
title: "De novo functional protein sequence generation: overcoming data scarcity through regeneration and large language models"
type: source
source_type: paper
aliases: ["Ren et al. 2026", "ProteinRG paper"]
sources: [ren-2026-protein-generation]
raw_file: "11 data scarcity in LLMs.pdf"
authors: [Chenyu Ren, Daihai He, Jian Huang]
year: 2026
venue: "Briefings in Bioinformatics 27, bbag095"
doi: "10.1093/bib/bbag095"
article_type: "Problem Solving Protocol"
created: 2026-10-26
updated: 2026-10-26
---

# De novo functional protein sequence generation: overcoming data scarcity through regeneration and large language models

**One-line summary:** [[proteinrg]], a two-stage generative model that first produces an [[esm|ESM-2]]
representation of a protein from its [[gene-ontology]] labels and only then the amino acid sequence,
so that functional sequences can be designed from datasets too small to train a one-stage model —
demonstrated on [[lysozyme]] and [[malate-dehydrogenase]] (Abstract, p. 1).

**Extraction:** [[extracted/ren-2026-protein-generation/fulltext.md|full text]] ·
[[extracted/ren-2026-protein-generation/audit.md|audit]] ·
[[extracted/ren-2026-protein-generation/gaps.md|gaps]]

## Overview

The problem is [[data-scarcity]]: "the scarcity of functional protein sequence data for certain types
can hinder the training of these models, which often require large datasets" (Abstract, p. 1). The
paper's two worked examples are both small: UniProtKB holds "only 711 unique full-length sequences" of
hexon, and "∼2650 unique full-length sequences for Lysozyme, comprising 1163 sequences for Lysozyme C
and 1490 sequences for Lysozyme G, and some lack essential keywords" (§Introduction, pp. 1–2).

The answer is [[regeneration-learning]]: factorize P(X | Y) through an intermediate representation R, so
the model learns the two easier conditional distributions P(R | Y) and P(X | R, Y) instead of the hard
one. The dimensionality argument is explicit — for a typical length L = 2048 and A = 21 amino acid types,
X has dimension 43 008, and "Training a generative model in such a high-dimensional space with limited
data is extremely difficult" (§Method, p. 2).

This is the wiki's first research article on generative protein design, as against the reviews that
describe the field. The whole 12-page article was read, text, Table 1, all seven figures and the three
equations. The supplement (Figs. S2, S6, S7a, S7b, S10 and the metric definitions) is cited but is not in
`raw/`, so several stated results cannot be checked here
([[extracted/ren-2026-protein-generation/gaps.md|gaps]] item 11).

## Key Contributions

- **ProteinRG**, a hierarchical model in three modules — "(a) the latent feature capture module, (b) the
  first-stage generative module, and (c) the second-stage generative module" — which generates a latent
  representation before the sequence (§Conclusion, p. 10; Fig. 2, p. 4).
- **A benchmark against four generative baselines** on 157 890 sequences with 50 GO labels, where the
  model leads on all four metrics ([[extracted/ren-2026-protein-generation/tables/table-1.md|Table 1]],
  p. 10).
- **A three-level evaluation protocol** — [[multiple-sequence-alignment]] and Shannon entropy at the 1D
  level, [[t-sne]] of [[esm|ESM-2]] embeddings at the 2D level, and [[alphafold2]] structures at the 3D
  level — rather than a single score (§Results, p. 5).
- **An ablation of the representation itself:** performance improves with the protein-LLM representation,
  and conditioning on labels alone gives "a faster convergence rate but reduced quality"
  (§Discussion, p. 10).
- **A novelty analysis that separates global from local identity:** generated MDH sequences reach up to
  95 % global identity to natural ones, "local identity in specific regions can drop to below 50%", and
  the low-identity regions coincide with high Shannon entropy — "flexible regions where diversity is
  tolerated and generated" (§Malate dehydrogenase sequences, p. 6).

## Experimental System

- **Proteins:** [[lysozyme]] (C and G) and [[malate-dehydrogenase]], both from UniProtKB, plus the
  157 890-sequence, 50-label set taken from the ProteoGAN paper for the comparison
  (§Datasets, p. 2; §Comparative analysis, p. 8).
- **Computational models:** [[proteinrg]] (this paper), with [[esm|ESM-2]] as the representation model
  and [[alphafold2]] for structure prediction; baselines [[proteogan]], [[oplgan]], ProGen
  ([[progen2]]) and a conditional [[variational-autoencoder]] (§Comparative analysis, pp. 7–8).
- **Datasets and annotations:** [[uniprot]] (UniProtKB) for sequences, [[gene-ontology]] for the
  conditioning labels (§Datasets, p. 2).
- **Supporting software**, named without further treatment: Clustal Omega, MMseqs2, scikit-learn,
  Biopython, MEGA (§Results, p. 5; Fig. 5, p. 8).
- **No organism and no laboratory work:** every result is computational. The paper says explicitly that
  for applications "laboratory experiments are necessary to validate the generated results"
  (§Conclusion, p. 11).

## Conditions & Scale

- **Scale:** `in silico` throughout. No enzyme was expressed, purified or assayed (ingest observation).
- **Model and data settings as stated:** sequence length L = 2048, A = 21 amino acid types, X dimension
  43 008; [[esm|ESM-2]] embedding 480-dimensional; t-SNE with n_components = 2 and scikit-learn
  defaults; MSA by Clustal Omega, and by MEGA for Fig. 5c; a sliding window of three residues for local
  identity; 32 selected generated sequences for the identity analysis (§Method, p. 2; §Results, p. 5;
  §Malate dehydrogenase sequences, p. 6).
- **Hyperparameters:** β = 175 chosen by an optimization package, with performance declining above
  β = 300; a 10-fold increase in β improves performance (§Discussion, p. 10).
- **Validation sets:** about 500 natural and 500 generated sequences for each t-SNE; six natural and six
  generated lysozyme sequences for the entropy analysis in the text, where the Fig. 3 caption says five
  and five (§Lysozyme sequences, p. 5; Fig. 3, p. 6;
  [[extracted/ren-2026-protein-generation/gaps.md|gaps]] item 1).

## Methods

1. **Factorize.** With R = R(X) a deterministic, lower-dimensional abstraction of the sequence,
   P(X | Y) = P(X | R, Y) P(R | Y) (Eq. 1, p. 2). Instead of modelling P(X | Y) directly, the model
   learns the two factors — this is [[regeneration-learning]], "analogous to approaches used in
   text-conditional image generation" (§Method, p. 4).
2. **Capture the latent feature.** R comes from a pretrained large protein model,
   [[esm|ESM-2]] (§Method, p. 2; Fig. 2, p. 4).
3. **First stage:** generate R from the [[gene-ontology]] annotation Y.
4. **Second stage:** generate the sequence X from R and Y, with a discriminative classifier whose
   weight β the paper tunes (§Discussion, p. 10).
5. **Evaluate** at three levels, plus [[maximum-mean-discrepancy]] for distributional similarity and
   [[mean-reciprocal-rank]] for conditional consistency, with average entropy difference for diversity
   (§Evaluation metrics, p. 2; Table 1, p. 10).

## Results

- **Distributions match.** The t-SNE clouds of generated and natural sequences overlap for both lysozyme
  and MDH, "suggesting that the generative model has successfully learned the underlying distribution of
  the data" (§Lysozyme sequences, p. 5; §Malate dehydrogenase sequences, pp. 5–7).
- **Conservation is preserved.** Shannon entropy per MSA position is "comparable" between natural and
  generated sequences (§Lysozyme sequences, p. 5).
- **Structures hold up.** Attention maps, per-position confidence and AlphaFold2 models "reveal a high
  degree of similarity between the generated and natural protein structures", and TM-scores in the
  supplement "indicate that the generated structures are largely consistent with their natural
  counterparts" (§Lysozyme sequences, p. 5; §Malate dehydrogenase sequences, p. 6).
- **It beats the four baselines on every metric** (Table 1, p. 10), and the authors read the AED column
  as showing the baselines producing "significantly lower diversity (OpLGAN, ProGen, ProteoGan) or
  excessively high diversity (CAVE)" — the latter spelled CVAE elsewhere
  ([[extracted/ren-2026-protein-generation/gaps.md|gaps]] item 10).
- **Stability is unchanged:** predicted ΔΔG distributions for generated and natural sequences "exhibit
  largely overlapping DDG distributions with only small differences in mean and median"
  (§Malate dehydrogenase sequences, pp. 6–7).
- **Fine-tuning ESM-2 did not help**, which the authors attribute to its pretraining already covering
  their data: the representations "might already encapsulate functional information about the protein
  sequences, potentially offering a broader perspective than that provided by GO annotations alone"
  (§Discussion, p. 10).

## Quantitative Results

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| MMD (similarity); MRR (conditional consistency), ProteinRG | 0.034; 0.603 | dimensionless | n/a (sequence datasets) | in silico | 157 890 sequences, 50 GO labels; lower MMD and higher MRR are better | Table 1, p. 10 |
| AED (diversity); distance, ProteinRG | 0.006; 0.001 | dimensionless | n/a | in silico | as above | Table 1, p. 10 |
| MMD; MRR, OpLGAN | 0.036; 0.597 | dimensionless | n/a | in silico | 50 unconditional GANs, one per label | Table 1, p. 10 |
| MMD; MRR, ProGen | 0.048; 0.394 | dimensionless | n/a | in silico | scaled down and retrained on this dataset | Table 1, p. 10 |
| MMD; MRR, CVAE | 0.232; 0.301 | dimensionless | n/a | in silico | conditional VAE, 50 labels, Bayesian hyperparameter search | Table 1, p. 10 |
| MMD; MRR, ProteoGAN | 0.043; 0.554 | dimensionless | n/a | in silico | conditional GAN on hierarchical GO annotations | Table 1, p. 10 |
| AED, OpLGAN; ProGen; CVAE; ProteoGAN | −0.062; −0.156; 0.247; −0.010 | dimensionless | n/a | in silico | negative values indicate lower diversity than real sequences | Table 1, p. 10 |
| Unique full-length lysozyme sequences in UniProtKB | ∼2650 | sequences | n/a (database) | in silico | 1163 lysozyme C and 1490 lysozyme G | §Introduction, p. 1 |
| Unique full-length hexon sequences in UniProtKB | 711 | sequences | n/a (database) | in silico | cited as the motivating example of data scarcity | §Introduction, p. 1 |
| Benchmark dataset size; distinct GO functions | 157 890; 50 | sequences; labels | n/a | in silico | taken from the ProteoGAN paper | §Comparative analysis, p. 8 |
| Sequence dimension: length; amino acid types; total | 2048; 21; 43 008 | residues; types; dimensions | n/a | in silico | one-hot encoding, L × A | §Method, p. 2 |
| ESM-2 embedding dimension | 480 | dimensions | n/a | in silico | reduced to 2 for t-SNE | §Results, p. 5 |
| Global sequence identity of generated MDH sequences | up to 95 | % | n/a (MDH sequences) | in silico | 32 selected generated sequences, Biopython | §Malate dehydrogenase sequences, p. 6 |
| Local identity in specific regions | below 50 | % | n/a (MDH sequences) | in silico | three-residue sliding window to the nearest training sequence | §Malate dehydrogenase sequences, p. 6 |
| Optimal β; threshold above which performance declines | 175; 300 | dimensionless | n/a | in silico | discriminative classifier weight | §Discussion, p. 10 |
| Confidence threshold for the high-confidence ΔΔG subset | ≥0.85 | dimensionless | n/a | in silico | stability comparison, supplement | §Malate dehydrogenase sequences, p. 6 |

No figure in this article prints a data value, so every number above comes from Table 1 or the prose
(ingest observation).

## Figures & Tables

- **Fig. 1** (p. 3): the regeneration concept, and the parallel between a natural-language LLM and a
  protein LLM. → [[extracted/ren-2026-protein-generation/figures/fig-1.md|description]]
- **Fig. 2** (p. 4): the three modules of ProteinRG.
  → [[extracted/ren-2026-protein-generation/figures/fig-2.md|description]]
- **Fig. 3** (p. 6): lysozyme — t-SNE, Shannon entropy, MSA.
  → [[extracted/ren-2026-protein-generation/figures/fig-3.md|description]]
- **Fig. 4** (p. 7): natural vs. generated lysozyme — attention map, per-position confidence, AlphaFold2
  structure. → [[extracted/ren-2026-protein-generation/figures/fig-4.md|description]]
- **Fig. 5** (p. 8): the same three analyses for MDH.
  → [[extracted/ren-2026-protein-generation/figures/fig-5.md|description]]
- **Fig. 6** (p. 9): natural vs. generated MDH, with the GO annotations used as input.
  → [[extracted/ren-2026-protein-generation/figures/fig-6.md|description]]
- **Fig. 7** (p. 10): ablations — with and without the LLM representation, with and without the
  classifier. → [[extracted/ren-2026-protein-generation/figures/fig-7.md|description]]
- **Table 1** (p. 10): the four metrics for five models.
  → [[extracted/ren-2026-protein-generation/tables/table-1.md|Table 1]]
- **Equations 1–3** (pp. 2, 4): the factorization, the ESM-2 fine-tuning loss and the training
  objective. → [[extracted/ren-2026-protein-generation/equations.md|equations]]

![[extracted/ren-2026-protein-generation/figures/fig-2.png]]

## Limitations & Open Questions

- **Stated by the authors** (§Conclusion, p. 11): generating diverse protein families at once needs a GO
  database with "a substantial number of labels", raising cost and dimensionality; the ESM-2 fine-tuning
  step needs refinement; and "In specific applications … laboratory experiments are necessary to
  validate the generated results".
- **No experimental validation at all** (ingest observation). Every claim is computational, including
  the structure comparisons, which use predictions rather than solved structures. This is the gap that
  [[shi-2026-ai-enzyme-engineering]] quantifies for the field as a whole.
- **Supplementary material is not in `raw/`** (ingest observation): Figs. S2, S6, S7a, S7b and S10, the
  dataset details and the formal metric definitions are all cited and absent, so the TM-score, ΔΔG and
  training-curve claims cannot be checked here
  ([[extracted/ren-2026-protein-generation/gaps.md|gaps]] item 11).
- **Within-source problems** (ingest observation), in
  [[extracted/ren-2026-protein-generation/gaps.md|gaps]]: the Fig. 3 caption says five natural and five
  generated sequences where the text says six and six and the panel shows ten rows (item 1); "IDDT" is
  expanded as "Identification of Directly Determined Contacts" and cited to a message-passing paper,
  although the plots are per-residue model confidence of the AlphaFold2 kind (item 4); both entropy
  panels label the x axis "Nucleotide Position" for amino acid alignments (item 6); the Fig. 6b GO list
  has seven identifiers in the caption and six in the body text (item 7); the body text describes a
  "Fig. 6c" that does not exist (item 8); the text calls Fig. 7c,d a comparison of β values while the
  caption and panels say with and without classifier (item 9); OpLGAN/OpL−GAN and CVAE/CAVE are spelled
  inconsistently (item 10); and "compared twith" appears in the abstract (item 12).
- **Food relevance is stated once and not pursued** (ingest observation): lysozyme is introduced for its
  use in "medicine, cosmetics, and food preservation" and for the egg-white allergy problem, with the
  stated aim of obtaining "protein sequences with desired functions that could remove the effect of
  allergenicity" (§Introduction, pp. 1–2) — but no allergenicity measurement or assessment appears
  anywhere in the paper. See [[allergenicity-assessment]].

- **Further within-source problems** (ingest observation), all in
  [[extracted/ren-2026-protein-generation/gaps.md|gaps]]: the lower attention map of Fig. 4b has its
  colour-bar tick labels clipped at the figure's right edge, so the top of that scale cannot be read
  (item 2); p. 6 prints "Figure 5 show the general analysis result", kept verbatim (item 13); and
  reference 19 is printed without a year or journal volume (item 14).

## Entities

- [[proteinrg]]: computational-model, the model introduced here
- [[proteogan]], [[oplgan]]: computational-model, the GAN baselines
- [[proteingan]]: computational-model, cited unnamed as ref. 9 in the introduction; not a baseline
- [[regeneration-learning]], [[data-scarcity]]: concept, the paper's framing
- [[maximum-mean-discrepancy]], [[mean-reciprocal-rank]]: metric, the evaluation statistics
- [[t-sne]], [[multiple-sequence-alignment]]: analytical-method, the evaluation tools
- [[gene-ontology]]: dataset, the conditioning labels
- [[lysozyme]], [[malate-dehydrogenase]]: enzyme, the two case studies
- [[esm]], [[alphafold2]], [[progen2]], [[variational-autoencoder]],
  [[generative-adversarial-network]], [[protein-language-model]], [[transformer]], [[uniprot]],
  [[transfer-learning]], [[de-novo-protein-design]], [[allergenicity-assessment]],
  [[generative-ai]], [[deep-learning]]: extended here

Mentioned without a page: ProtBert, ChatGPT, DeepMind, Clustal Omega, MMseqs2, scikit-learn, Biopython,
MEGA, hexon, Monte Carlo sequence design, reproducing kernel Hilbert space, Shannon entropy, TM-score,
ΔΔG (DDG), attention map, contact map, t-SNE perplexity defaults, Lysozyme C, Lysozyme G, mRNA design
as future work.

## Relation to Other Sources

- **It is the wiki's second research article on generative sequence design**, after
  [[steuer-2026-bitter-peptides]], and the first on whole proteins rather than short peptides;
  [[kim-2026-genai-synbio]], [[wu-2026-food-enzymes]], [[shi-2026-ai-enzyme-engineering]] and
  [[ullah-2026-enzyme-engineering]] are reviews of that field (comparison over the wiki's eleven
  source pages; ingest observation). The contrast with [[steuer-2026-bitter-peptides]] is the
  informative part: that paper carried its designs to a human sensory panel, while this one
  reports no expression, no assay and no enzyme activity.
- **It is a direct instance of the constraint all four reviews name.**
  [[kim-2026-genai-synbio]] argues that data, not architecture, is the binding constraint;
  [[shi-2026-ai-enzyme-engineering]] and [[ullah-2026-enzyme-engineering]] both name scarce and skewed
  functional data as the limit. This paper takes exactly that problem as its title and answers it
  architecturally, by moving the hard modelling step into a pretrained representation
  ([[transfer-learning]]).
- **The same enzyme, two sources, two purposes:** [[malate-dehydrogenase]] appears in
  [[shi-2026-ai-enzyme-engineering]] as ProteinGAN's demonstration, generating variants "with nearly 100
  mutations relative to the closest natural homologue" (§3.2.3, p. 6), and here as a ProteinRG case
  reaching "up to 95%" global identity to natural sequences. The two measure different things — mutation
  count from one homologue against identity to a training set. This paper reports no catalytic activity,
  and [[shi-2026-ai-enzyme-engineering]] says only that ProteinGAN "generated active variants", with no
  assay or conditions (§3.2.3, p. 6), so they are not comparable (§7.7; ingest observation). This paper
  also cites the ProteinGAN work itself, unnamed, as ref. 9 (§Introduction, p. 1; p. 11); see
  [[proteingan]].
- **Its food hook is lysozyme's allergenicity**, which connects to [[allergenicity-assessment]] and to
  the egg-white problem; [[lu-2026-microbial-proteins]] and [[wu-2026-food-enzymes]] carry the wiki's
  material on how such a claim would actually have to be assessed, which this paper does not attempt.
- **Register entries involving this source:**
  [[contradictions#allergenicity-prediction-for-de-novo-enzymes]],
  [[contradictions#gan-limitations-versus-proteingan-success]],
  [[contradictions#data-versus-architecture-remedy-divergence]].
