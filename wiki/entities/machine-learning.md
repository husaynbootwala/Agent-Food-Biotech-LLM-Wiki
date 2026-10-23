---
title: "Machine learning"
type: entity
category: concept
aliases: ["ML", "classical machine learning"]
sources: [xiao-2025-ml-omics, kim-2026-genai-synbio, guo-2026-milk-proteins, wu-2026-food-enzymes, steuer-2026-bitter-peptides]
created: 2026-10-22
updated: 2026-10-23
---

# Machine learning

**Definition:** Methods that are "particularly useful for classification, clustering, dimensionality
reduction, and pattern detection in large data sets"; the review divides them into classical ML,
[[deep-learning]] (DL) and artificial neural networks ([[xiao-2025-ml-omics]] Abstract, p. 1). The sources
treat DL as a subset of ML rather than a separate field: [[xiao-2025-ml-omics]] places "classical ML
algorithms" and "DL" as the two groups of one table of machine learning algorithms (Table 2, p. 9), and
[[wu-2026-food-enzymes]] describes a shift from "traditional algorithms" to "deep learning (DL) and
representation learning strategies" within the same AI toolkit (§2.3.1, p. 5).

## Key Details

### In [[xiao-2025-ml-omics]]

- **Why ML over conventional statistics:** traditional statistics "often fail to accurately address nonlinear
  interactions among diet, nutrients, and human health", whereas ML-driven multiomics analysis "effectively
  converts complex data sets into actionable biological insights" (§1, p. 1). Correlation-based analyses of
  milk metabolites "primarily focus on linear relationships … while often overlooking the complex and
  nonlinear interactions" (§1, p. 2).
- **Classical ML** — dimensionality reduction ([[principal-component-analysis]], [[partial-least-squares]]),
  clustering ([[k-means-clustering]], [[hierarchical-cluster-analysis]]) and [[random-forest]] — is presented
  as the toolkit for single-omics analysis (§4.1, p. 7; Table 2, p. 9); [[support-vector-machine]]s and
  [[gradient-boosting]] are used throughout.
- **[[deep-learning|Deep learning]]**, the review's other group of ML algorithms, is presented as the answer
  to high dimensionality and nonlinearity: as features grow, data become sparse, distances "become less
  distinguishable", and the risk of overfitting rises; DL embeds feature extraction in the model (§4.2,
  pp. 7–8). The DL rows of Table 2 are DNNs, [[convolutional-neural-network]]s,
  [[recurrent-neural-network]]s and LSTM/GRU (Table 2, p. 9); see also
  [[artificial-neural-network]]. [[graph-neural-network]]s are introduced in the text as a graph-based
  approach that can "directly operate on biological networks" (§4.2, p. 8; also §1, p. 1), and
  [[autoencoder]]s appear as anomaly detectors in the dairy supply chain (§5.2, p. 12) — neither is a row of
  Table 2 (ingest observation).
- **Learning paradigms** by use case (Table 3, p. 11): supervised learning for origin traceability (needs
  large labelled sets), unsupervised learning for microbial community clustering (limited interpretability),
  ensemble learning for multiomics fusion (heavy memory and computing), DL for high-dimensional spectral data
  (black-box hidden layers).
- **Workflow:** data preprocessing → feature selection (filter, wrapper, embedded methods) → model training
  and validation (algorithm selection, hyperparameter tuning, cross-validation, performance evaluation) →
  result analysis and application (Fig. 2, p. 5).
- **Reinforcement learning** appears twice: for optimising dietary patterns (§1, p. 1) and, with
  [[genome-scale-metabolic-model]]s, for fermentation optimisation (§2.2, p. 4); a deep reinforcement
  learning study is the source of the baker's yeast [[fed-batch-fermentation]] result (reference 56 title, p. 22).
- **Challenges:** data quantity and quality, data sharing, interpretability and reliability (§7, pp. 16–19);
  see [[explainable-ai]] and [[multiomics-integration]].


### In [[kim-2026-genai-synbio]] (§Introduction, p. 1; p. 7)

- A second source, which draws a line through the field that this wiki's other sources do not: supervised
  prediction is the *earlier* phase, generative design the current one. "Early applications of AI in
  synthetic biology focused on supervised predictive modeling to uncover regulatory logic from
  large-scale biological datasets. More recently, AI has shifted from inference toward creation through
  the emergence of generative AI" (§Introduction, p. 1). See [[generative-ai]].
- The line is not a ranking, though, and the article is careful about it: for context-specific regulatory
  DNA, "predictive DL-guided optimization remains one of the most widely adopted approaches", and
  "Although not explicitly generative, these methods have proven effective in producing functional CREs
  within synthetic biological systems" (p. 7). The same qualification is made for predictive RNA
  foundation models (p. 5).
- By this source's division, [[xiao-2025-ml-omics]] documents the predictive phase applied to food and
  nutrition data, while [[kim-2026-genai-synbio]] documents the generative one
  (synthesis of the citations above).


### In [[guo-2026-milk-proteins]] (§6, pp. 15–19; Table 2, pp. 17–18)

- A third source, and the one that is most explicit about what ML does *not* yet do in a food-production
  workflow: "current AI applications are primarily process efficiency tools; the capacity to
  simultaneously co-optimize yield, folding fidelity, PTM accuracy, and end-use functionality remains
  unrealized" (§7, p. 19).
- Its framing is a bottleneck-to-method map rather than an algorithm survey: secretion failures to
  signal-peptide classifiers and localization predictors, folding and disulfide pairing to structure
  prediction and [[inverse-folding]], aggregation and low titer to active learning and Bayesian
  optimization, PTM fidelity to phosphosite, kinase and glycoengineering models (§6, pp. 15–16;
  Table 2).
- The transferability caveat is stated twice and is this source's main qualification on Table 2: those
  tools "were developed in broader recombinant-protein or biomanufacturing systems rather than in
  milk-protein-specific workflows, so their value lies in transferable strategies for analogous problems
  rather than in directly solving milk protein production" (§6, p. 16), and the process-control results
  "were obtained on biomass, metabolites or plasmid DNA rather than secreted milk proteins" (§6.4,
  p. 19).

### In [[wu-2026-food-enzymes]] (§2.3, pp. 4–5; §2.3.1, p. 5; §2.3.3, p. 6; §6, p. 15)

- The fourth source applies ML to enzyme sequences rather than to food or omics data: "AI models can extract
  key features to accurately predict enzyme properties relevant to specific industrial conditions", in a
  workflow that "begins with sequence encoding, evolves through advanced deep learning models, and is
  ultimately applied in the food industry" (§2.3, pp. 4–5).
- It narrates the same classical-to-deep progression as [[xiao-2025-ml-omics]], but for protein sequences:
  "Early approaches relied on traditional algorithms like support vector machines (SVM), random forests, and
  decision trees" on "manually engineered features", and because these "struggle to capture long-range
  dependencies", "the field has rapidly shifted toward deep learning (DL) and representation learning
  strategies that automatically extract complex hierarchical features directly from raw sequences"
  (§2.3.1, p. 5). See [[support-vector-machine]], [[random-forest]], [[deep-learning]].
- Beyond classification, ML does regression for "continuous properties vital for food processing, such as
  optimal pH, temperature, or specific activity", and hybrid ML + [[ancestral-sequence-reconstruction]]
  strategies use stable ancestral nodes as "robust training data that enables ML to capture higher-order
  epistatic effects" (§2.3.3, p. 6).
- Its sharpest caveat concerns using predictors as proxies in offline model-based optimization: proxy models
  "trained on limited, independent and identically distributed data frequently suffer from
  out-of-distribution (OOD) issues and objective function exploitation during extrapolation", which can lead
  to "artificially inflated in silico predictions for OOD sequences" (§2.3.3, p. 6). The proposed remedies
  are distribution-shift diagnostics, physics-based scoring, uncertainty-aware proxies (Gaussian processes,
  deep ensembles) and novelty assessment (§2.3.3, p. 6).
- Data scarcity is the review's framing problem for ML in this field, answered by [[transfer-learning]] and
  zero-shot prediction (§6, p. 15).

### In [[steuer-2026-bitter-peptides]] (§Results and discussion, p. 2; p. 5)

- A research paper rather than a review, and it describes ML as the enabling method for sequence design:
  "Recent breakthroughs in ML-driven protein design have made this objective achievable by treating amino
  acid sequences as a functional language, a paradigm shift recognized by the 2024 Nobel Prize in
  Chemistry" (p. 2), which it then "translate[s] … from structural biology to flavor chemistry" (p. 2).
- It positions its own contribution against earlier ML work by what was validated, not by architecture:
  "While several machine learning tools have been developed for bitter peptide prediction, this work provides
  experimental sensory validation of a series of designed peptides" (p. 5).

## Relationships

- **uses** [[metabolomics]], [[metagenomics]], [[transcriptomics]], [[proteomics]], [[genomics]] data
- **part-of** [[foodomics]], [[nutriomics]]
- **measured-by** [[area-under-the-curve]], [[coefficient-of-determination]]
- **contrasts-with** conventional statistics (linear correlation, Pearson's and Spearman's coefficients)
- **part-of** relationship with [[deep-learning]]: DL is a subset of ML in all these sources
  ([[xiao-2025-ml-omics]] Table 2, p. 9; [[wu-2026-food-enzymes]] §2.3.1, p. 5)

## Sources

- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): Abstract and §1, pp. 1–2; §2.2, p. 4; §4.1,
  p. 7; §4.2, pp. 7–8; §7, pp. 16–19; Fig. 2, p. 5; Table 2, p. 9; Table 3, p. 11; reference 56, p. 22
- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): §Introduction, p. 1; p. 7
- [[guo-2026-milk-proteins]] (`rational design milk proteins.pdf`): §6, pp. 15–19; Table 2, pp. 17–18
- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §2.3, pp. 4–5; §2.3.1, p. 5;
  §2.3.3, p. 6; §6, p. 15
- [[steuer-2026-bitter-peptides]] (`de novo bitter peptides.pdf`): §Results and discussion, p. 2; p. 5
