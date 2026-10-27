---
title: "Isopentenyl pyrophosphate"
type: entity
category: compound-metabolite
aliases: ["IPP", "isopentenyl diphosphate"]
sources: [chen-2020-terpenoid-flavor]
created: 2026-10-27
updated: 2026-10-27
---

# Isopentenyl pyrophosphate

**Definition:** One of the two five-carbon molecules from which every [[terpenoid]] is built: "these
molecules are all polymerized from two five-carbon molecules, namely, isopentenyl pyrophosphate (IPP)
and dimethylallyl pyrophosphate (DMAPP)" ([[chen-2020-terpenoid-flavor]] §Pathway Design, p. 2).

## Key Details

### In [[chen-2020-terpenoid-flavor]]

- **Four routes make it, and the review compares them on energetics rather than on origin** (Table 1,
  p. 2): the [[methylerythritol-phosphate-pathway]] yields IPP *and* DMAPP together in seven steps from
  pyruvate and G3P; the [[mevalonate-pathway]] yields IPP alone in six steps from acetyl-coA; and of the
  two artificial [[isoprenoid-alcohol-pathway]] designs, alternative pathway 2 reaches IPP from fed
  isopentenol in two steps.
- **It is interconverted with [[dimethylallyl-pyrophosphate]] by Idi**, drawn as the single reversible
  step linking the two pools (Fig. 1, p. 2). Idi is marked rate-limiting in both natural pathways
  (§Pathway Design, p. 2).
- **Its accumulation is itself a problem.** "Intracellular PMK concentration is decreased significantly
  when *E. coli* responds to toxicity of IPP-accumulation", one of the post-translational regulations
  the review uses to argue that pathway flux must be balanced rather than maximized (§Pathway Design,
  p. 2). See [[product-toxicity]].
- **Feeding it is cheaper than making it, and less sustainable.** Alternative pathway 2 reaches carbon
  efficiency 1 with no redox cost, but "the pathway uses isopentenol as a pathway substrate and is
  therefore dependent on a petrochemical feedstock" (§Diversification…, p. 3; Table 1, p. 2).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Enzymatic steps to the C5 precursors, nonmevalonate route | 7 | steps | n/a (pathway accounting) | not stated | from pyruvate and G3P; yields IPP and DMAPP | [[chen-2020-terpenoid-flavor]] Table 1, p. 2 |
| Enzymatic steps, mevalonate route | 6 | steps | n/a (pathway accounting) | not stated | from acetyl-coA; yields IPP | [[chen-2020-terpenoid-flavor]] Table 1, p. 2 |
| Enzymatic steps, alternative pathway 2 | 2 | steps | n/a (pathway accounting) | not stated | from fed isopentenol; yields IPP | [[chen-2020-terpenoid-flavor]] Table 1, p. 2 |
| Carbon efficiency, alternative pathway 2 vs. both natural routes | 1; 0.83 | dimensionless | n/a (pathway accounting) | not stated | redox balance 0 vs. −3 and −2 NAD(P)H | [[chen-2020-terpenoid-flavor]] Table 1, p. 2 |

## Relationships

- **produced-by** [[mevalonate-pathway]]
- **produced-by** [[methylerythritol-phosphate-pathway]]
- **produced-by** [[isoprenoid-alcohol-pathway]] (alternative pathway 2, from fed isopentenol)
- **substrate-of** [[prenyltransferase]] (condensed with DMAPP to GPP, FPP and GGPP)
- **contrasts-with** [[dimethylallyl-pyrophosphate]] (its isomer; the two are interconverted by Idi)
- **part-of** [[terpenoid]] biosynthesis

## Sources

- [[chen-2020-terpenoid-flavor]] (`12 terpenoid flavor and fragrance.pdf`): §Pathway Design, p. 2;
  §Diversification of Terpenoid Structures, p. 3; Table 1, p. 2; Fig. 1, p. 2
