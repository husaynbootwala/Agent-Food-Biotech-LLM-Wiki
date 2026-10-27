---
title: "Support vector machine"
type: entity
category: computational-model
aliases: ["SVM", "support vector machines"]
sources: [xiao-2025-ml-omics, wu-2026-food-enzymes, ullah-2026-enzyme-engineering]
model_class: [Machine Learning]
validation: computational only
code_or_weights_available: Not stated
created: 2026-10-22
updated: 2026-10-26
---

# Support vector machine

**Definition:** "a kernel-based supervised learning algorithm" that "exhibits superior performance in
small-sample, high-dimensional classification tasks", with "nonlinear mapping capability through kernel
functions (e.g., the radial basis function)" ([[xiao-2025-ml-omics]] §5.3, p. 12).

## Profile

| Field | Value |
|---|---|
| Architecture | kernel-based maximum-margin classifier or regressor, e.g. with a radial basis function kernel ([[xiao-2025-ml-omics]] §5.3, p. 12); in enzyme work a "traditional algorithm" operating on "manually engineered features, such as amino acid composition or physico-chemical descriptors" ([[wu-2026-food-enzymes]] §2.3.1, p. 5) |
| Task | classification (authentic vs. adulterated, origin, disease state, bacterial type) and regression (nutrient content) ([[xiao-2025-ml-omics]] §2.1, p. 3; §5.1, p. 10; §5.2, p. 12); prediction of psychrophilic enzymes, and identification and characterisation of cellulases and estimation of xylanase activity as part of multi-algorithm tools ([[wu-2026-food-enzymes]] §2.3.1, p. 5; Table 2, p. 5) |
| Inputs | chromatographic fingerprints, NIR spectra, Raman spectra, hyperspectral images, sensor data, metabolomics, gut microbiome profiles and clinical biomarkers ([[xiao-2025-ml-omics]] §2.1, p. 3; §2.2, pp. 4–5; §5.1, p. 10; §5.2, p. 12); amino acid composition descriptors and metagenomic sequence data ([[wu-2026-food-enzymes]] §2.3.1, p. 5; Table 2, p. 5) |
| Outputs | class labels or predicted contents ([[xiao-2025-ml-omics]] §5.1, p. 10); enzyme class or environmental-adaptation labels and predicted activity, optimal temperature and pH ([[wu-2026-food-enzymes]] §2.3.1, p. 5; Table 2, p. 5) |
| Training data | varies by study; not stated in the review beyond the data type ([[xiao-2025-ml-omics]] §5.1, p. 10); not stated, beyond "manually engineered features" and metagenomic data ([[wu-2026-food-enzymes]] §2.3.1, p. 5; Table 2, p. 5) |
| Performance | no figure in the enzyme setting: [[ullah-2026-enzyme-engineering]] names SVMs among the supervised learners "very strong in modeling the correlation between mutational properties and catalytic efficiency, substrate specificity, enantioselectivity, and thermostability" without quantifying any of it (§4.1, pp. 9–10; Fig. 4, p. 8; ingest observation). In food analysis: R² 0.996 (fat) and 0.993 (protein) in pork by NIRS, outperforming PLS ([[xiao-2025-ml-omics]] §5.1, p. 10); 89.86 % accuracy for Fuji apple origin ([[xiao-2025-ml-omics]] §5.2, p. 12); accuracy above 95 % for origin traceability ([[xiao-2025-ml-omics]] Table 3, p. 11); up to 95 % for breast cancer detection with decision trees ([[xiao-2025-ml-omics]] Table 1, p. 6); 80.6 % prediction accuracy for psychrophilic enzymes ([[wu-2026-food-enzymes]] §2.3.1, p. 5) |
| Validation details | computational only as reported; the apple figure is for "the prediction set" ([[xiao-2025-ml-omics]] §5.2, p. 12); other schemes not stated; no validation scheme is given for the 80.6 % figure ([[wu-2026-food-enzymes]] §2.3.1, p. 5) |
| Code or weights | not stated (a general algorithm) ([[xiao-2025-ml-omics]] §5.3, p. 12; [[wu-2026-food-enzymes]] §2.3.1, p. 5) |
| Source wording | "SVM, for example, excels at classification and regression tasks related to food components" ([[xiao-2025-ml-omics]] §5.1, p. 10); "Early approaches relied on traditional algorithms like support vector machines (SVM), random forests, and decision trees" ([[wu-2026-food-enzymes]] §2.3.1, p. 5) |
| Classification rationale | `Machine Learning`: listed among classical ML methods by all three sources ([[xiao-2025-ml-omics]] Table 1, p. 6; §4.2, p. 7; [[wu-2026-food-enzymes]] §2.3.1, p. 5) (unambiguous). `validation: computational only` covers both sources: neither reports wet-lab validation of an SVM prediction (ingest inference) |
| Sources reviewed | [[xiao-2025-ml-omics]], [[wu-2026-food-enzymes]], [[ullah-2026-enzyme-engineering]] |

## Key Details

### In [[xiao-2025-ml-omics]]

- **Authentication and adulteration:** SVM on chromatographic fingerprints of extra virgin olive oil detects
  adulteration with lower-grade oils (§2.1, p. 3); SVM with Raman spectroscopy separates authentic from
  adulterated milk (§5.2, p. 12); SVM trained on integrated genomic and metabolomic data distinguishes
  authentic from adulterated foods (§3, p. 5); origin traceability of honey and of wine-producing areas
  (§5.3, p. 12; Table 3, p. 11) ([[food-authentication]], [[olive-oil]]).
- **Component analysis:** with [[near-infrared-spectroscopy]], SVM regression predicted pork fat and protein
  and "outperforms partial least squares (PLS) models" (§5.1, p. 10).
- **Safety:** SVM classifies foodborne pathogens and spoilage bacteria in milk from sensor data (§5.2,
  p. 12) ([[milk]]).
- **Nutrition:** SVM models on gut microbiome profiles and clinical biomarkers predicted individual
  responses to replacing refined grains with peanuts (§2.2, p. 4); SVM forecasts glucose fluctuations in
  diabetic patients from diet, exercise and glucose data (§6.1, p. 14); SVM on gut microbiome data forecast
  the effect of dietary fibre on constipation (§6.1, p. 14) ([[personalized-nutrition]]).
- **Combined with deep learning:** the Gastrodiae rhizoma grading model pairs SVM with CNNs (text, §4.2,
  p. 8) or with GNNs (Table 1, p. 6) — see [[contradictions#gastrodia-grading-model-description]].
- **Limits:** like other distance- and boundary-based methods, SVM degrades as dimensionality grows and data
  become sparse (§4.2, p. 7); supervised methods depend on "the continuous supply of large-scale and
  high-quality labeled sample sets" (Table 3, p. 11); interpretability "remains constrained" (§7.2, p. 18).

### In [[wu-2026-food-enzymes]] (§2.3.1, p. 5; Table 2, p. 5)

- The review places SVMs among the "traditional algorithms" (with random forests and decision trees) that
  dominated enzyme classification before [[deep-learning]]: they "typically operate on manually engineered
  features, such as amino acid composition or physico-chemical descriptors" (§2.3.1, p. 5).
- Example application: "Huang et al. (Huang et al., 2023a) developed a predictive model for psychrophilic
  enzymes using SVMs with amino acid composition descriptors, achieving a prediction accuracy of 80.6%"
  (§2.3.1, p. 5). No validation scheme or dataset is stated (ingest observation).
- Stated limitation: such models "are effective for handling simple tasks where local sequence features
  exhibit strong correlations with functions" but "inherently struggle to capture long-range dependencies,
  limiting their ability to predict the effects of distal mutations", which is why the field shifted to
  [[deep-learning]] and representation learning (§2.3.1, p. 5).
- Table 2 lists SVM inside two multi-algorithm tools: MCIC, which "identifies and characterizes cellulases
  from metagenomic data by temperature and pH" (decision tree, random forest, support vector machine,
  neural network), and a "Predictive regression model" for [[xylanase]] that "estimates the activity of
  newly discovered xylanases under given conditions" (SVM, k-nearest neighbors and random forest
  regression) (Table 2, p. 5).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Prediction accuracy for psychrophilic enzymes (SVM on amino acid composition descriptors) | 80.6 | % | not stated | in silico | validation scheme and dataset not stated | [[wu-2026-food-enzymes]] §2.3.1, p. 5 |
| R² for fat content (pork, NIRS) | 0.996 | dimensionless | n/a (pork) | in silico | SVM regression vs. PLS | [[xiao-2025-ml-omics]] §5.1, p. 10 |
| R² for protein content (pork, NIRS) | 0.993 | dimensionless | n/a (pork) | in silico | as above | [[xiao-2025-ml-omics]] §5.1, p. 10 |
| Classification accuracy for Fuji apple origin | 89.86 | % | n/a (Fuji apples, three areas in China) | in silico | hyperspectral images; PCA; prediction set | [[xiao-2025-ml-omics]] §5.2, p. 12 |
| Accuracy rate for food origin traceability | exceeds 95 | % | n/a (e.g. wine) | in silico | dataset not stated | [[xiao-2025-ml-omics]] Table 3, p. 11 |
| Accuracy of breast cancer early detection (with decision tree) | up to 95 | % | n/a (human metabolomics samples) | in silico | metabolomics | [[xiao-2025-ml-omics]] Table 1, p. 6 |

## Agreements & Contradictions

Register entries that involve this page:
- [[contradictions#gastrodia-grading-model-description]]: contradiction (within one source); status open

### In [[ullah-2026-enzyme-engineering]] (§4.1, pp. 9–10; Fig. 4, p. 8)

- **Named among the supervised learners** "that have proven to be very strong in modeling the
  correlation between mutational properties and catalytic efficiency, substrate specificity,
  enantioselectivity, and thermostability" (§4.1, pp. 9–10). See [[random-forest]],
  [[gradient-boosting]].
- Fig. 4's panel A groups it with random forests and gradient boosting for "sequence−function
  correlation and property prediction", against deep networks in panel B (p. 8).
- The review gives no performance figure for it in the enzyme setting (ingest observation).

## Relationships

- **is-a** supervised method within [[machine-learning]]
- **contrasts-with** [[random-forest]], [[partial-least-squares]] (outperformed PLS for pork fat and protein),
  [[deep-learning]] (hand-engineered features versus learned representations, [[wu-2026-food-enzymes]]
  §2.3.1, p. 5)
- **used-in-process** [[food-authentication]], [[flavor-prediction]], [[personalized-nutrition]]
- **trained-on** data from [[near-infrared-spectroscopy]], [[metabolomics]], [[gut-microbiota]] profiles

## Sources

- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §2.1, p. 3; §2.2, pp. 4–5; §3, p. 5; §4.2,
  pp. 7–8; §5.1, p. 10; §5.2, p. 12; §5.3, p. 12; §6.1, pp. 14–15; §7.2, p. 18; Table 1, p. 6; Table 3,
  p. 11
- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §2.3.1, p. 5; Table 2, p. 5
- [[ullah-2026-enzyme-engineering]] (`10 AI driven biocatalyst design.pdf`): §4.1, pp. 9–10; Fig. 4, p. 8
