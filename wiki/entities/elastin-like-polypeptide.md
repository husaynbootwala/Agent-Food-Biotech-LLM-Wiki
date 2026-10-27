---
title: "Elastin-like polypeptide"
type: entity
category: gene-protein
aliases: ["ELP", "ELPs", "rhELP", "elastin-like polypeptides"]
sources: [lu-2026-microbial-proteins]
created: 2026-10-23
updated: 2026-10-26
---

# Elastin-like polypeptide

**Definition:** "A class of genetically engineered biopolymers characterized by repetitive amino-acid
sequences that exhibit unique thermoresponsive behavior through inverse transition cycling (ITC)",
valued for "exceptional biocompatibility, tunable physicochemical properties, and ability to undergo
reversible phase separation in response to environmental stimuli"
([[lu-2026-microbial-proteins]] §2.3.3, p. 10). Figure 2 gives the sequence of the modelled example as
(VPGVG)60 (Fig. 2 caption, p. 3).

## Key Details

### It is designed, not borrowed

Unlike every other protein in the review, an ELP is not a natural food or animal protein expressed in a
microbe: it is a repeat polymer written to specification. That is why the review places it in the
structuring class on the strength of its material behaviour rather than a dairy or meat precedent
(§2.3.3, p. 10; ingest inference).

### Production ([[lu-2026-microbial-proteins]] §2.3.3, p. 10; Table 1, p. 6)

The bottleneck the review names is not expression but scale: "the transition from laboratory research
to industrial-scale production has been hindered by limitations in both expression and purification
efficiency". The reported solution is an integrated bioprocess in [[escherichia-coli]]:

- "systematic optimization of induction parameters, including temperature, optical density (OD600), and
  inducer concentration, through response surface methodology (RSM) initially achieved a shake-flask
  titer of 990 mg/L" — see [[response-surface-methodology]];
- "subsequent scale-up to automated bioreactor systems (5 L, 200 L, and 500 L) employing high-cell-density
  fermentation strategies further enhanced production, with rhELP titers exceeding 5000 mg/L,
  demonstrating robust scalability compatible with industrial manufacturing requirements".

This is the only result in the review carried past bench scale to 200-L and 500-L vessels, which makes
it the review's clearest counter-example to its own complaint that "shake-flask data are often poorly
predictive of fermenter performance" (§3.4, p. 16; ingest observation). See [[fermentation-scale-up]].

### Food application is prospective ([[lu-2026-microbial-proteins]] §2.3.3, p. 10)

Elastin "collaborates with collagen to maintain skin elasticity and firmness", declines with age, and is
"widely used in antiaging cosmetics". The food case is explicitly forward-looking: incorporating
bioactive ELP "into beverages, supplements, or functional foods could support endogenous elastin
synthesis", aligning with demand for ingestible beauty products, "However, challenges remain in
achieving oral bioavailability, maintaining bioactivity during processing, and establishing regulatory
frameworks for such functional ingredients." No approval is named in any jurisdiction (ingest
observation).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Titer of recombinant human ELP | > 5000 | mg/L | [[escherichia-coli]] | pilot | automated bioreactors at 5, 200 and 500 L; high-cell-density fermentation | [[lu-2026-microbial-proteins]] §2.3.3, p. 10; Table 1, p. 6 |
| Titer before scale-up | 990 | mg/L | [[escherichia-coli]] | flask | shake flask; induction temperature, OD600 and inducer concentration optimized by RSM | [[lu-2026-microbial-proteins]] §2.3.3, p. 10 |

## Relationships

- **produced-by** [[escherichia-coli]]
- **part-of** the structuring and texturizing class of [[alternative-protein]]
- **uses** [[response-surface-methodology]], [[fermentation-scale-up]]
- **contrasts-with** [[collagen]] (a natural structural protein, where this is a designed repeat
  polymer)
- **used-in-process** [[precision-fermentation]]

## Sources

- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §2.3.3, p. 10; §3.4, p. 16;
  Table 1, p. 6; Fig. 2, p. 3
