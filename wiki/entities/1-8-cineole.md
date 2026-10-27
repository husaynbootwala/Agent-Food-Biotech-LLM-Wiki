---
title: "1,8-Cineole"
type: entity
category: compound-metabolite
aliases: ["eucalyptol", "cineole"]
sources: [chen-2020-terpenoid-flavor]
created: 2026-10-27
updated: 2026-10-27
---

# 1,8-Cineole

**Definition:** A cyclic C10 monoterpene ether made in *E. coli* from [[geranyl-pyrophosphate]] by
cineole synthase, and the product whose reported titer the review states two different ways
([[chen-2020-terpenoid-flavor]] Table 2, p. 3; §Translational and Post-Translational Control…, p. 6).

## Key Details

### In [[chen-2020-terpenoid-flavor]]

- **Two levers were pulled together**: "increase GPP and increase copy number of cineole synthase"
  (Table 2, p. 3), the GPP increase coming from the ispA S81F mutation that makes the *E. coli*
  prenyltransferase "accumulate more GPP instead of FPP" (§Translational…, p. 6).
- **Its synthase is the source of a transferable design rule.** Mutagenesis of 1,8-cineole synthase
  from *Salvia fruticosa* (SfCinS1) showed "substrate selectivity between NPP and GPP was attributed
  to the residue Phe571"; the analogous residues in limonene and sabinene synthases were then mutated
  to shift them toward [[neryl-pyrophosphate]] (§Translational…, p. 6). Recorded on
  [[terpene-synthase]].
- **The titer is reported inconsistently within the source**: 635 mg/L in the text, 653 mg/L in
  Table 2, both for the same study.

> [!contradiction] The 1,8-cineole titer differs between the text and Table 2
> [[chen-2020-terpenoid-flavor]] gives "a total of 635 mg/L 1,8-cineole and 505 mg/L linalool … in a
> batch process" (§Translational…, p. 6), while Table 2 (p. 3) gives 653 mg/L. Both cite the same
> study and the linalool figure agrees, so only this number is in doubt.
> See [[contradictions#cineole-titer-text-vs-table-chen-2020]].

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Titer (Table 2) | 653 | mg/L | [[escherichia-coli]] | not stated | glucose; increase GPP and cineole synthase copy number | [[chen-2020-terpenoid-flavor]] Table 2, p. 3 |
| Titer (body text) | 635 | mg/L | [[escherichia-coli]] | not stated | batch process; ispA S81F; both synthases optimized | [[chen-2020-terpenoid-flavor]] §Translational…, p. 6 |

## Agreements & Contradictions

Register entries that involve this page:
- [[contradictions#cineole-titer-text-vs-table-chen-2020]]: contradiction (within one source); status open

## Relationships

- **produced-by** [[terpene-synthase]] (cineole synthase; SfCinS1 from *Salvia fruticosa*)
- **produced-by** [[escherichia-coli]]
- **is-a** monoterpenoid, from [[geranyl-pyrophosphate]]
- **part-of** [[terpenoid]]

## Sources

- [[chen-2020-terpenoid-flavor]] (`12 terpenoid flavor and fragrance.pdf`): §Translational and
  Post-Translational Control…, p. 6; Table 2, p. 3; Fig. 2, p. 4
