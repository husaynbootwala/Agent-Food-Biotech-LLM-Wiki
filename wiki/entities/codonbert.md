---
title: "CodonBERT"
type: entity
category: computational-model
aliases: []
sources: [guo-2026-milk-proteins]
model_class: [Deep Learning]
validation: Not stated
code_or_weights_available: Not stated
created: 2026-10-22
updated: 2026-10-23
---

# CodonBERT

**Definition:** A BERT-based model for [[codon-optimization]] that "uses cross-attention between
amino-acid and codon sequences to capture context-dependent codon preference with near-complete
accuracy" ([[guo-2026-milk-proteins]] §6.1, p. 18).

## Profile

| Field | Value |
|---|---|
| Architecture | "a BERT-based model using cross-attention between amino-acid queries and codon sequences"; no depth, width or pre-training detail is given (Table 2, pp. 17-18; §6.1, p. 18) |
| Task | predict context-dependent codon preference for a protein, i.e. codon choice "for stable, high expression" (§6.1, p. 18; Table 2, pp. 17-18) |
| Inputs | an amino-acid sequence as the attention query, attended against codon sequences (Table 2, pp. 17-18) |
| Outputs | predicted codons capturing context-dependent preference (§6.1, p. 18; Table 2, pp. 17-18) |
| Training data | not stated in this source |
| Performance | "near-complete accuracy" (§6.1, p. 18); Table 2: "Achieved near-perfect median codon-prediction accuracy and outperformed BiLSTM-CRF baselines" — no numeric score is given (Table 2, pp. 17-18) |
| Validation details | the only reported result is median codon-prediction accuracy against BiLSTM-CRF baselines; the source neither reports a wet-lab expression outcome nor states that none was performed, so `validation` is `Not stated` (Table 2, pp. 17-18) |
| Code or weights | not stated in this source |
| Source wording | "… CodonBERT uses cross-attention between amino-acid and codon sequences to capture context-dependent codon preference with near-complete accuracy" (§6.1, p. 18); Table 2 method: "CodonBERT, a BERT-based model using cross-attention between amino-acid queries and codon sequences"; outcome: "Achieved near-perfect median codon-prediction accuracy and outperformed BiLSTM-CRF baselines"; challenge: "Capturing context-dependent codon preferences for stable, high expression" (Table 2, pp. 17-18) |
| Classification rationale | `Deep Learning` only, not `GenAI`: every description in this source is predictive — "codon preference", "codon-prediction accuracy" against sequence-labelling baselines (BiLSTM-CRF) — and unlike [[deepcodon]] and [[codontransformer]] the source never calls it generative or speaks of sequence generation. `Not stated` for `validation`: the single reported outcome is a prediction-accuracy benchmark, and the source says nothing either way about experimental validation of this model, so the absence of a reported wet-lab result is not evidence that the work was computational only — the same reading applied to [[codontransformer]] (§6.1, p. 18; Table 2, pp. 17-18) (ingest inference) |

## Key Details

### In [[guo-2026-milk-proteins]] (§6.1, p. 18; Table 2, pp. 17-18)

- The review groups it with cell-type-specific codon models as a model that "target[s] the failure modes
  specific to secreted milk proteins", in contrast to the general-purpose and cross-host models
  (§6.1, p. 18).
- The mechanism the review singles out is the cross-attention link between the amino-acid and codon
  levels, which is what makes codon preference context-dependent rather than a per-codon frequency
  lookup (§6.1, p. 18; Table 2, pp. 17-18).
- The claimed accuracy is reported only in words — "near-complete accuracy" in the text and
  "near-perfect median codon-prediction accuracy" in Table 2 — with no figure, score or test set, so no
  number can be recorded for it (ingest observation).
- The baseline it beats, BiLSTM-CRF, is a sequence-labelling architecture, which fits the predictive
  framing rather than a generative one (Table 2, pp. 17-18).
- The review's general caveat covers it: the Table 2 methods were mostly "developed in broader
  recombinant-protein or biomanufacturing systems rather than in milk-protein-specific workflows", so
  their value "lies in transferable strategies for analogous problems" (§6, p. 16).
- No quantitative values are reported for this model in the source, so this page carries no
  `## Quantitative Data` table.

## Relationships

- **is-a** [[transformer]]-family (BERT-based) model for [[codon-optimization]]
- **contrasts-with** [[deepcodon]] (codon prediction versus constrained sequence generation)
- **contrasts-with** [[codontransformer]] (context-dependent prediction versus host-conditioned
  generation)
- **improves** codon-prediction accuracy over BiLSTM-CRF baselines
- **used-in-process** [[precision-fermentation]]

## Sources

- [[guo-2026-milk-proteins]] (`rational design milk proteins.pdf`): §6, p. 16; §6.1, p. 18;
  Table 2, pp. 17-18
