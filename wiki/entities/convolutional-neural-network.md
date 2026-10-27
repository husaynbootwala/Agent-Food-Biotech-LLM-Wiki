---
title: "Convolutional neural network"
type: entity
category: computational-model
aliases: ["CNN", "CNNs"]
sources: [xiao-2025-ml-omics, wu-2026-food-enzymes, kim-2026-genai-synbio, shi-2026-ai-enzyme-engineering, du-2024-plm4alg, du-2024-synthetic-promoter]
model_class: [Deep Learning]
validation: both
code_or_weights_available: code only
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
| Architecture | "convolutional layers, pooling layers, and fully connected layers", plus a residual variant (ResNet) for spectra. [[du-2024-plm4alg]] gives a complete small instance: Conv1D → MaxPooling1D → Flatten → Dense → a 2-unit output, with filter size, kernel size, stride and first-dense-layer units as the tuned hyperparameters (Fig. 1b, p. 2; §Performance…, p. 6) ([[xiao-2025-ml-omics]] §3, p. 5; §4.2, p. 8). [[wu-2026-food-enzymes]] adds that CNNs use "1D convolution" on raw sequences and "excel at capturing local structural motifs" but not "global, long-range dependencies" (§2.3.2, pp. 5–6). [[kim-2026-genai-synbio]] states no architecture (pp. 5, 7). [[du-2024-synthetic-promoter]] gives a second complete instance, for regression: four Conv1D layers (kernel 5, stride 1, padding 2; channels 100, 200, 200, 10), each with batch normalisation and ReLU, then max-pooling, flattening and a fully connected layer to one value (§Predictor training process, p. 13) |
| Task | image and spectrum classification: food type recognition, external and internal quality, ripening stage, defects, freshness, crop disease ([[xiao-2025-ml-omics]] §3, p. 5; §4.2, p. 8; §5.2, p. 11); sequence classification of enzymes ([[wu-2026-food-enzymes]] §2.3.2, pp. 5–6); activity or fitness prediction supplying the objective for a generative or optimizing framework ([[kim-2026-genai-synbio]] pp. 5, 7). [[du-2024-synthetic-promoter]] adds sequence-to-expression regression: predict the strength of a 50 bp *E. coli* [[promoter]] so that generated candidates can be ranked before synthesis (p. 13) |
| Inputs | RGB food images, spectral data and multisource data; FT-NIR spectra (ResNet) ([[xiao-2025-ml-omics]] §3, p. 5; §4.2, p. 8); protein sequences for [[deepgh]] ([[wu-2026-food-enzymes]] §2.3.2, pp. 5–6); nucleotide sequences with massively parallel reporter assay activity data ([[kim-2026-genai-synbio]] pp. 5, 7). 50 bp DNA sequences in [[du-2024-synthetic-promoter]] (p. 13) |
| Outputs | in [[du-2024-plm4alg]], a two-way allergenic / non-allergenic call (Fig. 1b, p. 2). Elsewhere class labels, predicted internal qualities (sugar content, acidity) and shelf-life estimates ([[xiao-2025-ml-omics]] §3, p. 5; §4.2, p. 8); glycoside hydrolase class with Grad-CAM motif attributions ([[wu-2026-food-enzymes]] §2.3.2, pp. 5–6); predicted activity or transcriptional efficiency scores used to rank or steer designs ([[kim-2026-genai-synbio]] pp. 5, 7). [[du-2024-synthetic-promoter]] outputs a single predicted expression value per sequence, not a class (p. 13) |
| Training data | varies by study. Not stated in [[xiao-2025-ml-omics]] or [[wu-2026-food-enzymes]]; [[kim-2026-genai-synbio]] names "massively parallel reporter assay (MPRA) datasets" for the Castillo-Hair and [[coda]] predictors (pp. 5, 7). [[du-2024-synthetic-promoter]]: 11,000 deduplicated 50 bp *E. coli* promoter sequences with measured expression, split 0.56 : 0.24 : 0.2 (p. 13) |
| Performance | in [[du-2024-plm4alg]], 93.4–95.1% accuracy on allergenicity classification across five embedding widths, the CNN being held constant while the encoder varied (Table 2, p. 5). Elsewhere: avocado maturity "88.8% accuracy" with shelf-life prediction error "just 0.92 days" ([[xiao-2025-ml-omics]] §3, p. 5). No CNN-specific figure is given in [[wu-2026-food-enzymes]] (§2.3.2, pp. 5–6) or [[kim-2026-genai-synbio]] (pp. 5, 7). [[du-2024-synthetic-promoter]] reports none in the paper: its predictor is said to reach "the same Pearson correlation value" as its predecessor without either value being printed, and the comparisons live in the [[gpro]] package wiki, outside `raw/` (p. 13; ingest observation) |
| Validation details | computational only in [[du-2024-plm4alg]] too — ten random 8:2 splits, with 5-fold cross-validation used during hyperparameter selection, though "random data set divisions were not performed during the grid search" (§Performance…, p. 6). Computational only as reported in [[xiao-2025-ml-omics]] (§3, p. 5; §4.2, p. 8; §5.2, p. 11). In [[wu-2026-food-enzymes]] the [[deepgh]] attributions guided mutant design with "significantly enhanced kcat/Km", but no value is given (§2.3.2, pp. 5–6). In [[kim-2026-genai-synbio]] the CNN-steered frameworks were experimentally validated: RBSs "achieved targeted experimental outputs" (p. 5), 5′ UTR fragments "enhanced translation of a gene-editing enzyme in human cells" (p. 5), and [[coda]] enhancers were "experimentally validated to drive transgene expression across multiple human cell lines" (p. 7). [[du-2024-synthetic-promoter]] validates its predictor experimentally and in both directions: the 24 sequences it scored high were all functional *in vivo* and the four it scored low "exhibited low activities similar to random sequences" (p. 7) |
| Code or weights | not stated in any of the six sources; [[du-2024-plm4alg]] gives code at github.com/dzjxzyd/pLM4Alg and the deployed models on Google Drive (§CNN Model Architecture… and §Web Server Development, p. 4), and [[du-2024-synthetic-promoter]] ships its predictor inside [[gpro]] (p. 13) |
| Source wording | from [[du-2024-plm4alg]]: "to the best of our knowledge, deep learning methods such as CNN have not been used in allergenicity prediction until now" and "we introduced a convolutional layer before the dense layers by employing CNN, which allows to extract more patterns from the embeddings" (§Comparison…, p. 6). From [[xiao-2025-ml-omics]]: "CNNs is one of the most popular DL models and has been widely applied in many fields ranging from image recognition to speech translation" ([[xiao-2025-ml-omics]] §4.2, p. 8). "DL architectures, such as convolutional neural networks (CNNs), represent a significant step forward in representation learning by automatically capturing local sequence patterns" ([[wu-2026-food-enzymes]] §2.3.2, p. 5). "a convolutional neural network (CNN)-based activity predictor" ([[kim-2026-genai-synbio]] p. 5). "This model is particularly suitable for short sequences (50, 80, 165 bp) and exhibits excellent performance" ([[du-2024-synthetic-promoter]] §Predictor training process, p. 13) |
| Classification rationale | `Deep Learning`: [[du-2024-plm4alg]] calls it a deep learning method explicitly and contrasts it with "traditional ML methods (e.g., random forest, support vector machine, k-nearest neighboring, Naïve Bayes, etc.)" (§Comparison…, p. 7); [[xiao-2025-ml-omics]] lists CNNs under DL in Table 2 (p. 9), [[wu-2026-food-enzymes]] calls them a "DL architecture" (§2.3.2, p. 5) and [[kim-2026-genai-synbio]] uses them only as predictors steering a separate generator (pp. 5, 7), and [[shi-2026-ai-enzyme-engineering]] has the CNN as a component inside a kinetic predictor, a long-context genome architecture and an edge-deployable sensing framework (§4.1, §4.2, p. 9; §5.4, p. 12), so no source treats the CNN itself as generative (unambiguous). `validation: both` because the CNN-steered designs in [[kim-2026-genai-synbio]] were tested in cells (pp. 5, 7) while the [[xiao-2025-ml-omics]] CNN results are reported as model performance only (ingest inference). `code_or_weights_available: code only` since [[du-2024-plm4alg]] gives "The detailed codes are available at https://github.com/dzjxzyd/pLM4Alg" (§CNN Model Architecture…, p. 4) and [[du-2024-synthetic-promoter]] ships its predictor in [[gpro]] (§Predictor training process, p. 13); the four earlier sources mention none (synthesis of the citations above). [[du-2024-synthetic-promoter]] is `Deep Learning` on the same grounds and adds no new class; it is the page's first regression use rather than classification (ingest observation) |
| Sources reviewed | [[xiao-2025-ml-omics]], [[wu-2026-food-enzymes]], [[kim-2026-genai-synbio]], [[shi-2026-ai-enzyme-engineering]], [[du-2024-plm4alg]], [[du-2024-synthetic-promoter]] |

## Key Details

Six sources use CNNs for five different jobs. Grouped by job rather than by source (§6.3); every
bullet cites the source it comes from.

### On images and spectra

- **Food images:** CNNs on RGB images identify food types by extracting "texture, shape, and color"; they
  assess vegetables, meat and seafood, and with spectral data predict internal qualities such as sugar
  content and acidity ([[xiao-2025-ml-omics]] §4.2, p. 8; Table 2, p. 9).
- **Shelf life:** CNNs classified avocado ripening stages across three storage conditions (88.8 % accuracy,
  0.92-day shelf-life error) (§3, p. 5); FT-NIR spectroscopy with a residual network (ResNet) estimated
  shelf life of edible mushrooms ([[xiao-2025-ml-omics]] §3, p. 5) ([[shelf-life]]).
- **Quality control:** CNNs and ANNs "automate defect identification and freshness assessment" (§5.2,
  p. 11); CNN-based computer vision quantifies lesion expansion for crop disease diagnosis
  ([[xiao-2025-ml-omics]] §5.2, p. 11).
- **Metabolomics:** a combined SVM and CNN model graded Gastrodiae rhizoma by phenolic glycoside markers
  ([[xiao-2025-ml-omics]] §4.2, p. 8) — but Table 1 calls it SVM and GNNs; see
  [[contradictions#gastrodia-grading-model-description]].

This is the only theme on the page whose input is not a biological sequence: [[xiao-2025-ml-omics]] is
the page's one food-analysis source, and the other five all feed the network sequence data (scan of
the six sources' uses; ingest observation).

### As a sequence classifier

- The enzyme classifier [[deepgh]] is "a CNN designed to classify glycoside hydrolases", whose Grad-CAM
  attributions identify catalytically important motifs ([[wu-2026-food-enzymes]] §2.3.2, pp. 5–6; the
  sentence introducing CNNs is on p. 5 and the Grad-CAM continuation on p. 6).
- **In [[du-2024-plm4alg]] it is the classifier head on a frozen pLM embedding**, and the architecture
  is given in full: Conv1D → MaxPooling1D → Flatten → Dense → a 2-unit output layer (Fig. 1b, p. 2).
  Four hyperparameters were tuned — "filter size, kernel size, and stride in the convolutional layer,
  and units in the first dense layer" — of which "units in the first dense layer played a dominate role
  in improving the final model performance" ([[du-2024-plm4alg]] §Performance…, p. 6).
- **Using it at all is presented as novel for that task**: "to the best of our knowledge, deep
  learning methods such as CNN have not been used in allergenicity prediction until now, which
  contributed to the observed improvement in performance" ([[du-2024-plm4alg]] §Comparison…, p. 6).
- **Why a convolution over an embedding vector**: it "allows to extract more patterns from the
  embeddings", against the multilayer perceptron the ESM papers recommend ([[du-2024-plm4alg]]
  §Comparison…, p. 7).

### As the predictor that steers a generator

In this role the CNN is not the designer but the fitness predictor. It scores candidates, and a
[[generative-adversarial-network]] or an optimizer maximizes that score — a different division of
labour from the two themes above, where the network's own output is the answer (synthesis of the
citations in this subsection).

- Three cases in [[kim-2026-genai-synbio]] (pp. 5, 7):
  - "Riley et al. integrated a convolutional neural network (CNN)-based activity predictor with a
    generative adversarial network (GAN)-based generator to design bacterial regulatory RNA sequences,
    including RBSs that achieved targeted experimental outputs" (p. 5).
  - "Castillo-Hair et al. used massively parallel reporter assay (MPRA) datasets with a CNN-based activity
    predictor in a GAN-based iterative framework to produce short fragments (25 or 50 nt) within 5′ UTRs
    that enhanced translation of a gene-editing enzyme in human cells" (p. 5).
  - [[coda]] builds "on CNN-based sequence-to-transcriptional efficiency prediction derived from MPRA
    datasets" before applying evolutionary, probabilistic and gradient-based optimization (p. 7).
- **[[du-2024-synthetic-promoter]] gives the same role in full detail** — the regressor that decided
  which generated promoters were worth building (§Predictor training process, p. 13). Four 1D
  convolutional layers, "the same kernel size of 5, stride of 1, padding size of 2, and the output
  channels are 100, 200, 200, and 10, respectively. After each convolutional layer, a batch
  normalization layer was employed, followed by a rectified linear unit (RELU) nonlinearity. The
  outputs are finally down-sampled using a max-pooling layer, flattened, and then passed through a
  linear fully connected neural network to obtain a single value output" (p. 13). Unlike the classifier
  in [[du-2024-plm4alg]], this one regresses to one number.
- **Training settings:** batch 64, 200 epochs, learning rate 1e-5, checkpoints every 20 epochs, early
  stopping after 50 epochs without an improvement in [[pearson-correlation-coefficient]]; data are
  11,000 deduplicated 50 bp sequences split 0.56 : 0.24 : 0.2 ([[du-2024-synthetic-promoter]] p. 13).
- **Its accuracy is asserted, not reported.** The model "primarily aligns with that of Wang et al.,
  with a slight improvements in model architecture but the same Pearson correlation value on the 50 bp
  *E. coli* benchmark" — and neither value is printed; comparisons against other predictors are
  referred to the [[gpro]] package wiki, which is not in `raw/` ([[du-2024-synthetic-promoter]] p. 13;
  ingest observation).
- **Where it is said to work.** "This model is particularly suitable for short sequences (50, 80, 165
  bp) and exhibits excellent performance" ([[du-2024-synthetic-promoter]] p. 13) — no claim is made at
  1,000 bp.
- **It is the reason that paper's *in vivo* result reads the way it does.** The 24 promoters built were
  those the CNN predicted would be strongly expressed, and the four negative controls were those it
  predicted would be weak; both predictions held ([[du-2024-synthetic-promoter]] p. 7). The 100%
  functional rate therefore belongs to the generator-plus-predictor pipeline, not to the generator
  alone (ingest inference, from the selection procedure described on p. 7).

### As a component inside a larger model

- **Inside a kinetic predictor:** [[dlkcat]] "utilizes a GNN-based architecture to encode
  substrate structures, which are then integrated with protein sequence features via a convolutional
  neural network (CNN) to predict turnover numbers (kcat)" ([[shi-2026-ai-enzyme-engineering]] §4.1,
  p. 9); Table 4 records the architecture as a "CNN/GNN hybrid" (p. 10).
- **At genome scale:** [[evo]] uses "a long-context convolutional architecture to model the interplay
  between DNA, RNA, and proteins" ([[shi-2026-ai-enzyme-engineering]] §4.2, p. 9).

### Capacity, data size and deployment

- **The argument for depth is about where the field is going, not where it is**: "deep learning
  methods generally have higher model complexity than traditional ML modeling methods. As allergy
  research gains increasing attention, it is anticipated that the data set sizes will continuously
  grow in the future. Consequently, deep learning methods are expected to be extensively exploited"
  ([[du-2024-plm4alg]] §Comparison…, p. 6).
- **Model capacity has to be matched to data size**, which the same paper states as the limit on going
  wider: "although a higher output dimension contains more information, it also requires more
  parameters to fit the feature space. Consequently, a sufficiently large data set size is
  necessary" ([[du-2024-plm4alg]] §Performance…, p. 6).
- **Cheap enough to run at the edge**, which is the most unusual claim any source makes for CNNs:
  "real-time control of bioreactors and on-site enzymatic sensing require energy-efficient CNN and LSTM
  frameworks", and CNNs "can be co-optimized using hardware offset binary coding (OBC) techniques, such
  as the COMET framework, which leverages bit-width asymmetry to enable deployment on low-power edge
  devices without sacrificing accuracy" ([[shi-2026-ai-enzyme-engineering]] §5.4, p. 12, on
  [[biofoundry|biofoundries]]). The hardware detail is outside this wiki's topic and is recorded here
  only as the stated motivation (ingest observation).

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
- [[du-2024-synthetic-promoter]] (`15 synthetic promoter e.coli.pdf`): §MDM-generated promoters show high in vivo validation rate, p. 7; §Predictor training process, p. 13
