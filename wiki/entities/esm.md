---
title: "ESM (Evolutionary Scale Modeling)"
type: entity
category: computational-model
aliases: ["ESM", "Evolutionary Scale Modeling", "ESM series", "ESM-3", "ESM3"]
sources: [kim-2026-genai-synbio, shi-2026-ai-enzyme-engineering, ullah-2026-enzyme-engineering, ren-2026-protein-generation, du-2024-plm4alg]
model_class: [Deep Learning, GenAI]
validation: computational only
code_or_weights_available: Not stated
created: 2026-10-22
updated: 2026-10-27
---

# ESM (Evolutionary Scale Modeling)

**Definition:** Meta's series of [[protein-language-model]]s, given as the representative example of
BERT-style masked-language-model pretraining, "with ESM-3 supporting generative modeling through
integrated sequence, structure, and function representations" ([[kim-2026-genai-synbio]] p. 3).

## Profile

| Field | Value |
|---|---|
| Architecture | bidirectional transformer encoders (BERTs) with masked language modeling (MLM) objectives — [[du-2024-plm4alg]] adds the sizes of the ESM-2 family, from 6 layers and 8 million parameters (320 output dimensions) to 48 layers and 15 billion (5120) (Table 1, p. 4); ESM-3 additionally integrates sequence, structure and function representations. No layer counts, parameter counts or other detail are given ([[kim-2026-genai-synbio]] p. 3). [[shi-2026-ai-enzyme-engineering]] agrees on the multimodality — "ESM3 is a multimodal generative language model that reasons over sequence, structure, and function simultaneously" — and adds no architectural detail either (§4.2, p. 9) |
| Task | for the series: recovering masked amino acids, i.e. learning representations of protein sequences; for ESM-3: generative modeling as well ([[kim-2026-genai-synbio]] p. 3). [[shi-2026-ai-enzyme-engineering]] adds two further uses: zero-shot inference of functional perturbations where labelled kinetic data are scarce (§2.2, p. 3) and generation of "bright fluorescent proteins with low sequence identity to known templates" (§4.2, p. 9) |
| Inputs | amino acid sequences (masked during pretraining); for ESM-3, integrated sequence, structure and function representations ([[kim-2026-genai-synbio]] p. 3; [[shi-2026-ai-enzyme-engineering]] §4.2, p. 9) |
| Outputs | recovered amino acids and learned representations; ESM-3 additionally generates ([[kim-2026-genai-synbio]] p. 3) — in [[shi-2026-ai-enzyme-engineering]], generated proteins satisfying "complex functional prompts, such as designing a pocket that activates a specific fluorophore while maintaining global thermostability" (§5.3, p. 11) |
| Training data | **named for the first time by [[du-2024-plm4alg]]**: ESM-2 was pretrained on "a data set (UR50/D 2021_04 …) containing 48 million sequences", about 2% of them shorter than 50 residues, and containing nonstandard amino acids ([BOUZ]) (§Pretrained pLMs…, p. 5). Otherwise not stated beyond the general statement that PLMs are pretrained "on massive unlabeled datasets" ([[kim-2026-genai-synbio]] p. 3); [[shi-2026-ai-enzyme-engineering]] says only that PLMs use "self-supervised learning on massive unlabeled data sets" (§2.2, p. 3). [[ren-2026-protein-generation]] is the one source that quantifies it, for ESM-2: "pretrained with 15 billion parameters on a dataset comprising over 60 million protein sequences from the UniRef50 database" (§Method, p. 4). Compatible with [[ullah-2026-enzyme-engineering]]'s "650M−15B params" for the ESMFold/ESM-2 entry, which gives the family's range where this gives one model's size (Table 2, p. 11; ingest observation) |
| Performance | **[[du-2024-plm4alg]] is the only source that benchmarks ESM models against each other**: used as frozen encoders for an allergenicity classifier, five ESM-2 releases give 93.4 ± 0.3% to 95.1 ± 0.4% accuracy, rising monotonically with output dimension from 320 to 2560 (Table 2, p. 5). No benchmark or metric is reported for any ESM model by [[kim-2026-genai-synbio]] (p. 3); [[shi-2026-ai-enzyme-engineering]] gives only the claim of "simulating 500 million years of evolution" (§4.2, p. 9), which is a scale rather than a performance figure (ingest observation). [[ren-2026-protein-generation]] reports a negative result instead: fine-tuning ESM-2 "does not significantly affect the quality of the generated sequences" (§Discussion, p. 10) |
| Validation details | computational only in [[du-2024-plm4alg]], over ten random 8:2 splits of a 16 058-sequence set (§Performance…, p. 6). Not stated by [[kim-2026-genai-synbio]] (p. 3) or [[shi-2026-ai-enzyme-engineering]] (§4.2, p. 9); neither describes an experiment testing an ESM model. `computational only` follows [[ren-2026-protein-generation]], which uses ESM-2 throughout and validates only in silico — t-SNE of its 480D embeddings and predicted structures, with no protein expressed (§Results, p. 5; §Conclusion, p. 11) |
| Code or weights | not stated in any of the five sources; [[du-2024-plm4alg]] names the six public ESM-2 releases by identifier and parameter count (Table 1, p. 4) but no licence or repository. [[shi-2026-ai-enzyme-engineering]] states the hardware instead: running ESM-3 on a 400-residue protein "typically requires a high-end consumer GPU (e.g., NVIDIA RTX 3090/4090 with 24 GB VRAM)" (§4.6, p. 10) |
| Source wording | "Common pretraining strategies include bidirectional transformer encoders (BERTs) with masked language modeling (MLM) objectives that learn to recover masked amino acids. … Representative examples include Meta’s Evolutionary Scale Modeling (ESM) series, … with ESM-3 supporting generative modeling through integrated sequence, structure, and function representations." (p. 3) |
| Classification rationale | `Deep Learning`: the series is presented as masked-language-model transformer encoders, i.e. learned representation models; `GenAI` is added because [[kim-2026-genai-synbio]] says ESM-3 supports generative modeling (p. 3) and [[shi-2026-ai-enzyme-engineering]] calls ESM3 "a multimodal generative language model" (§4.2, p. 9) (ingest inference) |
| Sources reviewed | [[kim-2026-genai-synbio]], [[shi-2026-ai-enzyme-engineering]], [[ullah-2026-enzyme-engineering]], [[ren-2026-protein-generation]], [[du-2024-plm4alg]] |

## Key Details

### In [[kim-2026-genai-synbio]] (p. 3)

- The series is cited in the source's account of sequence-based de novo protein design, which it says
  "has been transformed by protein language models (PLMs)" (p. 3).
- The function attributed to PLMs generally: through pretraining on massive unlabeled datasets they
  "capture physicochemical, structural, functional, and evolutionary information encoded in amino acid
  sequences" (p. 3).
- ESM is the named example of one of the two pretraining strategies the source distinguishes: BERT-style
  masked language modeling, as against autoregressive PLMs exemplified by [[progen2]] and discrete
  diffusion-based PLMs such as EvoDiff and DPLM (pp. 3–4).
- ESM-3 is singled out as the point at which the series supports generative modeling, by integrating
  sequence, structure and function representations (p. 3; cited to ref. 91, p. 13).
- The series is cited as refs. 89–91, i.e. three papers spanning the line of work, with ESM-3 as ref. 91
  (p. 3; refs. 89–91, p. 13).
- No application of ESM to a synthetic biological system is reported here; the source states that PLM
  "application to synthetic biological systems remains limited" and points to [[transfer-learning]] and
  to platforms such as [[evolvepro]] as the routes by which PLM utility is extended (p. 4).
- (ingest observation) Three related models carrying the ESM name appear elsewhere in the wiki only as
  plain-text mentions — ESMFold (structure prediction), ESM-IF (on [[inverse-folding]]) and ESM-1b (the
  backbone of [[esm-ezy]]). No ingested source discusses the ESM series itself apart from this one, so
  this page claims no alias belonging to those models and they stay plain text.

### In [[shi-2026-ai-enzyme-engineering]] (§2.2, p. 3; §4.2, p. 9; §4.6, p. 10; §5.3, p. 11)

- **The answer to the kinetic "data desert".** Because functional labels are "several orders of
  magnitude smaller than known sequence data", the field "pivoted from strictly supervised learning to
  a 'Pre-training & Knowledge Transfer' paradigm", in which PLMs "such as ESM-3 or ProtTrans capture
  deep evolutionary constraints and physicochemical 'grammars' embedded within sequences", enabling
  zero-shot or few-shot inference (§2.2, p. 3). See [[sequence-function-gap]], [[transfer-learning]].
- **The generative claim, with its headline number:** "ESM3 is a multimodal generative language model
  that reasons over sequence, structure, and function simultaneously, capable of simulating 500 million
  years of evolution to generate bright fluorescent proteins with low sequence identity to known
  templates" (§4.2, p. 9).
- **It is the review's example of multimodal integration**, "a significant milestone by simultaneously
  reasoning over sequence, structure, and function labels", able to satisfy "complex functional prompts,
  such as designing a pocket that activates a specific fluorophore while maintaining global
  thermostability" (§5.3, p. 11).
- **Frontier models integrate three data levels:** "current Frontier models like ESM3 integrate 1D
  (sequence), 2D (residue contacts), and 3D (structure) data into unified frameworks" (§4.6, p. 9).
- **A figure–text mismatch** (ingest observation): Fig. 4 names "ESM-1b, ProtTrans" as its PLM examples
  while the body text discusses ESM3; ESM-1b appears nowhere in the text
  ([[extracted/shi-2026-ai-enzyme-engineering/gaps.md|gaps]] item 2).

### In [[ullah-2026-enzyme-engineering]] (§4.1, pp. 9–10; Table 1, p. 4; Table 2, p. 11)

- **ESM-1v as a zero-shot stability predictor:** "ESM-1v zero-shot PLM scores correlate with stability
  modifications in different protein families", set between supervised regressors trained on melting
  temperature data, which "work well in cases involving single point mutations", and RoseTTAFold
  embeddings for harder structural cases (§4.1, pp. 9–10). See [[zero-shot-prediction]],
  [[melting-temperature]].
- **Table 2 treats the zero-shot family as one tool class** — "Zero-Shot Predictors
  (EVmutation/ESM-1v)" — whose capabilities are "Unsupervised models exploiting evolutionary covariation
  (EVmutation) or pretrained PLM log-likelihoods (ESM-1v); zero-shot ΔΔG and activity predictions; used
  as ZS scores in MLDE pipelines to guide library design" (p. 11). See [[mlde]].
- **ESM-2 appears as the folding model** rather than the embedding model, under the entry
  "ESMFold/ESM-2" (Table 2, p. 11); the wiki records that line on [[esmfold]].
- Table 1 lists ESM-1v first among the key tools of ML-guided engineering (p. 4).

### In [[ren-2026-protein-generation]] (§Method, pp. 2–4; §Results, p. 5; §Discussion, p. 10)

- **ESM-2 is used as a representation model, not a generator.** It is Module 1 of [[proteinrg]]: "we
  utilize ESM-2, a state-of-the-art LLM specifically designed for learning representations of proteins"
  (§Method, p. 4). The latent representation is extracted from a residual block inside a classification
  network fine-tuned on the training data, with the downstream task "to classify protein functions".
  See [[regeneration-learning]].
- **The one quantified description of ESM-2 in the wiki:** "This model has been pretrained with 15
  billion parameters on a dataset comprising over 60 million protein sequences from the UniRef50
  database, making it one of the largest protein language models evaluated to date" (§Method, p. 4).
- **It also supplies the evaluation embedding:** "We initially embed the protein sequences using ESM-2,
  which yields a 480D representation", reduced to two dimensions for [[t-sne]] (§Results, p. 5). It is
  used again to predict the attention maps shown for natural and generated sequences
  (§Lysozyme sequences, p. 5).
- **Fine-tuning it was not worth doing**, a finding the authors report against their own expectation:
  "we observe that fine-tuning ESM-2 does not significantly affect the quality of the generated
  sequences. This could be attributed to the fact that ESM-2 has been pretrained on millions of protein
  sequences, and it is likely that our training dataset might overlap with the pretrained dataset."
  They add that the pretrained representations "might already encapsulate functional information about
  the protein sequences, potentially offering a broader perspective than that provided by GO
  annotations alone" (§Discussion, p. 10). See [[gene-ontology]].
- **A semi-supervised option is noted:** the raw pretrained output can serve as the representation
  without the classification network, "useful in a semi-supervised setting, where the dataset includes
  protein sequences whose annotations are not available" (§Method, p. 4).
- The paper refines the fine-tuning step as an open problem: "there may be a need to refine the method
  of fine-tuning the ESM-2 model during the latent feature extraction stage to further enhance
  performance" (§Conclusion, p. 11).


### In [[du-2024-plm4alg]]

- **This is the wiki's one source that varies ESM model size and reports what it buys.** Five ESM-2
  releases were used as frozen encoders — esm2_t36_3B_UR50D (2560 output dimensions),
  esm2_t33_650M_UR50D (1280), esm2_t30_150M_UR50D (640), esm2_t12_35M_UR50D (480) and
  esm2_t6_8M_UR50D (320) — and accuracy rose monotonically with width, 93.4% to 95.1% (Table 1,
  p. 4; Table 2, p. 5). See [[plm4alg]].
- **The explanation offered is information retention**: "a positive correlation between overall
  performance and output dimension was observed … This can be attributed to the higher output
  dimension and the greater amount of contained information in the larger pretrained pLMs"; the pLM
  "can map the full input space to a lower dimension, while striving to retain as much meaningful
  information as possible" (§Performance…, p. 6).
- **Size has a hard cost.** The sixth release, esm2_t48_15B_UR50D at 5120 dimensions, "was not
  selected because of the excessive computation demands in sequence embeddings" (Table 1 footnote,
  p. 4), and sequences above 900 residues exceeded "80 GB RAM and 40 GB GPU memory" (§Comparison…,
  p. 7).
- **What it was pretrained on, as this source states it**: "a data set (UR50/D 2021_04 …) containing
  48 million sequences", of which "around 2%" are shorter than 50 residues — which the authors use to
  argue the model can handle short peptides (§Pretrained pLMs…, p. 5).
- **Two capabilities follow from the pretraining, not from this paper's additions**: the data set
  "contains nonstandard amino acids ([BOUZ])", so "the resulting ESM-2 pLMs have the ability to
  encode protein sequences with these residues", and "even if a given sequence has absent residues at
  a few positions, ESM-2 pLMs can still encode the sequence because of its inherent capacity from the
  masked language model strategy" (§Pretrained pLMs…, p. 5).
- **How the embedding is reduced**: ESM-2's final hidden state is an *n*×*dim* matrix, and "an average
  pooling operation is conducted to generate a 1*dim feature to represent the original sequences,
  thus allowing sequences with varying lengths to be unified to the same length" (§Pretrained pLMs…,
  p. 5).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| ESM-2 pretraining parameters; sequences | 15 billion; over 60 million | parameters; sequences | n/a (sequence model) | in silico | UniRef50 database | [[ren-2026-protein-generation]] §Method, p. 4 |
| ESM-2 embedding dimension | 480 | dimensions | n/a (sequence model) | in silico | reduced to 2 for t-SNE visualization | [[ren-2026-protein-generation]] §Results, p. 5 |
| GPU memory to run ESM-3 on a 400-residue protein | 24 | GB VRAM | n/a | in silico | NVIDIA RTX 3090/4090 | [[shi-2026-ai-enzyme-engineering]] §4.6, p. 10 |
| Evolution simulated by ESM3 | 500 million | years | n/a | in silico | generation of bright fluorescent proteins | [[shi-2026-ai-enzyme-engineering]] §4.2, p. 9 |

The parameter and sequence counts above describe ESM-2 specifically; [[ullah-2026-enzyme-engineering]]
gives the family range "650M−15B params" for its ESMFold/ESM-2 entry (Table 2, p. 11), which is
consistent but not the same quantity (ingest observation).

## Relationships

- **used-by** [[zero-shot-prediction]] and [[mlde]] pipelines, which use its log-likelihoods as
  variant scores ([[ullah-2026-enzyme-engineering]] Table 2, p. 11)
- **contrasts-with** [[esmfold]], the folding model built on the same family

- **is-a** [[protein-language-model]] series
- **is-a** [[transformer]]-based masked language model (BERT-style encoder)
- **contrasts-with** [[progen2]] (masked-language-model pretraining versus autoregressive generation)
- **used-by** [[de-novo-protein-design]] on its sequence-based side
- **used-by** [[transfer-learning]] approaches that couple PLM-derived embeddings with specialized
  modules
- **is-a** candidate [[biological-foundation-model]] for proteins (large-scale pretraining on unlabeled
  sequence data, p. 3; ingest inference)
- **used-by** [[proteinrg]] as its representation model, and by [[t-sne]] as the embedding it reduces
  ([[ren-2026-protein-generation]] §Method, p. 4; §Results, p. 5)
- **trained-on** [[uniprot]] data: UniRef50 for ESM-2's pretraining
  ([[ren-2026-protein-generation]] §Method, p. 4)

## Sources

- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): p. 3; p. 4; refs. 89–91, p. 13
- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §2.2, p. 3; §4.2, p. 9;
  §4.6, p. 10; §5.3, p. 11; Fig. 4, p. 8
- [[ullah-2026-enzyme-engineering]] (`10 AI driven biocatalyst design.pdf`): §4.1, pp. 9–10; Table 1, p. 4; Table 2, p. 11
- [[ren-2026-protein-generation]] (`11 data scarcity in LLMs.pdf`): §Method, pp. 2–4; §Results, p. 5;
  §Lysozyme sequences, p. 5; §Discussion, p. 10; §Conclusion, p. 11
- [[du-2024-plm4alg]] (`14 pLM4alg allergenic proteins.pdf`): §Pretrained pLMs in Sequence Embeddings, p. 5; §Performance of pLMs-Based Models, p. 6; §Comparison…, p. 7; Tables 1–2, pp. 4–5; Fig. 1b, p. 2
