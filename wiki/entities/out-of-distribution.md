---
title: "Out-of-distribution failure"
type: entity
category: concept
aliases: ["OOD", "distribution shift"]
sources: [wu-2026-food-enzymes, shi-2026-ai-enzyme-engineering]
created: 2026-10-16
updated: 2026-10-26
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

### In [[shi-2026-ai-enzyme-engineering]] (§1, pp. 1–3; §4.3, p. 9; §5.1, p. 11)

- **Named as a design objective for a generative model:** SCUBA-D "further refines this by incorporating
  adversarial losses to minimize data-out-of-distribution errors, enabling the generation of novel folds
  not observed in nature" (§4.3, p. 9).
- **The underlying worry is evolutionary bias:** "Since the natural protein universe is a product of
  evolutionary selection, AI models may inherit “evolutionary biases”, making them less effective at
  designing proteins that occupy the vast, unexplored uncharacterized sequence space" (§1, pp. 1–3).
- **And it is stated as a limit on generalisation:** "models often struggle to predict the effects of
  mutations that fall outside the “evolutionary plausibility” boundaries", with the resulting "data bias"
  leading to models "overfitted to natural sequences, hindering their generalization to non-natural
  substrates or extreme industrial environments" (§5.1, p. 11).
- The food-matrix version of the same problem is treated separately as
  [[physics-informed-machine-learning]] (§5.3, pp. 11–12).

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
- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §1, pp. 1–3; §4.3, p. 9; §5.1, p. 11
