---
title: "pLM4Alg"
type: entity
category: computational-model
aliases: ["pLM4Alg-2560", "pLM4Alg-1280", "pLM4Alg-640", "pLM4Alg-480", "pLM4Alg-320"]
sources: [du-2024-plm4alg]
model_class: [Deep Learning]
validation: [computational only]
code_or_weights_available: [web server or API only]
created: 2026-10-27
updated: 2026-10-27
---

# pLM4Alg

**Definition:** Five binary classifiers for allergenic proteins and peptides, each pairing an
[[esm]]-2 [[protein-language-model]] embedding with a [[convolutional-neural-network]]; "the
developed pLM4Alg models have achieved state-of-the-art performance with accuracy, Matthews
correlation coefficient, and area under the curve scoring 93.4−95.1%, 0.869−0.902, and 0.981−0.990,
respectively" ([[du-2024-plm4alg]] Abstract, p. 1).

## Profile

| Field | Value |
|---|---|
| Architecture | an ESM-2 pLM produces the last hidden state (*n*×*dim* for an *n*-residue sequence), average-pooled over residues to one 1×*dim* vector; that vector feeds a CNN of Conv1D → MaxPooling1D → Flatten → Dense → a 2-unit output layer (Fig. 1b, p. 2; §Pretrained pLMs…, p. 5). The five models differ only in *dim*: 2560, 1280, 640, 480 and 320 |
| Task | binary classification of a protein or peptide sequence as allergenic or non-allergenic (Abstract, p. 1) |
| Inputs | one protein or peptide sequence, up to 900 residues. Unusually for this task it accepts "residue-missed sequences and sequences containing nonstandard amino acid residues", which follows from ESM-2's masked-language-model training (Abstract, p. 1; §Pretrained pLMs…, p. 5) |
| Outputs | a two-way call, drawn in Fig. 1b as `Yes` / `No` |
| Training data | 16 058 sequences, balanced: 8029 allergenic from five allergen databases and 8029 non-allergenic sampled from 557 590 UniProt sequences to match the allergens' length distribution; 8:2 train/test, training set 6423 + 6423 (Fig. 1a, p. 2). **CD-HIT redundancy filtering was deliberately not applied** (§, p. 5) |
| Performance | ACC 93.4 ± 0.3% (320) to 95.1 ± 0.4% (2560); MCC 0.869 ± 0.006 to 0.902 ± 0.008; AUC 0.981 ± 0.001 to 0.990 ± 0.001, each a mean ± SD over ten random data-set divisions (Table 2, p. 5) |
| Validation details | computational only. Ten random 8:2 splits for the final evaluation; 5-fold cross-validation during hyperparameter selection, though "due to limited computation resources, random data set divisions were not performed during the grid search" (§Performance…, p. 6). No laboratory validation of any prediction (ingest observation) |
| Code or weights | a web server at `https://f6wxpfd3sh.us-east-1.awsapprunner.com`, deployed on AWS App Runner with Flask 2.2.2 and Docker 24.0.5 (§Web Server Development, p. 4). No repository, licence or weight release is named, so `web server or API only` |
| Source wording | "pLM4Alg is the first model capable of handling prediction tasks involving residue-missed sequences and sequences containing nonstandard amino acid residues"; "pLM4Alg is expected to become the leading machine learning-based prediction model for allergenic peptides and proteins" (Abstract, p. 1) |
| Classification rationale | `Deep Learning`: a CNN head on pretrained transformer embeddings, with no generative component — the pLM is used as an encoder, not to generate sequences (unambiguous). `computational only`: every reported number is a classification metric (ingest inference) |

## Key Details

### In [[du-2024-plm4alg]]

- **Model size maps monotonically onto accuracy** across all five releases, which is the paper's
  cleanest result: "a positive correlation between overall performance and output dimension was
  observed", explained as "a higher output dimension means that the encoder preserved more
  information after the encoding process" (§Performance…, p. 6). See [[esm]].
- **The sixth and largest ESM-2 model was left out.** esm2_t48_15B_UR50D (5120 dimensions) is in
  Table 1 but "was not selected because of the excessive computation demands in sequence embeddings"
  (Table 1 footnote, p. 4) — so the monotonic trend is reported over the five sizes that were
  affordable, not over the whole family (ingest observation).
- **The comparison with other predictors is made twice, and the second time is the one that counts.**
  Table 2's grid puts pLM4Alg above every comparator, but "considering the different data sets used
  in the listed models, it would be unfair to simply state that one performs better than others"; so
  the authors re-fitted their models on three competitors' data sets, reaching 91.2–92.8% ACC against
  [[allertop]]'s 88.7% and [[allergenfp]]'s 87.9%, and 96.8–97.7% AUC against [[allerstat]]'s 87.8%
  (§Comparison…, p. 6). Those re-fits are in SI Document S3, which is not in `raw/`.
- **Against [[algpred]] the claim is about what was not needed**: AlgPred 2.0 reaches 92.8% by adding
  BLAST searching and MERCI motif mapping to a k-NN model, and "we used a similar data set as that in
  AlgPred 2.0 and achieved better performance in pLM4Alg models without the help of epitope mapping"
  (§Comparison…, pp. 6–7).
- **Its stated limit is length, and it is a hardware limit.** Above 900 residues "the computational
  requirements for embeddings become enormous, surpassing the capabilities of our test setup with
  80 GB RAM and 40 GB GPU memory", so "pLM4Alg is not recommended for prediction tasks which involve
  the long sequence (>900 residues) proteins" (§Comparison…, p. 7).
- **Redundancy filtering was rejected on evidence, not overlooked**: CD-HIT at 0.4 and 0.9 was tried
  and "the model performance was undermined by the decreased data set size, rather than improved by
  the less redundant data set" (p. 5). The preliminary runs are in SI Document S2, not in `raw/`, so
  whether train–test similarity inflates the headline accuracy cannot be checked here (ingest
  observation).

## Variants

| Variant | Embedding model | Output dimension | ACC (%) | MCC | AUC | Source |
|---|---|---|---|---|---|---|
| pLM4Alg-2560 | esm2_t36_3B_UR50D | 2560 | 95.1 ± 0.4 | 0.902 ± 0.008 | 0.990 ± 0.001 | [[du-2024-plm4alg]] Table 2, p. 5 |
| pLM4Alg-1280 | esm2_t33_650M_UR50D | 1280 | 94.7 ± 0.4 | 0.894 ± 0.009 | 0.988 ± 0.001 | [[du-2024-plm4alg]] Table 2, p. 5 |
| pLM4Alg-640 | esm2_t30_150M_UR50D | 640 | 94.4 ± 0.4 | 0.888 ± 0.008 | 0.986 ± 0.002 | [[du-2024-plm4alg]] Table 2, p. 5 |
| pLM4Alg-480 | esm2_t12_35M_UR50D | 480 | 94.0 ± 0.4 | 0.881 ± 0.008 | 0.985 ± 0.002 | [[du-2024-plm4alg]] Table 2, p. 5 |
| pLM4Alg-320 | esm2_t6_8M_UR50D | 320 | 93.4 ± 0.3 | 0.869 ± 0.006 | 0.981 ± 0.001 | [[du-2024-plm4alg]] Table 2, p. 5 |

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Accuracy, best model (2560) | 95.1 ± 0.4 | % | n/a (sequence classifier) | in silico | 16 058-sequence balanced set; mean ± SD over 10 random 8:2 splits | [[du-2024-plm4alg]] Table 2, p. 5 |
| Accuracy, smallest model (320) | 93.4 ± 0.3 | % | n/a | in silico | as above | [[du-2024-plm4alg]] Table 2, p. 5 |
| MCC range across the five models | 0.869–0.902 | dimensionless | n/a | in silico | as above | [[du-2024-plm4alg]] Table 2, p. 5 |
| AUC range across the five models | 0.981–0.990 | dimensionless | n/a | in silico | as above | [[du-2024-plm4alg]] Table 2, p. 5 |
| Accuracy re-fitted on the AllerTOPv2 and AllergenFP data sets | 91.2–92.8 | % | n/a | in silico | competitors' own data; hyperparameters chosen on the authors' data | [[du-2024-plm4alg]] §Comparison…, p. 6 |
| AUC re-fitted on the AllerStat data set | 96.8–97.7 | % | n/a | in silico | against 87.8% for AllerStat itself | [[du-2024-plm4alg]] §Comparison…, p. 6 |
| Maximum input length | 900 | residues | n/a | in silico | above this, embedding exceeded 80 GB RAM and 40 GB GPU memory | [[du-2024-plm4alg]] §Comparison…, p. 7 |

## Relationships

- **uses** [[esm]], [[protein-language-model]], [[convolutional-neural-network]]
- **trained-on** [[allergen-database]], [[uniprot]]
- **measured-by** [[matthews-correlation-coefficient]], [[area-under-the-curve]]
- **used-in-process** [[allergenicity-assessment]]
- **contrasts-with** [[algpred]], [[allertop]], [[allergenfp]], [[allerstat]]
- **extends** the authors' earlier pLM-plus-CNN architecture for peptide bioactivity

## Sources

- [[du-2024-plm4alg]] (`14 pLM4alg allergenic proteins.pdf`): Abstract, p. 1; §Data Set Construction, pp. 3–4; §Model Evaluation, p. 4;
  §Web Server Development, p. 4; §Pretrained pLMs in Sequence Embeddings, p. 5; §Performance of
  pLMs-Based Models, p. 6; §Comparison with Existing Methods, pp. 6–7; Tables 1–2, pp. 4–5;
  Figs. 1–2, pp. 2–3
