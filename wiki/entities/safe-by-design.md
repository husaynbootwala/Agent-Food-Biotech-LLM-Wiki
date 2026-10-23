---
title: "Safe-by-Design"
type: entity
category: concept
aliases: ["SbD"]
sources: [wu-2026-food-enzymes]
created: 2026-10-16
updated: 2026-10-23
---

# Safe-by-Design

**Definition:** Embedding safety constraints directly into the generative objective or guidance process, so
that sequence generation is steered into safer regions of sequence space, rather than screening candidates
after generation ([[wu-2026-food-enzymes]] §5.3, pp. 13–14).

## Key Details

### The shift it names ([[wu-2026-food-enzymes]] §5.3, pp. 13–14)

- The status quo is post-screening: generated candidates are evaluated with standalone AI predictors such as
  ToxinPred2, filtering high-risk variants before wet-lab validation. The review calls this easily
  integrated but reactive (§5.3, pp. 13–14).
- The risk it answers: generative models optimising only for thermodynamic stability or structural features
  may inadvertently introduce toxigenic motifs or novel allergenic epitopes (§5.3, p. 14).
- Although discussed after allergenicity and toxicity for clarity, SbD is implemented at the earliest stage
  of enzyme generation (§5.3, p. 13; Fig. 8 Section 1, p. 13).

### How safety signals enter generation (§5.3, p. 14)

- Early attempts used classifier-based or likelihood-ratio guidance, where external predictive models bias
  the generative trajectory; biosafety-aware frameworks invoke pretrained toxicity classifiers during
  generation to penalise toxic variants (§5.3, p. 14).
- Problem with that: generators may exploit external classifier gradients, causing distributional shifts or
  structurally implausible sequences (§5.3, p. 14).
- [[classifier-free-guidance|Classifier-free guidance]] is offered as the alternative — one conditional network with guidance weights
  tuned at inference, balancing safety constraints without external gradients and preserving structural
  plausibility (§5.3, p. 14).
- [[nevermore]] is given as a conceptual blueprint for multi-objective safety optimisation, using
  precomputed ADMET databases and explicit penalty terms (§5.3, p. 14).

### Limits the review states

- Safety considerations cannot entirely sacrifice functional targets such as catalytic efficiency or thermal
  stability, so resolving the conflict needs multi-objective scoring and Pareto-aware search (§5.3, p. 14).
- Reliable safety predictors remain hard to build for de novo proteins beyond existing training
  distributions, so SbD "must therefore operate as a supplementary strategy", tightly coupled to
  experimental validation and regulatory assessment (§5.3, p. 14).

## Agreements & Contradictions

Register entries that involve this page:
- [[contradictions#allergenicity-prediction-for-de-novo-enzymes]]: open question; status open

## Relationships

- **part-of** the safety framework with [[allergenicity-assessment]], [[toxicity-assessment]] and
  [[production-strain-safety]]
- **uses** [[nevermore]] (blueprint), classifier-free guidance
- **contrasts-with** post-hoc screening with standalone predictors
- **validated-by** experimental validation and [[substantial-equivalence]]-era regulatory assessment
- **part-of** [[de-novo-protein-design]] workflows

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §5.3, pp. 13–14; §6, p. 15;
  Fig. 8, p. 13
