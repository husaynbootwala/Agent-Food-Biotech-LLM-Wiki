---
title: "LC-MS"
type: entity
category: analytical-method
aliases: ["LC−MS", "LC-MS/MS", "liquid chromatography–mass spectrometry", "liquid chromatography-mass spectrometry"]
sources: [xiao-2025-ml-omics]
created: 2026-10-22
updated: 2026-10-22
---

# LC-MS

**Definition:** Liquid chromatography–mass spectrometry; "metabolomics based on liquid chromatography−mass
spectrometry (LC−MS) is often used to comprehensively analyze the effects of different feeding methods on
milk nutrients" ([[xiao-2025-ml-omics]] §1, p. 2).

## Key Details

### In [[xiao-2025-ml-omics]]

- **Milk:** LC−MS metabolomics of milk under different feeding regimes; most such studies relied on linear
  correlation, which ML approaches now replace (§1, p. 2) ([[milk]]).
- **Matrix effect:** "Matrix effect refers to the signal interference caused by the sample matrix and
  impurities coeluting with the target analyte, which affects the quantitative results in LC-MS/MS crop
  sample analysis" (§7.1, p. 17). Remedies are impurity removal in pretreatment, the internal standard method
  and matrix-matched standards (§7.1, p. 17).
- **Consequence for ML:** "If data affected by matrix effects are directly used for training, the model may
  learn spurious associations caused by matrix noise", so matrix removal is "a crucial prerequisite for
  successfully integrating omics technologies with ML methods" (§7.1, p. 17).
- The analytical matrix effect described here is distinct from the enzyme-performance sense recorded on
  [[food-matrix-effects]] (ingest observation).

## Relationships

- **uses** [[mass-spectrometry]]
- **used-by** [[metabolomics]]
- **contrasts-with** [[food-matrix-effects]] (same word, different phenomenon)

## Sources

- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §1, p. 2; §7.1, p. 17
