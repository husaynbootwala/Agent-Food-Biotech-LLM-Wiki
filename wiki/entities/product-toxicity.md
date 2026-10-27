---
title: "Product toxicity"
type: entity
category: concept
aliases: ["compound toxicity", "product inhibition"]
sources: [chen-2020-terpenoid-flavor]
created: 2026-10-27
updated: 2026-10-27
---

# Product toxicity

**Definition:** The constraint that a cell factory's own product harms it, so that titer is limited by
what the host survives rather than by what the pathway can make. In
[[chen-2020-terpenoid-flavor]]: "many flavor and fragrance terpenoids, especially monoterpenoids, have
antibacterial and antifungal properties, and hence can severely impact cell viability and limit the
productivity potential achievable by industrial organisms" (§Genomic and Strain Optimization, p. 7).

## Key Details

### In [[chen-2020-terpenoid-flavor]]

- **The one threshold it quantifies:** [[limonene]] "inhibits *S. cerevisiae* growth at 60 mg/L"
  (§Genomic…, p. 7) — against limonene titers of 0.9 to 2.7 g/L elsewhere in the same review, which is
  what makes the remedies below necessary rather than optional.
- **Four distinct remedies are described**, each for a different kind of product:
  1. **Tolerance by evolution.** 200 generations of [[adaptive-laboratory-evolution]] improved yeast
     fitness toward limonene 9-fold; sequencing traced it to a truncated Tcb3p, and in *E. coli* a
     mutation in ahpC "alleviated limonene toxicity" (§Genomic…, p. 7).
  2. **Removal from the broth.** For volatile C10 and C15 products, an organic overlay captures them as
     they are secreted; vegetable oils extracted ">98% (−)-α-bisabolol" (§Genomic…, p. 8). See
     [[in-situ-product-recovery]] and [[bisabolol]].
  3. **Export.** "Incorporation of efflux transporters into terpenoid producing strains proved to be an
     effective strategy to further 'push' the end products outside the cells"; tolC with macAB, emrAB
     or emrKY raised amorphadiene more than 3-fold (§Genomic…, p. 8).
  4. **Leaving the cell out.** Cell-free biosynthesis "completely decouple[s] cell growth from
     production"; 27 purified enzymes produced >15 g/L monoterpenes in 5 days (§Genomic…, p. 8).
- **For the carotenoids, the problem inverts.** They are not secreted but "sequestered in the cell
  membrane", and TEM images of carotene-overproducing *E. coli* "showed irregular cell shape and
  ruptured cell membranes". Here the answer is not removal but storage capacity:
  [[membrane-engineering]] and [[lipid-engineering]] (§Genomic…, p. 8). Attempts "to identify and
  engineer carotenoids-specific transporters have met with limited success".
- **Intermediates are toxic too, not only products**: HMBPP, the product of [[ispg]], is cytotoxic
  (§Pathway Design, p. 2), and IPP accumulation itself lowers PMK (§Pathway Design, p. 2).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Limonene concentration that inhibits yeast growth | 60 | mg/L | [[saccharomyces-cerevisiae]] | not stated | growth inhibition threshold | [[chen-2020-terpenoid-flavor]] §Genomic…, p. 7 |
| Fitness improvement after 200 generations of evolution to limonene | 9 | -fold | [[saccharomyces-cerevisiae]] | not stated | Tcb3p truncation identified by reverse engineering | [[chen-2020-terpenoid-flavor]] §Genomic…, p. 7 |
| Amorphadiene titer increase from efflux transporter expression | more than 3 | -fold | [[escherichia-coli]] | not stated | tolC with macAB, emrAB or emrKY | [[chen-2020-terpenoid-flavor]] §Genomic…, p. 8 |
| (−)-α-Bisabolol extracted from broth by vegetable oil | more than 98 | % | [[escherichia-coli]] | not stated | in situ recovery | [[chen-2020-terpenoid-flavor]] §Genomic…, p. 8 |


## Agreements & Contradictions

Register entries that involve this page:
- [[contradictions#yeast-robustness-to-product-toxicity]]: tension; status open

## Relationships

- **part-of** [[metabolic-engineering]]
- **inhibits** [[escherichia-coli]], [[saccharomyces-cerevisiae]]
- **measured-by** [[titer]]
- **contrasts-with** [[feedback-inhibition]] (regulation of the pathway by its own intermediates,
  rather than damage to the host)
- **used-by** [[adaptive-laboratory-evolution]], [[in-situ-product-recovery]],
  [[membrane-engineering]], [[lipid-engineering]] (the remedies the review describes)

## Sources

- [[chen-2020-terpenoid-flavor]] (`12 terpenoid flavor and fragrance.pdf`): §Pathway Design, p. 2;
  §Genomic and Strain Optimization, pp. 7–8
