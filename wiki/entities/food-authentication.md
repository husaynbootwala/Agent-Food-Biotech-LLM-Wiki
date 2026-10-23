---
title: "Food authentication"
type: entity
category: concept
aliases: ["food origin traceability", "adulteration detection", "food fraud detection"]
sources: [xiao-2025-ml-omics]
created: 2026-10-22
updated: 2026-10-22
---

# Food authentication

**Definition:** Verifying that a food is what it claims to be — its origin, variety or freedom from
adulteration; the review describes ML trained on multiomics data "to accurately distinguish authentic from
adulterated foods", which "enhances quality control and supports regulatory decision-making, thereby
safeguarding consumer trust and mitigating food fraud" ([[xiao-2025-ml-omics]] §3, p. 5).

## Key Details

### In [[xiao-2025-ml-omics]]

The most frequent application of ML in the review's foodomics sections (ingest observation). Examples, each
reported second-hand:
- [[olive-oil]]: SVM on chromatographic fingerprints of extra virgin olive oil detects adulteration with
  lower-grade oils (§2.1, p. 3); NMR metabolomics with PCA and RF classified olive oils of four varieties from
  California's ultrahigh-density cultivation systems (§5.2, p. 12; Table 1, p. 6).
- Rice: GC−MS with RF distinguished a fragrant rice and its products by origin (§4.1, p. 7; the name differs
  between text and Table 2 — [[contradictions#rice-cultivar-name-text-versus-table-2]]).
- Apples: SVM on hyperspectral images of Fuji apples from three producing areas, with PCA, reached 89.86 %
  accuracy on the prediction set (§5.2, p. 12).
- [[wine]]: GC−MS data analysed by PCA and discriminant analysis separated wines by origin (§5.1, p. 10);
  SVM accuracy above 95 % is cited for wine-producing area discrimination (Table 3, p. 11).
- Others: honey origin by SVM (§5.3, p. 12); Wuyi Rock Tea by metabolomics and ML (§5.2, p. 12); milk
  adulteration by SVM with Raman spectroscopy (§5.2, p. 12) ([[milk]]); integrated genomic and metabolomic
  data with SVM (§3, p. 5).

## Relationships

- **uses** [[support-vector-machine]], [[random-forest]], [[principal-component-analysis]], [[autoencoder]]
- **uses** [[gc-ms]], [[nmr-spectroscopy]], [[metabolomics]], [[genomics]]
- **part-of** [[foodomics]]

## Sources

- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §2.1, p. 3; §3, p. 5; §4.1, p. 7; §5.1, p. 10;
  §5.2, p. 12; §5.3, p. 12; Table 1, p. 6; Table 3, p. 11
