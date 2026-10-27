---
title: "Prenyltransferase"
type: entity
category: enzyme
aliases: ["GPP synthase", "FPP synthase", "GGPP synthase", "cis-prenyltransferase", "trans-prenyltransferase"]
sources: [chen-2020-terpenoid-flavor]
engineering_approach: [Rational design, Natural/unengineered]
created: 2026-10-27
updated: 2026-10-27
---

# Prenyltransferase

**Definition:** The enzyme class that condenses [[isopentenyl-pyrophosphate]] and
[[dimethylallyl-pyrophosphate]] into the larger prenyl precursors: "IPP and DMAPP are first condensed
by prenyltransferases to form larger isoprenoid precursors, such as GPP, FPP, and GGPP"
([[chen-2020-terpenoid-flavor]] Fig. 2 caption, p. 4).

## Profile

| Field | Value |
|---|---|
| EC number | not stated |
| Source organism | *E. coli* (ispA), *S. cerevisiae* (erg20), and the cis-prenyltransferases "discovered in the trichrome of tomatoes" ("trichrome" as printed, for trichome); the carotenogenic GGPP synthase CrtE was screened from *Pantoea ananatis* among nine hosts ([[chen-2020-terpenoid-flavor]] §Diversification…, p. 3; §Translational…, p. 6) |
| Mutations | ispA S81F — "Ser81 to Phe (S81F) mutation was introduced to ispA, enabling the enzyme to accumulate more GPP instead of FPP" (§Translational…, p. 6). No other mutation is given |
| Screening or selection method | screening homologues across hosts rather than mutagenesis: CrtE from 9 hosts (with CrtB from 5 and CrtI from 7) in the lycopene work (§Translational…, p. 6) |
| Library size | not stated as a library; the stated search set is 9 CrtE homologues |
| Rounds | not stated |
| Measured improvements | ispA S81F contributed to 635 mg/L 1,8-cineole and 505 mg/L linalool in one batch; CrtE/CrtB/CrtI screening gave 22-fold more lycopene in yeast and a 118 mg/L three-host combination in a host the review does not name; peptide-tag fusion of Idi to CrtE added 58% (§Translational…, pp. 6–7) |
| Approach combination | one rational point mutation to shift chain-length specificity (ispA S81F), otherwise homologue screening; the fusion work is post-translational and is recorded on [[enzyme-fusion]] (§Translational…, pp. 6–7) |
| Source wording | "The majority of terpenoid precursors are synthesized by trans-prenyltransferases. Interestingly, cis-prenyltransferases that synthesize NPP, Z,E-FPP, or Z,Z-FPP were discovered in the trichrome of tomatoes" — "trichrome" is as printed, for trichome ([[extracted/chen-2020-terpenoid-flavor/gaps.md|gaps]] item 12) — "providing additional sources to diversify the terpenoid backbones" (§Diversification…, p. 3) |
| Classification rationale | `Rational design` for ispA S81F, a single designed substitution with a stated mechanistic aim; `Natural/unengineered` for the homologue screening and for the cis-prenyltransferases, which are used as found (ingest inference) |

## Key Details

### In [[chen-2020-terpenoid-flavor]]

- **It sets the chain length, and so decides the product class.** GPPS gives C10, FPPS C15, GGPPS C20
  and the carotenoids; the enzyme is therefore the branch point between every product family in Fig. 2
  (p. 4).
- **It also competes with the product.** The yeast FPP synthase erg20 drains the GPP pool, which is
  why the 1.68 g/L geraniol result required "enzyme screening and engineering of geraniol synthase and
  erg20" (Table 2, p. 3), and why shifting ispA toward GPP with S81F raised monoterpenoid output
  (§Translational…, p. 6).
- **The cis enzymes are a way out of that competition.** Because "the endogenous yeast FPP synthase
  cannot metabolize NPP", NPPS-based routes avoid the competition entirely and raised limonene 6-fold
  (§Diversification…, p. 3). The cis enzymes themselves were "discovered in the trichrome of tomatoes"
  (p. 3; "trichrome" as printed). See [[neryl-pyrophosphate]].
- **Its supply of C10 and C20 precursors is the review's closing diagnosis**: "GPP (C10) and GGPP (C20)
  are not as readily available as FPP (C15) … Enzyme screening and optimization of GPP and GGPP
  synthases may help to unblock the situation" (§OUTLOOK, p. 8).
- **Tuning it translationally worked on its own**: 1.12 g/L geraniol from "RBS tuning of GPPS" with no
  other change recorded (Table 2, p. 3). See [[ribosome-binding-site]].

## Variants

| Variant | Mutations or genotype | Parent | Approach | Measured change | Conditions & scale | Source |
|---|---|---|---|---|---|---|
| ispA (S81F) | S81F | *E. coli* ispA (FPP synthase) | Rational design | accumulates more GPP instead of FPP; contributed to 635 mg/L 1,8-cineole and 505 mg/L linalool | batch process; other conditions not stated | [[chen-2020-terpenoid-flavor]] §Translational…, p. 6 |

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| 1,8-Cineole and linalool after ispA S81F plus synthase optimization | 635; 505 | mg/L | [[escherichia-coli]] | not stated | batch process; Table 2 gives 653 mg/L for 1,8-cineole | [[chen-2020-terpenoid-flavor]] §Translational…, p. 6 |
| Geraniol titer from RBS tuning of GPPS alone | 1.12 | g/L | [[escherichia-coli]] | not stated | carbon source not printed | [[chen-2020-terpenoid-flavor]] Table 2, p. 3 |
| Lycopene improvement from CrtE/CrtB/CrtI screening across three hosts | 22 | -fold | [[saccharomyces-cerevisiae]] | not stated | more active enzyme variants | [[chen-2020-terpenoid-flavor]] §Translational…, p. 6 |


## Agreements & Contradictions

Register entries that involve this page:
- [[contradictions#cineole-titer-text-vs-table-chen-2020]]: contradiction (within one source); status open

## Relationships

- **catalyzes** the condensation of [[isopentenyl-pyrophosphate]] with
  [[dimethylallyl-pyrophosphate]]
- **produces** [[geranyl-pyrophosphate]], [[neryl-pyrophosphate]], [[farnesyl-pyrophosphate]],
  [[geranylgeranyl-pyrophosphate]]
- **expressed-in** [[escherichia-coli]], [[saccharomyces-cerevisiae]]
- **part-of** [[terpenoid]] biosynthesis
- **used-by** [[terpene-synthase]] (which takes its products as substrates)

## Sources

- [[chen-2020-terpenoid-flavor]] (`12 terpenoid flavor and fragrance.pdf`): §Diversification of
  Terpenoid Structures, p. 3; §Translational and Post-Translational Control…, pp. 6–7; §OUTLOOK, p. 8;
  Table 2, p. 3; Fig. 2, p. 4
