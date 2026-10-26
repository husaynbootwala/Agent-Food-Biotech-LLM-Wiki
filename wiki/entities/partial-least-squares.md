---
title: "Partial least squares (PLS-DA, PLSR)"
type: entity
category: computational-model
aliases: ["PLS", "PLS-DA", "PLSR", "partial least-squares discriminant analysis", "partial least-squares regression"]
sources: [xiao-2025-ml-omics, li-2026-baijiu-yeasts]
model_class: [Statistical]
validation: computational only
code_or_weights_available: Not stated
created: 2026-10-22
updated: 2026-10-25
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
| Performance | PLSR on NIRS for wheat gave accuracy that "aligns with production requirements" (no number) and PLS lost to SVM on pork ([[xiao-2025-ml-omics]] §5.1, pp. 10–11); OPLS-DA of baijiu-yeast volatiles gave Q² 0.42–0.5448 (Quantitative Data) ([[li-2026-baijiu-yeasts]] §§3.4–3.7, pp. 8–13) |
| Validation details | computational only. Not stated in [[xiao-2025-ml-omics]]; in [[li-2026-baijiu-yeasts]] each OPLS-DA was checked by a permutation test (n = 200, Q² permutation p = 0.0050) and PERMANOVA (§3.4, p. 8) |
| Code or weights | n/a (a general method); SIMCA-P 14.1 in [[li-2026-baijiu-yeasts]] (§2.10, p. 5) |
| Source wording | "PLS-DA … supervised dimensionality reduction, enhancing intergroup differences" ([[xiao-2025-ml-omics]] Table 2, p. 9); "orthogonal partial least squares discriminant analysis (OPLS-DA)" ([[li-2026-baijiu-yeasts]] §2.10, p. 5) |
| Classification rationale | `Statistical`: a linear latent-variable method; the review files it under classical ML (Table 2, p. 9) but describes it in statistical terms (ingest inference); [[li-2026-baijiu-yeasts]] lists OPLS-DA among multivariate statistical analyses (§2.10, p. 5) |
| Sources reviewed | [[xiao-2025-ml-omics]], [[li-2026-baijiu-yeasts]] |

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

### In [[li-2026-baijiu-yeasts]]

- The orthogonal variant, OPLS-DA (three PLS components, Pareto scaling), was fitted to HS-SPME-GC-MS
  volatiles of baijiu yeast fermentations for each factor (acetic acid, ethanol, inoculum volume, strain).
  Compounds with VIP > 1 (and p < 0.05) were taken as key differential compounds: 11, 9, 12 and 12
  respectively, with [[ethyl-acetate]] first in all four (§2.10, p. 5; §§3.4–3.7, pp. 8–13; Fig. 5,
  p. 11).
- The VIP compounds then fed [[hierarchical-cluster-analysis]] and a four-set Venn diagram, in which eight
  compounds were shared by all factors (Fig. 5E, p. 11).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| OPLS-DA R²X; R²Y; Q², acetic acid | 0.9446; 0.5673; 0.5151 | dimensionless | *W. anomalus* strains, averaged | in silico | 3 PLS components | [[li-2026-baijiu-yeasts]] §3.4, p. 8 |
| OPLS-DA R²X; R²Y; Q², ethanol | 0.9592; 0.5765; 0.5448 | dimensionless | as above | in silico | as above | [[li-2026-baijiu-yeasts]] §3.5, p. 8 |
| OPLS-DA R²X; R²Y; Q², inoculum volume | 0.9674; 0.5618; 0.5069 | dimensionless | as above | in silico | as above | [[li-2026-baijiu-yeasts]] §3.6, p. 12 |
| OPLS-DA R²X; R²Y; Q², strain | 0.97; 0.42; 0.42 | dimensionless | seven strains + TT | in silico | as above | [[li-2026-baijiu-yeasts]] §3.7, p. 13 |
| Compounds with VIP > 1: acetic acid; ethanol; inoculum; strain | 11; 9; 12; 12 | count | as above | in silico | OPLS-DA | [[li-2026-baijiu-yeasts]] §§3.4–3.7, pp. 8–13 |

## Relationships

- **extends** [[principal-component-analysis]] (adds supervision, per the definition)
- **contrasts-with** [[support-vector-machine]]
- **trained-on** [[metabolomics]], [[transcriptomics]] and [[near-infrared-spectroscopy]] data

## Sources

- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §2.1, p. 3; §3, p. 6; §4.1, p. 7; §5.1, pp. 10–11;
  Table 2, p. 9
- [[li-2026-baijiu-yeasts]] (`07 Fengxiang Taibai Baijiu Fermentation.pdf`): §2.10, p. 5; §§3.4–3.7,
  pp. 8–13; Fig. 5, p. 11
