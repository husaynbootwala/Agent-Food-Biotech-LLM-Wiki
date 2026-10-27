---
title: "Recent Advances in Integrating Machine Learning with Omics Approaches in Food Science and Nutrition Research"
type: source
source_type: paper
aliases: ["Xiao et al. 2025", "ML with omics in food"]
sources: [xiao-2025-ml-omics]
raw_file: "ML with omics in Food.pdf"
authors: [Xiang Xiao, Lin Fu, Zhihong Zhang, Zhengyang Tu, Ning Shen, Songtao Fan]
year: 2025
venue: "Journal of Agricultural and Food Chemistry 73, 29998−30025"
doi: "10.1021/acs.jafc.5c08522"
article_type: "Review"
created: 2026-10-22
updated: 2026-10-26
---

# Recent Advances in Integrating Machine Learning with Omics Approaches in Food Science and Nutrition Research

**One-line summary:** A review of how [[machine-learning]] is combined with omics data in two fields it calls
[[foodomics]] (food composition, quality, safety, flavour) and [[nutriomics]] (diet–[[gut-microbiota]]–host
interactions and [[personalized-nutrition]]), organised by algorithm family from [[principal-component-analysis]]
and [[random-forest]] to [[convolutional-neural-network]]s and [[recurrent-neural-network]]s, and closing on data
quality, interpretability and [[explainable-ai]] (§Abstract, p. 1; Tables 1–2, pp. 6, 9).

**Extraction:** [[extracted/xiao-2025-ml-omics/fulltext.md|full text]] ·
[[extracted/xiao-2025-ml-omics/audit.md|audit]] ·
[[extracted/xiao-2025-ml-omics/gaps.md|gaps]]

## Overview

The review argues that conventional statistics and low-throughput analysis cannot capture the nonlinear,
high-dimensional relationships in food and nutrition data, and that ML applied to genomics,
transcriptomics, proteomics, metabolomics and their integration can (§1, pp. 1–2; §5, p. 10). It defines
foodomics as omics applied to the food production system and nutriomics as omics in in vitro and in vivo
nutrition studies (§1, p. 1), then surveys classical ML (dimensionality reduction, clustering, random forest;
§4.1, p. 7), [[deep-learning]] (§4.2, pp. 7–10), applications in food component analysis, quality control and
flavour prediction (§5, pp. 10–13), and prediction of individual responses to diet and of gut microbiota
changes (§6, pp. 13–16). It ends with challenges — small and heterogeneous data, matrix effects, recall bias,
interpretability, missing standards — and future directions (§7, pp. 16–19).

The whole 28-page article was read: the body text, all three figures and all four tables, and the reference
titles needed to check citations. No supplementary material is cited. Every quantitative result is
second-hand, reported from cited primary studies, usually without experimental conditions. Nine internal
inconsistencies were found during extraction; they are listed in
[[extracted/xiao-2025-ml-omics/gaps.md|gaps]] and the substantive ones are in the register.

## Key Contributions

- Two working definitions: foodomics "refers specifically to the application of omics technologies in food
  production system, while nutriomics particularly concentrates on in vitro and in vivo nutrition studies"
  (§1, p. 1).
- A catalogue of ML algorithms by family, function and food or nutrition application
  ([[extracted/xiao-2025-ml-omics/tables/table-2.md|Table 2]], p. 9), and of representative omics–ML
  applications ([[extracted/xiao-2025-ml-omics/tables/table-1.md|Table 1]], p. 6).
- A four-step workflow for ML on omics data: preprocessing, feature selection, model training and
  validation, result analysis and application ([[extracted/xiao-2025-ml-omics/figures/fig-2.md|Fig. 2]], p. 5).
- A description of three data-fusion levels for [[multiomics-integration]] — early, intermediate and late
  fusion — with the claim that feature-level fusion "typically yields the highest predictive accuracy" while
  decision-level fusion is the most interpretable (§4.2, p. 8).
- A practical guide to data-quality problems and remedies: small samples, class imbalance, batch effects,
  missing data and recall bias ([[extracted/xiao-2025-ml-omics/tables/table-4.md|Table 4]], p. 17).
- A framework for ML-driven precision nutrition, from individual drivers to dynamic intervention
  ([[extracted/xiao-2025-ml-omics/figures/fig-3.md|Fig. 3]], p. 14).

## Experimental System

A review: it reports others' results and runs no experiments.
- **Organisms and strains:** baker's yeast (fed-batch fermentation optimised by [[deep-learning]]; §3,
  p. 5), linked to [[saccharomyces-cerevisiae]] because baker's yeast is that species (background, not from
  sources; the review names no species); [[lacticaseibacillus-paracasei]] SMN-LBK (cheese starter studied by
  metabolomics and transcriptomics; §2.1, p. 3); [[listeria-monocytogenes]] (pathogen studied by
  transcriptomics under lactic acid stress; §5.2, p. 11); the [[gut-microbiota]] as a community (§2.2, §6).
- **Enzymes and proteins:** none studied; the review contains no enzyme work.
- **Computational models:** [[random-forest]], [[support-vector-machine]], [[principal-component-analysis]],
  [[partial-least-squares]], [[k-means-clustering]], [[hierarchical-cluster-analysis]],
  [[gradient-boosting]] (XGBoost), [[artificial-neural-network]]s and DNNs, [[convolutional-neural-network]]s,
  [[recurrent-neural-network]]s (LSTM, GRU), [[autoencoder]]s, [[graph-neural-network]]s,
  [[genome-scale-metabolic-model]]s; [[alphafold2]] in one sentence, as one of the "DL-assisted
  [[molecular-docking]] tools" (§2.2, p. 4); [[bayesian-optimization]] for formula fine-tuning (§5.3,
  p. 13).
- **Analytical platforms:** [[metabolomics]], [[metagenomics]], [[transcriptomics]], [[proteomics]],
  [[genomics]], [[mass-spectrometry]], [[gc-ms]], [[lc-ms]], [[near-infrared-spectroscopy]],
  [[nmr-spectroscopy]], [[electronic-nose]], [[16s-rrna-gene-sequencing]].
- **Foods and substrates:** [[milk]], [[beer]], [[wine]], [[olive-oil]], [[dietary-fiber]] and
  [[short-chain-fatty-acid]]s, plus many single examples (pork, apples, rice, avocado, tea, honey; see
  "Mentioned without a page").

## Conditions & Scale

- The review states almost no experimental conditions for the results it cites. Model performance values
  are recorded with scale `in silico` (a computational evaluation of data), with the dataset noted where the
  review gives it; the review rarely says whether a value comes from cross-validation, a hold-out set or
  external validation.
- The one bioprocess result (baker's yeast fed-batch yield, §3, p. 5) has no scale, medium, temperature or
  time; scale is `not stated`.
- Human studies (postprandial glucose, 800 volunteers, §3, p. 5; §6.1, p. 14) and the sensory results
  (tomato soup saltiness, beer double-blind tests, §5.3, p. 13) give cohort or sample sizes but no further
  conditions; sensory results are `human sensory`, cohort sizes `not stated`.

## Scope & Structure

- **§1–2 Omics in food and nutrition (pp. 1–5).** Conventional chromatography is "constrained by their focus
  on predefined, narrow sets of compounds"; HRMS-based metabolomics captures far more metabolites than
  LRMS (§2.1, pp. 2–3; [[mass-spectrometry]]). Culture-based microbiology misses unculturable organisms in
  fermented foods (§2.1, p. 3). Nutriomics works through "two complementary pathways: direct nutrient-host
  interplay and microbiome-mediated effects" (§2.2, p. 4).
- **§3 ML-driven omics analysis (pp. 5–6).** ML for food authentication, quality, fermentation control and
  personalised nutrition; the four-step workflow of Fig. 2.
- **§4 Algorithms (pp. 6–10).** Classical ML for single-omics analysis (§4.1): PCA, PLS-DA, K-means, HCA,
  RF. [[deep-learning|Deep learning]] for multiomics integration (§4.2): DNNs, fusion strategies, GNNs, CNNs, RNNs/LSTM/GRU.
  The case for DL rests on the curse of dimensionality: as features grow, "data becomes increasingly sparse
  in high-dimensional spaces, which significantly degrades the performance of traditional ML algorithms such
  as linear regression and SVM" (§4.2, p. 7).
- **§5 Foodomics applications (pp. 10–13).** High-throughput component analysis (§5.1), quality control and
  safety (§5.2), [[flavor-prediction]] (§5.3).
- **§6 Nutriomics (pp. 13–16).** Heterogeneous host responses to diet (§6.1) and prediction of gut
  microbiota responses (§6.2).
- **§7 Challenges (pp. 16–19).** Data quantity, quality and sharing (§7.1), interpretability and reliability
  (§7.2), future directions (§7.3).

## Main Claims

- **ML beyond description:** PCA and PLS-DA "often remain descriptive without further biological
  interpretation", which is the gap ML predictive modelling fills (§2.1, p. 3).
- **Food authentication:** SVM on olive-oil chromatographic fingerprints,
  RF with GC−MS on rice origin, SVM on hyperspectral images of apples, NMR metabolomics with PCA and RF on
  olive oils (§2.1, p. 3; §4.1, p. 7; §5.2, p. 12; [[food-authentication]]).
- **Fermentation and processing:** [[deep-learning|deep learning]] adjusted feeding in a baker's yeast
  [[fed-batch-fermentation]] (§3, p. 5); RNNs can forecast flavour-compound pathways during peanut
  processing and sugar–acid ratios during apple storage (§4.2, p. 8); genome-scale metabolic models with
  reinforcement learning were used to optimise polysaccharide supplementation in kefir fermentation
  (§2.2, p. 4; but see [[contradictions#reference-47-cited-for-two-studies]]).
- **Quality and safety:** CNNs for defect and freshness detection and crop disease diagnosis; RF and SVM for
  milk spoilage, adulteration, grading and pathogen detection; autoencoders for anomaly detection in the
  dairy supply chain (§5.2, pp. 11–12; [[milk]]).
- **Flavour:** SVM, RF, ANN and k-NN for flavour classification; a bitter-peptide classifier for milk; the
  beer flavour model of 250 commercial beers (§5.3, pp. 12–13; [[flavor-prediction]], [[beer]],
  [[bitter-peptide]]). For flavour optimisation, "Bayesian optimization algorithms are used to fine-tune
  food formulas, identifying the ideal flavor combinations" (§5.3, p. 13; [[bayesian-optimization]]).
- **Personalised nutrition:** "identical meals caused up to a 3-fold variation in PPGR among 800
  participants" (§6.1, p. 14); gradient boosting on microbiome and glucose-monitoring data predicted these
  responses (§3, p. 5; [[postprandial-glucose-response]]). Dietary fibre, SCFAs and the gut microbiota are
  the main mechanistic thread (§2.2, §6.2).
- **Data quality is the binding constraint:** small sample sizes "fundamentally conflict" with ML's need for
  large data; matrix effects in LC-MS/MS can make a model "learn spurious associations caused by matrix
  noise"; dietary recall data carry memory bias (§7.1, pp. 16–17).
- **Interpretability:** the "black-box" nature of DL "limits their credibility and acceptance in practical
  applications"; SHAP, LIME, attention mechanisms and hybrid models such as the Metabolic-Informed Neural
  Network are offered as remedies (§7.2, pp. 18–19; [[explainable-ai]]).

## Quantitative Results

Every value is reported second-hand from a cited study; the review rarely gives the dataset, validation
scheme or experimental conditions behind it. `in silico` marks a computational evaluation of a model.

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Individuals in a faecal metagenomic disease-classification study | 2320 | individuals | n/a (human faecal microbiota, healthy and diseased) | not stated | metagenomic sequencing; ML disease classification; nine disease states | [[xiao-2025-ml-omics]] §1, p. 2 |
| Volatile metabolites captured by HRMS (citrus peel) | approximately 1,000 | metabolites | n/a (citrus peel) | not stated | HRMS-based metabolomics vs. LRMS; 53 nonvolatile captured simultaneously | [[xiao-2025-ml-omics]] §2.1, p. 2 |
| Nonvolatile metabolites captured by HRMS (citrus peel) | 53 | metabolites | n/a (citrus peel) | not stated | as above | [[xiao-2025-ml-omics]] §2.1, p. 2 |
| Reduction of experimental validation cycles by ML virtual screening | up to 80 | % | n/a (computational screening) | in silico | molecular fingerprinting and quantum chemical calculations; antioxidant peptides and nonpeptide hypoglycemic agents | [[xiao-2025-ml-omics]] §2.1, p. 3 |
| AUC of XGBoost predicting metabolic-syndrome intervention outcomes | 0.91 | dimensionless | n/a (human gut microbiome data) | in silico | outcomes: changes in diastolic blood pressure and body weight; vs. conventional statistical models; validation scheme not stated | [[xiao-2025-ml-omics]] §2.2, p. 4 |
| Increase in baker's yeast yield from DL-optimised feeding | 25.66 | % | baker's yeast ([[saccharomyces-cerevisiae]]: background, not from sources) | not stated | fed-batch; feeding adjusted to real-time metabolic cues; ethanol byproduct also reduced (no value); medium, temperature, time not stated | [[xiao-2025-ml-omics]] §3, p. 5 |
| Volunteers in the PPGR prediction study | 800 | volunteers | n/a (human cohort) | not stated | microbiome data, continuous glucose monitoring, gradient boosting regression | [[xiao-2025-ml-omics]] §3, p. 5 |
| Reduction of PPGR prediction error vs. conventional methods | 28 | % | n/a (human cohort) | in silico | as above; validation scheme not stated | [[xiao-2025-ml-omics]] §3, p. 5 |
| Variation in PPGR to identical meals | up to 3 | -fold | n/a (human cohort, 800 participants) | not stated | identical meals; multiomics and ML | [[xiao-2025-ml-omics]] §6.1, p. 14 |
| Accuracy of CNN maturity assessment (avocado) | 88.8 | % | n/a (avocado) | in silico | ripening stages across three storage conditions | [[xiao-2025-ml-omics]] §3, p. 5 |
| Shelf-life prediction error (avocado CNN) | 0.92 | days | n/a (avocado) | in silico | as above | [[xiao-2025-ml-omics]] §3, p. 5 |
| AUC of a model predicting glycemic responses to high-fiber diets | 0.91 | dimensionless | n/a (gut microbial features of metabolic syndrome patients) | in silico | "one reported model"; validation scheme not stated; see [[contradictions#two-auc-0-91-claims]] | [[xiao-2025-ml-omics]] §3, p. 5 |
| R² of ML models predicting postprandial glucose fluctuations | 0.82 | dimensionless | n/a (human data) | in silico | 640,000 data points; vs. traditional methods | [[xiao-2025-ml-omics]] §3, p. 6 |
| Data points in the postprandial glucose study | 640,000 | data points | n/a (human data) | not stated | as above | [[xiao-2025-ml-omics]] §3, p. 6 |
| Accuracy of breast cancer early detection (SVM, decision tree) | up to 95 | % | n/a (human metabolomics samples) | in silico | metabolomics | [[xiao-2025-ml-omics]] Table 1, p. 6 |
| Olive oil varieties classified (NMR metabolomics, PCA, RF) | 4 | varieties | n/a (olive oil) | not stated | California ultrahigh-density cultivation systems | [[xiao-2025-ml-omics]] Table 1, p. 6; §5.2, p. 12 |
| R² of SVM regression for fat content (pork, NIRS) | 0.996 | dimensionless | n/a (pork) | in silico | NIRS with SVM regression; outperformed PLS | [[xiao-2025-ml-omics]] §5.1, p. 10 |
| R² of SVM regression for protein content (pork, NIRS) | 0.993 | dimensionless | n/a (pork) | in silico | as above | [[xiao-2025-ml-omics]] §5.1, p. 10 |
| Prediction accuracy for myristic acid (C14:0) in milk (RF) | exceeding 93 | % | n/a (milk) | in silico | RF; conjugated linoleic acid also predicted (no value) | [[xiao-2025-ml-omics]] §5.1, p. 10 |
| Prediction accuracy of ANN flavour score (beef fat residues) | over 90 | % | n/a (beef fat residues) | in silico | Maillard reaction data; outperformed traditional regression | [[xiao-2025-ml-omics]] §5.1, p. 10 |
| Classification accuracy for corn field diseases | 92.7 | % | n/a (corn field) | in silico | multimodel integration; spatial distribution maps | [[xiao-2025-ml-omics]] §5.2, p. 11 |
| Accuracy rate of SVM for food origin traceability | exceeds 95 | % | n/a (e.g. wine) | in silico | supervised learning; dataset not stated | [[xiao-2025-ml-omics]] Table 3, p. 11 |
| Classification accuracy for Fuji apple origin (SVM) | 89.86 | % | n/a (Fuji apples, three producing areas in China) | in silico | hyperspectral images; PCA dimension reduction; prediction set | [[xiao-2025-ml-omics]] §5.2, p. 12 |
| Umami intensity prediction accuracy (deep ANN) | >92 | % | n/a (fermented sauces) | in silico | electronic tongue/nose signals; >3 hidden layers | [[xiao-2025-ml-omics]] §5.3, p. 12 |
| Misclassification rate for tea grades (k-NN) | <5 | % | n/a (tea) | in silico | sensory-driven classification | [[xiao-2025-ml-omics]] §5.3, p. 12 |
| Accuracy of a bitter-peptide classification model | 90.3 | % | n/a (milk-derived peptides) | in silico | independent tests; peptidomics with ML (per reference 158 title) | [[xiao-2025-ml-omics]] §5.3, p. 13 |
| R² of XGBoost for wine sensory scores | exceeding 0.5 | dimensionless | n/a (wine) | in silico | across 15 sensory descriptors; outperformed traditional statistics | [[xiao-2025-ml-omics]] §5.3, p. 13 |
| Piperine concentration enhancing perceived saltiness | 0.55 | mg/L | n/a (tomato soup) | human sensory | K-means clustering and ANOVA | [[xiao-2025-ml-omics]] §5.3, p. 13 |
| Increase in perceived saltiness of tomato soup | 40.5 | % | n/a (tomato soup) | human sensory | piperine 0.55 mg/L | [[xiao-2025-ml-omics]] §5.3, p. 13 |
| Beers analysed in the beer flavour model | 250 | beers | n/a (commercial beers, 22 categories) | not stated | over 200 chemical indicators | [[xiao-2025-ml-omics]] §5.3, p. 13 |
| R² for sensory attribute prediction (beer model) | > 0.72 | dimensionless | n/a (commercial beers) | in silico | from beer chemical composition | [[xiao-2025-ml-omics]] §5.3, p. 13 |
| Consumer score prediction error (beer model) | <8.5 | % | n/a (commercial beers) | in silico | market acceptance | [[xiao-2025-ml-omics]] §5.3, p. 13 |
| Increase in sensory scores of model-optimised beers | 12.7 | % | n/a (commercial beers incl. nonalcoholic) | human sensory | double-blind testing | [[xiao-2025-ml-omics]] §5.3, p. 13 |

## Figures & Tables

- **Fig. 1** (p. 2): ring schematic of omics tools at the centre of foodomics (food composition, fermentation,
  digestion) and nutriomics (human, animal, cell studies). Read via: visual, text-layer. No values.
  → [[extracted/xiao-2025-ml-omics/figures/fig-1.md|description]]
- **Fig. 2** (p. 5): the four-step ML workflow, preprocessing → feature selection → training and validation →
  result analysis. Read via: visual, text-layer. No values.
  → [[extracted/xiao-2025-ml-omics/figures/fig-2.md|description]]
- **Fig. 3** (p. 14): ring schematic of ML-driven precision nutrition: drivers of individual response,
  multi-omics with RF/SVM/GNN, dynamic intervention, challenges. Read via: visual, text-layer. No values.
  → [[extracted/xiao-2025-ml-omics/figures/fig-3.md|description]]
- **Table 1** (p. 6): seven representative omics–ML applications with algorithms, outcomes and references.
  Read via: text-layer, visual. → [[extracted/xiao-2025-ml-omics/tables/table-1.md|table]]
- **Table 2** (p. 9): eleven algorithm rows (classical ML and DL) with functions and omics applications.
  Read via: text-layer, visual. → [[extracted/xiao-2025-ml-omics/tables/table-2.md|table]]
- **Table 3** (p. 11): supervised, unsupervised, ensemble and DL methods in food component analysis, with
  advantages and limitations. Read via: text-layer, visual.
  → [[extracted/xiao-2025-ml-omics/tables/table-3.md|table]]
- **Table 4** (p. 17): five data-quality problems with symptoms and remedies. Read via: text-layer, visual.
  → [[extracted/xiao-2025-ml-omics/tables/table-4.md|table]]
- No equations.

![[extracted/xiao-2025-ml-omics/figures/fig-2.png]]

## Limitations & Open Questions

- **Stated by the review:** data quality and quantity, data heterogeneity, multiomics integration, model
  interpretability and generalisability across food matrices and populations remain open; future work should
  pursue data fusion, cheaper algorithms, interdisciplinary platforms, ethics and privacy of omics metadata
  (§7, pp. 16–19).
- **Second-hand numbers without conditions:** almost none of the quantitative results comes with a dataset
  size, validation scheme or experimental conditions, so they cannot be compared with each other or with
  other sources beyond their order of magnitude (ingest observation).
- **Internal inconsistencies** (all in [[extracted/xiao-2025-ml-omics/gaps.md|gaps]]):
  - the Gastrodiae rhizoma grading model is "SVM and GNNs" in Table 1, "SVM and CNNs" in the text and DNNs in
    Table 2 ([[contradictions#gastrodia-grading-model-description]]);
  - an AUC of 0.91 is reported for two different predictions under two references
    ([[contradictions#two-auc-0-91-claims]]);
  - reference 47 is cited for two different studies, and its title matches only one
    ([[contradictions#reference-47-cited-for-two-studies]]);
  - the rice cultivar is "Daohuaxiang" in the text and "Donghua Xiang" in Table 2, for the same reference
    ([[contradictions#rice-cultivar-name-text-versus-table-2]]);
  - several citations on p. 4 do not match their claims; Table 3's references and one cell are unclear; the
    avocado study is credited to "Pedro et al.", which matches no listed first author (item 8); and the
    article calls itself a Review, a Perspective and an Account, the wiki following the journal's label
    (item 9).
- **Scope note:** most of the review concerns food analysis and human nutrition; food biotechnology in the
  narrower sense appears only in the fermentation examples (ingest observation).

## Entities

- [[machine-learning]]: concept, the subject of the review
- [[foodomics]]: concept, defined and surveyed
- [[nutriomics]]: concept, defined and surveyed
- [[multiomics-integration]]: concept, data-fusion strategies discussed in §4.2
- [[personalized-nutrition]]: concept, the main nutriomics application
- [[gut-microbiota]]: concept, the mediator of diet–host interactions in §2.2 and §6
- [[food-authentication]]: concept, origin, variety and adulteration testing across §2.1, §4.1 and §5.2
- [[flavor-prediction]]: concept, §5.3
- [[explainable-ai]]: concept, the proposed remedy for black-box models (§7.2)
- [[deep-learning]]: concept, the DL family surveyed in §4.2 (DNNs, CNNs, RNNs, autoencoders, GNNs)
- [[random-forest]]: computational-model, classification and prediction in foodomics and nutriomics (e.g. rice origin, milk grading)
- [[support-vector-machine]]: computational-model, classification and regression on omics and spectra
- [[principal-component-analysis]]: computational-model, the standard dimensionality reduction
- [[partial-least-squares]]: computational-model, PLS-DA and PLSR
- [[k-means-clustering]]: computational-model, dietary pattern clustering
- [[hierarchical-cluster-analysis]]: computational-model, odour profiles of pig breeds
- [[gradient-boosting]]: computational-model, XGBoost and the PPGR predictor
- [[artificial-neural-network]]: computational-model, ANNs, DNNs and MLPs
- [[convolutional-neural-network]]: computational-model, image and spectral data
- [[recurrent-neural-network]]: computational-model, RNNs, LSTM and GRU for time series
- [[autoencoder]]: computational-model, dimensionality reduction and anomaly detection
- [[graph-neural-network]]: computational-model, network-structured omics data
- [[genome-scale-metabolic-model]]: computational-model, combined with reinforcement learning and in MINN
- [[alphafold2]]: computational-model, mentioned once, described as a docking tool
- [[molecular-docking]]: computational-model, the task AlphaFold2 is credited with (§2.2, p. 4)
- [[bayesian-optimization]]: computational-model, fine-tuning of food formulas for flavour (§5.3, p. 13)
- [[metabolomics]]: analytical-method, food composition, quality, flavour and nutrition studies
- [[metagenomics]]: analytical-method, gut microbiome studies
- [[transcriptomics]]: analytical-method
- [[proteomics]]: analytical-method
- [[genomics]]: analytical-method
- [[mass-spectrometry]]: analytical-method, LRMS vs. HRMS
- [[gc-ms]]: analytical-method
- [[lc-ms]]: analytical-method, matrix effects
- [[near-infrared-spectroscopy]]: analytical-method, rapid component analysis
- [[nmr-spectroscopy]]: analytical-method, NMR metabolomics
- [[electronic-nose]]: analytical-method, odour and flavour classification
- [[16s-rrna-gene-sequencing]]: analytical-method, microbial profiling
- [[sensory-panel]]: analytical-method, the reference for flavour models
- [[saccharomyces-cerevisiae]]: organism-strain, baker's yeast in DL-optimised fed-batch fermentation (the
  review says only "baker's yeast"; the species link is background, not from sources)
- [[lacticaseibacillus-paracasei]]: organism-strain, strain SMN-LBK in cheese fermentation
- [[listeria-monocytogenes]]: organism-strain, pathogen under lactic acid stress
- [[fed-batch-fermentation]]: process, optimised by deep learning
- [[milk]]: food-product, quality grading, spoilage and adulteration models and the bitter-peptide classifier
- [[beer]]: food-product, the beer flavour model
- [[wine]]: food-product, aroma, origin and sensory-score models
- [[olive-oil]]: food-product, adulteration and variety classification
- [[short-chain-fatty-acid]]: compound-metabolite, products of fibre fermentation by gut microbes
- [[dietary-fiber]]: substrate-ingredient, the main dietary lever in §6
- [[postprandial-glucose-response]]: metric, PPGR prediction
- [[shelf-life]]: metric, predicted by neural networks
- [[area-under-the-curve]]: metric, AUC
- [[coefficient-of-determination]]: metric, R²
- [[bitter-peptide]]: concept, the milk bitter-peptide classifier (§5.3)
- [[transfer-learning]]: concept, a remedy for small samples and for image-model generalisation
- [[generative-adversarial-network]]: computational-model, discussed at §5.2, p. 11

Mentioned without a page: reinforcement learning, decision tree, k-nearest neighbours (k-NN), linear and
logistic regression, Bayesian networks, discriminant analysis, linear discriminant
analysis, ANOVA, Pearson's and Spearman's correlation, multilayer perceptron (on [[artificial-neural-network]]),
LSTM and GRU (on [[recurrent-neural-network]]), JISAE-O1 (on [[autoencoder]]), ResNet, generative adversarial
networks (for food-image augmentation), attention mechanisms, SHAP and LIME (on [[explainable-ai]]), SparseCBM,
Metabolic-Informed Neural Network (MINN), computer vision, HPLC, LRMS and HRMS (on [[mass-spectrometry]]),
triple-quadrupole, TOF and Orbitrap analysers, LC-MS/MS, FT-NIR, Raman spectroscopy and SERS, hyperspectral
imaging, electronic tongue, DNA sensor arrays, whole genome and whole exome sequencing, lipidomics,
epigenetics, Firmicutes, Bacteroidetes, Proteobacteria, Bifidobacterium, Lactobacillus (genus),
Clostridium difficile, Intestinimonas, Fusobacterium nucleatum, Salmonella, Lactobacillus curvatus, lactic
acid bacteria and yeasts in fermented foods, INSR, APOA5, APOE4, kynurenine, butyrate (on
[[short-chain-fatty-acid]]), epilactose, limonin, (Z)-2-penten-1-ol, parishins A, B and L, myristic acid,
conjugated linoleic acid, piperine, flavonoids, phenolic acids, ω-3 polyunsaturated fatty acids, volatile
basic nitrogen, CO2, kefir, yogurt, cheese, fermented soy products, Chinese liquor, Chinese vinegar,
fermented sauces, honey, tea and Wuyi Rock Tea, "Daohuaxiang" rice, Fuji apples, avocado, edible mushrooms,
abalone, fish balls, Gastrodiae rhizoma, citrus peel, beef fat residues, pork, wheat, peanuts, tomato
soup, corn, cabbage, strawberries, Maillard reaction, AMPK pathway, inflammatory bowel disease,
colorectal cancer, FAIR Data Principles, MIAME, MINSEQE, NutriRECS, ISO food composition standards,
Chinese Academy of Agricultural Sciences, Jiangsu University, National Natural Science Foundation of China.

## Relation to Other Sources

- **Scope.** [[wu-2026-food-enzymes]] and [[steuer-2026-bitter-peptides]] use ML to *design* enzymes and
  peptides; this review uses ML to *analyse* food and nutrition data (classify, predict, authenticate). The
  overlap is the toolbox, not the task. It is the first source in the wiki on omics, food analysis and
  nutrition, and it adds the classical ML methods (RF, SVM, PCA, PLS, clustering) that the two earlier sources
  barely mention (synthesis of the citations above).
- **AlphaFold2.** This review calls AlphaFold2 one of the "DL-assisted molecular docking tools" that "offer
  predictions of nutrient-receptor binding affinities" (§2.2, p. 4). [[wu-2026-food-enzymes]] describes it as
  a model that infers tertiary structure from sequence, and treats docking and binding affinity as tasks for
  other tools: [[molecular-docking]] for the enzyme–substrate complex and QM/MM for binding affinity
  ([[wu-2026-food-enzymes]] §3, p. 6; §3.2.1, p. 9; §3.3.1, p. 9). Recorded as
  [[contradictions#alphafold2-docking-and-affinity-claim]].
- **Bitter peptides.** This review reports a milk bitter-peptide classifier with 90.3 % accuracy "in
  independent tests" (§5.3, p. 13); [[steuer-2026-bitter-peptides]] reports 80 % accuracy for
  [[bitterpep-gcn]] on 31 peptides tasted by a human panel (Fig. 3, p. 5 there). The numbers are not
  comparable: different models, different peptide sets (milk-derived vs. designed short peptides), and an
  in silico test set vs. prospective sensory validation (§7.7). Recorded as
  [[contradictions#bitter-peptide-classifier-accuracy]].
- **Transfer learning.** Both this review and [[steuer-2026-bitter-peptides]] present
  [[transfer-learning]] as the answer to small datasets: here as a generic remedy for small sample sizes
  (Table 4, p. 17) and for image models (§5.2, p. 11), there as the way ZymCTRL was fine-tuned on a small
  sensory dataset. They agree.
- **GANs.** This review mentions GANs only for augmenting food image datasets (§5.2, p. 11), a third task
  alongside the structure and sequence generation discussed in
  [[contradictions#gan-limitations-versus-proteingan-success]].
- **Validation.** Like the two earlier sources, this review insists on validation, but its own evidence is
  almost entirely computational accuracy figures reported without validation design; neither earlier source
  is contradicted by this, but its numbers carry less context (ingest observation).
- **Register entries involving this source:** [[contradictions#alphafold2-docking-and-affinity-claim]],
  [[contradictions#bitter-peptide-classifier-accuracy]], [[contradictions#gastrodia-grading-model-description]],
  [[contradictions#two-auc-0-91-claims]], [[contradictions#reference-47-cited-for-two-studies]],
  [[contradictions#rice-cultivar-name-text-versus-table-2]],
  [[contradictions#gan-limitations-versus-proteingan-success]]   (auto-maintained, §8.1 step 8)

## Sources

- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §Abstract and §1, pp. 1–2; §2, pp. 2–5; §3,
  pp. 5–6; §4, pp. 6–10; §5, pp. 10–13; §6, pp. 13–16; §7, pp. 16–19; Figs. 1–3, pp. 2, 5, 14; Tables 1–4,
  pp. 6, 9, 11, 17
