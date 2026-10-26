---
title: "GC-MS"
type: entity
category: analytical-method
aliases: ["GC−MS", "gas chromatography–mass spectrometry", "gas chromatography-mass spectrometry"]
sources: [xiao-2025-ml-omics, li-2026-baijiu-yeasts]
created: 2026-10-22
updated: 2026-10-25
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

### In [[li-2026-baijiu-yeasts]] (§2.8, p. 4)

- **HS-SPME-GC-MS of baijiu volatiles:** 5.0 mL sample with 1.0 g NaCl and internal standards
  (4-methyl-2-pentanol and methyl octanoate, 1.0 g/L each) equilibrated and extracted at 40°C for 30 min on
  a 50/30 µm DVB/CAR/PDMS fibre; Agilent 7890B GC with 5975B MSD, HP-INNOWAX column (60 m × 0.25 mm ×
  0.25 µm), helium at 1.0 mL/min, splitless, 50°C to 220°C at 3°C/min; EI at 70 eV, m/z 25–350.
- **Identification:** retention indices against C7–C40 n-alkanes on three columns of different polarity,
  plus reverse-search library matching; quantification by internal-standard peak-area ratios, in
  triplicate. 71 compounds plus their total are reported (Fig. 3, p. 9).
- The volatile data fed PCA, OPLS-DA and an XGBoost model of total volatiles (§2.9–2.10, pp. 4–5)
  ([[flavor-prediction]], [[gradient-boosting]]).

## Relationships

- **uses** [[mass-spectrometry]]
- **used-by** [[random-forest]], [[artificial-neural-network]], [[principal-component-analysis]]
- **used-in-process** [[flavor-prediction]], [[food-authentication]]
- **used-by** [[gradient-boosting]], [[partial-least-squares]], [[hierarchical-cluster-analysis]] (via the volatile data of [[li-2026-baijiu-yeasts]])

## Sources

- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §2.1, pp. 2–3; §4.1, p. 7; §5.1, p. 10; §7.1, p. 17
- [[li-2026-baijiu-yeasts]] (`07 Fengxiang Taibai Baijiu Fermentation.pdf`): §2.8, p. 4; §2.9–2.10,
  pp. 4–5; Fig. 3, p. 9
