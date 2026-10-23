---
title: "GC-MS"
type: entity
category: analytical-method
aliases: ["GC−MS", "gas chromatography–mass spectrometry", "gas chromatography-mass spectrometry"]
sources: [xiao-2025-ml-omics]
created: 2026-10-22
updated: 2026-10-22
---

# GC-MS

**Definition:** Gas chromatography–mass spectrometry, which the review names as a chromatography technique
"constrained by their focus on predefined, narrow sets of compounds, lacking a system-level understanding of
food compositions" ([[xiao-2025-ml-omics]] §2.1, p. 2), but which supplies volatile-compound data to many of
its ML examples.

## Key Details

### In [[xiao-2025-ml-omics]]

- **Inputs to ML:** GC−MS volatility maps with environmental variables let ANNs predict the aroma of Pinot
  Noir wine (§2.1, p. 3); GC−MS with RF distinguished rice by origin (§4.1, p. 7); GC−MS data with PCA and
  discriminant analysis distinguished wines by origin (§5.1, p. 10) ([[wine]], [[food-authentication]]).
- **Limits:** like HPLC and gas chromatography generally, it is "time-consuming, expensive, and require[s]
  complex sample processing", so real-time monitoring of fermentation components "is not feasible" (§5.1,
  p. 10); "instrument-specific response factors in GC−MS-based food flavor profiling can introduce significant
  analytical biases" (§7.1, p. 17).

## Relationships

- **uses** [[mass-spectrometry]]
- **used-by** [[random-forest]], [[artificial-neural-network]], [[principal-component-analysis]]
- **used-in-process** [[flavor-prediction]], [[food-authentication]]

## Sources

- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §2.1, pp. 2–3; §4.1, p. 7; §5.1, p. 10; §7.1, p. 17
