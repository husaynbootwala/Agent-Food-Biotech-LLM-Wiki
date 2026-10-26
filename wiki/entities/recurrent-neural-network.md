---
title: "Recurrent neural network (incl. LSTM, GRU)"
type: entity
category: computational-model
aliases: ["RNN", "RNNs", "LSTM", "long short-term memory", "GRU", "gated recurrent unit"]
sources: [xiao-2025-ml-omics, shi-2026-ai-enzyme-engineering]
model_class: [Deep Learning]
validation: computational only
code_or_weights_available: Not stated
created: 2026-10-22
updated: 2026-10-26
---

# Recurrent neural network (incl. LSTM, GRU)

**Definition:** "Recurrent neural networks (RNNs), including their variants such as LSTM and Gated Recurrent
Units (GRU), offer distinct advantages in food science and nutrition due to their capacity for modeling
temporal relationships" ([[xiao-2025-ml-omics]] §4.2, p. 8).

## Profile

| Field | Value |
|---|---|
| Architecture | recurrent networks; LSTM and GRU variants "solve the problem of long-term sequence dependence"; a "Parallel LSTM network" is named as a feature extractor ([[xiao-2025-ml-omics]] Table 2, p. 9; §5.3, p. 13) |
| Task | time-series prediction: metabolic dynamics, effects of processing parameters, storage changes, nutrient biotransformation ([[xiao-2025-ml-omics]] §2.2, p. 4; §4.2, p. 8) |
| Inputs | time-series multiomics data (metabolomics, NMR, metagenomics) and process parameters such as pH and temperature ([[xiao-2025-ml-omics]] §2.2, p. 4; §4.2, p. 8) |
| Outputs | forecasts of product quality, metabolite levels or pathways over time |
| Training data | varies by study; not stated |
| Performance | not reported as a number in either source ([[xiao-2025-ml-omics]] Table 2, p. 9; [[shi-2026-ai-enzyme-engineering]] §5.4, p. 12) |
| Validation details | computational only as reported |
| Code or weights | not stated in either source |
| Source wording | "temporal dynamic modeling; nonlinear relationship mining" (Table 2, p. 9) |
| Classification rationale | `Deep Learning`: listed under DL in [[xiao-2025-ml-omics]] Table 2 (p. 9); [[shi-2026-ai-enzyme-engineering]] likewise treats LSTMs as deep networks, discussing their hardware acceleration rather than reclassifying them (§5.4, p. 12) (unambiguous) |
| Sources reviewed | [[xiao-2025-ml-omics]], [[shi-2026-ai-enzyme-engineering]] |

## Key Details

### In [[xiao-2025-ml-omics]]

- **Processing:** RNNs "can predict how key parameters, such as pH and temperature, impact the final
  product's quality"; with time-series multiomics data on lipids and proteins during peanut processing they
  can "forecast the metabolic pathways of flavor compound generation" (§4.2, p. 8).
- **Storage:** RNNs "can dynamically predict changes in the sugar-acid ratio of apples during storage"; NMR
  data on Shanxi apple sugars and polyphenols can train RNNs to forecast nutritional quality under different
  cultivation conditions (§4.2, p. 8).
- **Host–microbe dynamics:** LSTM networks integrating metagenomics and metabolomics "enable dynamic
  simulations of nutrient biotransformation processes within host-microbe ecosystems" (§2.2, p. 4); LSTM/GRU
  modelled the association between the APOE4 gene and the time course of fatty acid metabolism (Table 2,
  p. 9).
- **Flavour:** a Parallel LSTM feature extractor was developed for flavour discrimination in Chinese vinegar
  (§5.3, p. 13); time-series analysis forecasts flavour changes under different temperature and humidity
  (§5.3, p. 13).

### In [[shi-2026-ai-enzyme-engineering]] (§5.4, p. 12)

- **LSTMs are cast as the edge-deployable architecture for autonomous
  [[biofoundry|biofoundries]]**, not as a modelling tool: "real-time control of bioreactors and on-site
  enzymatic sensing require energy-efficient CNN and LSTM frameworks" (§5.4, p. 12). See
  [[convolutional-neural-network]].
- **The stated application is enzyme kinetics as sequential data:** "for sequential data processing in
  enzyme kinetics, long short-term memory (LSTM) networks can be significantly accelerated through
  Radix-r OBC schemes and pipelined distributed arithmetic (DA) architectures, which reduce the
  complexity of high-order matrix-vector multiplications" (§5.4, p. 12).
- **Compression for portable hardware:** "the integration of circulant and block-circulant matrices
  provides an effective strategy for network compression, allowing LSTMs to be implemented with
  minimized area and power footprints in portable VLSI systems" (§5.4, p. 12).
- These three paragraphs are the review's only treatment of recurrent networks, and they concern chip
  design rather than enzymes; no enzyme result is reported for an LSTM anywhere in the article (ingest
  observation).

## Relationships

- **is-a** [[artificial-neural-network]] architecture (deep learning)
- **contrasts-with** [[convolutional-neural-network]]
- **used-in-process** [[flavor-prediction]], [[multiomics-integration]]

## Sources

- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §2.2, p. 4; §4.2, p. 8; §5.3, p. 13; Table 2, p. 9
- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §5.4, p. 12
