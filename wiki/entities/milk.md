---
title: "Milk"
type: entity
category: food-product
aliases: ["dairy milk"]
sources: [xiao-2025-ml-omics, guo-2026-milk-proteins]
created: 2026-10-22
updated: 2026-10-23
---

# Milk

**Definition:** The review's most worked example of ML in food quality and safety control, drawn mostly from
one cited review of animal-source foods (reference 146) ([[xiao-2025-ml-omics]] §5.2, p. 12).

## Key Details

### In [[xiao-2025-ml-omics]]

- **Nutrients:** LC−MS metabolomics analyses how feeding affects milk nutrients; ML now identifies variation
  patterns among milk metabolites and predicts milk quality from biomarkers (§1, p. 2) ([[lc-ms]]).
- **Composition:** RF predicts myristic acid (C14:0) and conjugated linoleic acid content, with myristic acid
  accuracy "exceeding 93%" (§5.1, p. 10) ([[random-forest]]).
- **Safety and quality** (§5.2, p. 12): SVM classifies foodborne pathogens and spoilage bacteria from sensor
  data; RF identifies bacteria from DNA sensor arrays, predicts spoilage from pH and fat content, and grades
  milk as low, medium or high quality; SVM with Raman spectroscopy detects adulteration; DL models identify
  antibiotic residues and mycotoxins; neural networks predict subclinical mastitis from production data and
  composition; autoencoders flag unqualified products in the dairy supply chain.
- **Flavour:** a bitter-peptide classifier reached 90.3 % accuracy and "reveals the molecular basis of milk
  bitterness" (§5.3, p. 13) ([[bitter-peptide]]); SVM identifies thermal processing of dairy products
  (§5.3, p. 12).


### In [[guo-2026-milk-proteins]] (§1, p. 2; §2, pp. 4–5)

- A second source, which treats milk as the benchmark a fermented product is measured against rather
  than as a sample to analyse. Its compositional argument for precision fermentation is that the
  platform yields "purified protein fractions that are not intrinsically accompanied by lactose, milk
  fat, somatic cells, or breed- and season-related variation in raw milk composition" (§1, p. 2).
- It gives native concentrations per species for the proteins it targets — [[alpha-lactalbumin]] at
  2.44 ± 0.64 g/L in mature human milk and 1.2–1.3 g/L in cow's milk; [[beta-lactoglobulin]] at about
  2–4 g/L in cow's and goat's milk but absent from human milk; [[lactoferrin]] at 2–3 g/L in mature
  human milk against 0.03–0.49 g/L in mature cow's milk (§2.2–§2.4, pp. 4–5). Those gaps are the
  article's economic argument for which targets are worth fermenting (synthesis of the citations above).
- Its framing of why species differ: "Natural milk proteins are not universal commodities that allow for
  seamless cross-species substitution. Every mammal produces a unique milk profile" (§2, p. 2).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Prediction accuracy for myristic acid (C14:0) | exceeding 93 | % | n/a (milk) | in silico | RF | [[xiao-2025-ml-omics]] §5.1, p. 10 |
| Accuracy of a milk bitter-peptide classifier | 90.3 | % | n/a (milk-derived peptides) | in silico | independent tests | [[xiao-2025-ml-omics]] §5.3, p. 13 |

## Relationships

- **measured-by** [[lc-ms]], [[random-forest]], [[support-vector-machine]], [[autoencoder]]
- **produces** [[bitter-peptide]]s (milk-derived)

## Sources

- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §1, p. 2; §5.1, p. 10; §5.2, p. 12; §5.3,
  pp. 12–13
- [[guo-2026-milk-proteins]] (`rational design milk proteins.pdf`): §1, p. 2; §2, pp. 4–5
