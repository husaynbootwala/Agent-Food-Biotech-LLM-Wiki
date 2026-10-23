---
title: "Offline model-based optimization"
type: entity
category: concept
aliases: ["MBO", "offline MBO"]
sources: [wu-2026-food-enzymes]
created: 2026-10-16
updated: 2026-10-16
---

# Offline model-based optimization

**Definition:** Using a trained predictive model as a proxy for the real fitness function and optimising
against it offline, to explore sequence space without new experiments
([[wu-2026-food-enzymes]] §2.3.3, p. 6).

## Key Details

### In [[wu-2026-food-enzymes]] (§2.3.3, p. 6; Fig. 3, p. 5)

- The failure mode: proxy models trained on limited, independent and identically distributed data suffer
  [[out-of-distribution]] problems and objective-function exploitation during extrapolation, producing
  artificially inflated in-silico predictions for sequences that may be unstable, misfolded or inactive
  (§2.3.3, p. 6).
- Three guardrails the review recommends:
  1. **Control distribution shift** — monitor sequence similarity to wild-type enzymes, add evolutionary or
     sequence-prior regularisation, and integrate physics-based scoring functions to assess structural
     plausibility (§2.3.3, p. 6).
  2. **Quantify uncertainty** — use uncertainty-aware proxy models such as Gaussian processes or deep
     ensembles, so unreliable predictions in poorly sampled regions are penalised, and use acquisition
     objectives that balance predicted performance against uncertainty (§2.3.3, p. 6).
  3. **Assess novelty** — apply diversity metrics and distribution-based measures in protein embedding
     space, so designs are both novel and structurally reasonable (§2.3.3, p. 6).
- At the structural level, [[residpo]] adds residue-level reward signals from AlphaFold confidence scores to
  the same problem (§2.3.3, p. 6).
- Hybrid strategies feed it better data: [[ancestral-sequence-reconstruction]] enriches the fitness
  landscape with stable ancestral nodes, which helps models capture higher-order epistatic effects
  (§2.3.3, p. 6).
- Fig. 3 places MBO as the most advanced of three downstream tasks, after classification and regression, and
  draws the structural and physics-based guardrails explicitly (Fig. 3, p. 5).

## Relationships

- **uses** [[protein-language-model]] and regression models as proxies
- **part-of** sequence-based AI design — see [[rational-design]]
- **contrasts-with** [[directed-evolution]] (optimisation in silico versus by screening)
- **validated-by** [[molecular-dynamics]] and physics-based scoring
- **improves** with [[ancestral-sequence-reconstruction]] data and [[residpo]] regularisation

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §2.3.3, p. 6; Fig. 3, p. 5
