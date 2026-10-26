---
title: "GRACE"
type: entity
category: computational-model
aliases: ["Generative Redesign in Artificial Computational Enzymology"]
sources: [shi-2026-ai-enzyme-engineering]
model_class: [Hybrid, GenAI]
validation: computational only
code_or_weights_available: Not stated
created: 2026-10-25
updated: 2026-10-25
---

# GRACE

**Definition:** An automated enzyme-design pipeline: "The GRACE (Generative Redesign in Artificial
Computational Enzymology) workflow exemplifies this integration: it uses [[rfdiffusion|RFdiffusion]] for
backbone generation, [[proteinmpnn|ProteinMPNN]] for sequence design, and [[clean|CLEAN]] for functional
verification, followed by molecular dynamics (MD) simulations to assess stability"
([[shi-2026-ai-enzyme-engineering]] §4.5, pp. 9–10).

## Profile

| Field | Value |
|---|---|
| Architecture | a pipeline rather than a single model, chaining four components: [[rfdiffusion]] (diffusion probabilistic backbone generation), [[proteinmpnn]] (message-passing GNN sequence design), [[clean]] (contrastive-learning functional verification) and [[molecular-dynamics]] simulation for stability (§4.5, pp. 9–10) |
| Task | de novo enzyme design with in-silico functional checking: "to rapidly iterate through de novo designs and validate their functional classification in silico" (§3.3, pp. 6–7) |
| Inputs | not stated; implicitly the functional constraints RFdiffusion is conditioned on, since that is the pipeline's first stage (ingest inference) |
| Outputs | designed backbones with sequences, carrying a predicted functional classification and an MD-based stability assessment (§3.3, pp. 6–7; §4.5, pp. 9–10) |
| Training data | n/a as a workflow; its components' training data are not stated (ingest inference) |
| Performance | not stated. The review reports no success rate, hit rate or benchmark for GRACE itself; the de novo success figures it gives (">60%" foldable, "<1−5%" catalytically native-like) are attributed to de novo platforms generally, with RFdiffusion as the example (§3.3, pp. 6–7; ingest observation) |
| Validation details | computational only, and explicitly so: the designs are validated "in silico" (§3.3, pp. 6–7). No experimental expression, folding or activity result is reported for a GRACE design |
| Code or weights | not stated |
| Source wording | "Recent automated workflows like Generative Redesign in Artificial Computational Enzymology (GRACE) illustrate this integration by combining RFdiffusion, ProteinMPNN, and CLEAN to rapidly iterate through de novo designs and validate their functional classification in silico" (§3.3, pp. 6–7) |
| Classification rationale | `Hybrid` (ingest inference): the workflow combines components of different classes — a generative diffusion model, a graph neural network, a contrastive-learning classifier and physics-based MD — so no single architecture label fits. `GenAI` is kept alongside it because the design step that creates new structures is generative (§4.5, pp. 9–10). `validation: computational only` follows the review's own "in silico" (§3.3, pp. 6–7). `code_or_weights_available: Not stated` |

## Key Details

### In [[shi-2026-ai-enzyme-engineering]] (§3.3, pp. 6–7; §4.5, pp. 9–10)

- **It is the review's example of tool integration.** §4.5 opens: "Modern enzyme engineering projects
  often combine several of the aforementioned tools into automated pipelines" (pp. 9–10), and GRACE is
  the illustration, with [[icase]] named immediately after as the redesign-side counterpart.
- **The four stages in order:** backbone generation, sequence design, functional verification, stability
  assessment — so generation is followed by two independent filters before any experiment (§4.5,
  pp. 9–10; ingest observation).
- **Why filters matter here:** the same section of the review argues that generative models need
  "discriminative gatekeepers" because of [[protein-hallucination]], where models "produce structurally
  plausible scaffolds that ultimately fail to fold or function in vitro" (§6.1, p. 12).
- **Its limit, in the review's own framing:** GRACE validates "functional classification in silico"
  (§3.3, pp. 6–7), which is a prediction of what class an enzyme belongs to, not a measurement of
  catalysis — exactly the gap §4.6 describes between structural and functional success (p. 10). See
  [[sequence-function-gap]].
- It is introduced in the same paragraph as the review's statement that de novo platforms "achieve high
  success in generating foldable scaffolds (>60%)" while "the frequency of attaining native-like
  catalytic efficiency remains substantially lower (<1−5%), necessitating postcomputational experimental
  directed evolution" (§3.3, pp. 6–7).

## Relationships

- **uses** [[rfdiffusion]], [[proteinmpnn]], [[clean]] and [[molecular-dynamics]]
- **used-in-process** [[de-novo-protein-design]] of enzymes
- **contrasts-with** [[icase]] (generation of new scaffolds versus tailoring of existing industrial
  enzymes; §4.5 names them together as integrated frameworks)
- **extends** the [[design-build-test-learn-cycle]] into an automated in-silico loop
- **is-a** integrated generative design workflow

## Sources

- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §3.3, pp. 6–7; §4.5, pp. 9–10;
  §4.6, p. 10; §6.1, p. 12
