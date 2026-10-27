---
title: "Convolutional neural network"
type: entity
category: computational-model
aliases: ["CNN", "CNNs"]
sources: [xiao-2025-ml-omics, wu-2026-food-enzymes, kim-2026-genai-synbio, shi-2026-ai-enzyme-engineering, du-2024-plm4alg]
model_class: [Deep Learning]
validation: both
code_or_weights_available: Not stated
created: 2026-10-22
updated: 2026-10-27
---

# Convolutional neural network

**Definition:** A [[deep-learning|deep learning]] model that "excel[s] at processing grid-like data, such as spectral images
and chromatograms, by utilizing convolutional layers that effectively capture local features"
([[xiao-2025-ml-omics]] §4.2, p. 8).

## Profile

| Field | Value |
|---|---|
| Architecture | "convolutional layers, pooling layers, and fully connected layers", plus a residual variant (ResNet) for spectra. [[du-2024-plm4alg]] gives a complete small instance: Conv1D → MaxPooling1D → Flatten → Dense → a 2-unit output, with filter size, kernel size, stride and first-dense-layer units as the tuned hyperparameters (Fig. 1b, p. 2; §Performance…, p. 6) ([[xiao-2025-ml-omics]] §3, p. 5; §4.2, p. 8). [[wu-2026-food-enzymes]] adds that CNNs use "1D convolution" on raw sequences and "excel at capturing local structural motifs" but not "global, long-range dependencies" (§2.3.2, pp. 5–6). [[kim-2026-genai-synbio]] states no architecture (pp. 5, 7) |
| Task | image and spectrum classification: food type recognition, external and internal quality, ripening stage, defects, freshness, crop disease ([[xiao-2025-ml-omics]] §3, p. 5; §4.2, p. 8; §5.2, p. 11); sequence classification of enzymes ([[wu-2026-food-enzymes]] §2.3.2, pp. 5–6); activity or fitness prediction supplying the objective for a generative or optimizing framework ([[kim-2026-genai-synbio]] pp. 5, 7) |
| Inputs | RGB food images, spectral data and multisource data; FT-NIR spectra (ResNet) ([[xiao-2025-ml-omics]] §3, p. 5; §4.2, p. 8); protein sequences for [[deepgh]] ([[wu-2026-food-enzymes]] §2.3.2, pp. 5–6); nucleotide sequences with massively parallel reporter assay activity data ([[kim-2026-genai-synbio]] pp. 5, 7) |
| Outputs | in [[du-2024-plm4alg]], a two-way allergenic / non-allergenic call (Fig. 1b, p. 2). Elsewhere class labels, predicted internal qualities (sugar content, acidity) and shelf-life estimates ([[xiao-2025-ml-omics]] §3, p. 5; §4.2, p. 8); glycoside hydrolase class with Grad-CAM motif attributions ([[wu-2026-food-enzymes]] §2.3.2, pp. 5–6); predicted activity or transcriptional efficiency scores used to rank or steer designs ([[kim-2026-genai-synbio]] pp. 5, 7) |
| Training data | varies by study. Not stated in [[xiao-2025-ml-omics]] or [[wu-2026-food-enzymes]]; [[kim-2026-genai-synbio]] names "massively parallel reporter assay (MPRA) datasets" for the Castillo-Hair and [[coda]] predictors (pp. 5, 7) |
| Performance | in [[du-2024-plm4alg]], 93.4–95.1% accuracy on allergenicity classification across five embedding widths, the CNN being held constant while the encoder varied (Table 2, p. 5). Elsewhere: avocado maturity "88.8% accuracy" with shelf-life prediction error "just 0.92 days" ([[xiao-2025-ml-omics]] §3, p. 5). No CNN-specific figure is given in [[wu-2026-food-enzymes]] (§2.3.2, pp. 5–6) or [[kim-2026-genai-synbio]] (pp. 5, 7) |
| Validation details | computational only in [[du-2024-plm4alg]] too — ten random 8:2 splits, with 5-fold cross-validation used during hyperparameter selection, though "random data set divisions were not performed during the grid search" (§Performance…, p. 6). Computational only as reported in [[xiao-2025-ml-omics]] (§3, p. 5; §4.2, p. 8; §5.2, p. 11). In [[wu-2026-food-enzymes]] the [[deepgh]] attributions guided mutant design with "significantly enhanced kcat/Km", but no value is given (§2.3.2, pp. 5–6). In [[kim-2026-genai-synbio]] the CNN-steered frameworks were experimentally validated: RBSs "achieved targeted experimental outputs" (p. 5), 5′ UTR fragments "enhanced translation of a gene-editing enzyme in human cells" (p. 5), and [[coda]] enhancers were "experimentally validated to drive transgene expression across multiple human cell lines" (p. 7) |
| Code or weights | not stated in any of the five sources; [[du-2024-plm4alg]] releases its CNN only behind a web server (§Web Server Development, p. 4) |
| Source wording | from [[du-2024-plm4alg]]: "to the best of our knowledge, deep learning methods such as CNN have not been used in allergenicity prediction until now" and "we introduced a convolutional layer before the dense layers by employing CNN, which allows to extract more patterns from the embeddings" (§Comparison…, p. 7). From [[xiao-2025-ml-omics]]: "CNNs is one of the most popular DL models and has been widely applied in many fields ranging from image recognition to speech translation" ([[xiao-2025-ml-omics]] §4.2, p. 8). "DL architectures, such as convolutional neural networks (CNNs), represent a significant step forward in representation learning by automatically capturing local sequence patterns" ([[wu-2026-food-enzymes]] §2.3.2, p. 5). "a convolutional neural network (CNN)-based activity predictor" ([[kim-2026-genai-synbio]] p. 5) |
| Classification rationale | `Deep Learning`: [[du-2024-plm4alg]] calls it a deep learning method explicitly and contrasts it with "traditional ML methods (e.g., random forest, support vector machine, k-nearest neighboring, Naïve Bayes, etc.)" (§Comparison…, p. 7); [[xiao-2025-ml-omics]] lists CNNs under DL in Table 2 (p. 9), [[wu-2026-food-enzymes]] calls them a "DL architecture" (§2.3.2, p. 5) and [[kim-2026-genai-synbio]] uses them only as predictors steering a separate generator (pp. 5, 7), and [[shi-2026-ai-enzyme-engineering]] has the CNN as a component inside a kinetic predictor, a long-context genome architecture and an edge-deployable sensing framework (§4.1, §4.2, p. 9; §5.4, p. 12), so no source treats the CNN itself as generative (unambiguous). `validation: both` because the CNN-steered designs in [[kim-2026-genai-synbio]] were tested in cells (pp. 5, 7) while the [[xiao-2025-ml-omics]] CNN results are reported as model performance only (ingest inference). `code_or_weights_available: Not stated` because no source mentions code, weights or a server (synthesis of the citations above) |
| Sources reviewed | [[xiao-2025-ml-omics]], [[wu-2026-food-enzymes]], [[kim-2026-genai-synbio]], [[shi-2026-ai-enzyme-engineering]], [[du-2024-plm4alg]] |

## Key Details

### In [[xiao-2025-ml-omics]]

- **Food images:** CNNs on RGB images identify food types by extracting "texture, shape, and color"; they
  assess vegetables, meat and seafood, and with spectral data predict internal qualities such as sugar
  content and acidity (§4.2, p. 8; Table 2, p. 9).
- **Shelf life:** CNNs classified avocado ripening stages across three storage conditions (88.8 % accuracy,
  0.92-day shelf-life error) (§3, p. 5); FT-NIR spectroscopy with a residual network (ResNet) estimated
  shelf life of edible mushrooms (§3, p. 5) ([[shelf-life]]).
- **Quality control:** CNNs and ANNs "automate defect identification and freshness assessment" (§5.2,
  p. 11); CNN-based computer vision quantifies lesion expansion for crop disease diagnosis (§5.2, p. 11).
- **Metabolomics:** a combined SVM and CNN model graded Gastrodiae rhizoma by phenolic glycoside markers
  (§4.2, p. 8) — but Table 1 calls it SVM and GNNs; see [[contradictions#gastrodia-grading-model-description]].

### In [[wu-2026-food-enzymes]]

- The enzyme classifier [[deepgh]] is "a CNN designed to classify glycoside hydrolases", whose Grad-CAM
  attributions identify catalytically important motifs ([[wu-2026-food-enzymes]] §2.3.2, pp. 5–6; the
  sentence introducing CNNs is on p. 5 and the Grad-CAM continuation on p. 6).


### In [[kim-2026-genai-synbio]] (pp. 5, 7)

- A third source, in which CNNs appear in one specific role: the *fitness predictor* that steers a
  generative model, not the generator itself.
  - "Riley et al. integrated a convolutional neural network (CNN)-based activity predictor with a
    generative adversarial network (GAN)-based generator to design bacterial regulatory RNA sequences,
    including RBSs that achieved targeted experimental outputs" (p. 5).
  - "Castillo-Hair et al. used massively parallel reporter assay (MPRA) datasets with a CNN-based activity
    predictor in a GAN-based iterative framework to produce short fragments (25 or 50 nt) within 5′ UTRs
    that enhanced translation of a gene-editing enzyme in human cells" (p. 5).
  - [[coda]] builds "on CNN-based sequence-to-transcriptional efficiency prediction derived from MPRA
    datasets" before applying evolutionary, probabilistic and gradient-based optimization (p. 7).
- This is a different division of labour from the earlier sources, where CNNs are used directly as
  predictors of a property; here they supply the objective that a [[generative-adversarial-network]] or an
  optimizer maximizes (synthesis of the citations above).

### In [[shi-2026-ai-enzyme-engineering]] (§4.1, p. 9; §4.2, p. 9; §5.4, p. 12)

- **As a component of a kinetic predictor:** [[dlkcat]] "utilizes a GNN-based architecture to encode
  substrate structures, which are then integrated with protein sequence features via a convolutional
  neural network (CNN) to predict turnover numbers (kcat)" (§4.1, p. 9); Table 4 records the
  architecture as a "CNN/GNN hybrid" (p. 10).
- **At genome scale:** [[evo]] uses "a long-context convolutional architecture to model the interplay
  between DNA, RNA, and proteins" (§4.2, p. 9).
- **As the edge-deployable architecture for [[biofoundry|biofoundries]].** This is the review's most
  unusual claim for CNNs: "real-time control of bioreactors and on-site enzymatic sensing require
  energy-efficient CNN and LSTM frameworks", and CNNs "can be co-optimized using hardware offset binary
  coding (OBC) techniques, such as the COMET framework, which leverages bit-width asymmetry to enable
  deployment on low-power edge devices without sacrificing accuracy" (§5.4, p. 12). The hardware detail
  is outside this wiki's topic and is recorded here only as the stated motivation (ingest observation).


### In [[du-2024-plm4alg]]

- **It is the classifier head on a frozen pLM embedding**, and the architecture is given in full:
  Conv1D → MaxPooling1D → Flatten → Dense → a 2-unit output layer (Fig. 1b, p. 2). Four
  hyperparameters were tuned — "filter size, kernel size, and stride in the convolutional layer, and
  units in the first dense layer" — of which "units in the first dense layer played a dominate role
  in improving the final model performance" (§Performance…, p. 6).
- **Using it at all is presented as novel for this task**: "to the best of our knowledge, deep
  learning methods such as CNN have not been used in allergenicity prediction until now, which
  contributed to the observed improvement in performance" (§Comparison…, p. 7).
- **Why a convolution over an embedding vector**: it "allows to extract more patterns from the
  embeddings", against the multilayer perceptron the ESM papers recommend (§Comparison…, p. 7).
- **The argument for depth is about where the field is going, not where it is**: "deep learning
  methods generally have higher model complexity than traditional ML modeling methods. As allergy
  research gains increasing attention, it is anticipated that the data set sizes will continuously
  grow in the future. Consequently, deep learning methods are expected to be extensively exploited"
  (§Comparison…, p. 7).
- **Model capacity has to be matched to data size**, which the paper states as the limit on going
  wider: "although a higher output dimension contains more information, it also requires more
  parameters to fit the feature space. Consequently, a sufficiently large data set size is
  necessary" (§Performance…, p. 6).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Accuracy of maturity assessment (avocado) | 88.8 | % | n/a (avocado) | in silico | three storage conditions | [[xiao-2025-ml-omics]] §3, p. 5 |
| Shelf-life prediction error (avocado) | 0.92 | days | n/a (avocado) | in silico | as above | [[xiao-2025-ml-omics]] §3, p. 5 |

## Agreements & Contradictions

Register entries that involve this page:
- [[contradictions#gastrodia-grading-model-description]]: contradiction (within one source); status open

## Relationships

- **is-a** [[artificial-neural-network]] architecture (deep learning)
- **used-by** [[deepgh]]
- **used-in-process** [[shelf-life]] prediction, food quality inspection
- **contrasts-with** [[recurrent-neural-network]] (local spatial features vs. temporal dependencies)

## Sources

- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §3, p. 5; §4.2, p. 8; §5.2, p. 11; Table 2, p. 9
- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §2.3.2, pp. 5–6
- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): pp. 5, 7
- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §4.1, p. 9; §4.2, p. 9;
  §5.4, p. 12; Table 4, p. 10
- [[du-2024-plm4alg]] (`14 pLM4alg allergenic proteins.pdf`): §CNN Model Architecture and Prediction Model Development, p. 3; §Performance of pLMs-Based Models, p. 6; §Comparison…, p. 7; Fig. 1b, p. 2
