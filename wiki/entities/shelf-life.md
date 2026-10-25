---
title: "Shelf life"
type: entity
category: metric
aliases: []
sources: [xiao-2025-ml-omics, lu-2026-microbial-proteins]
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
| Shelf life of untreated plant-based meat | 14 | days | n/a (formulated product) | not stated | exceeded microbial limits; sensory score 90 → 52 | [[lu-2026-microbial-proteins]] §4.3, p. 19 |
| Shelf life with chitosan, tea polyphenols and nisin | 56 | days | n/a (formulated product) | not stated | 1% chitosan, 2.5% tea polyphenols, 0.04% nisin | [[lu-2026-microbial-proteins]] §4.3, p. 19 |
| Shelf-life prediction error (avocado CNN) | 0.92 | days | n/a (avocado) | in silico | three storage conditions | [[xiao-2025-ml-omics]] §3, p. 5 |

### In [[lu-2026-microbial-proteins]] (§4.3, p. 19; §2.6.1, p. 12; §2.6.2, p. 13)

- **As a safety outcome.** In a storage study of plant-based meat, "untreated control samples
  exceeded microbial limits within 14 days of storage, with sensory scores declining from 90 to 52,
  accompanied by tissue degradation and off-flavors. In contrast, samples treated with a combination
  of 1% chitosan, 2.5% tea polyphenols, and 0.04% nisin extended shelf life to 56 days" (§4.3,
  p. 19). The review draws the general conclusion that "postprocessing contamination remains a
  critical concern, and biological preservatives may offer an effective nontoxic mitigation
  strategy". See [[plant-based-meat]], [[sensory-panel]].
- **As a target for fermentation-made materials.** Silk fibroin films and coatings "slow down water
  loss and reduce oxidative stress, thereby extending the shelf life of produce" (§2.6.1, p. 12),
  and resilin-like proteins could give "smart packaging that adjusts gas permeability to extend
  shelf life" (§2.6.2, p. 13). See [[silk-protein]], [[resilin-like-protein]].
- The sensory scale (90 → 52) is reported without its range, panel size or attributes (ingest
  observation).

## Relationships

- **measured-by** [[convolutional-neural-network]], [[artificial-neural-network]] predictions
- **contrasts-with** [[half-life]] (product storage stability vs. enzyme stability)

## Sources

- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §3, p. 5; §7.2, p. 18
- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §2.6.1, p. 12; §2.6.2, p. 13; §4.3,
  p. 19
