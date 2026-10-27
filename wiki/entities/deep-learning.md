---
title: "Deep learning"
type: entity
category: concept
aliases: ["DL"]
sources: [xiao-2025-ml-omics, wu-2026-food-enzymes, kim-2026-genai-synbio, guo-2026-milk-proteins, shi-2026-ai-enzyme-engineering, ren-2026-protein-generation]
created: 2026-10-23
updated: 2026-10-26
---

# Deep learning

**Definition:** The branch of [[machine-learning]] built on multilayer neural networks that "addresses the
challenge of data representation by embedding feature extraction directly into the ML model"
([[xiao-2025-ml-omics]] §4.2, p. 8); in protein work, the strategies "that automatically extract complex
hierarchical features directly from raw sequences" ([[wu-2026-food-enzymes]] §2.3.1, p. 5).

## Key Details

### In [[xiao-2025-ml-omics]] (Abstract, p. 1; §4.2, pp. 7–10; Tables 2–3, pp. 9, 11; §7.2, p. 18)

- **Place in the taxonomy:** the review sorts ML techniques into "classical ML, deep learning (DL), and
  artificial neural networks (ANNs)" (Abstract, p. 1); DL and ANNs share one section, §4.2 "Deep Learning
  and Artificial Neural Networks in Multiomics Integration" (p. 7).
- **Why DL:** "Traditional ML methods are often inadequate for handling the high dimensionality and
  nonlinearity characteristic of these data sets. DL and ANNs have emerged as effective alternatives,
  enabling automated feature extraction and enhanced modeling of complex biological relationships"
  (§4.2, p. 7). As features grow, data become sparse and "the distances between data points become less
  distinguishable", and overfitting risk rises (§4.2, p. 7).
- **What it does:** "DL excels in classification tasks, particularly when working with large-scale data
  sets", which the review attributes to advances in deep neural networks ([[artificial-neural-network]])
  (§4.2, p. 8). "DL models are capable of automatically extracting significant features, reducing the
  reliance on manual feature selection" (§4.2, p. 8).
- **Multiomics fusion:** DL integrates heterogeneous data by soft-level (early), midlevel (intermediate)
  or high-level (late) fusion; feature-level fusion "typically yields the highest predictive accuracy",
  decision-level fusion "provides the most interpretable framework" (§4.2, p. 8). Graph-based approaches
  ([[graph-neural-network]]s) operate directly on biological networks (§4.2, p. 8).
- **Architectures (Table 2, p. 9):** the DL rows are DNNs ("automatic feature extraction; processing
  heterogeneous data fusion"), [[convolutional-neural-network]]s ("local feature capture; advantages in
  image/spectrum processing"), [[recurrent-neural-network]]s ("temporal dynamic modeling; nonlinear
  relationship mining") and LSTM/GRU ("solve the problem of long-term sequence dependence"). "CNNs is one
  of the most popular DL models" (§4.2, p. 8).
- **Use case and limitation (Table 3, p. 11):** DL is listed for "feature extraction of high-dimensional
  spectral data, such as near-infrared image analysis"; its limitation is that the hidden-layer
  representation of DNNs "exhibits a significant tendency toward black-box operation".
- **Food applications named in the text:** compound identification and bioactive screening (§2.1, p. 3);
  optimising [[fed-batch-fermentation]] of baker's yeast (§3, p. 5); identifying antibiotic residues and
  mycotoxins in milk (§5.2, p. 12); lipidomics with multilayer perceptrons on cardiovascular risk (§6.1,
  p. 14); [[dietary-fiber]] effects on [[short-chain-fatty-acid]] production (§6.2, p. 16); "DL-assisted
  molecular docking tools like AlphaFold2" (§2.2, p. 4; see [[molecular-docking]] and [[alphafold2]]).
- **Interpretability:** "DL models, in particular, possess complex internal mechanisms that are difficult
  to intuitively comprehend", e.g. when predicting [[shelf-life]] (§7.2, p. 18); see
  [[explainable-ai]].

### In [[wu-2026-food-enzymes]] (§1, p. 2; §2.3.1–§2.3.2, pp. 5–6; Fig. 3, p. 5; §3.3.3, p. 11; §4, p. 12)

- **The shift from feature engineering:** early enzyme classifiers ([[support-vector-machine]]s,
  [[random-forest]]s, decision trees) worked on manually engineered features and "inherently struggle to
  capture long-range dependencies"; "Consequently, the field has rapidly shifted toward deep learning (DL)
  and representation learning strategies that automatically extract complex hierarchical features
  directly from raw sequences" (§2.3.1, p. 5).
- **Architectures:** "DL architectures, such as convolutional neural networks (CNNs), represent a
  significant step forward in representation learning by automatically capturing local sequence
  patterns" (example [[deepgh]]); for long-range dependencies the field "has increasingly adopted PLMs
  based on transformer architecture" ([[protein-language-model]], [[transformer]]) (§2.3.2, pp. 5–6).
  Fig. 3 shows the "Evolution of sequence-to-function models from traditional ML to advanced DL and PLMs"
  (Fig. 3, p. 5).
- "Unlike traditional regression models that interpolate within known data, emerging deep learning
  architectures, particularly protein language models (PLMs) and diffusion models, can extract
  high-dimensional latent features from evolutionary data" (§1, p. 2); see [[diffusion-model]].
- **Inverse folding:** "deep learning–based inverse folding models, such as ProteinMPNN … and ESM-IF,
  treat this task as a pattern recognition problem"; their failure mode is sequences that look compatible
  in silico "but fail to fold correctly in vitro" (§3.3.3, p. 11). See [[inverse-folding]],
  [[proteinmpnn]].
- **De novo design:** "The workflow has evolved from pure physics calculations to deep learning
  pipelines" (§4, p. 12), but "While deep learning models excel at optimizing catalytic fitness in
  silico, successful commercialization requires integrating downstream industrial translation aspects"
  (§4.1, p. 12).

### In [[kim-2026-genai-synbio]] (§Introduction, p. 1; pp. 2–3, 7–8)

- "the integration of artificial intelligence (AI), particularly deep learning (DL), stands out as
  especially transformative" for synthetic biology (§Introduction, p. 1).
- **Proteins:** de novo design was "supported by DL-based sequence-to-structure prediction models" and
  inverse folding frameworks such as ProteinMPNN (p. 2); multi-step workflows "integrate multiple DL-based
  and biophysics-informed models" (p. 3), e.g. [[rosetta]] combined with DL design modules (p. 3).
- **Regulatory DNA:** "predictive DL-guided optimization remains one of the most widely adopted approaches
  for context-specific regulatory DNA design in synthetic biology" (p. 7); see [[promoter]].
- **Modules:** "Two complementary DL frameworks established predictive modeling of toehold switch
  function" ([[rna-toehold-switch]]) (p. 8); the authors' lab developed "a supervised DL framework to
  characterize the combinatorial regulatory effects of chromatin regulator pairs" in yeast (p. 8).
- The generative models the review centres on are themselves deep models ("Deep generative models",
  [[generative-ai]]) (p. 1).

### In [[guo-2026-milk-proteins]] (§6, pp. 15–16; §6.1–§6.3, pp. 16–19)

- AI reshapes milk-protein manufacturing "By leveraging machine learning, deep learning, and reinforcement
  learning to extract patterns from large-scale biological datasets" (§6, p. 15); secretion failures map
  to "deep-learning signal-peptide classifiers, localization predictors, and codon and secretory-pathway
  models" (§6, p. 15).
- **Codons:** [[deepcodon]] "is a deep-learning model trained on over 1.5 million Enterobacteriaceae
  sequences" (§6.1, p. 16); "deep-learning models have demonstrated superior codon prediction performance
  over frequency-based conventional methods" (§6.1, p. 18). See [[codon-optimization]].
- **Signal peptides:** "Machine learning and deep learning now offer fundamentally new design strategies"
  (§6.2, p. 18); see [[signal-peptide]], [[spgo]].
- **Process control:** a "hybrid deep-learning model based on long short-term memory networks" for
  [[komagataella-phaffii]] substrate feeding (§6.3, p. 19).

### In [[shi-2026-ai-enzyme-engineering]] (§1, p. 1; §4, p. 9; §4.6, pp. 9–10; §6.1, p. 12)

- **The "Algorithmic Revolution" framing:** the field moved "from classical physics-based
  simulations-which were computationally expensive and often struggled with the vast complexity of
  protein dynamics-to data-driven deep learning (DL) architectures" that "excel at extracting
  high-dimensional patterns from the 'big data' of genomics and proteomics" (§4, p. 9).
- **Four architectures are dissected** as the field's working set: [[graph-neural-network]]s,
  [[protein-language-model]]s and attention, generative models
  ([[generative-adversarial-network]]s and [[diffusion-model]]s), and contrastive learning
  (§4.1–4.4, p. 9).
- **The trajectory is toward multimodality:** "While early models focused on single tasks-such as 1D
  sequence-to-function mapping-current Frontier models like ESM3 integrate 1D (sequence), 2D (residue
  contacts), and 3D (structure) data into unified frameworks" (§4.6, p. 9).
- **Success still depends on data, not depth:** "a critical evaluation of these algorithms reveals that
  their success is still highly dependent on the quality of the training data", and generative models
  need "a rigorous computational filter-integrating metrics like pLDDT … and solubility scores" to raise
  experimental success (§4.6, p. 10).
- **Interpretability is the named next requirement** — "Clear-Box" models that explain mutation effects
  — possibly through reinforcement learning (§4.6, p. 10; §5.2, p. 11). See [[explainable-ai]].

### In [[ren-2026-protein-generation]] (§Introduction, pp. 1–2; §Discussion, p. 10)

- **Its stated advantage over the physics-based alternative:** "deep learning has gained traction as a
  powerful and efficient approach to protein engineering", against Monte Carlo sequence search that is
  "computationally intensive and time-consuming" (§Introduction, p. 1).
- **The binding constraint named is supervision, not capacity:** "a major challenge in the supervised
  training of these generative models is the scarcity of labeled data" (§Introduction, p. 1), answered
  by pretraining and fine-tuning (§Introduction, p. 2). See [[data-scarcity]],
  [[transfer-learning]].
- **A worked case of a deep model's limits being practical rather than theoretical:** the authors could
  not test higher-dimensional representations "due to constraints in computational resources", and
  hypothesise "a threshold dimension beyond which the performance gains may plateau or diminish"
  (§Discussion, p. 10).

## Relationships

- **is-a** [[machine-learning]] (listed among "various ML techniques" in [[xiao-2025-ml-omics]] Abstract, p. 1)
- **uses** [[artificial-neural-network]], [[convolutional-neural-network]], [[recurrent-neural-network]],
  [[graph-neural-network]], [[autoencoder]], [[transformer]]
- **used-by** [[protein-language-model]], [[inverse-folding]], [[generative-ai]], [[deepgh]],
  [[deepcodon]], [[proteinmpnn]]
- **contrasts-with** classical machine learning (manual feature engineering) ([[wu-2026-food-enzymes]]
  §2.3.1, p. 5; [[xiao-2025-ml-omics]] §4.2, p. 7)

## Sources

- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): Abstract, p. 1; §2.1, p. 3; §2.2, p. 4; §3, p. 5;
  §4.2, pp. 7–10; Table 2, p. 9; Table 3, p. 11; §5.2, p. 12; §6.1, p. 14; §6.2, p. 16; §7.2, p. 18
- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §1, p. 2; §2.3.1, p. 5; §2.3.2,
  pp. 5–6; Fig. 3, p. 5; §3.3.3, p. 11; §4, p. 12; §4.1, p. 12
- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): §Introduction, p. 1; pp. 2–3, 7–8
- [[guo-2026-milk-proteins]] (`rational design milk proteins.pdf`): §6, pp. 15–16; §6.1, pp. 16, 18;
  §6.2, p. 18; §6.3, p. 19
- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §1, p. 1; §4, p. 9;
  §4.1–§4.4, p. 9; §4.6, pp. 9–10; §5.2, p. 11; §6.1, p. 12
- [[ren-2026-protein-generation]] (`11 data scarcity in LLMs.pdf`): §Introduction, pp. 1–2;
  §Discussion, p. 10
