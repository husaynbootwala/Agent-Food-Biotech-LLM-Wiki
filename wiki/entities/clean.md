---
title: "CLEAN"
type: entity
category: computational-model
aliases: ["Contrastive Learning-enabled Enzyme Annotation"]
sources: [shi-2026-ai-enzyme-engineering]
model_class: [Deep Learning]
validation: experimentally validated
code_or_weights_available: Not stated
created: 2026-10-25
updated: 2026-10-25
---

# CLEAN

**Definition:** "The CLEAN (Contrastive Learning-enabled Enzyme Annotation) algorithm … us[es] a
contrastive learning framework to embed enzymes into a functional space where enzymes with the same
Enzyme Commission (EC) numbers are clustered together" ([[shi-2026-ai-enzyme-engineering]] §2.4, p. 4).

## Profile

| Field | Value |
|---|---|
| Architecture | contrastive learning; Table 4 gives the core architecture as "contrastive learning" and §4.4 adds the objective: it "utilizes triplet loss to ensure that enzymes with the same function are closer in the embedding space than those with different functions" ([[shi-2026-ai-enzyme-engineering]] §4.4, p. 9; Table 4, p. 10) |
| Task | functional annotation of enzymes, specifically assignment of Enzyme Commission numbers to uncharacterized sequences, and detection of catalytic promiscuity (§2.4, p. 4; §4.4, p. 9; Table 4, p. 10) |
| Inputs | enzyme sequences; the review does not state the input representation (§2.4, p. 4) |
| Outputs | an embedding in a functional space from which EC numbers are read, plus corrections to mislabeled database entries and secondary activities (§4.4, p. 9) |
| Training data | not stated |
| Performance | "F1 score: 0.865 (>50% identity split); F1 score: 0.67 (even at 10% identity)", with generalization rated "high; effectively annotates understudied enzymes, corrects mislabeled proteins" (Table 5, p. 11). Table 5 reports these under the pair "CLEAN/ECNet" rather than for CLEAN alone (ingest observation) |
| Validation details | Table 5 records "in vitro validation SAM hydrolases. Identified the promiscuous enzyme SsFlA with three distinct functions" (p. 11). No assay, substrate or condition is given (ingest observation) |
| Code or weights | not stated |
| Source wording | "CLEAN has demonstrated superior accuracy in annotating understudied enzymes and identifying promiscuous activities that traditional sequence alignment would miss" (§2.4, p. 4); "This contrastive framework allows CLEAN to correct mislabeled enzymes in databases and identify secondary activities in multifunctional catalysts" (§4.4, p. 9) |
| Classification rationale | `Deep Learning`: the review places it among the deep learning architectures of §4 and describes a learned embedding trained with triplet loss, not a generative model (§4.4, p. 9; Table 4, p. 10). `validation: experimentally validated` follows Table 5's in vitro column (p. 11). `code_or_weights_available: Not stated` because the review mentions no code, weights or server |

## Key Details

### In [[shi-2026-ai-enzyme-engineering]] (§2.4, p. 4; §3.3, pp. 6–7; §4.4, p. 9; §4.5, pp. 9–10; Tables 4–5, pp. 10–11)

- **The problem it answers:** "Traditional methods like BLASTp often fail when sequence identity is low
  or when enzymes exhibit catalytic promiscuity" (§2.4, p. 4); §4.4 restates it as the failure of
  "Traditional BLAST-based methods [that] rely on global similarity" (p. 9).
- **How it works:** enzymes are embedded so that same-function enzymes cluster, with triplet loss as the
  training objective (§4.4, p. 9).
- **What it is used for beyond annotation:** it serves as the functional-verification step of the
  [[grace]] workflow, which "uses [[rfdiffusion]] for backbone generation, [[proteinmpnn]] for sequence
  design, and CLEAN for functional verification, followed by [[molecular-dynamics]] (MD) simulations to
  assess stability" (§4.5, pp. 9–10). The same combination is described in §3.3 (pp. 6–7).
- **Where the review places it:** CLEAN is one of the two tools named in the abstract as bridging
  "sequences with catalytic properties, including kinetic parameters and substrate specificity"
  (Abstract, p. 1), the other being [[alphafold2]].
- Table 5 pairs CLEAN with [[ecnet]] in a single "functional annotation" row and cites reference 33,
  which §2.4 and §4.4 use for CLEAN; the F1 scores are therefore most plausibly CLEAN's rather than
  ECNet's, but the table does not say so (ingest observation).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| F1 score at >50 % sequence identity split | 0.865 | dimensionless | n/a (enzyme sequence benchmark) | in silico | reported for the pair "CLEAN/ECNet" | [[shi-2026-ai-enzyme-engineering]] Table 5, p. 11 |
| F1 score at 10 % sequence identity | 0.67 | dimensionless | n/a (enzyme sequence benchmark) | in silico | reported for the pair "CLEAN/ECNet" | [[shi-2026-ai-enzyme-engineering]] Table 5, p. 11 |
| Distinct functions identified in the promiscuous enzyme SsFlA | three | functions | SsFlA | in vitro | in vitro validation of SAM hydrolases; assay not stated | [[shi-2026-ai-enzyme-engineering]] Table 5, p. 11 |

## Relationships

- **used-in-process** functional annotation and EC-number assignment of uncharacterized enzymes
- **used-by** [[grace]] as its functional-verification step
- **contrasts-with** BLASTp and BLAST-based global-similarity searching, which the review says fail at
  low identity and on promiscuous enzymes
- **contrasts-with** [[ecnet]] (annotation versus sequence-to-fitness mapping; Table 4 files both under
  "function")
- **is-a** [[deep-learning]] model applied to [[protein-language-model]]-era enzyme annotation

## Sources

- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): Abstract, p. 1; §2.4, p. 4;
  §3.3, pp. 6–7; §4.4, p. 9; §4.5, pp. 9–10; Table 4, p. 10; Table 5, p. 11
