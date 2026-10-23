---
title: "ProteinGuide"
type: entity
category: computational-model
aliases: []
sources: [wu-2026-food-enzymes]
model_class: [GenAI]
validation: computational only
code_or_weights_available: Not stated
created: 2026-10-16
updated: 2026-10-23
---

# ProteinGuide

**Definition:** A guidance method that introduces exact continuous-time Markov chain guidance, allowing
precise conditioning of generative protein models during generation
([[wu-2026-food-enzymes]] §4, p. 12).

## Profile

| Field | Value |
|---|---|
| Architecture | exact continuous-time Markov chain guidance applied to existing generative models (§4, p. 12) |
| Task | condition generation precisely on desired properties, across masked language models, autoregressive architectures and diffusion models (§4, p. 12) |
| Inputs | a pretrained generative model plus the conditioning target; specifics not stated (§4, p. 12) |
| Outputs | conditioned generated sequences (§4, p. 12) |
| Training data | not stated |
| Performance | not quantified in the review (ingest observation) |
| Validation details | computational only; the review reports no experimental test (§4, p. 12) |
| Code or weights | not stated in this source |
| Source wording | "recent breakthroughs like ProteinGuide introduce exact continuous-time Markov chain guidance … This enables precise conditioning across masked language models, autoregressive architectures, and diffusion models directly during the generative process" (§4, p. 12) |
| Classification rationale | `GenAI`: a method that operates inside generative sampling; its purpose is control of generation, not prediction (ingest inference) |

## Key Details

### In [[wu-2026-food-enzymes]] (§4, p. 12)

- The review sets it against two weaker control strategies: post-hoc ranking frameworks such as CHASE, which
  generate pools and filter them with predictive oracles at high computational cost, and implicit
  conditioning such as [[classifier-free-guidance|classifier-free guidance]], which can be unstable and hard to control finely
  (§4, p. 12).
- Its claimed advantage is being exact and architecture-agnostic, working during generation rather than
  after it (§4, p. 12).
- The review's caveat applies to it as to all guided frameworks: success remains dependent on the quality of
  the proxy predictor, and over-conditioning collapses diversity (§4, p. 12).

## Relationships

- **improves** controllability of [[de-novo-protein-design]]
- **contrasts-with** post-hoc ranking (CHASE) and classifier-free guidance
- **part-of** the response to [[out-of-distribution]] failure

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §4, p. 12
