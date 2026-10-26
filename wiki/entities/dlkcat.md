---
title: "DLKcat"
type: entity
category: computational-model
aliases: []
sources: [shi-2026-ai-enzyme-engineering]
model_class: [Deep Learning]
validation: computational only
code_or_weights_available: Not stated
created: 2026-10-25
updated: 2026-10-25
---

# DLKcat

**Definition:** "a DL framework that predicts kcat values for metabolic enzymes from any organism using
substrate structures and protein sequences as inputs" ([[shi-2026-ai-enzyme-engineering]] §2.2, p. 3).

## Profile

| Field | Value |
|---|---|
| Architecture | "CNN/GNN hybrid" (Table 4, p. 10); §4.1 spells out the split: it "utilizes a GNN-based architecture to encode substrate structures, which are then integrated with protein sequence features via a convolutional neural network (CNN) to predict turnover numbers (kcat)" (§4.1, p. 9). See [[graph-neural-network]], [[convolutional-neural-network]] |
| Task | prediction of the turnover number kcat for metabolic enzymes "from any organism"; parametrization of enzyme-constrained genome-scale metabolic models (§2.2, p. 3; Table 4, p. 10) |
| Inputs | substrate structures and protein sequences (§2.2, p. 3) |
| Outputs | predicted kcat values, used as constraints in [[genome-scale-metabolic-model]]s (§2.2, p. 3; §6.3.2, p. 13) |
| Training data | not stated |
| Performance | "Pearson's r: 0.71 (test set); RMSE: 1.06", with "expanded coverage 5% to 80%, strong correlation (r:0.94) with experimental data for enzyme mutants" and generalization rated "high; scalable for large-scale enzyme library mining and high-throughput screening" (Table 5, p. 11). Table 5 reports these for the pair "DLKcat/PreKcat" rather than for DLKcat alone (ingest observation) |
| Validation details | benchmarked against existing experimental data rather than by new experiments: a held-out test set (r 0.71, RMSE 1.06) and a correlation with measured values for enzyme mutants (r 0.94) (Table 5, p. 11). Its applied use is also computational — parametrizing metabolic models that explain "phenotypic differences across hundreds of species" (§2.2, p. 3) |
| Code or weights | not stated |
| Source wording | "DLKcat has been utilized to parametrize enzyme-constrained genome-scale metabolic models, explaining phenotypic differences across hundreds of species" (§2.2, p. 3); "tools like DLKcat enable high-fidelity phenotypic predictions and 'digital twin' simulations for nonmodel organisms" (§6.3.2, p. 13) |
| Classification rationale | `Deep Learning`: the review calls it "a DL framework" and gives a CNN/GNN architecture, with no generative component (§2.2, p. 3; §4.1, p. 9; Table 4, p. 10). `validation: computational only`: every reported result is a benchmark correlation or a model-parametrization exercise; no enzyme was characterized experimentally to test a DLKcat prediction (ingest inference from §2.2, p. 3 and Table 5, p. 11). `code_or_weights_available: Not stated` |

## Key Details

### In [[shi-2026-ai-enzyme-engineering]] (§2.2, pp. 3–4; §4.1, p. 9; §6.3.2, p. 13; Tables 4–5, pp. 10–11)

- **Why kinetics is hard:** "Historically, kinetic data were sparse and inconsistent due to varying
  experimental conditions" (§2.2, p. 3), and the review later calls this a "profound 'data desert',
  where the volume of experimentally validated functional labels is several orders of magnitude smaller
  than known sequence data" (§2.2, pp. 3–4).
- **What it enables:** researchers can "bypass the labor-intensive initial screening of enzyme
  libraries, focusing resources on candidates with the highest catalytic proficiency" (§2.2, p. 3).
- **Its role in the [[virtual-cell]] agenda:** "Virtual Cells are currently anchored in
  Enzyme-Constrained Genome-scale Metabolic Models (ecGEMs). By integrating kcat and enzyme abundance
  constraints, tools like DLKcat enable high-fidelity phenotypic predictions and 'digital twin'
  simulations for nonmodel organisms" (§6.3.2, p. 13).
- **Its companion tool** is [[prekcat]], introduced in the same paragraph for the same quantity and
  grouped with it in both summary tables (§2.2, p. 3; Table 4, p. 10; Table 5, p. 11).
- The review uses DLKcat as its example of the limit it emphasises elsewhere: sequence-to-function
  models "demonstrate impressive correlation coefficients (r: 0.71−0.86) on curated data sets", yet
  "their experimental hit rates for designing novel, high-efficiency catalysts remain notably low (often
  <5%)" (§4.6, p. 10). See [[sequence-function-gap]].

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Pearson's r on the test set | 0.71 | dimensionless | n/a (kinetic benchmark) | in silico | reported for the pair "DLKcat/PreKcat" | [[shi-2026-ai-enzyme-engineering]] Table 5, p. 11 |
| RMSE on the test set | 1.06 | dimensionless | n/a (kinetic benchmark) | in silico | unit of the error not stated | [[shi-2026-ai-enzyme-engineering]] Table 5, p. 11 |
| Coverage expansion | 5 % to 80 | % | n/a | in silico | as printed in Table 5 | [[shi-2026-ai-enzyme-engineering]] Table 5, p. 11 |
| Correlation with experimental data for enzyme mutants | r 0.94 | dimensionless | n/a (enzyme mutants) | in silico | mutants and assay not named | [[shi-2026-ai-enzyme-engineering]] Table 5, p. 11 |

## Relationships

- **measured-by** [[catalytic-efficiency]] — it predicts the turnover number kcat
- **uses** [[graph-neural-network]] to encode substrates and [[convolutional-neural-network]] for
  sequence features
- **used-in-process** parametrization of [[genome-scale-metabolic-model]]s and [[virtual-cell]]
  simulation
- **contrasts-with** [[prekcat]] (the same prediction task, a different implementation)
- **is-a** [[deep-learning]] predictor of enzyme kinetics

## Sources

- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §2.2, pp. 3–4; §4.1, p. 9;
  §4.6, p. 10; §6.3.2, p. 13; Table 4, p. 10; Table 5, p. 11
