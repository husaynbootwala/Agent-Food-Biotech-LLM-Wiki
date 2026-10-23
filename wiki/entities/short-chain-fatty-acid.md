---
title: "Short-chain fatty acid"
type: entity
category: compound-metabolite
aliases: ["SCFA", "SCFAs", "short-chain fatty acids"]
sources: [xiao-2025-ml-omics]
created: 2026-10-22
updated: 2026-10-23
---

# Short-chain fatty acid

**Definition:** A class of gut microbial metabolites: "SCFAs, including acetic, propionic, and butyric acids,
result from the fermentation of dietary fibers and other substrates by the gut microbiota"
([[xiao-2025-ml-omics]] §6.2, p. 15).

## Key Details

### In [[xiao-2025-ml-omics]]

- **Roles:** SCFAs "play key roles in colonocyte energy supply, immune modulation, and lipid metabolism"
  (§2.2, p. 4) and in "regulating blood sugar, blood lipids, and anti-inflammatory processes" (§6.2, p. 15).
- **Disease:** "Diabetic individuals often exhibit lower levels of SCFAs, which adversely affects their energy
  metabolism and insulin sensitivity" (§6.2, p. 15); reduced SCFA-producing bacteria in obesity can lead to
  enhanced energy harvest (§2.2, p. 4).
- **Diet:** different fibre sources yield different types and amounts of SCFAs; changes in the
  Bacteroidetes-to-Firmicutes ratio affect their synthesis (§6.2, p. 16) ([[dietary-fiber]]).
- **Butyrate:** high-fibre interventions activate butyric acid synthesis pathways (§6.2, p. 15); an ML
  analysis linked butyrate production to Intestinimonas abundance and a protective AMPK-mediated mechanism
  under hypobaric hypoxia (§2.2, p. 4).
- **Prediction:** ML models can forecast how interventions change SCFA generation from microbiome and diet
  data, and DL can examine the pathways involved (§6.2, p. 16); model stability for SCFA prediction should be
  tested across laboratories (§7.2, p. 18).

## Relationships

- **produced-by** — produced by the [[gut-microbiota]]
- **substrate-of** — derived from [[dietary-fiber]] fermentation
- **part-of** [[nutriomics]] mechanisms

## Sources

- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §2.2, p. 4; §6.2, pp. 15–16; §7.2, p. 18
