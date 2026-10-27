---
title: "Isoprenoid alcohol pathway"
type: entity
category: pathway
aliases: ["artificial isoprenoid alcohol pathway", "alternative pathway 1", "alternative pathway 2", "IUP"]
sources: [chen-2020-terpenoid-flavor]
created: 2026-10-27
updated: 2026-10-27
---

# Isoprenoid alcohol pathway

**Definition:** Two artificial routes that reach the C5 terpenoid precursors by phosphorylating an
isoprenoid alcohol twice, bypassing both natural pathways: dimethylallyl alcohol → DMAPP (alternative
pathway 1) and isopentenol → IPP (alternative pathway 2)
([[chen-2020-terpenoid-flavor]] §Pathway Design, p. 2; Table 1, p. 2; Fig. 1, p. 2).

## Key Details

### In [[chen-2020-terpenoid-flavor]]

- **Where the idea came from.** Natural mevalonate variants "bifurcation from either MVA or MVAP …
  identified in Archaea and Chloroflexi bacteria" showed that the lower pathway is malleable, and
  "these pathway diversifications have inspired researchers to design and validate artificial
  biosynthetic pathways from isoprenoid alcohol to produce IPP and DMAPP" (§Pathway Design, p. 2).
- **Two demonstrations.** Lund et al. fed dimethylallyl alcohol (DMAA) or isopentenol (ISO) directly
  into *E. coli* medium, "which were further phosphorylated to DMAPP or IPP by two kinases, PhoN and
  IPK, respectively"; "the 5 mM alcohol precursor has been converted to ∼200 mg/L lycopene … which is
  approximately 60% conversion rate". Clomburg et al. instead made the alcohol in the cell, from
  acetyl-coA via DMAA, and produced 0.6 g/L [[geraniol]] from 40 g/L glycerol (§Pathway Design, p. 2;
  §, p. 3). Fig. 1 also names ThiM on the DMAA branch, which the text does not mention.
- **It is the most and the least attractive route at once.** Alternative pathway 2 is the shortest
  (2 steps against 6, 7 and 8) and the only one of the four with carbon efficiency 1 and no redox cost
  (comparison across all four columns of Table 1; ingest observation) (Table 1, p. 2) — but "the
  pathway uses isopentenol as a pathway substrate and is therefore dependent on a petrochemical
  feedstock. While the specific energy requirements of the synthesis pathway appear favorable, the use
  of a petrochemical substrate is not really a sustainable situation" (p. 3). Alternative pathway 1,
  which builds the alcohol from acetyl-coA, needs 8 steps, more than either natural route.
- **Its own bottleneck is already visible**: "DMAA was also accumulated, suggesting the kinases that
  phosphorylate DMAA could be rate-limiting" (p. 3).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Enzymatic steps, alternative pathway 1 (acetyl-coA → DMAPP) | 8 | steps | n/a (pathway accounting) | not stated | carbon efficiency 0.83; −2 ATP; −2 NAD(P)H; CoA required | [[chen-2020-terpenoid-flavor]] Table 1, p. 2 |
| Enzymatic steps, alternative pathway 2 (isopentenol → IPP) | 2 | steps | n/a (pathway accounting) | not stated | carbon efficiency 1; −2 ATP; redox balance 0; cofactor cell printed empty | [[chen-2020-terpenoid-flavor]] Table 1, p. 2 |
| Lycopene from 5 mM fed prenyl alcohol | ∼200 | mg/L | [[escherichia-coli]] | not stated | LB media; ∼60% conversion | [[chen-2020-terpenoid-flavor]] §Pathway Design, p. 2; Table 2, p. 3 |
| Geraniol from the acetyl-coA → DMAA route | 0.6 | g/L | [[escherichia-coli]] | not stated | from 40 g/L glycerol | [[chen-2020-terpenoid-flavor]] §Pathway Design, p. 2; Table 2, p. 3 |

## Relationships

- **produces** [[isopentenyl-pyrophosphate]], [[dimethylallyl-pyrophosphate]]
- **contrasts-with** [[mevalonate-pathway]], [[methylerythritol-phosphate-pathway]]
- **part-of** [[terpenoid]] biosynthesis
- **used-in-process** [[metabolic-engineering]], [[synthetic-biology]]

## Sources

- [[chen-2020-terpenoid-flavor]] (`12 terpenoid flavor and fragrance.pdf`): §Pathway Design, pp. 2–3;
  Table 1, p. 2; Table 2, p. 3; Fig. 1, p. 2
