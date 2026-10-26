---
title: "Machine learning"
type: entity
category: concept
aliases: ["ML", "classical machine learning"]
sources: [xiao-2025-ml-omics, kim-2026-genai-synbio, guo-2026-milk-proteins, wu-2026-food-enzymes, steuer-2026-bitter-peptides, lu-2026-microbial-proteins, shi-2026-ai-enzyme-engineering]
created: 2026-10-22
updated: 2026-10-26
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

Seven sources now cite this page, so the material below is grouped by theme rather than by source
(§6.3); every bullet names the source it comes from.

### What ML is for, and why not plain statistics

- Nonlinearity is the stated reason in every source that gives one. Traditional statistics "often fail to
  accurately address nonlinear interactions among diet, nutrients, and human health", whereas ML-driven
  multiomics analysis "effectively converts complex data sets into actionable biological insights"
  ([[xiao-2025-ml-omics]] §1, p. 1); correlation-based analyses of milk metabolites "primarily focus on
  linear relationships … while often overlooking the complex and nonlinear interactions" (§1, p. 2).
- The same claim for protein data: "AI's core advantage lies in its ability to reveal complex, nonlinear
  relationships within high-dimensional biological data-patterns that are often invisible to classical
  physics-based models or simple statistical analyses" ([[shi-2026-ai-enzyme-engineering]] §1, p. 1).
- For enzymes the promise is property prediction: "AI models can extract key features to accurately
  predict enzyme properties relevant to specific industrial conditions", in a workflow that "begins with
  sequence encoding, evolves through advanced deep learning models, and is ultimately applied in the food
  industry" ([[wu-2026-food-enzymes]] §2.3, pp. 4–5).

### The classical-to-deep progression

- **Classical ML** — dimensionality reduction ([[principal-component-analysis]],
  [[partial-least-squares]]), clustering ([[k-means-clustering]], [[hierarchical-cluster-analysis]]) and
  [[random-forest]] — is the toolkit for single-omics analysis ([[xiao-2025-ml-omics]] §4.1, p. 7;
  Table 2, p. 9); [[support-vector-machine]]s and [[gradient-boosting]] are used throughout.
- The same progression for sequences: "Early approaches relied on traditional algorithms like support
  vector machines (SVM), random forests, and decision trees" on "manually engineered features", and
  because these "struggle to capture long-range dependencies", "the field has rapidly shifted toward deep
  learning (DL) and representation learning strategies that automatically extract complex hierarchical
  features directly from raw sequences" ([[wu-2026-food-enzymes]] §2.3.1, p. 5).
- **[[deep-learning|Deep learning]]** is presented as the answer to high dimensionality and
  nonlinearity: as features grow, data become sparse, distances "become less distinguishable", and the
  risk of overfitting rises; DL embeds feature extraction in the model ([[xiao-2025-ml-omics]] §4.2,
  pp. 7–8). The DL rows of its Table 2 are DNNs, [[convolutional-neural-network]]s,
  [[recurrent-neural-network]]s and LSTM/GRU (Table 2, p. 9); see also [[artificial-neural-network]].
  [[graph-neural-network]]s appear in the text as a graph-based approach that can "directly operate on
  biological networks" (§4.2, p. 8; also §1, p. 1), and [[autoencoder]]s as anomaly detectors in the
  dairy supply chain (§5.2, p. 12) — neither is a row of that table (ingest observation).
- **But classical ML has not been displaced where the data suit it.** "Systematic machine learning (ML)
  evaluations—utilizing architectures like SVMs and ANNs—demonstrate that amino acid composition often
  serves as a more robust predictor than structural or genomic data alone, with optimized models
  achieving accuracies of 91%" ([[shi-2026-ai-enzyme-engineering]] §2.5, p. 4).

### From prediction to generation

- One source draws a line through the field that the others do not: supervised prediction is the
  *earlier* phase, generative design the current one. "Early applications of AI in synthetic biology
  focused on supervised predictive modeling to uncover regulatory logic from large-scale biological
  datasets. More recently, AI has shifted from inference toward creation through the emergence of
  generative AI" ([[kim-2026-genai-synbio]] §Introduction, p. 1). See [[generative-ai]].
- The line is not a ranking, and that source is careful about it: for context-specific regulatory DNA,
  "predictive DL-guided optimization remains one of the most widely adopted approaches", and "Although
  not explicitly generative, these methods have proven effective in producing functional CREs within
  synthetic biological systems" ([[kim-2026-genai-synbio]] p. 7). The same qualification is made for
  predictive RNA foundation models (p. 5).
- By that division, [[xiao-2025-ml-omics]] documents the predictive phase applied to food and nutrition
  data, while [[kim-2026-genai-synbio]] documents the generative one (synthesis of the citations above).

### Applied to food, omics and nutrition data

- **Learning paradigms by use case** ([[xiao-2025-ml-omics]] Table 3, p. 11): supervised learning for
  origin traceability (needs large labelled sets), unsupervised learning for microbial community
  clustering (limited interpretability), ensemble learning for multiomics fusion (heavy memory and
  computing), DL for high-dimensional spectral data (black-box hidden layers).
- **Workflow:** data preprocessing → feature selection (filter, wrapper, embedded methods) → model
  training and validation (algorithm selection, hyperparameter tuning, cross-validation, performance
  evaluation) → result analysis and application ([[xiao-2025-ml-omics]] Fig. 2, p. 5).
- **Reinforcement learning** appears twice: for optimising dietary patterns (§1, p. 1) and, with
  [[genome-scale-metabolic-model]]s, for fermentation optimisation (§2.2, p. 4); a deep reinforcement
  learning study is the source of the baker's yeast [[fed-batch-fermentation]] result
  ([[xiao-2025-ml-omics]] reference 56 title, p. 22).

### Applied to protein and enzyme sequences

- Beyond classification, ML does regression for "continuous properties vital for food processing, such as
  optimal pH, temperature, or specific activity", and hybrid ML + [[ancestral-sequence-reconstruction]]
  strategies use stable ancestral nodes as "robust training data that enables ML to capture higher-order
  epistatic effects" ([[wu-2026-food-enzymes]] §2.3.3, p. 6).
- **Multi-objective industrial engineering is where ML earns its place:** "combining machine learning
  (ML) with rational structural modification allows researchers to navigate these trade-offs with
  surgical precision", against "complex epistatic interactions" ([[shi-2026-ai-enzyme-engineering]]
  §3.4, p. 7). See [[stability-activity-tradeoff]].
- A research paper in the wiki describes ML as the enabling method for sequence design: "Recent
  breakthroughs in ML-driven protein design have made this objective achievable by treating amino acid
  sequences as a functional language, a paradigm shift recognized by the 2024 Nobel Prize in Chemistry"
  ([[steuer-2026-bitter-peptides]] p. 2), which it then "translate[s] … from structural biology to flavor
  chemistry" (p. 2). It positions its own contribution by what was validated, not by architecture:
  "While several machine learning tools have been developed for bitter peptide prediction, this work
  provides experimental sensory validation of a series of designed peptides" (p. 5).

### Inside metabolic engineering and production workflows

- One review places ML within its four "key engineering strata" (genetic module, enzyme, pathway, genome)
  rather than treating it as a field of its own, and calls it "[a] prominent contemporary trend… moving
  beyond traditional trial-and-error approaches" ([[lu-2026-microbial-proteins]] §3.3.1, p. 15). Three
  worked cases, each with a number:
  - *Genetic parts:* "using an ML-driven promoter design tool, researchers optimized a five-gene
    tryptophan biosynthesis pathway, increasing production by 106%"; and "a deep learning-based RBS
    design tool demonstrated high predictive accuracy and generated a novel RBS variant that enhanced
    gene expression by 35% compared to a conventional strong RBS". See [[promoter]],
    [[ribosome-binding-site]].
  - *Enzymes:* "a structure-guided ML tool engineered an imine reductase, boosting conversion from 10% to
    71% and enantioselectivity to 92% ee".
  - **Not ML:** that review's fermentation and medium optimization is [[response-surface-methodology]]
    and [[artificial-neural-network]] work, discussed separately in §3.4 (p. 16), and its pathway design
    example is a retrosynthesis tool rather than a learned model (§3.3.1, p. 15). Compared with the
    wiki's dedicated AI sources the treatment is brief: three sentences with three numbers, no model
    named, no dataset and no validation design (ingest observation).
- Another maps bottlenecks to methods rather than surveying algorithms: secretion failures to
  signal-peptide classifiers and localization predictors, folding and disulfide pairing to structure
  prediction and [[inverse-folding]], aggregation and low titer to active learning and Bayesian
  optimization, PTM fidelity to phosphosite, kinase and glycoengineering models
  ([[guo-2026-milk-proteins]] §6, pp. 15–16; Table 2, pp. 17–18).

### What limits it

- **It is not yet co-optimizing a production workflow:** "current AI applications are primarily process
  efficiency tools; the capacity to simultaneously co-optimize yield, folding fidelity, PTM accuracy, and
  end-use functionality remains unrealized" ([[guo-2026-milk-proteins]] §7, p. 19).
- **Transferability**, that source's main qualification on its own table: those tools "were developed in
  broader recombinant-protein or biomanufacturing systems rather than in milk-protein-specific workflows,
  so their value lies in transferable strategies for analogous problems rather than in directly solving
  milk protein production" (§6, p. 16), and the process-control results "were obtained on biomass,
  metabolites or plasmid DNA rather than secreted milk proteins" (§6.4, p. 19).
- **Out-of-distribution failure when predictors are used as proxies.** Proxy models "trained on limited,
  independent and identically distributed data frequently suffer from out-of-distribution (OOD) issues
  and objective function exploitation during extrapolation", which can lead to "artificially inflated in
  silico predictions for OOD sequences" ([[wu-2026-food-enzymes]] §2.3.3, p. 6). The proposed remedies
  are distribution-shift diagnostics, physics-based scoring, uncertainty-aware proxies (Gaussian
  processes, deep ensembles) and novelty assessment. See [[out-of-distribution]].
- **Data, stated as ML's problem specifically:** functional labels are "several orders of magnitude
  smaller than known sequence data", and the absence of negative data "limits the ability of models to
  learn the boundaries of protein fitness" ([[shi-2026-ai-enzyme-engineering]] §2.2, p. 3; §5.1, p. 11).
  See [[data-scarcity]], [[sequence-function-gap]]. [[wu-2026-food-enzymes]] frames data scarcity as the
  field's problem too, answered by [[transfer-learning]] and zero-shot prediction (§6, p. 15).
- **[[active-learning]] is the proposed answer to scarcity:** AL frameworks "streamlined experimental
  cycles, enabling the identification of high-performance variants, by screening less than 1% of the
  potential sequence space" ([[shi-2026-ai-enzyme-engineering]] §5.1, p. 11).
- **And the standing list:** data quantity and quality, data sharing, interpretability and reliability
  ([[xiao-2025-ml-omics]] §7, pp. 16–19); see [[explainable-ai]] and [[multiomics-integration]].

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Tryptophan pathway production, ML-designed promoters | 106 | % increase | not stated | not stated | five-gene tryptophan biosynthesis pathway; baseline not described | [[lu-2026-microbial-proteins]] §3.3.1, p. 15 |
| Gene expression from a deep-learning-designed ribosome binding site | 35 | % increase | not stated | not stated | against a conventional strong RBS | [[lu-2026-microbial-proteins]] §3.3.1, p. 15 |
| Imine reductase conversion after structure-guided ML engineering | 10 → 71 | % | n/a (purified enzyme) | not stated | enantioselectivity raised to 92% ee | [[lu-2026-microbial-proteins]] §3.3.1, p. 15 |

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
- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §3.3.1, p. 15; §3.4, p. 16
- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §1, p. 1; §2.2, p. 3;
  §2.5, p. 4; §3.4, p. 7; §5.1, p. 11
