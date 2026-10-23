---
title: "Near-infrared spectroscopy"
type: entity
category: analytical-method
aliases: ["NIR", "NIRS", "FT-NIR", "Fourier-transform near-infrared spectroscopy"]
sources: [xiao-2025-ml-omics, guo-2026-milk-proteins]
created: 2026-10-22
updated: 2026-10-23
---

# Near-infrared spectroscopy

**Definition:** A method that "can quickly and nondestructively analyze food components by measuring the
absorption spectrum of samples in the near-infrared range" ([[xiao-2025-ml-omics]] §5.1, p. 10).

## Key Details

### In [[xiao-2025-ml-omics]]

- **With SVM:** NIRS and SVM regression quantified protein, fat and moisture in pork; SVM outperformed PLS
  for fat (R² 0.996) and protein (R² 0.993), offering "a fast and nondestructive solution for meat quality
  grading" (§5.1, p. 10) ([[support-vector-machine]]).
- **With PLSR:** a NIRS-based PLSR model for wheat protein, moisture and starch "improved detection efficiency
  while ensuring prediction accuracy aligns with production requirements" (§5.1, p. 11)
  ([[partial-least-squares]]).
- **With [[deep-learning|deep learning]]:** FT-NIR with residual neural networks (ResNet) estimated shelf life of edible
  mushrooms (§3, p. 6) ([[shelf-life]]); DL is suited to "feature extraction of high-dimensional spectral data,
  such as near-infrared image analysis" (Table 3, p. 11).

### In [[guo-2026-milk-proteins]] (§3.3, p. 10; §6, p. 16)

- A second source, which uses it as a process sensor rather than as a food-quality assay: near-infrared
  and Raman spectroscopy were deployed "for real-time online monitoring of glucosamine-6-phosphate
  levels and maintaining substrate concentrations within the optimal range through closed-loop
  fed-batch feeding, thereby boosting product yield" (§3.3, p. 10). The source gives no spectral range,
  calibration model, organism or vessel for this application (ingest observation). See
  [[fed-batch-fermentation]], [[fermentation-scale-up]].
- It places the approach among the two routes to dynamic regulation in large-scale bioreactors —
  biosensor-based genetic feedback and this kind of spectroscopic closed-loop control — and says both
  "carry direct and practical implications for precision fermentation of dairy proteins" (§3.3, p. 10).
- At the AI level it maps "[b]atch variability and scale-up instability" to "Raman and omics soft
  sensors, Bayesian optimization, digital twins, and model-predictive control" (§6, p. 16).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| R² for fat content (pork, SVM) | 0.996 | dimensionless | n/a (pork) | in silico | NIRS + SVM regression | [[xiao-2025-ml-omics]] §5.1, p. 10 |
| R² for protein content (pork, SVM) | 0.993 | dimensionless | n/a (pork) | in silico | NIRS + SVM regression | [[xiao-2025-ml-omics]] §5.1, p. 10 |

## Relationships

- **used-by** [[support-vector-machine]], [[partial-least-squares]], [[convolutional-neural-network]]
- **used-in-process** [[fed-batch-fermentation]] — closed-loop substrate control
  ([[guo-2026-milk-proteins]] §3.3, p. 10)
- **contrasts-with** [[gc-ms]] (rapid and nondestructive vs. hours-long chromatography cycles; §5.1, p. 10)

## Sources

- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §3, p. 6; §5.1, pp. 10–11; Table 3, p. 11
- [[guo-2026-milk-proteins]] (`rational design milk proteins.pdf`): §3.3, p. 10; §6, p. 16
