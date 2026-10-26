---
title: "Virtual cell"
type: entity
category: concept
aliases: ["AI-powered virtual cell", "virtual cell emulator"]
sources: [shi-2026-ai-enzyme-engineering]
created: 2026-10-25
updated: 2026-10-25
---

# Virtual cell

**Definition:** The second of the review's two convergent paradigms for the next decade of enzyme
engineering: "the shift from modeling proteins in isolation to simulating their function within the
holistic context of a virtual cell" ([[shi-2026-ai-enzyme-engineering]] §6.3, p. 12).

## Key Details

### The problem it addresses ([[shi-2026-ai-enzyme-engineering]] §6.3.2, p. 13)

- "The Frontier of biocatalysis lies in predicting the performance of an engineered enzyme within the
  stochastic and crowded environment of a living cell."
- The consequence the review draws: "enzyme engineering is no longer an isolated discipline but is
  becoming a core component of cell-wide reprogramming. Future engineering efforts will likely focus on
  'programmable intracellular catalysis', where bespoke enzymes are designed to operate as modular units
  within a fully simulated, AI-powered virtual cell emulator."

### What it is built on today (§6.3.2, p. 13)

- **Metabolic models are the anchor:** "Virtual Cells are currently anchored in Enzyme-Constrained
  Genome-scale Metabolic Models (ecGEMs). By integrating kcat and enzyme abundance constraints, tools
  like [[dlkcat]] enable high-fidelity phenotypic predictions and 'digital twin' simulations for
  nonmodel organisms. This allows for in silico metabolic flux mapping before any wet-lab
  experimentation, bridging the gap to whole-cell modeling." See [[genome-scale-metabolic-model]].
- **Genome-scale foundation models are the other route:** "Emerging multimodal foundation models, such
  as the 18-billion-parameter [[evo|Evo]] architecture, represent a significant leap toward this goal.
  By modeling biological information across the whole-genome scale-integrating DNA, RNA, and protein
  sequences-these models allow for the design of biocatalysts that are functionally harmonized with the
  host's metabolic flux and regulatory networks."
- **A worked example of cell-level design:** "functional design systems like GPlad, which utilizes de
  novo designed proteins to guide targeted protein degradation within E. coli" (§6.3.2, p. 13; also
  §3.3, pp. 6–7). See [[escherichia-coli]].
- §5.3 makes the same point from the modelling side: "the expansion of modeling to the genomic scale
  with tools like Evo enables the design of not just individual enzymes, but entire metabolic pathways
  and regulatory circuits" (p. 12).

### What limits it (§6.3.2, p. 13)

- "scalability from single-enzyme optimization to multi-enzyme metabolic networks is often hindered by
  context-dependency and metabolic flux complexity" — the same sentence the review applies to
  [[biofoundry|biofoundries]].

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Parameters of the Evo architecture | 18 billion | parameters | n/a | in silico | whole-genome-scale multimodal foundation model | [[shi-2026-ai-enzyme-engineering]] §6.3.2, p. 13 |

## Relationships

- **uses** [[genome-scale-metabolic-model]]s, specifically enzyme-constrained ones (ecGEMs)
- **uses** [[dlkcat]] to supply the kcat constraints those models need
- **uses** [[evo]] as the genome-scale foundation model route
- **part-of** the same outlook as the [[biofoundry]], the review's two convergent paradigms
- **contrasts-with** modelling proteins in isolation, which the review presents as the paradigm being
  left behind

## Sources

- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §3.3, pp. 6–7; §5.3, p. 12;
  §6.3, p. 12; §6.3.2, p. 13
