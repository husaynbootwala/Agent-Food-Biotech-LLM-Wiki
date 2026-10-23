---
title: "Classifier-free guidance"
type: entity
category: computational-model
aliases: ["CFG"]
sources: [wu-2026-food-enzymes]
model_class: [GenAI, Deep Learning]
validation: Not stated
code_or_weights_available: Not stated
created: 2026-10-23
updated: 2026-10-23
---

# Classifier-free guidance

**Definition:** One of three control mechanisms for generative protein design in
[[wu-2026-food-enzymes]]: "implicit conditioning methods like classifier-free guidance (CFG) steer the
generation process without external classifiers but can suffer from instability and limited
controllability, particularly when fine-grained functional constraints are required" (§4, p. 12).

## Profile

| Field | Value |
|---|---|
| Architecture | not an architecture but a conditioning mechanism applied to a generative model: "Training a single conditional network and dynamically tuning guidance weights at inference" (§5.3, p. 14) |
| Task | steering generation toward desired properties without an external classifier — in the review's safety context, balancing "safety constraints without external gradients" while preserving "the structural plausibility of generated proteins" (§4, p. 12; §5.3, p. 14) |
| Inputs | a conditional generative network plus a guidance weight set at inference (§5.3, p. 14); the conditioning signals discussed are functional targets and safety constraints (Fig. 8, Section 1, p. 13; image) |
| Outputs | conditioned de novo protein or peptide sequences (§4, p. 12; §5.3, p. 14) |
| Training data | not stated; the review describes the mechanism generically, with no model, dataset or enzyme instance (ingest observation) |
| Performance | not quantified; the review reports only qualitative properties — "instability and limited controllability" when fine-grained constraints are needed (§4, p. 12), and that it "provides a promising alternative" to classifier-based guidance (§5.3, p. 14) |
| Validation details | none reported; no experimental or in-silico result is attributed to CFG in this review (ingest observation) |
| Code or weights | not stated |
| Source wording | "Alternatively, implicit conditioning methods like classifier-free guidance (CFG) steer the generation process without external classifiers but can suffer from instability and limited controllability" (§4, p. 12). "CFG provides a promising alternative. Training a single conditional network and dynamically tuning guidance weights at inference allows CFG to balance safety constraints without external gradients. This approach helps preserve the structural plausibility of generated proteins" (§5.3, p. 14) |
| Classification rationale | `GenAI` and `Deep Learning`: a conditioning method for deep generative models, discussed only as part of generative sequence design (§4, p. 12) (ingest inference). `validation: Not stated` because the review attaches no result to it |

## Key Details

### In [[wu-2026-food-enzymes]] (§4, p. 12; Fig. 8, p. 13; §5.3, p. 14)

- **Position among three control strategies.** "Current state-of-the-art practical control mechanisms can
  be contrasted into three main strategies: post-hoc ranking, implicit conditioning, and exact
  generation-time guidance" (§4, p. 12). CFG is the implicit-conditioning case; CHASE is the post-hoc
  ranking case, which is "computationally expensive and heavily dependent on downstream predictors"; and
  [[proteinguide]] is the exact case, introducing "exact continuous-time Markov chain guidance" that
  "enables precise conditioning across masked language models, autoregressive architectures, and
  diffusion models directly during the generative process" (§4, p. 12).
- **The trade-off that applies to all three:** "implementing these advanced control mechanisms introduces
  a fundamental methodological trade-off: balancing guidance strength against sequence diversity.
  Over-conditioning frequently collapses the explorative power of generative models, forcing them into
  narrow local optima and sacrificing the structural diversity necessary for discovering novel catalytic
  scaffolds" (§4, p. 12).
- **Safety role (§5.3, p. 14).** The review contrasts CFG with classifier-based guidance. Earlier safety
  work "relied on classifier-based or likelihood-ratio guidance, where external predictive models bias the
  generative trajectory", and biosafety-aware frameworks "invoke pre-trained toxicity classifiers during
  generation, actively penalizing toxic variants"; but "in complex protein design, generators may exploit
  external classifier gradients, potentially leading to distributional shifts or structurally implausible
  sequences. CFG provides a promising alternative" (§5.3, p. 14). See [[safe-by-design]],
  [[toxicity-assessment]], [[allergenicity-assessment]].
- **In the Safe-by-Design figure,** the "Control Mechanism" box of Fig. 8 Section 1 offers two
  checkboxes, "Classifier-Free Guidance" and "Multi-objective Scoring Function" (Fig. 8, p. 13; image).
- **Complementary route.** For the multi-objective side the review points to [[nevermore]], which
  "provides a robust conceptual blueprint for integrating safety constraints into multi-objective
  generative optimization" (§5.3, p. 14).

  > [!uncertain] A mechanism discussed, not demonstrated
  > The review recommends CFG for safety-constrained enzyme generation (§5.3, p. 14) while also saying it
  > "can suffer from instability and limited controllability" when fine-grained functional constraints are
  > required (§4, p. 12), and it reports no application, model or measurement for CFG in food enzyme
  > design (ingest observation).

## Relationships

- **used-by** [[generative-ai]], [[diffusion-model]], [[protein-language-model]] (the model classes the
  review's control mechanisms apply to, §4, p. 12)
- **used-in-process** [[de-novo-protein-design]], [[safe-by-design]] (§4, p. 12; §5.3, p. 14)
- **contrasts-with** [[proteinguide]] (exact generation-time guidance versus implicit conditioning, §4,
  p. 12) and classifier-based guidance (§5.3, p. 14)
- **contrasts-with** [[nevermore]] (multi-objective scoring as the other control mechanism offered in
  Fig. 8, p. 13)

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §4, p. 12; Fig. 8, p. 13; §5.3,
  p. 14
