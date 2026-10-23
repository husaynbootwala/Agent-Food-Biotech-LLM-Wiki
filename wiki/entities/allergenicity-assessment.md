---
title: "Allergenicity assessment"
type: entity
category: regulatory-safety
aliases: []
sources: [wu-2026-food-enzymes, guo-2026-milk-proteins]
created: 2026-10-16
updated: 2026-10-22
---

# Allergenicity assessment

**Definition:** The bioinformatic and experimental evaluation of whether a protein may cause an allergic
response, which the review calls the primary safety hurdle for novel food proteins
([[wu-2026-food-enzymes]] §5.1, p. 13).

## Key Details

### The standard workflow ([[wu-2026-food-enzymes]] §5.1, p. 13; §5.4, p. 14)

- Assessments follow the weight-of-evidence framework proposed by the FAO and WHO, in which bioinformatics
  analysis is "the key screening defense line" (§5.1, p. 13).
- The sequence criterion: a sliding window of 80 amino acids with sequence identity greater than 35%
  against known allergens in databases such as AllergenOnline; §5.4 states the same criterion as
  "≥35% sequence identity over an 80-amino-acid sliding window" under OECD, FAO and WHO frameworks
  (§5.1, p. 13; §5.4, p. 14).
- For structural changes introduced by rational design, tools based on physicochemical properties and
  machine learning — AlgPred 2.0 and SDAP — assess whether mutations disrupt existing conformational
  epitopes or create new sensitisation regions (§5.1, p. 13).
- If in-silico screening suggests significant homology with known allergens, human serum IgE binding tests
  are necessary to rule out allergenic risk (§5.4, p. 14).

### Why design makes it harder (§5.1, p. 13; §5.4, p. 14)

- Rational design often improves stability or solubility by mutating surface residues, and such changes may
  inadvertently generate new IgE-binding epitopes or increase cross-reactivity with known allergens
  (§5.1, p. 13).
- Static sequence- or structure-based prediction is insufficient, because processing alters immune response
  characteristics by inducing conformational changes that modulate IgE or IgG binding; assessment must
  extend to the final product matrix (§5.1, p. 13).
- [[efsa]] has explicitly acknowledged that current methods cannot reliably predict the allergenicity of de
  novo designed enzymes, and the [[fda]] framework provides no dedicated protein-specific allergenicity
  guidance (§5.4, p. 14).

> [!uncertain] Prediction may not be reliable for de novo enzymes
> [[efsa]] has acknowledged that current methods cannot reliably predict the allergenicity of de novo
> designed enzymes, and the [[fda]] framework has no protein-specific guidance ([[wu-2026-food-enzymes]]
> §5.4, p. 14). See [[contradictions#allergenicity-prediction-for-de-novo-enzymes]].



### In [[guo-2026-milk-proteins]] (§2.1, p. 4; §2.3, p. 4; §4.2, p. 13; §7, p. 20)

- A second source, which states the point most directly for precision fermentation: "Because precision
  fermentation preserves the primary amino-acid sequence of native milk proteins, the associated
  allergenic epitopes are likewise retained; as a result, animal-free production does not intrinsically
  confer hypoallergenicity" (§7, p. 20). That is the counterpart, for an intentionally identical
  protein, of the de-novo-design problem the earlier sources discuss (synthesis of the citations above).
- It adds the design opening and its cost: the programmability of microbial expression "offers a unique
  opportunity to rationally redesign or attenuate immunogenic epitopes", but any "deimmunized" or
  hypoallergenic variant "would themselves require rigorous safety validation, including confirmation
  that epitope modification does not introduce new immunological risks" (§7, p. 20).
- Species matters here: bovine CSN1S1's high allergenicity is attributed to its structural divergence
  from the human protein (§2.1, p. 4), and [[beta-lactoglobulin]] "is one of the most prominent
  allergenic proteins in dairy products" while being naturally absent from human milk (§2.3, p. 4).
- At the regulatory level, allergenicity assessment is named as a requirement for EU authorization,
  alongside an agreed limit on glycoform heterogeneity (§4.2, p. 13). See [[eu-novel-food-regulation]].

## Agreements & Contradictions

Register entries that involve this page:
- [[contradictions#allergenicity-prediction-for-de-novo-enzymes]]: open question; status open

## Relationships

- **part-of** the safety framework with [[toxicity-assessment]] and [[production-strain-safety]]
- **regulated-by** [[efsa]], [[fda]]
- **validated-by** human serum IgE binding tests
- **used-in-process** [[safe-by-design]] (zero allergenicity as a generative constraint)
- **contrasts-with** [[substantial-equivalence]] (which it outlives for AI-designed proteins)

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §5.1, p. 13; §5.4, p. 14;
  Fig. 8, p. 13
- [[guo-2026-milk-proteins]] (`rational design milk proteins.pdf`): §2.1, p. 4; §2.3, p. 4; §4.2, p. 13; §7, p. 20
