---
title: "pLM4Alg: Protein Language Model-Based Predictors for Allergenic Proteins and Peptides"
type: source
source_type: paper
aliases: ["Du et al. 2024", "pLM4Alg paper"]
sources: [du-2024-plm4alg]
raw_file: "14 pLM4alg allergenic proteins.pdf"
authors: [Zhenjiao Du, Yixiang Xu, Changqi Liu, Yonghui Li]
year: 2024
venue: "Journal of Agricultural and Food Chemistry 72, 752−760"
doi: "10.1021/acs.jafc.3c07143"
article_type: "Research paper"
created: 2026-10-27
updated: 2026-10-27
---

# pLM4Alg: Protein Language Model-Based Predictors for Allergenic Proteins and Peptides

**One-line summary:** Five binary classifiers built by embedding protein sequences with
[[esm]]-2 [[protein-language-model]]s of increasing size and training a small
[[convolutional-neural-network]] on the embedding; the largest reaches 95.1 ± 0.4% accuracy on a
balanced 16 058-sequence set, and the models handle sequences with missing or nonstandard residues,
which the authors say no existing allergenicity predictor does (Abstract, p. 1; Table 2, p. 5).

**Extraction:** [[extracted/du-2024-plm4alg/fulltext.md|full text]] ·
[[extracted/du-2024-plm4alg/audit.md|audit]] ·
[[extracted/du-2024-plm4alg/gaps.md|gaps]]

## Overview

The problem is regulatory as much as scientific: [[allergenicity-assessment]] of a new or modified
food protein starts with a bioinformatic comparison against known allergens, and the incumbent rule
— the FAO/WHO criteria, which look for an exact match over a window or a high identity over 80
residues — is a similarity search, not a learned model (§INTRODUCTION, pp. 1–2).

The paper's move is to replace hand-designed sequence descriptors with
[[protein-language-model]] embeddings. Five ESM-2 models of different size turn a sequence of any
length into one fixed-width vector, and a CNN classifies it (Fig. 1, p. 2). The output dimension is
the one thing varied across the five released models, which makes the paper a clean reading of what
model size buys: accuracy rises monotonically with embedding width, from 93.4% at 320 dimensions to
95.1% at 2560 (Table 2, p. 5).

All nine pages were read: text, both tables, both figures and the four equations. **The Supporting
Information is cited and is not in `raw/`** (SI Documents S2 and S3, holding the hyperparameter
search and the head-to-head re-fits on three other groups' data sets), so those results are recorded
here only as the paper states them ([[extracted/du-2024-plm4alg/gaps.md|gaps]] item 6).

## Key Contributions

- **The first use of protein language model embeddings for allergenicity prediction**, by the
  authors' own statement and not checked here (ingest observation): "to our best knowledge, they have not been used for predicting allergenic
  proteins/peptides" (Abstract, p. 1).
- **A balanced, length-matched data set of 16 058 sequences** — 8029 allergenic and 8029
  non-allergenic — built from five allergen databases plus UniProt, with the non-allergens sampled
  to match the allergens' length distribution (Fig. 1a, p. 2; Fig. 2, p. 3).
- **Five released models at five embedding widths**, so the size-performance relationship is
  reported rather than assumed (Table 2, p. 5).
- **Two capabilities the authors claim are new to this task**: handling "residue-missed sequences"
  and sequences with nonstandard amino acids, which follows from the pLM's masked-language-model
  training rather than from anything added here (Abstract, p. 1; §Pretrained pLMs…, p. 5).
- **A deployed web server** at `https://f6wxpfd3sh.us-east-1.awsapprunner.com`, on AWS App Runner,
  built with Flask 2.2.2 and Docker 24.0.5 (§Web Server Development, p. 4).

## Experimental System

- **Organisms and strains:** none. This is a sequence-classification study with no wet-lab work
  (ingest observation).
- **Enzymes and proteins:** no individual protein is named as a subject. The objects are allergenic
  and non-allergenic protein and peptide **sequences** drawn from the databases below.
- **Computational models:** [[esm]]-2 [[protein-language-model]]s at five sizes — esm2_t36_3B_UR50D
  (2560 dimensions), esm2_t33_650M_UR50D (1280), esm2_t30_150M_UR50D (640), esm2_t12_35M_UR50D (480),
  esm2_t6_8M_UR50D (320) — each feeding a [[convolutional-neural-network]] classifier (Conv1D →
  MaxPooling1D → Flatten → Dense → 2-way output). The sixth ESM-2 model, esm2_t48_15B_UR50D at 5120
  dimensions, is listed in Table 1 and **was not used**, "because of the excessive computation
  demands in sequence embeddings" (Table 1 footnote, p. 4). Comparators in Table 2: AlgPred 2.0,
  AllerStat, Allerdictor, AllerTOPv2, AllergenFP and five unnamed models.
- **Substrates and products:** n/a. The inputs are sequences; the output is a binary allergenic /
  non-allergenic call.
- **Data sources:** ALLERGOME, COMPARE, ALLERGEN ONLINE, IUIS and [[uniprot]] for the allergens;
  UniProt (Swiss-Prot, "high-quality, manually annotated, and nonredundant") for the non-allergens
  (Fig. 1a, p. 2; §Data Set Construction, pp. 3–4).

## Conditions & Scale

- **Scale:** `in silico` throughout. No experiment, no organism, no medium.
- **Data set split:** 8:2 train/test, with the test evaluation repeated "ten times with random data
  set divisions"; the reported ± values are the spread over those ten splits (Fig. 1a, p. 2;
  §Performance of pLMs-Based Models, p. 6).
- **Training set composition:** 6423 allergens and 6423 non-allergens (Fig. 1a, p. 2).
- **Hyperparameter search:** four hyperparameters — filter size, kernel size and stride in the
  convolutional layer, and units in the dense layer that follows — tuned by "customized grid searching",
  then the higher-performing combinations re-checked by 5-fold cross-validation. "Due to limited computation
  resources, random data set divisions were not performed during the grid search" (§Performance of
  pLMs-Based Models, p. 6).
- **Hardware ceiling, stated as a limit on use:** sequences above 900 residues were excluded "due to the limited sequence availability"; separately,
  "the computational requirements for embeddings become enormous, surpassing the capabilities of our
  test setup with 80 GB RAM and 40 GB GPU memory" (§Comparison with Existing Methods, pp. 6–7).
- **Sequence length range covered:** 0 to 900 residues, most below 400 (Fig. 2, p. 3).

## Methods

1. **Data set** (§Data Set Construction, pp. 3–4). 22 330 allergen sequences retrieved from the five
   databases, reduced to 8029 by removing duplicates and sequences over 900 residues; 557 590 UniProt
   sequences sampled down to 8029 non-allergens matched on the allergens' length distribution.
   **CD-HIT was deliberately not used**: "CD-HIT was not used for the nonredundancy construction
   since the superiority of pLMs in effective representation/embeddings of peptide/protein sequence",
   and preliminary runs with CD-HIT at 0.4 and 0.9 thresholds showed "the model performance was
   undermined by the decreased data set size" (p. 5; the preliminary runs are in SI Document S2,
   which is not in `raw/`).
2. **Embedding** (§Pretrained pLMs…, p. 5). ESM-2's final hidden state gives an *n*×*dim* matrix
   for an *n*-residue sequence; average pooling over residues yields one 1×*dim* vector, "thus
   allowing sequences with varying lengths to be unified to the same length".
3. **Classifier** (§CNN Model Architecture…, p. 3; Fig. 1b, p. 2). Conv1D → MaxPooling1D → Flatten →
   Dense → 2-unit output.
4. **Evaluation** (§Model Evaluation, p. 4). ACC, Sn, Sp and MCC by the four equations of
   [[extracted/du-2024-plm4alg/equations.md|equations.md]]; AUC via scikit-learn's `roc_auc_score`.

## Results

- **Accuracy rises with embedding width, monotonically across all five models** (Table 2, p. 5), and
  the paper attributes this to information retained by the encoder: "a higher output dimension means
  that the encoder preserved more information after the encoding process" (§Performance…, p. 6).
- **All five beat every comparator on accuracy, though not on every metric — AlgPred 2.0's sensitivity of 94.04% exceeds four of the five, and "not specified-3" has a higher specificity than pLM4Alg-320 (comparison across the rows of Table 2; ingest observation)** — but the paper says
  plainly why that is not a fair contest: "Considering the different data sets used in the listed
  models, it would be unfair to simply state that one performs better than others" (§Comparison…,
  p. 6).
- **So the authors re-ran their own models on three competitors' data sets.** On the AllerTOPv2 and
  AllergenFP sets their accuracy was 91.2–92.8% against 88.7% and 87.9%; on the AllerStat set their
  AUC was 96.8–97.7% against 87.8% (§Comparison…, p. 6; details in SI Document S3, not in `raw/`).
- **Against AlgPred 2.0 the comparison is closest in kind**, same database sources, and the point is
  what was not needed: AlgPred 2.0's best model is a hybrid adding BLAST searching and MERCI motif
  mapping to reach 92.8% ACC, "and achieved the SOTA performance at that time", while "we used a
  similar data set as that in AlgPred 2.0 and achieved better performance in pLM4Alg models without
  the help of epitope mapping" (§Comparison…, pp. 6–7).
- **Deep learning had not been applied to this task before**, by the authors' statement: "to the best
  of our knowledge, deep learning methods such as CNN have not been used in allergenicity prediction
  until now" (§Comparison…, pp. 6–7).
- **The CNN is a deliberate departure from the pLM papers' own advice**: "in the original pLM papers,
  a multilayer perceptron (MLP) was suggested and used in downstream tasks. In this study, we
  introduced a convolutional layer before the dense layers by employing CNN, which allows to extract
  more patterns from the embeddings" (§Comparison…, pp. 6–7).

## Quantitative Results

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Accuracy, pLM4Alg-2560 | 95.1 ± 0.4 | % | n/a (sequence classifier) | in silico | 16 058-sequence balanced set; mean ± SD over 10 random 8:2 splits | Table 2, p. 5; §Performance…, p. 6 |
| Sensitivity, pLM4Alg-2560 | 94.2 ± 0.7 | % | n/a | in silico | as above | Table 2, p. 5 |
| Specificity, pLM4Alg-2560 | 96.0 ± 0.4 | % | n/a | in silico | as above | Table 2, p. 5 |
| MCC, pLM4Alg-2560 | 0.902 ± 0.008 | dimensionless | n/a | in silico | as above | Table 2, p. 5 |
| AUC, pLM4Alg-2560 | 0.990 ± 0.001 | dimensionless | n/a | in silico | as above | Table 2, p. 5 |
| Accuracy, pLM4Alg-1280 | 94.7 ± 0.4 | % | n/a | in silico | as above | Table 2, p. 5 |
| Accuracy, pLM4Alg-640 | 94.4 ± 0.4 | % | n/a | in silico | as above | Table 2, p. 5 |
| Accuracy, pLM4Alg-480 | 94.0 ± 0.4 | % | n/a | in silico | as above | Table 2, p. 5 |
| Accuracy, pLM4Alg-320 | 93.4 ± 0.3 | % | n/a | in silico | as above | Table 2, p. 5 |
| MCC, pLM4Alg-320 (the weakest of the five) | 0.869 ± 0.006 | dimensionless | n/a | in silico | as above | Table 2, p. 5 |
| Accuracy range across the five models | 93.4–95.1 | % | n/a | in silico | the full spread from 320 to 2560 dimensions | Table 2, p. 5 |
| MCC range across the five models | 0.869–0.902 | dimensionless | n/a | in silico | as above | Table 2, p. 5 |
| AUC range across the five models | 0.981–0.990 | dimensionless | n/a | in silico | as above | Table 2, p. 5 |
| Accuracy, AlgPred 2.0 (the comparator the paper discusses most) | 92.7 | % | n/a | in silico | 20 150-sequence set; hybrid model with BLAST and MERCI epitope mapping; no SD reported | Table 2, p. 5 |
| Accuracy, AllerTOPv2 | 88.7 | % | n/a | in silico | 4854-sequence set; no SD reported | Table 2, p. 5 |
| Accuracy, AllergenFP | 87.9 | % | n/a | in silico | 4854-sequence set; no SD reported | Table 2, p. 5 |
| AUC, AllerStat | 0.878 | dimensionless | n/a | in silico | 21 154-sequence imbalanced set (2248 allergenic) | Table 2, p. 5 |
| pLM4Alg accuracy re-fitted on the AllerTOPv2 and AllergenFP data sets | 91.2–92.8 | % | n/a | in silico | same data sets as those models; hyperparameters chosen on the authors' own data | §Comparison…, p. 6 |
| pLM4Alg AUC re-fitted on the AllerStat data set | 96.8–97.7 | % | n/a | in silico | against 87.8% for AllerStat on its own data | §Comparison…, p. 6 |
| AlgPred 2.0 accuracy, AAC-based random forest alone vs. the hybrid | 84.1 → 92.8 | % | n/a | in silico | the gain the epitope mapping bought that model | §Comparison…, pp. 6–7 |
| Allergen sequences retrieved | 22 330 | sequences | n/a | in silico | from five allergen databases | Fig. 1a, p. 2 |
| Allergen sequences retained | 8029 | sequences | n/a | in silico | after removing duplicates and sequences > 900 residues | Fig. 1a, p. 2 |
| UniProt sequences screened for non-allergens | 557 590 | sequences | n/a | in silico | Swiss-Prot reviewed set | Fig. 1a, p. 2 |
| Non-allergen sequences selected | 8029 | sequences | n/a | in silico | length-distribution matched to the allergens | Fig. 1a, p. 2 |
| Total data set | 16 058 | sequences | n/a | in silico | balanced, 1:1 | Table 2, p. 5 |
| Training set | 6423 allergens + 6423 non-allergens | sequences | n/a | in silico | the 80% of the 8:2 split | Fig. 1a, p. 2 |
| Sequences shorter than 50 residues | 1816 (22.5%) | sequences (%) | n/a | in silico | the percentage's denominator is not stated | §Data Set Construction, p. 4; Fig. 2 caption, p. 3 |
| Sequence length range of the data set | 0–900 | residues | n/a | in silico | most below 400 | Fig. 2, p. 3; §, p. 4 |
| Maximum input length the released models accept | 900 | residues | n/a | in silico | above this, embedding exceeded 80 GB RAM and 40 GB GPU memory | §Comparison…, p. 7 |
| ESM-2 pretraining corpus | 48 million | sequences | n/a | in silico | UR50/D 2021_04; around 2% of sequences below 50 residues | §Pretrained pLMs…, p. 5 |
| Allergy prevalence, U.S. population | over 30 | % | n/a (epidemiological figure) | not stated | "and the prevalence continues to rise" | §INTRODUCTION, p. 1 |

## Figures & Tables

- **Table 1** (p. 4): the six public ESM-2 pretrained models by layers, parameters and output
  dimension, with a footnote on the one excluded. Read via: layout-tool, visual.
  → [[extracted/du-2024-plm4alg/tables/table-1.md|Table 1]]
- **Table 2** (p. 5): the five pLM4Alg models and ten comparators on ACC, Sn, Sp, MCC, AUC, web
  server availability, year and reference. Read via: layout-tool, visual.
  → [[extracted/du-2024-plm4alg/tables/table-2.md|Table 2]]
- **Fig. 1** (p. 2): (a) the three-stage pipeline from database retrieval to evaluation; (b) the
  ESM-2 and CNN architectures. Read via: visual, text-layer.
  → [[extracted/du-2024-plm4alg/figures/fig-1.md|description]]
- **Fig. 2** (p. 3): the length distribution of both classes in nine 100-residue bins. Read via:
  visual, text-layer. → [[extracted/du-2024-plm4alg/figures/fig-2.md|description]]
- **Four unnumbered equations** (p. 4) defining ACC, Sn, Sp and MCC.
  → [[extracted/du-2024-plm4alg/equations.md|equations]]

![[extracted/du-2024-plm4alg/figures/fig-1.png]]

## Limitations & Open Questions

- **Stated by the authors** (§Comparison…, pp. 6–7): "a limitation of pLM4Alg is the length restriction
  of input protein sequences … pLM4Alg is not recommended for prediction tasks which involve the
  long sequence (>900 residues) proteins", and traditional embeddings, being cheaper, are not so
  limited.
- **The comparison in Table 2 is across different data sets**, which the authors say themselves
  (§Comparison…, p. 6). The table also mixes two kinds of value: the five pLM4Alg rows give a mean ±
  SD over ten splits, while most comparator rows give a single published figure, several marked
  `N/A`, and four used imbalanced sets ([[extracted/du-2024-plm4alg/gaps.md|gaps]] item 5). The head-to-head re-fits that would settle it are in SI Document S3, which is
  not in `raw/` ([[extracted/du-2024-plm4alg/gaps.md|gaps]] item 6), so this wiki records those
  numbers as reported and cannot check them.
- **Nonredundancy was dropped deliberately**, with CD-HIT rejected because it shrank the data set
  (p. 5). Whether sequence similarity between train and test inflates the reported accuracy is
  therefore not settled by anything in the article (ingest observation).
- **Hyperparameters were not selected under the same protocol as the final evaluation**: the grid
  search used no random data-set divisions "due to limited computation resources" (§Performance…,
  p. 6).
- **A printed MCC formula with a product where the standard definition has a sum**
  ([[extracted/du-2024-plm4alg/gaps.md|gaps]] item 1; ingest observation). No reported number depends
  on it, since the MCC values come from the authors' code.
- **Smaller within-source slips** (ingest observation): "portability distribution" for "probability
  distribution" (item 2); 1816 of 8029 is 22.6% where the text prints 22.5% (item 3); and Figure 2
  labels no bar, so its distribution is readable only as a shape (item 4).
- **Nothing is validated in the laboratory.** Every result is a sequence-classification metric; no
  predicted allergen was tested for IgE binding here (ingest observation).

## Entities

- [[allergenicity-assessment]]: regulatory-safety, the task the model serves
- [[protein-language-model]], [[esm]]: computational-model, the embedding
- [[convolutional-neural-network]], [[deep-learning]], [[machine-learning]]: computational-model and
  concept, the classifier and its context
- [[plm4alg]]: computational-model, the five released predictors
- [[uniprot]]: dataset, the non-allergen source and part of the allergen sources
- [[allergen-database]]: dataset, ALLERGOME, COMPARE, ALLERGEN ONLINE and IUIS taken together
- [[area-under-the-curve]], [[matthews-correlation-coefficient]]: metric, the evaluation
- [[algpred]], [[allertop]], [[allergenfp]], [[allerstat]]: computational-model, the predictors
  pLM4Alg is measured against
- [[random-forest]], [[support-vector-machine]]: computational-model, the traditional modelling
  methods those predictors use
- [[bitter-peptide]]: the authors' own earlier architecture was built for peptide bioactivity, and
  this paper reuses it

Mentioned without a page: ALLERGOME, COMPARE, ALLERGEN ONLINE, IUIS, Swiss-Prot, AlgPred 2.0,
AllerCatPro, AllerCatPro 2.0, AllerStat, Allerdictor, AllerTOPv2, AllergenFP, ProtTrans, UniRep,
BERT, MLP, k-nearest neighbours, Naïve Bayes, BLAST, MERCI, CD-HIT, AAC, DPC, PSSM, AAindex, DPPS,
3Z-scale, 5-Zscale, HESH, FASGAI, ISA-ECI, E-scale, scikit-learn, Flask, Docker, AWS App Runner,
AWS Elastic Container Registry, FAO/WHO guidelines, IgE, Th2 cells, histamine, leukotriene,
hygiene hypothesis, epithelial barrier hypothesis.

## Relation to Other Sources

- **It is the wiki's first source on [[allergenicity-assessment]] as a prediction problem.**
  [[lu-2026-microbial-proteins]] and [[guo-2026-milk-proteins]] treat allergenicity as a safety
  property of a production protein to be assessed; this paper builds the classifier that assessment
  would use, and shows where the incumbent FAO/WHO similarity rule sits relative to a learned model.
- **It shares its architecture with [[steuer-2026-bitter-peptides]]'s subject matter.** Both apply a
  pretrained sequence model plus a small neural head to a binary peptide-property task in food
  science, and this paper says so: the design is "based on our previous universal architecture design
  using pLMs" (§Performance…, p. 6).
- **On [[esm]] it is the wiki's clearest size-performance reading.** [[wu-2026-food-enzymes]],
  [[shi-2026-ai-enzyme-engineering]] and [[ren-2026-protein-generation]] use ESM embeddings as a
  given; this paper varies only the model size across five releases and reports the resulting
  accuracy, which makes it the source to cite for what a larger pLM is worth on a downstream task.
- **It states a hardware limit where the other model sources state none** — 900 residues, 80 GB RAM
  and 40 GB GPU memory (§Comparison…, pp. 6–7). That is the kind of deployment constraint
  [[wu-2026-food-enzymes]] argues should be part of the design objective rather than discovered
  afterwards.
