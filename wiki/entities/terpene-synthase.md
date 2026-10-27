---
title: "Terpene synthase"
type: entity
category: enzyme
aliases: ["terpene cyclase", "monoterpene synthase", "sesquiterpene synthase", "diterpene synthase"]
sources: [chen-2020-terpenoid-flavor]
engineering_approach: [Rational design, Semi-rational design, Natural/unengineered]
created: 2026-10-27
updated: 2026-10-27
---

# Terpene synthase

**Definition:** The enzyme class that converts the prenyl diphosphate precursors into terpenes:
"these prenyl diphosphate backbones undergo dephosphorylation to form terpenes, which are catalyzed by
terpene synthases or cyclases", classified by product size into monoterpene (C10), sesquiterpene (C15)
and diterpene (C20) synthases ([[chen-2020-terpenoid-flavor]] §Diversification of Terpenoid
Structures, p. 3).

## Profile

| Field | Value |
|---|---|
| EC number | not stated |
| Source organism | many, and the review treats the choice as the main variable: *Catharanthus roseus* (geraniol synthase), *Salvia fruticosa* (SfCinS1, 1,8-cineole), *Citrus limon* (ClLimS, limonene), *Sideritis pomifera* (SpSabS, sabinene), *Coniophora puteana* (β-copaene and cubebol), *Agrocybe aegerita* (viridiflorol) ([[chen-2020-terpenoid-flavor]] §Diversification…, pp. 3–4; §Translational…, p. 6) |
| Mutations | SfCinS1 F571 identified as the NPP/GPP selectivity residue; the analogous ClLimS H570Y and SpSabS H561F made 2- and 2.5-fold more active with NPP (§Translational…, p. 6). No other point mutation is given |
| Screening or selection method | screening natural diversity in a precursor-rich host: 9 geraniol synthases from various hosts compared, and an *E. coli* strain overexpressing the nonmevalonate pathway used as a discovery platform for fungal synthases (§Diversification…, pp. 3–4; §Translational…, p. 6) |
| Library size | not stated as a library; the stated search sets are 9 geraniol synthases, and CrtE/CrtB/CrtI from 9, 5 and 7 hosts for the carotenogenic steps (§Translational…, p. 6) |
| Rounds | not stated |
| Measured improvements | more than 10-fold spread in geraniol titer across 9 synthases; 2- and 2.5-fold activity gains on NPP from the two selectivity mutations; 215 mg/L β-copaene and 497 mg/L cubebol and 25.7 g/L viridiflorol from newly discovered synthases (§Diversification…, p. 4; §Translational…, p. 6; Table 2, p. 3) |
| Approach combination | the review's sequence is: engineer the host for precursor supply first, screen natural synthases in it, then make rational point mutations guided by sequence alignment to a residue whose role was established in a homologue (§Diversification…, pp. 3–4; §Translational…, p. 6) |
| Source wording | "amazingly polyvalent enzymes which transform the same substrate to largely different products"; "terpene synthases have low catalytic efficiency" and "they are often the bottleneck enzyme along the biosynthetic pathway"; "engineering terpene synthases is indispensable to boost up the pathway productivity" (§Diversification…, pp. 3–4) |
| Classification rationale | `Natural/unengineered` for the discovery work, which screens wild synthases rather than engineering them; `Rational design` and `Semi-rational design` for the selectivity mutations, which are single substitutions chosen by sequence alignment to a residue identified in a homologue, not by library screening (§Translational…, p. 6) (ingest inference) |

## Key Details

### In [[chen-2020-terpenoid-flavor]]

- **It is the review's named bottleneck.** "Generally, terpene synthases have low catalytic efficiency" and "they are often the bottleneck
  enzyme along the biosynthetic pathway" (§Diversification…, p. 4).
- **Its function cannot be predicted from its sequence, and the review says so plainly.** "Certain
  similarity of the binding pocket is expected such as the aspartate rich (DDxxD) region, and yet a
  minor mutation near the active site can result in a totally different product being formed. This
  renders functional assignment of terpene synthases, a daunting task and limiting the possibility of
  in silico screening to find the best enzymes until such time as the fine details of
  structure−function relationships have been clearly established" (§Diversification…, p. 4). A
  "computer-aided predictive framework has been established to predict the activity of terpene
  synthases, although the scope is limited to several successful cases". See [[sequence-function-gap]].
- **The way round the prediction problem is a better screening host.** "Platform organisms with
  elevated isoprenoid precursor supply have been engineered to facilitate the discovery of terpene
  synthases, expanding the repository of terpenes and terpene synthases" — the route to the
  [[beta-copaene]], [[cubebol]] and [[viridiflorol]] synthases (§Diversification…, pp. 3–4).
- **Natural diversity outperformed engineering for geraniol**: across 9 geraniol synthases from
  various hosts "the geraniol titers differ by more than 10-fold", and the review names the one from
  *Catharanthus roseus* as the "more active geraniol synthase (GES)" it identified
  (§Translational…, p. 7).
- **Substrate selectivity is engineerable at one residue.** The F571 finding in SfCinS1 transferred by
  alignment to two other synthases, shifting both toward [[neryl-pyrophosphate]] (§Translational…,
  p. 6) — the enabling step for the orthogonal NPP routes.
- **Product inhibition compounds the low activity**: "an in vitro study has suggested sesquiterpene
  synthase is subjected to product inhibition, further exacerbating its poor kinetics"
  (§Diversification…, p. 4).

## Variants

| Variant | Mutations or genotype | Parent | Approach | Measured change | Conditions & scale | Source |
|---|---|---|---|---|---|---|
| ClLimS (H570Y) | H570Y | *Citrus limon* limonene synthase | Rational design | 2-fold more active with NPP | in vitro; conditions not stated | [[chen-2020-terpenoid-flavor]] §Translational…, p. 6 |
| SpSabS (H561F) | H561F | *Sideritis pomifera* sabinene synthase | Rational design | 2.5-fold more active with NPP | in vitro; conditions not stated | [[chen-2020-terpenoid-flavor]] §Translational…, p. 6 |
| SfCinS1 (F571 probed) | mutagenesis at F571 | *Salvia fruticosa* 1,8-cineole synthase | Semi-rational design | identified the residue governing NPP vs. GPP selectivity; no fold-change printed | in vitro; conditions not stated | [[chen-2020-terpenoid-flavor]] §Translational…, p. 6 |

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Spread of geraniol titer across 9 geraniol synthases | more than 10 | -fold | not stated | not stated | GESs from various hosts | [[chen-2020-terpenoid-flavor]] §Translational…, p. 6 |
| Activity of ClLimS H570Y and SpSabS H561F with NPP | 2; 2.5 | -fold | n/a (purified synthases) | in vitro | residue analogous to SfCinS1 F571; conditions not stated | [[chen-2020-terpenoid-flavor]] §Translational…, p. 6 |
| Limonene production increase from an additional limonene synthase gene | ∼40 | % | not stated | not stated | target from PCA of targeted proteomics | [[chen-2020-terpenoid-flavor]] §Diversification…, p. 4 |

## Relationships

- **catalyzes** the conversion of [[geranyl-pyrophosphate]], [[neryl-pyrophosphate]],
  [[farnesyl-pyrophosphate]] and [[geranylgeranyl-pyrophosphate]] to terpenes
- **produces** [[limonene]], [[linalool]], [[geraniol]], [[1-8-cineole]], [[beta-copaene]],
  [[cubebol]], [[viridiflorol]], [[beta-farnesene]], [[bisabolol]]
- **expressed-in** [[escherichia-coli]], [[saccharomyces-cerevisiae]]
- **part-of** [[terpenoid]] biosynthesis
- **improves** [[titer]]

## Sources

- [[chen-2020-terpenoid-flavor]] (`12 terpenoid flavor and fragrance.pdf`): §Diversification of
  Terpenoid Structures, pp. 3–4; §Translational and Post-Translational Control…, p. 6; §OUTLOOK, p. 8;
  Table 2, p. 3; Fig. 2, p. 4
