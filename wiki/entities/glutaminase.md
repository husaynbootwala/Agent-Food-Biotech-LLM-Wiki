---
title: "Glutaminase"
type: entity
category: enzyme
aliases: []
sources: [wu-2026-food-enzymes]
engineering_approach: [Semi-rational design, Rational design]
created: 2026-10-16
updated: 2026-10-23
---

# Glutaminase

**Definition:** An enzyme whose engineering the review uses to show that consensus sequence analysis works
best when combined with structure-based stability prediction ([[wu-2026-food-enzymes]] §2.1, p. 3).

## Profile

| Field | Value |
|---|---|
| EC number | not stated |
| Source organism | not stated (§2.1, p. 3) |
| Mutations | mPG-5M: A79S/T97V/S108P/N154D/L156Y (five substitutions) (§2.1, p. 3) |
| Screening or selection method | consensus sites pre-selected from a multiple sequence alignment (ClustalX, ESPript 3.0), then stability prediction with FoldX, DynaMut2 and FireProt (§2.1, p. 3) |
| Library size | not stated; the workflow is described as pre-selection rather than library screening (§2.1, p. 3) |
| Rounds | not stated |
| Measured improvements | 55.1-fold increase in half-life (t1/2) at 60 °C (§2.1, p. 3) |
| Approach combination | two stages: [[consensus-sequence-design]] identifies candidate positions from evolutionary conservation, then computational structural assessment ranks them; the review calls this "the synergy of combining consensus analysis with computational structural assessments" (§2.1, p. 3) |
| Source wording | "first used ClustalX and ESPript 3.0 for multiple sequence alignment to pre-select potential consensus mutation sites … employed computational tools like FoldX, DynaMut2, and FireProt for in-depth stability prediction" (§2.1, p. 3) |
| Classification rationale | `Semi-rational design` for the consensus-then-structure workflow (conservation narrows the search, structure ranks it); `Rational design` is also listed because the final five substitutions were chosen by explicit energy calculation, not screening (ingest inference) |

## Key Details

### In [[wu-2026-food-enzymes]] (§2.1, p. 3)

- The review's reasoning for consensus design in food: enzymes often work hot for long periods to raise
  reaction rates and suppress microbial growth, so an unstable enzyme inactivates quickly and raises costs,
  however high its initial activity (§2.1, p. 3).
- It also states the limit of pure consensus analysis: it ignores residue–residue interactions and structural
  context, so mutations chosen on conservation alone may reduce catalytic efficiency, especially near active
  sites (§2.1, p. 3). This is the stated reason for combining it with structure-based prediction.
- The 55.1-fold half-life gain is the largest stability improvement reported in the review
  (ingest observation).
- Glutaminase also appears as a [[molecular-docking|docking]] application for [[discovery-studio]] (Table 3, p. 7), but this
  attribution is uncertain.

> [!uncertain] Glutaminase as a Discovery Studio docking application
> Table 3 lists [[discovery-studio]] docking applied to "Glutaminase (Wang et al., 2021)"
> ([[wu-2026-food-enzymes]] Table 3, p. 7), while the text says the same reference used Discovery Studio
> on "glutamine transaminase TGm1 from Streptomyces mobaraenesis" (§3.2.1, p. 9), i.e. on
> [[transglutaminase]]. The Table 3 label is most likely an error (ingest inference), so both the
> docking application above and the "uses [[discovery-studio]]" relationship on this page are uncertain.
> See [[contradictions#wu-wang-2021-glutaminase-versus-transglutaminase]].

## Variants

| Variant | Mutations or genotype | Parent | Approach | Measured change | Conditions & scale | Source |
|---|---|---|---|---|---|---|
| mPG-5M | A79S/T97V/S108P/N154D/L156Y | wild-type glutaminase (not further identified) | Semi-rational: consensus pre-selection + computational stability prediction | half-life (t1/2) 55.1-fold increase | 60 °C; in vitro | [[wu-2026-food-enzymes]] §2.1, p. 3 |

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Half-life (t1/2) of mPG-5M | 55.1 | -fold increase | not stated | in vitro | 60 °C; not stated | [[wu-2026-food-enzymes]] §2.1, p. 3 |

## Agreements & Contradictions

Register entries that involve this page:
- [[contradictions#wu-wang-2021-glutaminase-versus-transglutaminase]]: contradiction (within one source); status open

## Relationships

- **is-a** example of [[consensus-sequence-design]]
- **uses** [[foldx]] (stability prediction), [[discovery-studio]] (docking application per Table 3, p. 7;
  uncertain — see [[contradictions#wu-wang-2021-glutaminase-versus-transglutaminase]])
- **measured-by** [[half-life]]
- **improves** thermostability — see [[stability-activity-tradeoff]]

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §2.1, p. 3; Table 3, p. 7
