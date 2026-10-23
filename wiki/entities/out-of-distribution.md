---
title: "Out-of-distribution failure"
type: entity
category: concept
aliases: ["OOD", "distribution shift"]
sources: [wu-2026-food-enzymes]
created: 2026-10-16
updated: 2026-10-16
---

# Out-of-distribution failure

**Definition:** The failure of a predictive model when asked about sequences unlike its training data, which
in enzyme design produces confident but wrong predictions for variants that may misfold or lose function
([[wu-2026-food-enzymes]] §2.3.3, p. 6).

## Key Details

### In [[wu-2026-food-enzymes]] (§2.3.3, p. 6; §3.3.3, p. 11; §4, p. 12)

- Where it arises: when [[model-based-optimization]] frameworks explore "the vast, uncharted sequence space
  of food enzymes", proxy models trained on limited data extrapolate badly, and algorithms exploit biases in
  the proxy (§2.3.3, p. 6).
- The consequence stated: artificially inflated in-silico predictions for OOD sequences that may show
  structural instability, misfolding or loss of catalytic function (§2.3.3, p. 6).
- The same failure appears structurally in [[inverse-folding]]: sequences that appear backbone-compatible in
  silico but fail to fold in vitro (§3.3.3, p. 11).
- And in generative control: if the guiding oracles fail under distribution shift, the entire controlled
  generation process is compromised (§4, p. 12).
- Remedies collected across the review: similarity monitoring and evolutionary priors, physics-based
  scoring, uncertainty-aware proxies, novelty metrics, and residue-level preference optimisation
  ([[residpo]]) (§2.3.3, p. 6).
- Fig. 3 illustrates the outcome visually as "Well-folded" versus "Misfolding/Structural collapse"
  (Fig. 3, p. 5).

## Relationships

- **part-of** [[model-based-optimization]]
- **contrasts-with** interpolation within the training domain
- **validated-by** physics-based scoring and [[molecular-dynamics]]
- **improves** when [[residpo]] or uncertainty-aware models are applied
- **used-in-process** [[de-novo-protein-design]] risk assessment, and by extension
  [[safe-by-design]]

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §2.3.3, p. 6; §3.3.3, p. 11;
  §4, p. 12; Fig. 3, p. 5
