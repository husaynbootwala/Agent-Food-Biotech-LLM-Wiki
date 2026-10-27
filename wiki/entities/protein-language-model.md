---
title: "Protein language model"
type: entity
category: computational-model
aliases: ["PLM", "PLMs"]
sources: [wu-2026-food-enzymes, steuer-2026-bitter-peptides, kim-2026-genai-synbio, shi-2026-ai-enzyme-engineering, ren-2026-protein-generation, du-2024-plm4alg]
model_class: [Deep Learning, GenAI]
validation: both
code_or_weights_available: code and weights
created: 2026-10-16
updated: 2026-10-27
---

# Protein language model

**Definition:** A class of transformer-based models that learn implicit evolutionary constraints and
physicochemical patterns from large sequence databases by self-supervised learning, without manual labelling
([[wu-2026-food-enzymes]] §2.3.2, pp. 5–6).

## Profile

| Field | Value |
|---|---|
| Architecture | [[transformer]], built on multi-head self-attention, which [[wu-2026-food-enzymes]] calls "the core of this architecture" (§2.3.2, p. 6). [[kim-2026-genai-synbio]] distinguishes three pretraining architectures: bidirectional transformer encoders with masked language modelling, autoregressive GPT-style decoders, and discrete diffusion-based PLMs (pp. 3–4). [[steuer-2026-bitter-peptides]] describes [[zymctrl]]'s "internal transformer architecture, specifically its attention mechanism" (§Results and discussion, p. 2) |
| Task | represent sequences as embeddings for downstream classification, regression and discovery, and supply generation and inverse folding in later sections; [[shi-2026-ai-enzyme-engineering]] and [[ren-2026-protein-generation]] both frame the class as the remedy for [[data-scarcity]] — pre-training on unlabelled sequence then transferring, so that models "infer functional perturbations via zero-shot" prediction (shi §2.2, p. 3) or fine-tune on "a smaller set of labeled data" (ren §Introduction, p. 2) ([[wu-2026-food-enzymes]] §2.3.2, p. 6; §3.3.3, p. 11); conditional generation of short taste-active peptides ([[steuer-2026-bitter-peptides]] §Methods, p. 5); sequence-based de novo protein design, zero-shot scoring and in silico directed evolution ([[kim-2026-genai-synbio]] pp. 3–4) |
| Inputs | raw amino acid sequences, without manual labelling ([[wu-2026-food-enzymes]] §2.3.2, p. 6); "massive unlabeled datasets", and for [[esm]]-3 integrated sequence, structure and function representations ([[kim-2026-genai-synbio]] pp. 3–4); a dataset label as the generation condition ([[steuer-2026-bitter-peptides]] §Methods, p. 5) |
| Outputs | high-dimensional embedding vectors encoding latent structural and functional information ([[wu-2026-food-enzymes]] §2.3.2, p. 6). [[du-2024-plm4alg]] states the shape: an *n*×*dim* last hidden state, average-pooled to one 1×*dim* vector, "thus allowing sequences with varying lengths to be unified to the same length" (§Pretrained pLMs…, p. 5); generated amino acid sequences — "coherent, functional sequences" from autoregressive PLMs ([[kim-2026-genai-synbio]] p. 4) and 161 unique peptides from [[zymctrl]] ([[steuer-2026-bitter-peptides]] §Results and discussion, p. 2) |
| Training data | "large-scale databases such as UniRef50" ([[wu-2026-food-enzymes]] §2.3.2, p. 6); "massive unlabeled datasets", not named ([[kim-2026-genai-synbio]] p. 3); BRENDA enzyme sequences for pre-training, then a curated bitter-peptide dataset for fine-tuning ([[steuer-2026-bitter-peptides]] §Results and discussion, p. 2) |
| Performance | reported through applications, not for the class. [[du-2024-plm4alg]] gives the clearest size-performance reading in the wiki: five ESM-2 encoders of increasing width give 93.4–95.1% accuracy on allergenicity classification, monotonically (Table 2, p. 5). [[wu-2026-food-enzymes]]: the ACE model reached 91% accuracy and an F1-score of 93% on acidophilic proteins (§2.3.2, p. 6). [[steuer-2026-bitter-peptides]]: the classifier-plus-sensory pipeline reached 80 % accuracy (§Results and discussion, pp. 2, 5). [[kim-2026-genai-synbio]] gives no number for any PLM (pp. 3–4) |
| Validation details | both. [[du-2024-plm4alg]] is computational only — ten random 8:2 splits, no laboratory test of any prediction (§Performance…, p. 6). [[wu-2026-food-enzymes]]: classifier metrics are computational, while [[maltogenic-amylase]] V296F/K418I ([[pro-prime]]) and [[esm-ezy]]-discovered asparaginases were tested experimentally (Table 1, p. 2; Table 2, p. 5). [[steuer-2026-bitter-peptides]]: generated peptides were synthesized and assessed by an expert human sensory panel (§Results and discussion, p. 2). [[kim-2026-genai-synbio]]: [[progen2]] fine-tuned on CRISPR operons generated Cas9-like effectors that "functioned effectively in human cells" (p. 8), while it also states that PLM "application to synthetic biological systems remains limited" (p. 4) |
| Code or weights | not stated in any of the six sources; [[du-2024-plm4alg]] releases its own pLM-based models as a web server only (§Web Server Development, p. 4) |
| Source wording | "the field has increasingly adopted PLMs based on transformer architecture … PLMs capture implicit evolutionary constraints and physicochemical patterns through self-supervised learning on large-scale databases such as UniRef50" ([[wu-2026-food-enzymes]] §2.3.2, p. 6). "Through pretraining on massive unlabeled datasets, PLMs capture physicochemical, structural, functional, and evolutionary information encoded in amino acid sequences" ([[kim-2026-genai-synbio]] p. 3). "ZymCTRL enables the generation of peptides that follow a learned probability distribution that reflects the desired properties present in a given dataset" ([[steuer-2026-bitter-peptides]] §Results and discussion, p. 2) |
| Classification rationale | `Deep Learning` for the representation-learning role that dominates [[wu-2026-food-enzymes]] §2.3 (pp. 5–6), and `GenAI` because [[wu-2026-food-enzymes]] counts PLMs among the generative tools of de novo design (§1, p. 2; Fig. 1, p. 3), [[steuer-2026-bitter-peptides]] uses one to sample de novo sequences (§Methods, p. 5) and [[kim-2026-genai-synbio]] devotes its PLM section to generation (pp. 3–4) (ingest inference). `validation: both` because sensory, expression and human-cell results exist alongside purely computational classifier metrics (ingest inference). `code_or_weights_available: code and weights` since [[du-2024-plm4alg]] gives both — "The detailed scripts and the deployed models for web server development are provided and available at https://github.com/dzjxzyd/pLM4Alg" and a Google Drive folder (§Web Server Development, p. 4); the five earlier sources mention none (synthesis of the citations above) |
| Sources reviewed | [[wu-2026-food-enzymes]], [[steuer-2026-bitter-peptides]], [[kim-2026-genai-synbio]], [[shi-2026-ai-enzyme-engineering]], [[ren-2026-protein-generation]], [[du-2024-plm4alg]] |

## Key Details

### In [[wu-2026-food-enzymes]] (§2.3.2, pp. 5–6)

- The stated advantage over earlier models: multi-head attention identifies co-evolutionary signals between
  residues that are close in 3D but distant in the primary sequence, which CNNs cannot capture
  (§2.3.2, p. 6).
- The review places PLMs at the end of a progression — manual feature engineering, then CNNs for local
  motifs, then transformers for global context (§2.3.1–§2.3.2, pp. 5–6; Fig. 3, p. 5).
- Named instances in the review: ESM-1b (via [[esm-ezy]]), Pro-PRIME (via [[pro-prime]]), ESM-IF for inverse
  folding, the ACE model combining PLM embeddings with logistic regression, and SignalP 6.0 for signal
  peptide design (§2.3.2, p. 6; §3.3.3, p. 11; §4.1, p. 12).
- In Fig. 1 the caption names PLMs, with diffusion models, as the generative tools enabling custom backbone
  generation and motif embedding (Fig. 1, p. 3).

### In [[steuer-2026-bitter-peptides]] (§Results and discussion, p. 2; §Methods, p. 5)

- A second, independent source for the class, and the first that uses a PLM **generatively** in this wiki (scan of the earlier sources; ingest
  observation):
  [[zymctrl]], a conditional language model, generates sequences conditioned on a label rather than
  embedding them for a downstream predictor (§Methods, p. 5).
- It confirms the review's emphasis on attention: ZymCTRL's "internal transformer architecture,
  specifically its attention mechanism, is highly effective at capturing sequence motifs, which are often
  responsible for high potency" (§Results and discussion, p. 2). [[wu-2026-food-enzymes]] makes the same
  architectural claim for representation learning (§2.3.2, p. 6 there), so the two sources agree on the
  mechanism while applying it to different ends (synthesis of the citations above).
- It extends the class beyond proteins and catalysis: the generated dataset "primarily includes peptides
  of up to nine amino acids, with a pronounced enrichment of tripeptides", and the target property is
  sensory — bitter taste (§Results and discussion, p. 4).
- It shows the pre-training corpus need not match the task: a model pre-trained on BRENDA enzymes was
  fine-tuned on bitter peptides by [[transfer-learning]], with the enzyme prior argued to favour stable,
  naturally occurring sequences (§Results and discussion, p. 2).
- Performance here is reported for the pipeline, not the language model alone: the generated peptides fall
  inside the known bitter chemical space, and the classifier-plus-sensory pipeline reached 80 % accuracy
  (§Results and discussion, pp. 2, 5; Fig. 2A, p. 3; Fig. 3, p. 5).


### In [[kim-2026-genai-synbio]] (pp. 3–4)

- A third source, and the most detailed of the five on how PLMs are pre-trained
  (ingest observation): "Through pretraining on massive
  unlabeled datasets, PLMs capture physicochemical, structural, functional, and evolutionary information
  encoded in amino acid sequences" (p. 3).
- It separates the two pretraining strategies explicitly — bidirectional encoders with masked language
  modelling ("Representative examples include Meta's Evolutionary Scale Modeling (ESM) series, with ESM-3
  supporting generative modeling through integrated sequence, structure, and function representations")
  and autoregressive models, "such as those based on generative pre-trained transformer (GPT)
  architectures", which "sequentially predict amino acids to produce coherent, functional sequences,
  exemplified by the ProGen family" (pp. 3–4). See [[esm]], [[progen2]],
  [[generative-pre-trained-transformer]].
- A third route is added: "Discrete diffusion-based PLMs such as EvoDiff and DPLM extend generative
  capabilities beyond autoregressive approaches" (p. 4). Both are named only here and have no page.
- On how PLMs are adapted, it lists the same mechanism this wiki already records plus several targets:
  "transfer learning approaches that couple PLM-derived embeddings with specialized modules, perturb
  targeted representations, or fine-tune models for specific biological contexts, including
  post-translational modifications, fusion oncoproteins, DNA-binding proteins, antimicrobial peptides, and
  therapeutic peptide binders" (p. 4). See [[transfer-learning]].
- It supplies the only validated case of a fine-tuned PLM in this wiki (scan of the source pages;
  ingest observation): [[progen2]] fine-tuned on
  CRISPR operons generated Cas9-like effectors that "functioned effectively in human cells", of which
  the article singles out [[opencrispr-1]] (p. 8).
- Its caveat is one the earlier sources do not make: "Although their application to synthetic biological
  systems remains limited, PLMs are becoming increasingly important for biologically grounded and
  functionally integrated protein design" (p. 4).

### In [[shi-2026-ai-enzyme-engineering]] (§2.2, p. 3; §2.6, p. 4; §3.5.3, p. 9; §4.2, p. 9; Table 3, p. 8)

- **PLMs are this review's answer to the data bottleneck.** Because experimentally validated functional
  labels are "several orders of magnitude smaller than known sequence data", the field has "pivoted from
  strictly supervised learning to a 'Pre-training & Knowledge Transfer' paradigm": self-supervised
  learning on unlabelled data lets PLMs "capture deep evolutionary constraints and physicochemical
  'grammars' embedded within sequences", so that models "infer functional perturbations via zero-shot
  prediction or substrate-specific transfer learning with minimal labeled input" (§2.2, p. 3). See
  [[sequence-function-gap]], [[transfer-learning]].
- **The food-biotechnology argument is explicit:** multimodal integration "significantly enhances the
  model's generalizability across 'non-model' enzymes prevalent in agricultural and food biotechnology,
  allowing for robust catalytic inference from sparse and heterogeneous experimental data sets"
  (§2.2, p. 3).
- **Paired with structural GNNs as a "dual-view":** their integration captures "both the evolutionary
  'grammar' of sequences and the geometric 'syntax' of active sites" (§2.6, p. 4). See
  [[graph-neural-network]].
- **Named instances:** ESM3 and Evo as milestones, [[evolvepro]] for in-silico directed evolution
  (§4.2, p. 9). See [[esm]], [[evo]].
- **In the review's synthesis of trends,** PLM-derived "semantic features" are one of the three strands —
  with structural dynamics and evolutionary history — that multimodal integration combines (§3.5.3,
  p. 9).
- **Its stated limitation, in Table 3** (p. 8): the "PLM/Rosetta" methodology is "limited by training
  set bias" — the same evolutionary-bias problem the review raises in §1 (ingest observation).

### In [[ren-2026-protein-generation]] (§Introduction, p. 2; §Method, p. 4; §Discussion, p. 10)

- **The argument for using one is stated as the answer to [[data-scarcity]]:** "This approach involves
  pretraining on a vast corpus of unlabeled data followed by fine-tuning on a smaller set of labeled
  data, effectively addressing the challenge of data scarcity" (§Introduction, p. 2). See
  [[transfer-learning]].
- **Three are named as the lineage:** [[alphafold2]], which "uses deep learning and attention
  mechanisms to predict protein structures with high accuracy"; ProtBert, which "trained on large
  protein sequence databases to perform various prediction tasks, such as the prediction of protein
  functions"; and [[esm|ESM]], which "leverages transformer architectures to capture evolutionary
  patterns in protein sequences" (§Introduction, p. 2).
- **The limitation it sets out to avoid** is keyword conditioning: an earlier LLM generated sequences
  "based on specific keywords for various protein families", but "the reliance on keywords presents a
  challenge, as they are not always available or complete in the UniProtKB database. Additionally,
  retraining a pretrained model to accommodate different protein descriptions can be prohibitively
  expensive" (§Introduction, p. 2). See [[uniprot]], [[gene-ontology]].
- **This paper uses a PLM as a representation, not a generator** — a distinct role from the other
  sources in this wiki: ESM-2's embedding is the intermediate object that [[regeneration-learning]]
  generates first, and the sequence is produced from it by a separate adversarial module
  (§Method, p. 4; ingest observation).
- **The ablation is the evidence that the representation matters:** "the model's performance improves
  with a representation from the protein LLM", and conditioning on labels instead gives "a faster
  convergence rate but reduced quality" (§Discussion, p. 10; Fig. 7, p. 10).
- **Fine-tuning the PLM proved unnecessary**, which the authors read as the pretrained representations
  already carrying the functional information, "potentially offering a broader perspective than that
  provided by GO annotations alone" (§Discussion, p. 10).


### In [[du-2024-plm4alg]]

- **The claim this paper makes for them is first-use on a task**: "recently, pretrained protein
  language models (pLMs) have successfully predicted protein structure and function. However, to our
  best knowledge, they have not been used for predicting allergenic proteins/peptides" (Abstract,
  p. 1).
- **Why they beat hand-designed descriptors here, in the paper's terms.** Global descriptors lose
  order: "a tripeptide 'ALL' encoded by AAC would be indistinguishable from the tripeptide 'LLA'",
  and in one cited study "pure machine learning models only achieved 84% accuracy with AAC as the
  descriptor". Local descriptors face the opposite problem, "challenges in unifying the feature
  dimension of the embeddings". A pLM solves both at once, because it "could capture more feature
  information at both the residue-wise and the contextual levels" and still returns a fixed-width
  vector (§Pretrained pLMs…, p. 5).
- **The distinguishing test the paper offers**: similar sequences such as "'ALL' and 'LLA', 'AAL' and
  'ALLA', 'ALLERGY' and 'ALLERGG'" are encoded distinctly, "avoiding highly similar or identical
  feature matrixes/vectors" (§Pretrained pLMs…, p. 5).
- **A pLM embedding is a global descriptor too, but a learned one**: "the representation of a
  sequence generated by ESM-2 pLM can be considered a global descriptor of the sequence"
  (§Pretrained pLMs…, p. 5).
- **The head on top was chosen against the pLM papers' own recommendation**: "in the original pLM
  papers, a multilayer perceptron (MLP) was suggested and used in downstream tasks. In this study, we
  introduced a convolutional layer before the dense layers by employing CNN, which allows to extract
  more patterns from the embeddings" (§Comparison…, p. 6). See [[convolutional-neural-network]].
- Three families are named — ProtTrans, [[esm]] and UniRep — of which only ESM-2 is used
  (§INTRODUCTION, p. 2).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Accuracy of the ACE model (PLM + logistic regression) | 91 | % | n/a (computational) | in silico | classification of acidophilic proteins | [[wu-2026-food-enzymes]] §2.3.2, p. 6 |
| F1-score of the ACE model | 93 | % | n/a (computational) | in silico | classification of acidophilic proteins | [[wu-2026-food-enzymes]] §2.3.2, p. 6 |

## Relationships

- **trained-on** large sequence databases (UniRef50)
- **used-by** [[esm-ezy]], [[pro-prime]], [[zymctrl]], [[proteinrg]] (as a representation rather than
  a generator, [[ren-2026-protein-generation]] §Method, p. 4)
- **uses** [[transfer-learning]] to reach small, task-specific datasets
- **extends** classical machine learning — contrasts-with [[deepgh]] (CNN, local motifs only)
- **part-of** [[de-novo-protein-design]] and [[inverse-folding]] pipelines

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §1, p. 2; §2.3.1–§2.3.2, pp. 5–6;
  §3.3.3, p. 11; §4.1, p. 12; Table 1, p. 2; Table 2, p. 5; Fig. 1, p. 3; Fig. 3, p. 5
- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §2.2, p. 3; §2.6, p. 4;
  §3.5.3, p. 9; §4.2, p. 9; Table 3, p. 8; Table 4, p. 10
- [[steuer-2026-bitter-peptides]] (`de novo bitter peptides.pdf`): §Results and discussion, pp. 2, 4, 5;
  §Methods, p. 5; Figs. 2–3, pp. 3, 5
- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): pp. 3–4
- [[ren-2026-protein-generation]] (`11 data scarcity in LLMs.pdf`): §Introduction, p. 2;
  §Method, p. 4; §Discussion, p. 10; Fig. 7, p. 10
- [[du-2024-plm4alg]] (`14 pLM4alg allergenic proteins.pdf`): Abstract, p. 1; §INTRODUCTION, p. 2; §Pretrained pLMs in Sequence Embeddings, p. 5; §Comparison…, p. 7
