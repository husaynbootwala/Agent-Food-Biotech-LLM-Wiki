---
title: "Artificial neural network (ANN, DNN)"
type: entity
category: computational-model
aliases: ["ANN", "ANNs", "neural network", "neural networks", "deep neural network", "DNN", "DNNs", "multilayer perceptron", "MLP"]
sources: [xiao-2025-ml-omics, kim-2026-genai-synbio]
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
| Task | classification and regression on heterogeneous data: aroma and flavour prediction, texture, shelf life, pathogen identification, bacterial growth, metabolic biomarkers ([[xiao-2025-ml-omics]] §2.1, p. 3; §4.2, p. 8; §5.2, p. 12; §6.2, p. 15); "composition-to-function prediction across diverse logic-gated architectures" for genetic circuits, and rate estimation inside a circuit simulator ([[kim-2026-genai-synbio]] p. 8) |
| Inputs | GC−MS volatility maps and environmental variables, Maillard reaction data, electronic tongue/nose signals, metabolomics, gut microbiome and metabolite data, starch and salt concentrations ([[xiao-2025-ml-omics]] §2.1, p. 3; §4.2, p. 8; §5.1–5.3, pp. 10–13); genetic circuit compositions from a high-throughput variant library ([[kim-2026-genai-synbio]] p. 8) |
| Outputs | class labels, scores or predicted quantities ([[xiao-2025-ml-omics]] §5.1, p. 10); predicted circuit function, and reaction rates for a numerical circuit model ([[kim-2026-genai-synbio]] p. 8) |
| Training data | varies by study; not stated ([[xiao-2025-ml-omics]] §4.2, p. 8); "a high-throughput library of genetic circuit variants in human cells" ([[kim-2026-genai-synbio]] p. 8) |
| Performance | ANN flavour score of beef fat residues "over 90% prediction accuracy" ([[xiao-2025-ml-omics]] §5.1, p. 10); deep ANN umami intensity "achieving >92% accuracy" for fermented sauces ([[xiao-2025-ml-omics]] §5.3, p. 12); no numbers for either circuit application ([[kim-2026-genai-synbio]] p. 8) |
| Validation details | computational only as reported; schemes not stated ([[xiao-2025-ml-omics]] §5.1, p. 10; §5.3, p. 12); the circuit simulator work "remains primarily a conceptual in silico simulation with limited biological constraints and no experimental validation" ([[kim-2026-genai-synbio]] p. 8) |
| Code or weights | not stated ([[xiao-2025-ml-omics]] Table 2, p. 9; [[kim-2026-genai-synbio]] p. 8) |
| Source wording | DNNs offer "automatic feature extraction; processing heterogeneous data fusion" ([[xiao-2025-ml-omics]] Table 2, p. 9); "a recent study trained a feed-forward neural network (FNN) on a high-throughput library of genetic circuit variants in human cells" ([[kim-2026-genai-synbio]] p. 8) |
| Classification rationale | `Deep Learning`: [[xiao-2025-ml-omics]] lists DNNs under DL (Table 2, p. 9) and calls ANNs a DL tool in Table 1 (p. 6), and [[kim-2026-genai-synbio]] places the FNN work under supervised deep learning for circuits (p. 8). [[xiao-2025-ml-omics]] sometimes treats "ANNs" as a third category beside classical ML and DL (Abstract, p. 1); this page groups ANNs, DNNs, MLPs and FNNs because the sources use the terms for the same layered feed-forward architecture (ingest inference). `validation: computational only` still covers both sources: no source reports a wet-lab test of an ANN prediction ([[kim-2026-genai-synbio]] p. 8 explicitly notes "no experimental validation" for the simulator) |
| Sources reviewed | [[xiao-2025-ml-omics]], [[kim-2026-genai-synbio]] |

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
