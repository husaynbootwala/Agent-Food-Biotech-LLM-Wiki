---
title: "Geranyl pyrophosphate"
type: entity
category: compound-metabolite
aliases: ["GPP", "geranyl diphosphate"]
sources: [chen-2020-terpenoid-flavor]
created: 2026-10-27
updated: 2026-10-27
---

# Geranyl pyrophosphate

**Definition:** The C10 prenyl precursor, made by condensing [[isopentenyl-pyrophosphate]] with
[[dimethylallyl-pyrophosphate]], from which the monoterpenoids are cyclized
([[chen-2020-terpenoid-flavor]] §Diversification of Terpenoid Structures, p. 3; Fig. 2, p. 4).

## Key Details

### In [[chen-2020-terpenoid-flavor]]

- **Its scarcity is the review's explanation for why monoterpenoids lag.** "GPP (C10) and GGPP (C20)
  are not as readily available as FPP (C15), imposing a major constraint on pathway flux", which is why
  no monoterpenoid result approaches theoretical yield (§OUTLOOK, p. 8). The recommended remedy is
  "enzyme screening and optimization of GPP and GGPP synthases".
- **Raising it is an enzyme-engineering problem, not an expression problem.** The ispA S81F mutation
  makes the *E. coli* enzyme "accumulate more GPP instead of FPP", and with cineole and linalool
  synthase expression also optimized it gave 1,8-cineole and linalool in one batch
  (§Translational…, p. 6). Several Table 2 strategies read simply "increase GPP" (Table 2, p. 3).
- **[[neryl-pyrophosphate]] is the orthogonal alternative.** Because the yeast FPP synthase "cannot
  metabolize NPP", routing monoterpenoid synthesis through NPP instead of GPP avoids competition for
  the GPP pool (§Diversification…, p. 3).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| 1,8-Cineole and linalool after ispA S81F plus synthase optimization | 635; 505 | mg/L | [[escherichia-coli]] | not stated | batch process; Table 2 gives 653 mg/L for 1,8-cineole | [[chen-2020-terpenoid-flavor]] §Translational…, p. 6 |
| Monoterpenoid titer when both NPP and GPP are available | 2 to 3 | -fold | [[saccharomyces-cerevisiae]] | not stated | vs. GPP alone | [[chen-2020-terpenoid-flavor]] §Diversification…, p. 3 |

> [!contradiction] The 1,8-cineole titer differs between the text and Table 2
> [[chen-2020-terpenoid-flavor]] gives 635 mg/L in the text (§Translational…, p. 6) and 653 mg/L in
> Table 2 (p. 3) for the same study. See
> [[contradictions#cineole-titer-text-vs-table-chen-2020]].

## Agreements & Contradictions

Register entries that involve this page:
- [[contradictions#cineole-titer-text-vs-table-chen-2020]]: contradiction (within one source); status open

## Relationships

- **produced-by** [[prenyltransferase]] (GPPS; and ispA, whose S81F variant shifts it toward GPP)
- **substrate-of** [[terpene-synthase]] (monoterpene synthases)
- **contrasts-with** [[neryl-pyrophosphate]] (the cis isomer used to build orthogonal routes)
- **part-of** [[terpenoid]] biosynthesis

## Sources

- [[chen-2020-terpenoid-flavor]] (`12 terpenoid flavor and fragrance.pdf`): §Diversification of
  Terpenoid Structures, p. 3; §Translational and Post-Translational Control…, p. 6; §OUTLOOK, p. 8;
  Table 2, p. 3; Fig. 2, p. 4
