---
title: "Artificial neural network (ANN, DNN)"
type: entity
category: computational-model
aliases: ["ANN", "ANNs", "neural network", "neural networks", "deep neural network", "DNN", "DNNs", "multilayer perceptron", "MLP"]
sources: [xiao-2025-ml-omics, kim-2026-genai-synbio, lu-2026-microbial-proteins]
model_class: [Deep Learning]
validation: computational only
code_or_weights_available: Not stated
created: 2026-10-22
updated: 2026-10-23
---

# Artificial neural network (ANN, DNN)

**Definition:** Deep neural networks "consist of a series of interconnected computational units. By passing
information through multiple layers, DNNs extract and process increasingly complex features, enabling
efficient data representation" ([[xiao-2025-ml-omics]] §4.2, p. 8). ANNs "excel at processing nonlinear,
high-dimensional data sets through hierarchical feature abstraction" (§5.3, p. 12).

## Profile

| Field | Value |
|---|---|
| Architecture | layered networks of interconnected units; "deep architectures (>3 hidden layers)" in one flavour study; multilayer perceptrons in lipidomics ([[xiao-2025-ml-omics]] §4.2, p. 8; §5.3, p. 12; §6.1, p. 14); a feed-forward neural network over genetic circuit variants, used as the predictive module inside a larger architecture ([[kim-2026-genai-synbio]] p. 8) |
| Task | classification and regression on heterogeneous data: aroma and flavour prediction, texture, shelf life, pathogen detection ([[xiao-2025-ml-omics]] §5.1, p. 10); predicting circuit function ([[kim-2026-genai-synbio]] p. 8); and, in [[lu-2026-microbial-proteins]], bioprocess optimization — "modeling complex relationships between process variables and metabolite yields", for "medium design and fermentation control" (§3.4, p. 16) |
| Inputs | GC−MS volatility maps and environmental variables, Maillard reaction data, electronic tongue and nose signals ([[xiao-2025-ml-omics]] §5.1, p. 10); genetic part libraries ([[kim-2026-genai-synbio]] p. 8); fermentation process variables and nutrient conditions in [[lu-2026-microbial-proteins]] (§3.4, p. 16) |
| Outputs | class labels, scores or predicted quantities ([[xiao-2025-ml-omics]] §5.1, p. 10); predicted circuit function ([[kim-2026-genai-synbio]] p. 8); predicted metabolite yields and the process conditions that maximize them ([[lu-2026-microbial-proteins]] §3.4, p. 16) |
| Training data | varies by study; not stated ([[xiao-2025-ml-omics]] §4.2, p. 8); "a high-throughput library of genetic circuit variants in human cells" ([[kim-2026-genai-synbio]] p. 8) |
| Performance | ANN flavour score of beef fat residues "over 90% prediction accuracy" ([[xiao-2025-ml-omics]] §5.1, p. 10). [[lu-2026-microbial-proteins]] reports no accuracy for any ANN: its one case, "a hybrid ANN-genetic algorithm approach [that] maximized aspartate-β-semialdehyde dehydrogenase production in *E. coli*", is given without a value or baseline (§3.4, p. 16) |
| Validation details | computational only as reported, schemes not stated ([[xiao-2025-ml-omics]] §5.1, p. 10; §5.3, p. 12; [[kim-2026-genai-synbio]] p. 8). In [[lu-2026-microbial-proteins]] the use is experimental by construction — the model picks process conditions and a fermentation is run — but no predicted-versus-observed comparison is reported (§3.4, p. 16) (ingest inference) |
| Code or weights | not stated in any of the three sources ([[xiao-2025-ml-omics]] Table 2, p. 9; [[kim-2026-genai-synbio]] p. 8; [[lu-2026-microbial-proteins]] §3.4, p. 16) |
| Source wording | DNNs offer "automatic feature extraction; processing heterogeneous data fusion" ([[xiao-2025-ml-omics]] Table 2, p. 9); "a recent study trained a feed-forward neural network (FNN) on a high-throughput library of genetic circuit variants in human cells" ([[kim-2026-genai-synbio]] p. 8) |
| Classification rationale | `Deep Learning`: [[xiao-2025-ml-omics]] lists DNNs under DL (Table 2, p. 9) and treats ANNs, DNNs and MLPs as the same layered architecture. [[lu-2026-microbial-proteins]] does not say how deep its ANNs are and treats them as a process-optimization tool beside [[response-surface-methodology]] (§3.4, p. 16), which does not change the class (ingest inference) |
| Sources reviewed | [[xiao-2025-ml-omics]], [[kim-2026-genai-synbio]], [[lu-2026-microbial-proteins]] |

## Key Details

### In [[xiao-2025-ml-omics]]

- **Why deep learning:** traditional ML suffers as data become sparse in high dimensions and assumes linear
  relationships; DL "addresses the challenge of data representation by embedding feature extraction directly
  into the ML model" (§4.2, pp. 7–8).
- **Food examples:** ANNs predicted the aroma profile of Pinot Noir wine from environmental variables and
  GC−MS volatility maps (§2.1, p. 3) ([[wine]]); DNNs predicted fish-ball texture from starch and salt
  concentrations (§4.2, p. 8); an ANN on Maillard reaction data predicted the flavour score of beef fat
  residues (§5.1, p. 10); deep ANNs decoded electronic tongue/nose signals into umami intensity
  (§5.3, p. 12) ([[electronic-nose]]).
- **Safety and quality:** ANNs on metabolomics for rapid pathogen identification (Table 1, p. 6); neural
  networks predict bacterial growth under varying conditions and subclinical mastitis from milk data (§5.2,
  p. 12) ([[milk]]); "Neural networks, in particular, have shown strong performance in forecasting shelf
  life" (§3, p. 6) ([[shelf-life]]).
- **Nutrition:** MLPs with lipidomics on fat intake and cardiovascular risk (§6.1, p. 14); DNNs on gut
  microbiome and metabolite data to identify metabolic biomarkers of chronic disease (§6.2, p. 15); DNNs on
  WGS/WES data for tumour subtypes (Table 1, p. 6).
- **Reaction prediction:** a DNN "has enabled the prediction of organic reaction outcomes", proposed as a
  route to designing flavour precursors (§5.3, p. 13).
- **Limits:** the feature representation of the hidden layer "exhibits a significant tendency toward black-box operation"
  (Table 3, p. 11);
  DNNs predicting gene-expression responses to diet make it hard "to identify specific pathways between
  nutrients and genes" (§7.2, p. 18) ([[explainable-ai]]).

### In [[kim-2026-genai-synbio]] (§AI-guided design of synthetic biological modules and circuits, p. 8)

- A second source, which uses a plain feed-forward network where the food sources use ANNs on spectra:
  "a recent study trained a feed-forward neural network (FNN) on a high-throughput library of genetic
  circuit variants in human cells, enabling composition-to-function prediction across diverse logic-gated
  architectures" (p. 8).
- A second application nests an FNN inside a mechanistic simulator: "a computational framework that
  simulates genetic circuit behavior using conservation equation-based numerical modeling integrated with an
  FNN for rate estimation within a recurrent neural network (RNN)-like architecture" (p. 8). See
  [[recurrent-neural-network]].
- The source qualifies that second case itself: it "remains primarily a conceptual in silico simulation with
  limited biological constraints and no experimental validation", though it "illustrates the emerging
  potential of AI for circuit-level inference" (p. 8).
- Both cases are predictive rather than generative, which is the phase this source assigns to earlier AI
  work in synthetic biology (p. 8; see [[machine-learning]]).

### In [[lu-2026-microbial-proteins]] (§3.4, p. 16; Fig. 3, p. 14)

- This source uses ANNs for **bioprocess optimization**, not for sequence or structure design: "ANN
  is another powerful tool for optimizing PF by modeling complex relationships between process
  variables and metabolite yields. Its ability to handle large datasets and detect hidden patterns
  makes it suitable for medium design and fermentation control" (§3.4, p. 16).
- It is presented as the counterpart to [[response-surface-methodology]], and Figure 3 draws the two
  as a single box, "RSM or ANN optimization", feeding both the process-parameter and culture-medium
  branches of the fermentation stage (Fig. 3, p. 14; image).
- **The one worked case is a hybrid:** "a hybrid ANN-genetic algorithm approach maximized
  aspartate-β-semialdehyde dehydrogenase production in *E. coli*, enhancing native protein
  concentration and shelf life by optimizing nutrient and process conditions" (§3.4, p. 16). No
  accuracy, yield or baseline is given for it (ingest observation).
- The review's caveat applies to both tools: "Optimization tools like RSM and ANN are labor-intensive
  and context-dependent" (§3.4, p. 16).
- The review also reports ANN-adjacent design work in a different section — ML-designed promoters
  raising a tryptophan pathway by 106%, and a deep-learning-designed ribosome binding site adding 35%
  over a conventional strong RBS (§3.3.1, p. 15) — but attributes those to machine learning
  generally rather than to an ANN. See [[machine-learning]], [[promoter]],
  [[ribosome-binding-site]].

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Prediction accuracy of flavour score (beef fat residues) | over 90 | % | n/a (beef fat residues) | in silico | ANN on Maillard reaction data | [[xiao-2025-ml-omics]] §5.1, p. 10 |
| Umami intensity prediction accuracy | >92 | % | n/a (fermented sauces) | in silico | deep ANN (>3 hidden layers) on electronic tongue/nose signals | [[xiao-2025-ml-omics]] §5.3, p. 12 |

## Relationships

- **is-a** deep learning approach within [[machine-learning]]
- **extends** to [[convolutional-neural-network]], [[recurrent-neural-network]], [[autoencoder]] and
  [[graph-neural-network]] (specialised architectures discussed beside it in §4.2)
- **used-in-process** [[flavor-prediction]], [[multiomics-integration]], genetic circuit design
  ([[kim-2026-genai-synbio]] p. 8)
- **part-of** [[deep-learning]]

## Sources

- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): Abstract, p. 1; §2.1, p. 3; §3, p. 6; §4.2,
  pp. 7–8; §5.1–5.3, pp. 10–13; §6.1, p. 14; §6.2, p. 15; §7.2, p. 18; Table 1, p. 6; Table 2, p. 9;
  Table 3, p. 11
- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): §AI-guided design of synthetic biological modules and
  circuits, p. 8
- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §3.3.1, p. 15; §3.4, p. 16; Fig. 3,
  p. 14
