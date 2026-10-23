---
title: "Graph convolutional network"
type: entity
category: computational-model
aliases: ["GCN"]
sources: [steuer-2026-bitter-peptides]
model_class: [Deep Learning]
validation: both
code_or_weights_available: Not stated
created: 2026-10-20
updated: 2026-10-23
---

# Graph convolutional network

**Definition:** A neural network architecture that operates on data represented as a graph; for peptides,
"each amino acid residue was treated as a node, and the covalent peptide bonds linking the residues were
represented as edges, thereby capturing the topological relationships essential for GCN processing"
([[steuer-2026-bitter-peptides]] §Methods, p. 5).

## Profile

| Field | Value |
|---|---|
| Architecture | graph neural network: convolution over a graph of nodes and edges rather than over a sequence or grid (§Methods, p. 5) |
| Task | as used here, binary classification of a molecule represented as a graph — bitter vs. non-bitter peptides (§Methods, p. 5) |
| Inputs | a graph per peptide: residues as nodes, peptide bonds as edges (§Methods, p. 5) |
| Outputs | a class label with a confidence score (§Results and discussion, p. 4) |
| Training data | depends on the instance; [[bitterpep-gcn]] was trained on the BTP640 benchmark (§Methods, p. 5) |
| Performance | reported only through its instance here: accuracy 80 %, precision 93 %, F1 0.83 on 31 peptides (§Results and discussion, p. 5) |
| Validation details | both, through [[bitterpep-gcn]]: computational classification followed by human sensory testing (§Results and discussion, pp. 4–5) |
| Code or weights | not stated for the architecture as such |
| Source wording | "BitterPep-GCN, a Graph Convolutional Network (GCN) capable of robust in silico bitter/non-bitter classification" (§Abstract, p. 1) |
| Classification rationale | `Deep Learning`: a discriminative neural architecture; no generative use appears in this source (unambiguous) |

## Key Details

### In [[steuer-2026-bitter-peptides]]

- The paper credits the graph-based representation with interpretability: BitterPep-GCN "decodes subtle
  sequence motifs using a graph-based representation of peptides" and, "due to its interpretable,
  graph-based architecture, it provides insights into sequence-activity relationships" (§Introduction,
  p. 2). It does not compare graph and sequence representations.
- Only one instance appears in this source, [[bitterpep-gcn]]; the architecture is otherwise described
  generically (§Methods, p. 5).
- It sits opposite [[protein-language-model]]s in the same pipeline: the GCN discriminates, the language
  model generates (§Abstract, p. 1) (ingest inference).

## Relationships

- **used-by** [[bitterpep-gcn]]
- **is-a** [[graph-neural-network]] (a GCN is one kind of GNN: background, not from sources)
- **contrasts-with** [[protein-language-model]] (graph-based discrimination vs. sequence-based generation)
- **used-in-process** bitter/non-bitter classification of [[bitter-peptide]] candidates

## Sources

- [[steuer-2026-bitter-peptides]] (`de novo bitter peptides.pdf`): §Abstract, p. 1; §Introduction, p. 2;
  §Results and discussion, pp. 4, 5; §Methods, p. 5
