---
title: "Beta-casein"
type: entity
category: gene-protein
aliases: ["CSN2", "β-casein", "beta-casein"]
sources: [guo-2026-milk-proteins, lu-2026-microbial-proteins]
created: 2026-10-22
updated: 2026-10-23
---

# Beta-casein

**Definition:** "Beta-casein (CSN2) is the most abundant casein subtype in milk and a core structural
component of casein micelles, serving primarily to transport calcium, phosphorus, and amino acids"
([[guo-2026-milk-proteins]] §2.1, p. 4).

## Key Details

### Why the review sets β-casein aside

- "Conventional isolation and extraction from bovine milk remains substantially more cost-effective than
  biosynthetic production, given the protein's high natural abundance and well-established fractionation
  workflows. Precision fermentation therefore offers limited competitive advantage for this particular
  target. For that reason, it will not be discussed further here"
  ([[guo-2026-milk-proteins]] §2.1, p. 4; [[precision-fermentation]]).
- In human [[milk]], by contrast, "casein composition is dominated by β-casein" (§2.1, p. 4), and camel
  CSN1S1 is said to have an "overall protein composition more similar to human β-casein" (§2.1, p. 4;
  [[alpha-s1-casein]]).
- Despite the exclusion, the review's closing paragraph of §2 names β-casein among the proteins "closely
  related to human infant nutrition, digestive behavior, or immune regulation" for which "human-derived
  sequences generally hold higher functional development value" (§2 summary, p. 5).

> [!tension] Excluded from discussion, then analysed anyway
> §2.1 (p. 4) states that β-casein "will not be discussed further here" because conventional extraction
> from bovine milk is more cost-effective, yet §2's own summary (p. 5) recommends human-derived β-casein
> as a high-value target, and §5.1 (p. 13) gives a one-paragraph comparison of native and
> precision-fermented β-casein. The claims are not strictly incompatible — commercial advantage and scientific
> interest are different criteria — but the page records both rather than following only the exclusion
> (ingest observation).
> See [[contradictions#beta-casein-excluded-then-analysed]].

### Phosphorylation and self-assembly

- Within the [[casein-micelle]], β-casein is "though comparatively hypophosphorylated, modulates
  self-assembly kinetics and influences the release of bioactive peptides"
  ([[guo-2026-milk-proteins]] §5.1, p. 13; [[phosphorylation]]).
- This places it between αs2-casein, which "carries the highest degree of phosphorylation and
  consequently exhibits the greatest mineral-chelating capacity", and αs1-casein, the
  "highly calcium-sensitive" micellar scaffold (§5.1, p. 13).

### Native versus precision-fermented β-casein

- "A comparative study of native and recombinant β-casein demonstrated that, while the precision-
  fermented protein closely resembles its native counterpart at the monomeric structural level,
  systematic deviations in charge and colloidal behavior are apparent"
  ([[guo-2026-milk-proteins]] §5.1, p. 13).
- The recombinant protein "exhibits a lower absolute ζ-potential and an isoelectric point shifted upward
  from approximately 4.5 to approximately 5.5, altering solubility across a critical pH window and
  reducing calcium sensitivity" (§5.1, p. 13; [[isoelectric-point]]). The review gives no ζ-potential
  values — `not stated`.
- "Functionally, the recombinant variant gels earlier and forms stronger gels, suggesting potential
  suitability for high-calcium or rapid-gelation applications; nonetheless, the consequences of absent
  phosphorylation warrant further dedicated investigation" (§5.1, p. 13). No gel-strength or gelation-
  time figures are given — `not stated`.

## Quantitative Data

Every number below is reported by this review from a cited primary study; the review itself measured
nothing.

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Titer in a methylotrophic yeast | 700–1000 | mg/L | [[komagataella-phaffii]] | not stated | alcohol oxidase 1 promoter; largely intracellular | [[lu-2026-microbial-proteins]] §2.3.1, p. 9; Table 1, p. 6 |
| Titer in baker's yeast | 10 | mg/L | [[saccharomyces-cerevisiae]] | not stated | wild-type β-casein; O-glycosylation of about 7 kDa | [[lu-2026-microbial-proteins]] §2.3.1, p. 9; Table 1, p. 6 |
| Glycan added by an introduced N-glycosylation site | ~3.6 | kDa | [[komagataella-phaffii]] | not stated | phosphorylation unaffected | [[lu-2026-microbial-proteins]] §2.3.1, p. 9 |
| Isoelectric point of native bovine β-casein | approximately 4.5 | pH | bovine (native milk protein) | not stated | comparative study of native vs. precision-fermented β-casein; conditions not stated | [[guo-2026-milk-proteins]] §5.1, p. 13 |
| Isoelectric point of recombinant β-casein | approximately 5.5 | pH | not stated (production host not named in this section) | not stated | same comparative study; shifted upward from the native value | [[guo-2026-milk-proteins]] §5.1, p. 13 |

## Agreements & Contradictions

Register entries that involve this page:

- [[contradictions#beta-casein-excluded-then-analysed]]: tension (within one source); status open

### In [[lu-2026-microbial-proteins]] (§2.3.1, p. 9; Table 1, p. 6)

- **In [[komagataella-phaffii]]:** 700–1000 mg/L "driven by the alcohol oxidase 1 promoter…, although
  largely intracellular; introducing an N-linked glycosylation site added approximately 3.6 kDa of
  glycan without affecting phosphorylation". See [[glycosylation]], [[phosphorylation]].
- **In [[saccharomyces-cerevisiae]]:** "wild-type β-casein was expressed at around 10 mg/L and
  exhibited O-glycosylation of about 7 kDa" — a seventyfold gap between the two yeasts, with the
  glycosylation pattern differing as well.
- Both figures are reported without conditions beyond the promoter (ingest observation;
  [[extracted/lu-2026-microbial-proteins/gaps.md|gaps]] item 9).

## Relationships

- **is-a** [[casein]] — the most abundant casein subtype in milk (§2.1, p. 4)
- **part-of** [[casein-micelle]] — a core structural component (§2.1, p. 4)
- **part-of** [[milk]] protein composition; dominant among human-milk caseins (§2.1, p. 4)
- **regulated-by** [[phosphorylation]], a form of [[post-translational-modification]]; β-casein is
  comparatively hypophosphorylated (§5.1, p. 13)
- **measured-by** [[isoelectric-point]] — the native/recombinant difference is reported as a pI shift
  (§5.1, p. 13)
- **contrasts-with** [[alpha-s1-casein]] — β-casein dominates human-milk casein where CSN1S1 is a trace
  component (§2.1, p. 4)
- **used-in-process** [[precision-fermentation]] — assessed as offering limited competitive advantage
  (§2.1, p. 4)

## Sources

- [[guo-2026-milk-proteins]] (`rational design milk proteins.pdf`): §2.1, p. 4; §2 summary, p. 5;
  §5.1, p. 13
- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §2.3.1, p. 9; Table 1, p. 6
