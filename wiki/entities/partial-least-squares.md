---
title: "Partial least squares (PLS-DA, PLSR)"
type: entity
category: computational-model
aliases: ["PLS", "PLS-DA", "PLSR", "partial least-squares discriminant analysis", "partial least-squares regression"]
sources: [xiao-2025-ml-omics]
model_class: [Statistical]
validation: computational only
code_or_weights_available: Not stated
created: 2026-10-22
updated: 2026-10-22
---

# Partial least squares (PLS-DA, PLSR)

**Definition:** "PLS-DA serves as a supervised linear dimensionality reduction approach, merging elements of
PCA and linear discriminant analysis to enhance group differentiation while minimizing data dimensions"
([[xiao-2025-ml-omics]] §4.1, p. 7). Its regression form, partial least-squares regression (PLSR), "is
another widely used technique for identifying food components based on spectral data" (§5.1, p. 11).

## Profile

| Field | Value |
|---|---|
| Architecture | supervised linear latent-variable projection; PLS-DA for classes, PLSR for continuous targets ([[xiao-2025-ml-omics]] §4.1, p. 7; §5.1, p. 11) |
| Task | group separation and classification (PLS-DA); content prediction from spectra (PLSR) |
| Inputs | metabolomic, transcriptomic and spectral (NIRS) data; blood biomarkers and dietary patterns ([[xiao-2025-ml-omics]] §3, p. 6; §4.1, p. 7; §5.1, p. 11) |
| Outputs | class assignments or predicted contents |
| Training data | varies by study; not stated |
| Performance | PLSR on NIRS for wheat protein, moisture and starch gave accuracy that "aligns with production requirements" (no number; §5.1, p. 11); PLS was outperformed by SVM for pork fat and protein (§5.1, p. 10) |
| Validation details | computational only as reported |
| Code or weights | n/a (a general method) |
| Source wording | "PLS-DA … supervised dimensionality reduction, enhancing intergroup differences" (Table 2, p. 9) |
| Classification rationale | `Statistical`: a linear latent-variable method; the review files it under classical ML (Table 2, p. 9) but describes it in statistical terms (ingest inference) |

## Key Details

### In [[xiao-2025-ml-omics]]

- **Multiomics:** PLS-DA on metabolomic and transcriptomic data can link nutrition-related genes to metabolic
  pathways, e.g. specific metabolites and obesity risk in genetically predisposed individuals (§4.1, p. 7;
  Table 2, p. 9).
- **Clinical risk:** PLS-DA on blood biomarkers and dietary patterns helps identify early risk of diabetes and
  cardiovascular disease (§3, p. 6).
- **Spectra:** PLSR on [[near-infrared-spectroscopy]] data predicts wheat protein, moisture and starch
  (§5.1, p. 11); PLS lost to [[support-vector-machine]] regression on pork (§5.1, p. 10).
- Paired with PCA as "foundational tools" that "often remain descriptive" (§2.1, p. 3).

## Relationships

- **extends** [[principal-component-analysis]] (adds supervision, per the definition)
- **contrasts-with** [[support-vector-machine]]
- **trained-on** [[metabolomics]], [[transcriptomics]] and [[near-infrared-spectroscopy]] data

## Sources

- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §2.1, p. 3; §3, p. 6; §4.1, p. 7; §5.1, pp. 10–11;
  Table 2, p. 9
