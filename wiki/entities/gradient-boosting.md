---
title: "Gradient boosting (incl. XGBoost)"
type: entity
category: computational-model
aliases: ["XGBoost", "extreme gradient boosting", "gradient boosting regression"]
sources: [xiao-2025-ml-omics, li-2026-baijiu-yeasts, ullah-2026-enzyme-engineering]
model_class: [Machine Learning]
validation: both
code_or_weights_available: Not stated
created: 2026-10-22
updated: 2026-10-26
---

# Gradient boosting (incl. XGBoost)

**Definition:** An ensemble learning method; the review uses it as "gradient boosting regression" in a
postprandial glucose predictor and as "extreme gradient boosting (XGBoost)" in microbiome and wine-sensory
models, without defining the method itself ([[xiao-2025-ml-omics]] §2.2, p. 4; §3, p. 5; §5.3, p. 13).

## Profile

| Field | Value |
|---|---|
| Architecture | boosted tree ensemble ("gradient boosting framework", [[xiao-2025-ml-omics]] Table 3, p. 11); XGBoost "offers built-in regularization to prevent overfitting and provides feature importance analysis", tuned to learning_rate 0.10, max_depth 6, n_estimators 100, subsample 0.80 in [[li-2026-baijiu-yeasts]] (§1, p. 2; §3.9, p. 14) |
| Task | classification and regression: intervention outcomes, postprandial glucose, wine sensory scores; in [[ullah-2026-enzyme-engineering]] supervised regression on protein stability, where "supervised regression models (RF and GB models), trained on melting temperature data, work well in cases involving single point mutations" (§4.1, pp. 9–10) ([[xiao-2025-ml-omics]] §2.2, p. 4; §3, p. 5; §5.3, p. 13); total volatile production of baijiu yeasts under stress, used to rank strains ([[li-2026-baijiu-yeasts]] §2.9, p. 4) |
| Inputs | microbiome, glucose-monitoring and wine-composition data ([[xiao-2025-ml-omics]]); melting-temperature data for single point mutations, and sequence encodings or PLM embeddings inside [[mlde]] pipelines ([[ullah-2026-enzyme-engineering]] §4.1, pp. 9–10; Table 2, p. 11); ethanol, acetic acid and inoculum levels with engineered polynomial, ratio, log and interaction features plus one-hot strain identity ([[li-2026-baijiu-yeasts]] §2.9, p. 4) |
| Outputs | predicted outcomes or scores; predicted total volatiles per strain and condition ([[li-2026-baijiu-yeasts]] §3.9, p. 14) |
| Training data | 800 volunteers for the PPGR system ([[xiao-2025-ml-omics]] §3, p. 5), otherwise not stated; 315 fermentation samples, 7 strains × 15 conditions × 3 replicates ([[li-2026-baijiu-yeasts]] §2.9, p. 4) |
| Performance | AUC 0.91, 28 % lower PPGR error, R² above 0.5 for wine ([[xiao-2025-ml-omics]]); R² 0.89 (± 0.03), MAE 66613, best of nine regressors ([[li-2026-baijiu-yeasts]] §3.9, p. 14); details in Quantitative Data |
| Validation details | no scheme given in [[xiao-2025-ml-omics]] beyond "Validated across 800 volunteers" (§3, p. 5); grouped 5-fold cross-validation by strain, permutation test (n = 200, p < 0.01), and a laboratory fermentation of the five top-ranked strains, all above the traditional process, in [[li-2026-baijiu-yeasts]] (§2.9, p. 4; §3.9–3.10, pp. 14–15) |
| Code or weights | not stated in any of the three sources; [[li-2026-baijiu-yeasts]] gives data "upon reasonable request" only (p. 17) |
| Source wording | "extreme gradient boosting (XGBoost) model achieved an area under the curve (AUC) of 0.91" ([[xiao-2025-ml-omics]] §2.2, p. 4); "XGBoost is particularly well-suited for this context. It demonstrates superior performance on small-to-medium-sized datasets" ([[li-2026-baijiu-yeasts]] §1, p. 2) |
| Classification rationale | `Machine Learning`: a classical ensemble learner, set against [[deep-learning]] in [[xiao-2025-ml-omics]] Table 3 (p. 11) (unambiguous). Validation `both`: computational only in [[xiao-2025-ml-omics]], experimentally checked by fermentation in [[li-2026-baijiu-yeasts]] |
| Sources reviewed | [[xiao-2025-ml-omics]], [[li-2026-baijiu-yeasts]], [[ullah-2026-enzyme-engineering]] |

## Key Details

### In [[xiao-2025-ml-omics]]

- **Personalised glucose prediction:** the PPGR prediction system "developed by Segal's team" integrated
  microbiome data, continuous glucose monitoring and gradient boosting regression; "Validated across 800
  volunteers, the model reduced prediction error by 28% compared to conventional methods, enabling tailored
  dietary advice for prediabetic individuals" (§3, p. 5) ([[postprandial-glucose-response]],
  [[personalized-nutrition]]).
- **Metabolic syndrome:** XGBoost on microbiome data predicted intervention outcomes (diastolic blood pressure,
  body weight) with AUC 0.91 (§2.2, p. 4); the same AUC is reported on p. 5 (§3) for a different prediction — see
  [[contradictions#two-auc-0-91-claims]].
- **Wine:** XGBoost predicted wine sensory scores with R² above 0.5 for 15 descriptors, "significantly"
  outperforming traditional statistics, and helped pinpoint key aroma compounds (§5.3, p. 13) ([[wine]]).
- Table 3 says DL feature construction is "particularly suitable for the ensemble learning methods of the
  gradient boosting framework" (p. 11); the meaning is unclear as printed
  ([[extracted/xiao-2025-ml-omics/gaps.md|gaps]] item 7).

### In [[li-2026-baijiu-yeasts]]

- **Why XGBoost:** chosen for "small-to-medium-sized datasets, which is a common scenario in Baijiu
  fermentation research", for built-in regularization and for feature importance (§1, p. 2).
- **Selection:** nine regressors (XGBoost, [[random-forest]], Extra Trees, CatBoost, GBRT, AdaBoost, KNN,
  Ridge, ElasticNet) were compared under 5-fold cross-validation with folds grouped by strain "to prevent
  data leakage"; the paper reports XGBoost with the highest mean R² and residuals "centered near zero and no
  systematic bias", although RF had the lower MAE (§2.9, p. 4; §3.9, p. 14; Fig. 6C, p. 15). The other gradient-boosting
  variants (CatBoost 0.85, GBRT 0.84, AdaBoost 0.71) trailed (Fig. 6C, p. 15; image).
- **Use:** predicted total volatiles of each [[wickerhamomyces-anomalus]] strain over an ethanol (2%–10%) ×
  acetic acid (0.05%–0.25%) grid, ranked strains by stress tolerance and suggested an inoculum of 14%–16%;
  the five top strains then beat the traditional process in a laboratory fermentation (§3.9–3.10,
  pp. 14–15) ([[solid-state-fermentation]], [[flavor-prediction]]).
- Where the model puts F12D-38's optimum differs between text and figure — see
  [[contradictions#f12d-38-predicted-optimum-text-versus-figure]].

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| AUC predicting metabolic-syndrome intervention outcomes (XGBoost) | 0.91 | dimensionless | n/a (human gut microbiome data) | in silico | diastolic blood pressure and body weight; validation not stated | [[xiao-2025-ml-omics]] §2.2, p. 4 |
| Reduction of PPGR prediction error vs. conventional methods | 28 | % | n/a (human cohort, 800 volunteers) | in silico | microbiome data + continuous glucose monitoring | [[xiao-2025-ml-omics]] §3, p. 5 |
| R² for wine sensory scores (XGBoost) | exceeding 0.5 | dimensionless | n/a (wine) | in silico | 15 sensory descriptors | [[xiao-2025-ml-omics]] §5.3, p. 13 |
| R², total volatiles of baijiu yeasts (XGBoost) | 0.89 (± 0.03) | dimensionless | seven *W. anomalus* strains | in silico | 315 samples; grouped 5-fold CV by strain | [[li-2026-baijiu-yeasts]] §3.9, p. 14 |
| MAE, same model | 66613 (± 4521) | not stated (presumably µg/L, the unit the source uses for total volatiles; ingest inference) | seven *W. anomalus* strains | in silico | as above | [[li-2026-baijiu-yeasts]] §3.9, p. 14 |
| R², CatBoost; GBRT; AdaBoost | 0.85; 0.84; 0.71 | dimensionless | seven *W. anomalus* strains | in silico | as above | [[li-2026-baijiu-yeasts]] Fig. 6C, p. 15; image |
| Permutation test vs. random predictions (XGBoost) | p < 0.01 | dimensionless | seven *W. anomalus* strains | in silico | n = 200 permutations | [[li-2026-baijiu-yeasts]] §3.9, p. 14 |

Comparing the two R² values above is not meaningful: wine sensory scores across 15 descriptors versus one
chemical total for baijiu yeasts, with different data and validation (§7.7; ingest observation).

## Agreements & Contradictions

Register entries that involve this page:
- [[contradictions#two-auc-0-91-claims]]: tension (within one source, uncertain); status open
- [[contradictions#f12d-38-predicted-optimum-text-versus-figure]]: contradiction (within one source); status open

### In [[ullah-2026-enzyme-engineering]] (§4.1, pp. 9–10; Fig. 4, p. 8; Table 2, p. 11)

- **One of the supervised learners for mutation–property correlation**, with random forests, Bayesian
  regression and SVMs (§4.1, pp. 9–10).
- **Paired with random forests for stability:** "supervised regression models (RF and GB models), trained
  on melting temperature data, work well in cases involving single point mutations" (§4.1, pp. 9–10).
- **A component of [[mlde]] pipelines**, which combine "sequence encodings or PLM embeddings with
  supervised models (Ridge, RF, GBM, CNN)" (Table 2, p. 11).
- This is the first source in the wiki to apply it to protein sequences rather than to omics or sensory
  data (ingest observation).

## Relationships

- **is-a** ensemble method within [[machine-learning]]
- **contrasts-with** [[random-forest]] (both tree ensembles in the usual implementations; background, not
  from sources)
- **used-in-process** [[personalized-nutrition]], [[flavor-prediction]], [[solid-state-fermentation]]
- **measured-by** [[area-under-the-curve]], [[coefficient-of-determination]]
- **validated-by** laboratory fermentation of [[wickerhamomyces-anomalus]] strains ([[li-2026-baijiu-yeasts]] §3.10, p. 15)

## Sources

- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §2.2, p. 4; §3, p. 5; §5.3, p. 13; Table 3, p. 11
- [[li-2026-baijiu-yeasts]] (`07 Fengxiang Taibai Baijiu Fermentation.pdf`): §1, p. 2; §2.9, p. 4;
  §3.9–3.10, pp. 14–15; Fig. 6C, p. 15; p. 17
- [[ullah-2026-enzyme-engineering]] (`10 AI driven biocatalyst design.pdf`): §4.1, pp. 9–10; Fig. 4, p. 8; Table 2, p. 11
