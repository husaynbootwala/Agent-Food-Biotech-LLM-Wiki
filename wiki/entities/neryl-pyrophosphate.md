---
title: "Neryl pyrophosphate"
type: entity
category: compound-metabolite
aliases: ["NPP", "neryl diphosphate"]
sources: [chen-2020-terpenoid-flavor]
created: 2026-10-27
updated: 2026-10-27
---

# Neryl pyrophosphate

**Definition:** The cis isomer of [[geranyl-pyrophosphate]], made by a cis-prenyltransferase (NPPS) and
used to build monoterpenoid routes that do not compete with the host's own prenyl metabolism
([[chen-2020-terpenoid-flavor]] §Diversification of Terpenoid Structures, p. 3; Fig. 2, p. 4).

## Key Details

### In [[chen-2020-terpenoid-flavor]]

- **It was found in plants, not designed.** "cis-prenyltransferases that synthesize NPP, Z,E-FPP, or
  Z,Z-FPP were discovered in the trichrome of tomatoes" — printed "trichrome" for "trichome"
  ([[extracted/chen-2020-terpenoid-flavor/gaps.md|gaps]] item 12) — ", providing additional sources to diversify the
  terpenoid backbones" (§Diversification…, p. 3).
- **Its value is orthogonality.** "Since the endogenous yeast FPP synthase cannot metabolize NPP,
  incorporating the orthogonal pathway reduced carbon loss by avoiding the competition from FPP
  synthase and effectively improved the titer of limonene by 6-fold to nearly 1 g/L" (p. 3).
- **Using it requires re-engineering the synthases.** Monoterpene synthases prefer GPP, so substrate
  selectivity had to be shifted: mutagenesis of 1,8-cineole synthase from *Salvia fruticosa* showed
  "substrate selectivity between NPP and GPP was attributed to the residue Phe571", and the analogous
  mutations in limonene and sabinene synthases (ClLimS H570Y, SpSabS H561F) made them 2- and 2.5-fold
  more active with NPP (§Translational…, p. 6). These mutations are recorded on [[terpene-synthase]].
- **Three Table 2 rows use it**: limonene at 0.9 g/L and at 166 mg/L, and sabinene at 113 mg/L, all in
  [[saccharomyces-cerevisiae]] (Table 2, p. 3).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Limonene titer improvement from the orthogonal NPP route | 6 | -fold, to nearly 1 g/L | [[saccharomyces-cerevisiae]] | not stated | FPP synthase cannot metabolize NPP | [[chen-2020-terpenoid-flavor]] §Diversification…, p. 3 |
| Activity of ClLimS H570Y and SpSabS H561F with NPP | 2; 2.5 | -fold | n/a (purified synthases) | not stated | residue analogous to SfCinS1 F571 | [[chen-2020-terpenoid-flavor]] §Translational…, p. 6 |
| Monoterpenoid titer with both NPP and GPP available | 2 to 3 | -fold | [[saccharomyces-cerevisiae]] | not stated | vs. GPP only | [[chen-2020-terpenoid-flavor]] §Diversification…, p. 3 |

## Relationships

- **produced-by** [[prenyltransferase]] (NPPS, a cis-prenyltransferase)
- **substrate-of** [[terpene-synthase]] (after selectivity engineering)
- **contrasts-with** [[geranyl-pyrophosphate]]
- **part-of** [[terpenoid]] biosynthesis

## Sources

- [[chen-2020-terpenoid-flavor]] (`12 terpenoid flavor and fragrance.pdf`): §Diversification of
  Terpenoid Structures, p. 3; §Translational and Post-Translational Control…, p. 6; Table 2, p. 3;
  Fig. 2, p. 4
