---
title: "Membrane engineering"
type: entity
category: engineering-method
aliases: ["extracellular membrane engineering"]
sources: [chen-2020-terpenoid-flavor]
created: 2026-10-27
updated: 2026-10-27
---

# Membrane engineering

**Definition:** Expanding or restructuring a host's membranes so that a hydrophobic product has
somewhere to go. In [[chen-2020-terpenoid-flavor]] it is one of the two answers — with
[[lipid-engineering]] — to the finding that carotenoid production is limited by storage rather than by
flux: "the main challenge to achieving high production for carotenes … is to increase cellular storage
capacity to capture carotenoids" (§Genomic and Strain Optimization, p. 8).

## Key Details

### In [[chen-2020-terpenoid-flavor]]

- **The problem it solves is physical damage.** Carotenoids "are hydrophobic tetraterpenoids that are
  usually sequestered in the cell membrane", and TEM images of carotene-overproducing *E. coli* "showed
  irregular cell shape and ruptured cell membranes, indicating a toxic effect of carotenoids in
  *E. coli* membranes" (§Genomic…, p. 8). See [[product-toxicity]].
- **It was reached only after the obvious alternative failed.** "Attempts to identify and engineer
  carotenoids-specific transporters have met with limited success", which is why the review turns from
  export to storage (§Genomic…, p. 8).
- **How it is done, in two steps.** Overexpressing "membrane binding proteins in *E. coli* to induce
  morphological changes to the membrane": the glycosyltransferase Almgs "introduced widespread
  formation of intracellular membrane vesicles", and when the membrane lipid pathways were
  overexpressed with it "the cellular β-carotene content increased by 2.7-fold, which was attributed to
  the increase in the cellular membrane content" (§Genomic…, p. 8).
- **A second version exports rather than stores.** Knocking out tolR and nlpI "destabilized outer
  membrane integrity in *E. coli* and facilitated the formation of outer membrane vesicles";
  β-carotene secretion into the medium was then detected and "further improved through membrane lipids
  synthesis" (§Genomic…, p. 8). This is the mechanism behind Table 2's 44.8 mg/g DCW β-carotene row,
  labelled "extracellular membrane engineering" (Table 2, p. 3).
- **It competes with the product for carbon.** "One caveat is that the lipid pathway is also using
  acetyl-coA, which may be creating competition for the central carbon metabolite that is also the
  source precursor for terpenoid synthesis" (§Genomic…, p. 8) — so the review calls for balancing
  carbon between terpenoid and lipid biosynthesis rather than maximizing either.

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| β-Carotene content increase from Almgs plus membrane lipid pathways | 2.7 | -fold | [[escherichia-coli]] | not stated | intracellular membrane vesicles induced | [[chen-2020-terpenoid-flavor]] §Genomic…, p. 8 |
| β-Carotene cellular content, extracellular membrane engineering | 44.8 | mg/g DCW | [[escherichia-coli]] | not stated | glycerol | [[chen-2020-terpenoid-flavor]] Table 2, p. 3 |

## Relationships

- **part-of** [[metabolic-engineering]]
- **improves** [[titer]]
- **used-by** [[beta-carotene]], [[lycopene]]
- **contrasts-with** [[lipid-engineering]] (the other storage strategy; both manipulate the
  phospholipid pathways)
- **contrasts-with** [[in-situ-product-recovery]] (which works for secreted volatiles, not for
  membrane-bound carotenoids)

## Sources

- [[chen-2020-terpenoid-flavor]] (`12 terpenoid flavor and fragrance.pdf`): §Genomic and Strain
  Optimization, p. 8; Table 2, p. 3; Fig. 3, p. 4
