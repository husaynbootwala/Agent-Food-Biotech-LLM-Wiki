---
title: "ProteinRG"
type: entity
category: computational-model
aliases: []
sources: [ren-2026-protein-generation]
model_class: [GenAI, Deep Learning]
validation: computational only
code_or_weights_available: Not stated
created: 2026-10-26
updated: 2026-10-26
---

# ProteinRG

**Definition:** "a hierarchical model named ProteinRG that can generate functional protein sequences
using relatively small datasets. ProteinRG begins by generating a representation of a protein sequence,
leveraging existing large protein sequence models, before producing a functional protein sequence"
([[ren-2026-protein-generation]] Abstract, p. 1).

## Profile

| Field | Value |
|---|---|
| Architecture | three modules ([[ren-2026-protein-generation]] §Method, pp. 2–5; Fig. 2, p. 4). Module 1 fine-tunes [[esm|ESM-2]] through "a network architecture that includes a residual block and fully connected layers", with the latent representation extracted from the residual block and a cross-entropy loss (Eq. 2, p. 4). Module 2 is "a denoising diffusion probabilistic model (DDPM, [7]) and a transformer-based network", specifically "a decoder-only transformer" that predicts the final latent representation directly "rather than predicting the noise in the forward process as in the original diffusion model", with [[classifier-free-guidance]] (Eq. 3, p. 5). Module 3 is "a Conditional Wasserstein Generative Adversarial Network (CWGAN) with Gradient Penalty (CWGAN-GP)" plus "an auxiliary discriminative classifier capable of handling multiple classes", adapted from ADCGAN |
| Task | conditional de novo generation of functional protein sequences from annotation labels, under [[data-scarcity]] (Abstract, p. 1; §Method, p. 2) |
| Inputs | a [[gene-ontology]] annotation label Y; training pairs "{x, y} = {(xi, yi): i = 1, 2, ..., N}" of sequence and annotation (§Method, pp. 2–4) |
| Outputs | an amino acid sequence, generated in two steps — "Step 1: generate r ∼ P(R | Y = y)" then "Step 2: generate x ∼ P(X|R = r, Y = y)" (§Method, p. 4) |
| Training data | the Lysozyme and MDH datasets from UniProtKB, with [[gene-ontology]] annotations (§Datasets, p. 2); for the baseline comparison, "the protein sequence dataset included in [10], which consists of 157 890 protein sequences, each annotated with one of 50 distinct GO functions" (§Comparative analysis, p. 8). Module 1's base model, [[esm|ESM-2]], was "pretrained with 15 billion parameters on a dataset comprising over 60 million protein sequences from the UniRef50 database" (§Method, p. 4) |
| Performance | best of five models on all four metrics: MMD 0.034, MRR 0.603, AED 0.006, distance 0.001 (Table 1, p. 10). Generated MDH sequences reach "up to 95%" global identity to natural ones, with local identity "below 50%" in some regions (§Malate dehydrogenase sequences, p. 6) |
| Validation details | computational only. Evaluated at three levels — [[multiple-sequence-alignment]] with Shannon entropy, [[t-sne]] of [[esm|ESM-2]] embeddings, and [[alphafold2]] structure prediction — plus [[maximum-mean-discrepancy]], [[mean-reciprocal-rank]], average entropy difference and distance (§Results, p. 5; Table 1, p. 10). No sequence was expressed or assayed; the paper states that "In specific applications, such as studies targeting certain drugs through protein sequence generation, laboratory experiments are necessary to validate the generated results" (§Conclusion, p. 11) |
| Code or weights | not stated. The data availability statement points to a GitHub repository path and to UniProt, but the article states no licence, release or weights for the model itself ([[extracted/ren-2026-protein-generation/gaps.md|gaps]] item 3) |
| Source wording | "we introduce ProteinRG, a hierarchical generative model inspired by regeneration learning [21]" (§Introduction, p. 2); "Our two-stage model demonstrates superior performance compared with other one-stage generative models for protein sequence design" (§Introduction, p. 2) |
| Classification rationale | `GenAI` because the model's purpose is to generate new sequences by diffusion and a GAN, and `Deep Learning` because its three modules are a fine-tuned transformer language model, a transformer-based diffusion model and a Wasserstein GAN (§Method, pp. 4–5) (ingest inference) |

## Key Details

### In [[ren-2026-protein-generation]] (§Method, pp. 2–5; §Results, pp. 5–8; §Discussion, pp. 8–10)

- **The problem it is built for.** "the scarcity of functional protein sequence data for certain types
  can hinder the training of these models, which often require large datasets" (Abstract, p. 1). The
  dimensionality argument is explicit: with L = 2048 and A = 21, X has dimension 43 008, and "Training a
  generative model in such a high-dimensional space with limited data is extremely difficult"
  (§Method, p. 2). See [[data-scarcity]].
- **Why two stages help.** "A key feature of our approach is that we fine-tune a pretrained large
  protein sequence model for learning the representation function R, which captures more information
  than the annotation labels about the structural details of amino acid sequences. This makes the
  sampling process from P(R|Y) and then from P(X|R, Y) more effective than directly sampling from
  P(X|Y)" (§Method, p. 4). See [[regeneration-learning]].
- **Module 2's design choices:** the diffusion time step t "is encoded using a cosine embedding", and
  [[classifier-free-guidance]] is applied "during training, which involves randomly omitting the
  condition Y in 10% of the time steps" (§Method, p. 5).
- **Module 3's addition:** an auxiliary discriminative classifier was added "To enhance conditional
  consistency and address the issue of low intra-class diversity", using "mutually exclusive one-hot
  encoding for multi-class generated data" (§Method, p. 5). The β that weights it was tuned to 175,
  with performance declining above 300 (§Discussion, p. 10).
- **The representation matters more than the label.** "we observe that the model's performance improves
  with a representation from the protein LLM. Additionally, when comparing performance based on label
  conditions instead of a representation, we observe a faster convergence rate but reduced quality"
  (§Discussion, p. 10).
- **Fine-tuning ESM-2 made little difference:** "we observe that fine-tuning ESM-2 does not significantly
  affect the quality of the generated sequences", which the authors attribute to overlap between their
  training data and ESM-2's pretraining set (§Discussion, p. 10).
- **Generality claimed beyond proteins:** "the fundamental concept of employing a large model for
  learning data representation, dimension reduction, and hierarchical generative modeling is broadly
  applicable and can be extended to other challenges, such as modeling RNA data or any type of sequence
  data" (§Conclusion, p. 10).
- **A reported limitation of the conditioning:** generating diverse protein families at once requires
  that "the GO annotations database must contain a substantial number of labels to facilitate effective
  embedding and classification", which "can pose challenges related to data completeness and may incur
  additional costs due to the increased dimensionality" (§Conclusion, p. 11).
- **What the per-residue confidence plots are called** is unsettled in the article: it writes "the IDDT
  (Identification of Directly Determined Contacts [31]) results for each position" and the figures label
  the axis `Predicted IDDT`, but the cited reference is a message-passing contact-prediction paper
  (§Lysozyme sequences, p. 5; [[extracted/ren-2026-protein-generation/gaps.md|gaps]] item 4; ingest
  observation).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| MMD (similarity) | 0.034 | dimensionless | n/a (sequence datasets) | in silico | 157 890 sequences, 50 GO labels; best of five models | [[ren-2026-protein-generation]] Table 1, p. 10 |
| MRR (conditional consistency) | 0.603 | dimensionless | n/a (sequence datasets) | in silico | as above | [[ren-2026-protein-generation]] Table 1, p. 10 |
| AED (diversity) | 0.006 | dimensionless | n/a (sequence datasets) | in silico | as above; read as diversity "comparable with, and slightly higher than" the real sequences | [[ren-2026-protein-generation]] Table 1, p. 10 |
| Distance between distributions | 0.001 | dimensionless | n/a (sequence datasets) | in silico | as above | [[ren-2026-protein-generation]] Table 1, p. 10 |
| Global sequence identity of generated MDH sequences | up to 95 | % | n/a (MDH sequences) | in silico | 32 selected generated sequences, Biopython | [[ren-2026-protein-generation]] §Malate dehydrogenase sequences, p. 6 |
| Local identity in specific regions | below 50 | % | n/a (MDH sequences) | in silico | three-residue sliding window to the nearest training sequence | [[ren-2026-protein-generation]] §Malate dehydrogenase sequences, p. 6 |
| Optimal classifier weight β; threshold above which performance declines | 175; 300 | dimensionless | n/a | in silico | chosen by an optimization package | [[ren-2026-protein-generation]] §Discussion, p. 8 |
| Condition dropout in classifier-free guidance | 10 | % of time steps | n/a | in silico | Module 2 training | [[ren-2026-protein-generation]] §Method, p. 5 |
| Sequence dimension: length; amino acid types; total | 2048; 21; 43 008 | residues; types; dimensions | n/a | in silico | one-hot encoding, L × A | [[ren-2026-protein-generation]] §Method, p. 2 |
| ESM-2 pretraining: parameters; sequences | 15 billion; over 60 million | parameters; sequences | n/a | in silico | UniRef50 database, as stated for the base model | [[ren-2026-protein-generation]] §Method, p. 4 |

## Agreements & Contradictions

Register entries that involve this page:
- [[contradictions#gan-limitations-versus-proteingan-success]]: tension (within one source); status open

## Relationships

- **uses** [[esm]] (ESM-2) as the representation model, [[diffusion-model]] in Module 2,
  [[generative-adversarial-network]] (CWGAN-GP) in Module 3, [[transformer]] architecture throughout,
  and [[classifier-free-guidance]]
- **uses** [[regeneration-learning]] as its statistical basis
- **trained-on** [[uniprot]] sequences with [[gene-ontology]] annotations
- **measured-by** [[maximum-mean-discrepancy]], [[mean-reciprocal-rank]]
- **validated-by** [[t-sne]], [[multiple-sequence-alignment]], [[alphafold2]] structure prediction
- **contrasts-with** [[proteogan]], [[oplgan]], [[progen2]] and [[variational-autoencoder]]-based
  conditional models, the four one-stage baselines it is compared against
- **used-in-process** [[de-novo-protein-design]]
- **produces** generated [[lysozyme]] and [[malate-dehydrogenase]] sequences

## Sources

- [[ren-2026-protein-generation]] (`11 data scarcity in LLMs.pdf`): Abstract, p. 1; §Introduction,
  pp. 1–2; §Datasets, p. 2; §Method, pp. 2–5; §Results, p. 5; §Lysozyme sequences, p. 5;
  §Malate dehydrogenase sequences, pp. 5–7; §Comparative analysis, pp. 7–8; §Discussion, pp. 8–10;
  §Conclusion, pp. 10–11; Table 1, p. 10; Fig. 2, p. 4; Eq. 1, p. 2; Eq. 2, p. 4; Eq. 3, p. 5
