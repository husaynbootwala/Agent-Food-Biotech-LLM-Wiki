---
title: "Shelf life"
type: entity
category: metric
aliases: []
sources: [xiao-2025-ml-omics]
created: 2026-10-22
updated: 2026-10-23
---

# Shelf life

**Definition:** The storage time over which a food keeps acceptable quality; the review presents it as a
target for neural-network prediction, since "Neural networks, in particular, have shown strong performance in
forecasting shelf life by capturing complex, nonlinear interactions among these variables" — processing
conditions, raw material composition and environmental factors such as humidity and storage duration
([[xiao-2025-ml-omics]] §3, p. 5).

## Key Details

### In [[xiao-2025-ml-omics]]

- **Avocado:** CNNs classified ripening stages across three storage conditions with 88.8 % accuracy,
  "limiting shelf life prediction error to just 0.92 days" (§3, p. 5) ([[convolutional-neural-network]]).
- **Mushrooms:** FT-NIR spectroscopy with ResNet "has enabled precise shelf life estimation in edible
  mushrooms" (§3, p. 5) ([[near-infrared-spectroscopy]]).
- **Benefits claimed:** "more sustainable inventory management, reduced food waste, and consistent product
  quality" (§3, p. 5).
- **Interpretability cost:** DL shelf-life models hide how predictions depend on components and storage,
  making optimisation hard for food companies (§7.2, p. 18) ([[explainable-ai]]).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Shelf-life prediction error (avocado CNN) | 0.92 | days | n/a (avocado) | in silico | three storage conditions | [[xiao-2025-ml-omics]] §3, p. 5 |

## Relationships

- **measured-by** [[convolutional-neural-network]], [[artificial-neural-network]] predictions
- **contrasts-with** [[half-life]] (product storage stability vs. enzyme stability)

## Sources

- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §3, p. 5; §7.2, p. 18
