---
title: "Metabolomics"
type: entity
category: analytical-method
aliases: ["metabolomic profiling", "nontargeted metabolomics", "targeted metabolomics"]
sources: [xiao-2025-ml-omics]
created: 2026-10-22
updated: 2026-10-22
---

# Metabolomics

**Definition:** Comprehensive measurement of the small-molecule metabolites in a sample; the review treats
it as one of the four core omics layers, used for targeted metabolic profiling and for "metabolic
fingerprinting that characterizes a wide range of primary and secondary metabolites in a food matrix"
([[xiao-2025-ml-omics]] §2.1, p. 3).

## Key Details

### In [[xiao-2025-ml-omics]]

- **Platforms:** LC−MS-based metabolomics analyses the effects of feeding on milk nutrients (§1, p. 2);
  HRMS-based metabolomics "is more adept at addressing the chemical complexity of food compositions" than
  LRMS (§2.1, p. 3); NMR-based metabolomics classified olive oils (Table 1, p. 6)
  ([[mass-spectrometry]], [[lc-ms]], [[nmr-spectroscopy]]).
- **Fermentation:** nontargeted and targeted metabolomics follow soybean component transformation in
  fermented soy products (§5.1, p. 10); integrated with transcriptomics it revealed metabolic reprogramming in
  [[lacticaseibacillus-paracasei]] SMN-LBK (§2.1, p. 3).
- **ML pairings:** metabolomics with SVM and decision trees for breast cancer detection, with SVM plus a
  neural network for Gastrodiae rhizoma grading, with ANNs for pathogen identification (Table 1, p. 6); RF on
  temporal metabolomic profiles forecast antibiotic tolerance in Salmonella (§5.2, p. 12); metabolomics with
  ML for Wuyi Rock Tea origin (§5.2, p. 12).
- **Food safety:** integrated metabolomics tracks metabolic pathway dynamics during bacterial stress
  adaptation (§5.2, p. 12).
- **Pitfalls:** instrument-specific response factors in GC−MS flavour profiling and matrix effects in
  LC-MS/MS bias results; small metabolomic studies "are prone to developing models that lack
  generalizability" (§7.1, p. 17).

## Relationships

- **uses** [[mass-spectrometry]], [[lc-ms]], [[gc-ms]], [[nmr-spectroscopy]]
- **part-of** [[multiomics-integration]], [[foodomics]], [[nutriomics]]
- **used-by** [[support-vector-machine]], [[random-forest]], [[artificial-neural-network]]

## Sources

- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §1, p. 2; §2.1, p. 3; §5.1, p. 10; §5.2, p. 12;
  §7.1, p. 17; Table 1, p. 6
