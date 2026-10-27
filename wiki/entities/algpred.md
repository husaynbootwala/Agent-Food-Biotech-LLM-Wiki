---
title: "AlgPred 2.0"
type: entity
category: computational-model
aliases: ["AlgPred"]
sources: [du-2024-plm4alg]
model_class: [Hybrid]
validation: [computational only]
code_or_weights_available: [web server or API only]
created: 2026-10-27
updated: 2026-10-27
---

# AlgPred 2.0

**Definition:** The allergenicity predictor [[du-2024-plm4alg]] treats as the state of the art it has to beat: a hybrid
combining a k-nearest-neighbours model on traditional embeddings with BLAST searching and MERCI
motif mapping of IgE epitopes (§Comparison with Existing Methods, pp. 6–7; Table 2, p. 5).

## Profile

| Field | Value |
|---|---|
| Architecture | a hybrid: a k-nearest-neighbours model on AAC and PSSM embeddings, plus BLAST-based searching and MERCI motif mapping of IgE epitopes ([[du-2024-plm4alg]] §Comparison…, p. 6) |
| Task | binary allergenicity prediction |
| Inputs | protein sequences; the embeddings named are AAC (amino acid composition) and PSSM |
| Outputs | an allergenic / non-allergenic call |
| Performance | ACC 92.7%, Sn 94.04%, Sp 91.46%, MCC 0.86, AUC 0.97 on its own 20 150-sequence set (Table 2, p. 5) |
| Code or weights | a working web server, per Table 2's "web server working: yes" (p. 5); nothing further is stated |
| Training data | its own data set, whose size [[du-2024-plm4alg]] gives in Table 2 (p. 5); the sequences themselves are not described here |
| Validation details | computational only. [[du-2024-plm4alg]] reports its published metrics as given and re-fits its own models on this data set where it was available online (§Comparison…, p. 6) |
| Source wording | the Table 2 row and, where the body text discusses it, §Comparison with Existing Methods (pp. 6–7) |
| Classification rationale | `Hybrid` on the description [[du-2024-plm4alg]] gives; this wiki has only that one source for the model, so the value rests on a comparator row rather than on the model's own paper (ingest inference) |

## Key Details

### In [[du-2024-plm4alg]]

- **It is the closest comparison in kind**, because the data came from the same place: "for
  AlgPred 2.0, our data set source is the same as that used in its machine learning model development
  regarding the databases" (§Comparison…, p. 6).
- **Its architecture is the point of the comparison.** "The best model in the AlgPred 2.0 papers is a
  hybrid model, integrating a k-nearest neighbors (KNN) model based on traditional embeddings (AAC
  and PSSM), along with two approaches for mapping IgE epitopes for allergen prediction: basic local
  alignment search tool (BLAST)-based searching and motif-emerging and with classes-identification
  (MERCI)" (§Comparison…, p. 6).
- **What the epitope mapping was worth, in its own paper**: "with an additional boost from epitope
  mapping for classification, the performance in ACC increased from 84.1% under the solely AAC-based
  random forest model to 92.8% and achieved the SOTA performance at that time" (§Comparison…, pp. 6–7).
- **And the claim [[du-2024-plm4alg]] makes against it**: "we used a similar data set as that in AlgPred 2.0 and
  achieved better performance in pLM4Alg models without the help of epitope mapping" (pp. 6–7) — a
  learned representation reaching further than a similarity search plus motif rules.
- Table 2 records it with a working web server, a 20 150-sequence data set and a 2021 release
  (Table 2, p. 5).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Accuracy | 92.7 | % | n/a (sequence classifier) | in silico | 20 150-sequence set; no spread reported | [[du-2024-plm4alg]] Table 2, p. 5 |
| Sensitivity | 94.04 | % | n/a | in silico | as above | [[du-2024-plm4alg]] Table 2, p. 5 |
| Specificity | 91.46 | % | n/a | in silico | as above | [[du-2024-plm4alg]] Table 2, p. 5 |
| MCC | 0.86 | dimensionless | n/a | in silico | as above | [[du-2024-plm4alg]] Table 2, p. 5 |
| AUC | 0.97 | dimensionless | n/a | in silico | as above | [[du-2024-plm4alg]] Table 2, p. 5 |
| Accuracy of its AAC-based random forest alone, before epitope mapping | 84.1 | % | n/a | in silico | the gain the hybrid bought: 84.1 to 92.8% | [[du-2024-plm4alg]] §Comparison…, pp. 6–7 |

## Relationships

- **contrasts-with** [[plm4alg]], which reports better figures "without the help of epitope mapping"
- **uses** [[random-forest]], k-nearest neighbours, BLAST and MERCI motif mapping
- **used-in-process** [[allergenicity-assessment]]
- **measured-by** [[matthews-correlation-coefficient]], [[area-under-the-curve]]
- **trained-on** [[allergen-database]]

## Sources

- [[du-2024-plm4alg]] (`14 pLM4alg allergenic proteins.pdf`): Table 2, p. 5; §Comparison with Existing Methods, pp. 6–7
