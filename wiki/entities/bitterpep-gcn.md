---
title: "BitterPep-GCN"
type: entity
category: computational-model
aliases: []
sources: [steuer-2026-bitter-peptides]
model_class: [Deep Learning]
validation: both
code_or_weights_available: code only
created: 2026-10-20
updated: 2026-10-26
---

# BitterPep-GCN

**Definition:** A graph convolutional network for the binary classification of peptides as bitter or
non-bitter, which "decodes subtle sequence motifs using a graph-based representation of peptides"
([[steuer-2026-bitter-peptides]] §Introduction, p. 2).

## Profile

| Field | Value |
|---|---|
| Architecture | [[graph-convolutional-network]]: each amino acid residue is a node, each covalent peptide bond an edge, "thereby capturing the topological relationships essential for GCN processing" (§Methods, p. 5) |
| Task | binary classification of peptides as bitter or non-bitter, and ranking by bitterness probability for candidate selection (§Results and discussion, p. 2; §Methods, p. 5) |
| Inputs | peptide sequences converted into a graph data structure (§Methods, p. 5) |
| Outputs | a bitter/non-bitter class, with a confidence score used to pick "high-confidence candidates" (§Abstract, p. 1; §Results and discussion, p. 4) |
| Training data | the BTP640 benchmark dataset, in the original published study; default hyperparameters were retained here (§Methods, p. 5) |
| Performance | on the 31 peptides tested here, all external to its training set: accuracy 80 %, precision 93 %, F1-score 0.83; confusion matrix 15 / 5 / 1 / 10 (§Results and discussion, p. 5; Fig. 3, p. 5) |
| Validation details | both: computational classification of 480 tripeptides and 161 generated peptides, then human sensory validation of 31 of them by [[sensory-panel]] and [[duo-trio-test]] (§Results and discussion, pp. 2–5) |
| Code or weights | the paper states that "the curated dataset, models, and generated peptide sequences" and the KNIME workflow are publicly available at https://github.com/DiPizio-Lab/bitter-peptide-design (§Methods, p. 5), and that "computational models" are deposited there (§Data availability, p. 6). The frontmatter value is `code only`, the defensible reading: the paper does not say whether trained weights are included, and the repository was not checked, so "models" cannot be taken to assert published weights (ingest inference) |
| Source wording | "a bitter peptide taste predictor, BitterPep-GCN, that decodes subtle sequence motifs using a graph-based representation of peptides" (§Introduction, p. 2); "a Graph Convolutional Network specifically optimized for the binary classification of bitter and non-bitter peptides" (§Methods, p. 5) |
| Classification rationale | `Deep Learning`, not `GenAI`: the model classifies, it does not generate — generation is [[zymctrl]]'s role in the same pipeline (§Abstract, p. 1) (ingest inference) |

## Key Details

### In [[steuer-2026-bitter-peptides]]

- The model is not introduced here; it was developed by the same group earlier ("we have developed a
  bitter peptide taste predictor, BitterPep-GCN", §Introduction, p. 2) and is applied here
  (§Results and discussion, pp. 2, 4). The paper's own claim is that "this work provides experimental sensory
  validation of a series of designed peptides" (§Results and discussion, p. 5).
- Its stated advantage is interpretability: "due to its interpretable, graph-based architecture, it
  provides insights into sequence-activity relationships" (§Introduction, p. 2).
- It was the filter for both libraries: 480 tripeptides were split into 191 predicted bitter and 289
  predicted non-bitter, and the 161 de novo peptides into 89 and 72 (§Results and discussion, pp. 2, 4).
- It predicted bitterness for peptides it had never seen: the caption of Fig. 3 states that both tested
  sets "are external to the training set of the BitterPep-GCN model" (Fig. 3, p. 5).
- Its errors were asymmetric: one false positive against five false negatives, so it under-called
  bitterness on this set — a recall of 15/20 = 75 %, which the paper does not report
  (Fig. 3, p. 5; ingest observation).
- The predicted class for five peptides (RPL, RAPF, RQPF, KLP, KI) differs between the body text and
  Table 2, so the model's own output for them cannot be read unambiguously from the article (p. 4).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Predictive accuracy | 80 | % | n/a (human sensory panel) | human sensory | 31 externally tested peptides | [[steuer-2026-bitter-peptides]] §Results and discussion, p. 5 |
| Precision | 93 | % | n/a (human sensory panel) | human sensory | 31 externally tested peptides | [[steuer-2026-bitter-peptides]] §Results and discussion, p. 5 |
| F1-score | 0.83 | dimensionless | n/a (human sensory panel) | human sensory | 31 externally tested peptides | [[steuer-2026-bitter-peptides]] §Results and discussion, p. 5 |
| True bitter, predicted bitter | 15 | peptides | n/a (human sensory panel) | human sensory | confusion matrix cell | [[steuer-2026-bitter-peptides]] Fig. 3, p. 5; image |
| True bitter, predicted non-bitter | 5 | peptides | n/a (human sensory panel) | human sensory | confusion matrix cell | [[steuer-2026-bitter-peptides]] Fig. 3, p. 5; image |
| True non-bitter, predicted bitter | 1 | peptides | n/a (human sensory panel) | human sensory | confusion matrix cell | [[steuer-2026-bitter-peptides]] Fig. 3, p. 5; image |
| True non-bitter, predicted non-bitter | 10 | peptides | n/a (human sensory panel) | human sensory | confusion matrix cell | [[steuer-2026-bitter-peptides]] Fig. 3, p. 5; image |
| Tripeptides classified | 480 | peptides | n/a (computational) | in silico | decomposition library | [[steuer-2026-bitter-peptides]] §Results and discussion, p. 2 |
| Generated peptides classified | 161 | peptides | n/a (computational) | in silico | ZymCTRL library after filtering | [[steuer-2026-bitter-peptides]] §Results and discussion, pp. 2, 4 |

> [!contradiction] Which peptides the model called bitter
> The body text lists RPL, RAPF, RQPF, KLP and KI among "candidate non-bitter" peptides, while Table 2
> records the BitterPep-GCN prediction for all five as "bitter"
> ([[steuer-2026-bitter-peptides]] §Results and discussion, p. 4; Table 2, p. 4).
> See [[contradictions#selection-lists-versus-table-2-predictions]].

## Agreements & Contradictions

Register entries that involve this page:
- [[contradictions#selection-lists-versus-table-2-predictions]]: contradiction (within one source); status open
- [[contradictions#non-bitter-count-versus-stated-criterion]]: contradiction (within one source); status open
- [[contradictions#bitter-peptide-classifier-accuracy]]: tension; status open

## Relationships

- **is-a** [[graph-convolutional-network]]
- **trained-on** the BTP640 benchmark dataset
- **used-in-process** the design pipeline together with [[zymctrl]]
- **validated-by** [[sensory-panel]] and [[duo-trio-test]]
- **measured-by** [[taste-recognition-threshold]]
- **introduced-in** earlier work by the same group, applied in [[steuer-2026-bitter-peptides]]

## Sources

- [[steuer-2026-bitter-peptides]] (`de novo bitter peptides.pdf`): §Abstract, p. 1; §Introduction, p. 2; §Results and
  discussion, pp. 2, 4, 5; §Methods, p. 5; §Data availability, p. 6; Table 2, p. 4; Fig. 3, p. 5
