---
title: "Dietary fiber"
type: entity
category: substrate-ingredient
aliases: ["dietary fibre", "fiber"]
sources: [xiao-2025-ml-omics]
created: 2026-10-22
updated: 2026-10-23
---

# Dietary fiber

**Definition:** The dietary component the review uses most often as the lever on the gut microbiota: dietary
fibre "has been shown to promote beneficial bacteria (e.g., Bifidobacterium and Lactobacillus) while
inhibiting pathogens like Clostridium difficile" ([[xiao-2025-ml-omics]] §2.2, p. 4).

## Key Details

### In [[xiao-2025-ml-omics]]

- **Mechanism:** fibre fermentation by gut microbes yields [[short-chain-fatty-acid]]s (§2.2, p. 4; §6.2,
  p. 15); a high-fibre diet can enhance Bacteroidetes, "particularly cellulose-decomposing bacteria", raising
  diversity and metabolic adaptability to hypoxia (§6.2, pp. 15–16).
- **Diversity:** "long-term high dietary fiber intake is closely associated with an increased microbiota
  diversity", and ML models can forecast richness and evenness from fibre intake patterns (frequency, types,
  quantities) (§6.2, p. 16).
- **Individual response:** fibre-fermenting microbiota bring stronger satiety and constipation relief, while
  imbalanced microbiota may bring no response or discomfort (§6.1, p. 14); logistic regression links fibre
  type and quantity to constipation improvement, and SVMs on microbiome data forecast the effect (§6.1,
  p. 15).
- **Glycaemic response:** models trained on gut microbial features predict glycaemic responses to high-fiber
  diets in metabolic syndrome patients (§3, p. 5) ([[contradictions#two-auc-0-91-claims]]).
- **Genotype:** nutriomics can determine which genotypes respond better to high-fiber diets (§2.2, p. 4).

## Relationships

- **substrate-of** [[gut-microbiota]] fermentation
- **produces** [[short-chain-fatty-acid]]s (via the gut microbiota)
- **used-in-process** [[personalized-nutrition]]

## Sources

- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §2.2, p. 4; §3, p. 5; §6.1, pp. 14–15; §6.2,
  pp. 15–16
