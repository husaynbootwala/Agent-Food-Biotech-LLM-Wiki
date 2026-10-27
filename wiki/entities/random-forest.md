---
title: "Random forest"
type: entity
category: computational-model
aliases: ["RF", "random forests"]
sources: [xiao-2025-ml-omics, wu-2026-food-enzymes, li-2026-baijiu-yeasts, ullah-2026-enzyme-engineering]
model_class: [Machine Learning]
validation: computational only
code_or_weights_available: Not stated
created: 2026-10-22
updated: 2026-10-26
---

# Random forest

**Definition:** "RF, an ensemble learning method, construct multiple decision trees and aggregate their
predictions to enhance model accuracy and stability" ([[xiao-2025-ml-omics]] §4.1, p. 7); it "integrates
multiple decision trees via bootstrap aggregation, effectively mitigating overfitting risks" (§5.3, p. 12).

## Profile

| Field | Value |
|---|---|
| Architecture | ensemble of decision trees combined by bootstrap aggregation ([[xiao-2025-ml-omics]] §4.1, p. 7; §5.3, p. 12); in enzyme work a "traditional algorithm" working on "manually engineered features" ([[wu-2026-food-enzymes]] §2.3.1, p. 5) |
| Task | in [[ullah-2026-enzyme-engineering]] supervised regression on enzyme properties, where RF is "very strong in modeling the correlation between mutational properties and catalytic efficiency, substrate specificity, enantioselectivity, and thermostability" and its niche is single point mutations, with [[zero-shot-prediction]] and [[rosettafold]] embeddings taking harder cases (§4.1, pp. 9–10); also a component of [[mlde]] (Table 2, p. 11). Elsewhere classification, regression and feature selection: food origin, freshness, spoilage, quality grade, bacterial identification, disease markers, microbiota changes ([[xiao-2025-ml-omics]] §4.1, p. 7; §5.2, p. 12; §6.2, pp. 15–16); identification of GT1 [[glycosyltransferase|glycosyltransferases]] acting on novel substrates, and of reactive GT1:acceptor pairs ([[wu-2026-food-enzymes]] §2.3.1, p. 5; Table 2, p. 5) |
| Inputs | melting-temperature data for the stability models, and sequence encodings or PLM embeddings inside [[mlde]] ([[ullah-2026-enzyme-engineering]] §4.1, pp. 9–10; Table 2, p. 11); otherwise omics and instrument data: GC−MS volatiles, NMR metabolomics, physicochemical parameters, sensor colour changes, DNA sensor arrays, temporal metabolomic profiles, 16S rRNA and dietary intake data ([[xiao-2025-ml-omics]] §4.1, p. 7; §5.2, p. 12; §6.2, p. 16); enzyme sequence features such as amino acid composition or physico-chemical descriptors, and metagenomic data ([[wu-2026-food-enzymes]] §2.3.1, p. 5; Table 2, p. 5) |
| Outputs | class labels (origin, grade, spoiled or not), predicted contents, and a feature-importance ranking ([[xiao-2025-ml-omics]] Table 2, p. 9; Table 3, p. 11); enzyme family or substrate-reactivity predictions, and predicted activity, optimal temperature and pH ([[wu-2026-food-enzymes]] Table 2, p. 5) |
| Training data | varies by study; not stated in the review beyond the data type ([[xiao-2025-ml-omics]] §5.1, p. 10); not stated ([[wu-2026-food-enzymes]] §2.3.1, p. 5) |
| Performance | prediction accuracy for myristic acid in milk "exceeding 93%" ([[xiao-2025-ml-omics]] §5.1, p. 10); no numbers for the GT-Predict and GASP enzyme tools ([[wu-2026-food-enzymes]] §2.3.1, p. 5); R² 0.88 (± 0.04) and the lowest MAE of nine regressors for total volatiles of baijiu yeasts, second to XGBoost on R² ([[li-2026-baijiu-yeasts]] §3.9, p. 14) |
| Validation details | computational only throughout. [[xiao-2025-ml-omics]] and [[wu-2026-food-enzymes]] state no validation scheme (ingest observation); [[li-2026-baijiu-yeasts]] uses 5-fold cross-validation grouped by strain, and its experimental check applies only to the selected XGBoost model (§2.9, p. 4; §3.10, p. 15) |
| Code or weights | not stated (a general algorithm; no specific implementation named) ([[xiao-2025-ml-omics]] §4.1, p. 7); the named enzyme tools GT-Predict and GASP are cited but no availability is given ([[wu-2026-food-enzymes]] Table 2, p. 5) |
| Source wording | "RF are particularly effective in data mining and feature selection for authenticity testing" ([[xiao-2025-ml-omics]] §4.1, p. 7); in Table 2, "integrating learning to combat overfitting; ranking of feature importance" ([[xiao-2025-ml-omics]] p. 9); "models such as GT-Predict and GASP employ decision trees and random forests, respectively, to effectively identify GT1 glycosyltransferases capable of acting on novel substrates" ([[wu-2026-food-enzymes]] §2.3.1, p. 5) |
| Classification rationale | `Machine Learning`: [[xiao-2025-ml-omics]] groups RF with "classical ML algorithms" (Table 2, p. 9) and [[wu-2026-food-enzymes]] calls it a "traditional algorithm" alongside SVMs and decision trees (§2.3.1, p. 5) (unambiguous) |
| Sources reviewed | [[xiao-2025-ml-omics]], [[wu-2026-food-enzymes]], [[li-2026-baijiu-yeasts]], [[ullah-2026-enzyme-engineering]] |

## Key Details

### In [[xiao-2025-ml-omics]]

- **Authentication:** GC−MS combined with RF distinguished "Daohuaxiang" rice and its products by origin
  (§4.1, p. 7; called "Donghua Xiang" in Table 2, p. 9 — see
  [[contradictions#rice-cultivar-name-text-versus-table-2]]); NMR metabolomics with PCA and RF classified olive
  oils of four varieties (Table 1, p. 6; §5.2, p. 12) ([[food-authentication]], [[olive-oil]]).
- **Personalised nutrition:** a diet recommendation system combined [[k-means-clustering]] (to group users)
  with RF (to recommend meals within each cluster) (§4.1, p. 7).
- **Milk:** RF predicts spoilage from pH and fat content, classifies milk into low-, medium- and high-quality
  grades, identifies bacteria from DNA sensor arrays and predicts myristic acid and conjugated linoleic acid
  content (§5.1, p. 10; §5.2, p. 12) ([[milk]]).
- **Food safety:** RF "accurately forecasted antibiotic tolerance development in Salmonella using temporal
  metabolomic profiles" and identifies resistance-related metabolite biomarkers (§5.2, p. 12).
- **Flavour:** RF predicts flavour categories of beer volatiles such as aroma and bitterness (§5.3,
  pp. 12–13) ([[beer]]).
- **Gut microbiota:** RF on microbiome structure data pinpoints microbial markers of chronic disease, and on
  16S rRNA plus dietary intake data forecasts changes in microbiota richness and evenness (§6.2,
  pp. 15–16) ([[gut-microbiota]]).
- **Limits:** "traditional ML methods such as RF and SVM perform well, but their interpretability remains
  constrained" (§7.2, p. 18); ensemble methods' memory and parallel-computing needs "increase
  exponentially" at industrial scale (Table 3, p. 11).

### In [[wu-2026-food-enzymes]] (§2.3.1, p. 5; Table 2, p. 5)

- Random forests are grouped with SVMs and decision trees as the "traditional algorithms" that early enzyme
  classification relied on, operating on "manually engineered features, such as amino acid composition or
  physico-chemical descriptors" (§2.3.1, p. 5).
- "models such as GT-Predict and GASP employ decision trees and random forests, respectively, to effectively
  identify GT1 glycosyltransferases capable of acting on novel substrates" (§2.3.1, p. 5); Table 2 assigns
  GT-Predict the "Decision tree algorithm" and GASP "Random forest", the latter identifying "reactive
  GT1:acceptor pairs" (Table 2, p. 5). See [[glycosyltransferase]].
- Table 2 also lists random forest inside two multi-algorithm tools: MCIC for cellulases from metagenomic
  data, and a predictive regression model that estimates [[xylanase]] activity (Table 2, p. 5).
- Stated limitation: these methods "inherently struggle to capture long-range dependencies, limiting their
  ability to predict the effects of distal mutations", which drove the shift to [[deep-learning]]
  (§2.3.1, p. 5). No performance numbers are given for the enzyme tools (ingest observation).

### In [[li-2026-baijiu-yeasts]] (§2.9, p. 4; §3.9, p. 14; Fig. 6, p. 15)

- One of nine regressors predicting total volatile production of [[wickerhamomyces-anomalus]] strains under
  ethanol, acetic acid and inoculum-volume conditions. RF reached R² 0.88 (± 0.04) with MAE 64661, the
  smallest of the nine MAEs (count over Fig. 6C; ingest observation), but XGBoost ([[gradient-boosting]]) was selected on mean R² and on residuals;
  RF and Extra Trees "exhibited greater dispersion" in the residual plots (§3.9, p. 14; Fig. 6C, E, H,
  p. 15).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Prediction accuracy for myristic acid (C14:0) in milk | exceeding 93 | % | n/a (milk) | in silico | RF; no validation scheme stated | [[xiao-2025-ml-omics]] §5.1, p. 10 |
| Olive oil varieties classified (with PCA, NMR metabolomics) | 4 | varieties | n/a (olive oil) | not stated | California ultrahigh-density cultivation systems | [[xiao-2025-ml-omics]] Table 1, p. 6 |
| R², total volatiles of baijiu yeasts | 0.88 (± 0.04) | dimensionless | seven *W. anomalus* strains | in silico | 315 samples; 5-fold CV grouped by strain | [[li-2026-baijiu-yeasts]] §3.9, p. 14 |
| MAE, same task | 64661 (± 4892) | not stated (presumably µg/L, the unit the source uses for total volatiles; ingest inference) | seven *W. anomalus* strains | in silico | as above | [[li-2026-baijiu-yeasts]] §3.9, p. 14 |

## Agreements & Contradictions

Register entries that involve this page:
- [[contradictions#rice-cultivar-name-text-versus-table-2]]: contradiction (within one source, minor); status open

### In [[ullah-2026-enzyme-engineering]] (§4.1, pp. 9–10; Fig. 4, p. 8; Table 2, p. 11)

- **Grouped with the other supervised learners as the classical half of the toolkit:** "The supervised
  learning techniques include random forests, gradient boosting machines, Bayesian regression models,
  and support vector machines that have proven to be very strong in modeling the correlation between
  mutational properties and catalytic efficiency, substrate specificity, enantioselectivity, and
  thermostability" (§4.1, pp. 9–10). See [[gradient-boosting]], [[support-vector-machine]],
  [[bayesian-optimization]].
- **Its stability niche is single mutations:** "supervised regression models (RF and GB models), trained
  on melting temperature data, work well in cases involving single point mutations" — with
  [[zero-shot-prediction]] scores and [[rosettafold]] embeddings taking the harder cases (§4.1,
  pp. 9–10). See [[melting-temperature]].
- **It is a component of [[mlde]]**, which "Combines sequence encodings or PLM embeddings with
  supervised models (Ridge, RF, GBM, CNN)" in an active-learning loop (Table 2, p. 11).
- Fig. 4's panel A covers "Classical machine learning models (random forests, support vector machines,
  gradient boosting) for sequence−function correlation and property prediction" (p. 8).

## Relationships

- **is-a** ensemble learning method within [[machine-learning]]
- **uses** decision trees
- **used-in-process** [[food-authentication]], [[flavor-prediction]]
- **contrasts-with** [[support-vector-machine]] (the other classical workhorse; both called hard to interpret)
- **contrasts-with** [[gradient-boosting]] (another tree ensemble)
- **contrasts-with** [[deep-learning]] (hand-engineered features and short-range signals versus learned
  representations, [[wu-2026-food-enzymes]] §2.3.1, p. 5)
- **used-by** [[glycosyltransferase]] discovery tools GT-Predict and GASP
  ([[wu-2026-food-enzymes]] Table 2, p. 5)
- **trained-on** data from [[gc-ms]], [[nmr-spectroscopy]], [[metabolomics]], [[16s-rrna-gene-sequencing]]

## Sources

- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §4.1, p. 7; §5.1, p. 10; §5.2, p. 12; §5.3,
  pp. 12–13; §6.2, pp. 15–16; §7.2, p. 18; Table 1, p. 6; Table 2, p. 9; Table 3, p. 11
- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §2.3.1, p. 5; Table 2, p. 5
- [[li-2026-baijiu-yeasts]] (`07 Fengxiang Taibai Baijiu Fermentation.pdf`): §2.9, p. 4; §3.9, p. 14;
  Fig. 6, p. 15
- [[ullah-2026-enzyme-engineering]] (`10 AI driven biocatalyst design.pdf`): §4.1, pp. 9–10; Fig. 4, p. 8; Table 2, p. 11
