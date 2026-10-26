---
title: "Graph neural network"
type: entity
category: computational-model
aliases: ["GNN", "GNNs", "graph neural network", "graph neural networks"]
sources: [xiao-2025-ml-omics, wu-2026-food-enzymes, shi-2026-ai-enzyme-engineering]
model_class: [Deep Learning]
validation: both
code_or_weights_available: Not stated
created: 2026-10-22
updated: 2026-10-26
---

# Graph neural network

**Definition:** A [[deep-learning|deep learning]] approach that can "directly operate on biological networks (e.g.,
protein−protein interactions, metabolic pathways), thereby leveraging topological inductive biases for
improved feature aggregation and generalization" ([[xiao-2025-ml-omics]] §4.2, p. 8).

## Profile

| Field | Value |
|---|---|
| Architecture | neural networks operating on graphs of nodes and edges, described only as "graph-based approaches" that "directly operate on biological networks" ([[xiao-2025-ml-omics]] §4.2, p. 8); a "Deep multi-task graph neural network" in [[caclens]] ([[wu-2026-food-enzymes]] Table 1, p. 2). [[shi-2026-ai-enzyme-engineering]] gives the protein-specific justification: "Proteins are inherently topological graphs, where amino acids represent nodes and their spatial or chemical interactions represent edges. GNNs are uniquely suited for this data modality as they maintain permutation invariance, ensuring that the model's output remains consistent regardless of how the atoms are indexed" (§4.1, p. 9) |
| Task | mapping cross-omics interactions, integrating multiomics data, identifying tumour subtypes and grading foods from metabolomics (with SVM, per Table 1) ([[xiao-2025-ml-omics]] §1, p. 1; §4.2, p. 8; Table 1, p. 6); mining a zearalenone-degrading enzyme ([[wu-2026-food-enzymes]] Table 1, p. 2); in [[shi-2026-ai-enzyme-engineering]], modelling the active-site microenvironment, encoding substrates for kcat prediction, designing sequences on fixed backbones, and predicting substrate specificity (§4.1, p. 9; §3.2.1, p. 6) |
| Inputs | biological networks (protein–protein interactions, metabolic pathways), WGS/WES data and metabolomics ([[xiao-2025-ml-omics]] §4.2, p. 8; Table 1, p. 6). [[wu-2026-food-enzymes]] states no input type for [[caclens]] (Table 1, p. 2). In [[shi-2026-ai-enzyme-engineering]]: protein residues as graph nodes, molecular graphs and fingerprints, and substrate structures (§4.1, p. 9; §3.2.1, p. 6) |
| Outputs | class labels, subtypes or predictions on network-structured data ([[xiao-2025-ml-omics]] §4.2, p. 8; Table 1, p. 6); the mined enzyme candidate ZD7 ([[wu-2026-food-enzymes]] Table 1, p. 2); turnover numbers, molecular properties, designed sequences and specificity predictions ([[shi-2026-ai-enzyme-engineering]] §4.1, p. 9) |
| Training data | not stated in any of the three sources |
| Performance | not reported as a number in [[xiao-2025-ml-omics]] (§1, p. 1; §4.2, p. 8; Table 1, p. 6) or for the GNN itself in [[wu-2026-food-enzymes]] (Table 1, p. 2). [[shi-2026-ai-enzyme-engineering]] reports results for GNN-based tools rather than for the architecture: [[proteinmpnn]] 52.4% sequence recovery (Table 5, p. 11) and a GNN-based topological optimization of industrial [[xylanase]]s giving "a 20 °C increase in thermal optima and a 42-fold improvement in catalytic efficiency" (§3.5.1, p. 8) |
| Validation details | computational only as reported in [[xiao-2025-ml-omics]] (§4.2, p. 8; Table 1, p. 6). The [[caclens]] case in [[wu-2026-food-enzymes]] was followed by experimental testing of the mined enzyme ZD7 (Table 1, p. 2) |
| Code or weights | not stated in any of the three sources |
| Source wording | "graph neural networks for mapping cross-omics interactions" ([[xiao-2025-ml-omics]] §1, p. 1); "graph-based approaches—such as Graph Neural Networks (GNNs)—can directly operate on biological networks" (§4.2, p. 8). "Deep multi-task graph neural network" ([[wu-2026-food-enzymes]] Table 1, p. 2) |
| Classification rationale | `Deep Learning`: [[xiao-2025-ml-omics]] lists GNNs under DL (Table 1, p. 6) and [[wu-2026-food-enzymes]] calls [[caclens]] a "Deep multi-task graph neural network" (Table 1, p. 2) (unambiguous). `validation: both` because the GNN-mined enzyme in [[wu-2026-food-enzymes]] was tested experimentally (Table 1, p. 2) while [[xiao-2025-ml-omics]] reports model results only (ingest inference) |
| Sources reviewed | [[xiao-2025-ml-omics]], [[wu-2026-food-enzymes]], [[shi-2026-ai-enzyme-engineering]] |

## Key Details

### In [[xiao-2025-ml-omics]]

- Named in the introduction as a method "for mapping cross-omics interactions" (§1, p. 1).
- One of the advanced integration strategies, with multiview learning, that "allow DL models to harness the
  complementary strengths of diverse data types" (§4.2, p. 8) ([[multiomics-integration]]).
- Table 1: DNNs and GNNs on WGS/WES data "identify the unmarked tumor subtypes"; a "combined model of SVM and
  GNNs" graded Gastrodiae rhizoma — which the text calls SVM and CNNs
  ([[contradictions#gastrodia-grading-model-description]]) (p. 6).
- Drawn in Fig. 3 beside RF and SVM as one of the models integrating multi-omics data into a personalised
  intervention plan (p. 14).

### In [[wu-2026-food-enzymes]]

- [[caclens]] is a "Deep multi-task graph neural network" that mined the zearalenone-degrading enzyme ZD7
  ([[wu-2026-food-enzymes]] Table 1, p. 2).

## Agreements & Contradictions

Register entries that involve this page:
- [[contradictions#gastrodia-grading-model-description]]: contradiction (within one source); status open

### In [[shi-2026-ai-enzyme-engineering]] (§2.3, p. 4; §3.2.1, p. 6; §3.5.1, p. 8; §4.1, p. 9)

- **The architectural argument for proteins.** Residues are nodes and their interactions are edges, and
  the property that matters is permutation invariance — the output "remains consistent regardless of how
  the atoms are indexed" (§4.1, p. 9).
- **Four named uses** (§4.1, p. 9): FP-GNN "simultaneously learns from molecular graphs and fingerprints
  to enhance the accuracy of molecular property prediction"; [[dlkcat]] "utilizes a GNN-based
  architecture to encode substrate structures, which are then integrated with protein sequence features
  via a convolutional neural network (CNN) to predict turnover numbers (kcat)"; cross-attention GNNs
  predict enzyme specificity by modelling "the interaction between the enzyme's 3D pocket and the
  substrate's chemical groups"; and [[proteinmpnn]] uses message passing for sequence design (§3.2.1,
  p. 6).
- **A measured industrial gain:** "GNN-based topological optimization of industrial xylanases achieved a
  20 °C increase in thermal optima and a 42-fold improvement in catalytic efficiency for eco-friendly
  biobleaching processes" (§3.5.1, p. 8). See [[xylanase]].
- **Paired with PLMs as the field's "dual-view":** their integration gives "a 'dual-view' of enzyme
  biology-capturing both the evolutionary 'grammar' of sequences and the geometric 'syntax' of active
  sites" (§2.6, p. 4). See [[protein-language-model]].

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Thermal optimum increase; catalytic efficiency gain, GNN-optimised xylanase | 20; 42-fold | °C; -fold | industrial xylanase; strain not stated | in vitro | topological optimization for biobleaching; buffer and substrate not stated | [[shi-2026-ai-enzyme-engineering]] §3.5.1, p. 8 |

## Relationships

- **is-a** [[artificial-neural-network]] architecture (deep learning)
- **used-by** [[dlkcat]], [[proteinmpnn]] ([[shi-2026-ai-enzyme-engineering]] §4.1, p. 9; §3.2.1, p. 6)
- **improves** [[xylanase]] thermal optimum and catalytic efficiency
  ([[shi-2026-ai-enzyme-engineering]] §3.5.1, p. 8)
- **used-by** [[caclens]]
- **contrasts-with** [[graph-convolutional-network]], the specific GNN type used by [[bitterpep-gcn]]
  (a GCN is one kind of GNN: background, not from sources)
- **used-in-process** [[multiomics-integration]], [[personalized-nutrition]]

## Sources

- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §1, p. 1; §4.2, p. 8; Table 1, p. 6; Fig. 3, p. 14
- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): Table 1, p. 2
- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §2.3, p. 4; §2.4, p. 4;
  §3.2.1, p. 6; §3.5.1, p. 8; §4.1, p. 9; Table 5, p. 11
