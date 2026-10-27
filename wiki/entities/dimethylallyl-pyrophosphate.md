---
title: "Dimethylallyl pyrophosphate"
type: entity
category: compound-metabolite
aliases: ["DMAPP", "dimethylallyl diphosphate"]
sources: [chen-2020-terpenoid-flavor]
created: 2026-10-27
updated: 2026-10-27
---

# Dimethylallyl pyrophosphate

**Definition:** The second of the two C5 building blocks of every [[terpenoid]], the isomer of
[[isopentenyl-pyrophosphate]] with which it is condensed to form all larger isoprenoid precursors
([[chen-2020-terpenoid-flavor]] §Pathway Design, p. 2).

## Key Details

### In [[chen-2020-terpenoid-flavor]]

- **Only two of the four routes deliver it directly** (count over the four route columns of Table 1,
  p. 2; Fig. 1, p. 2; ingest observation): the
  [[methylerythritol-phosphate-pathway]], whose final IspG/IspH step yields IPP and DMAPP together, and
  artificial alternative pathway 1, which phosphorylates fed dimethylallyl alcohol (DMAA) through ThiM
  and IPK. The [[mevalonate-pathway]] and alternative pathway 2 yield IPP only, so DMAPP must come from
  it through Idi.
- **The artificial route to it was demonstrated but left a bottleneck.** Supplying DMAA to *E. coli*
  worked, but "DMAA was also accumulated, suggesting the kinases that phosphorylate DMAA could be
  rate-limiting" (§Pathway Design, p. 2 continuing on p. 3).
- **It is the chain-starter in the drawn mechanism**: Fig. 2 (p. 4) places IPP and DMAPP together at
  the centre, with every prenyltransferase arrow leaving that pool.

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Enzymatic steps, alternative pathway 1 (to DMAPP) | 8 | steps | n/a (pathway accounting) | not stated | from acetyl-coA; carbon efficiency 0.83, −2 ATP, −2 NAD(P)H, CoA required | [[chen-2020-terpenoid-flavor]] Table 1, p. 2 |
| Lycopene from 5 mM fed prenyl alcohol via the artificial route | ∼200 | mg/L | [[escherichia-coli]] | not stated | LB media; ∼60% conversion of the alcohol precursor | [[chen-2020-terpenoid-flavor]] §Pathway Design, p. 2; Table 2, p. 3 |

## Relationships

- **produced-by** [[methylerythritol-phosphate-pathway]]
- **produced-by** [[isoprenoid-alcohol-pathway]] (alternative pathway 1, from fed dimethylallyl alcohol)
- **substrate-of** [[prenyltransferase]]
- **contrasts-with** [[isopentenyl-pyrophosphate]]
- **part-of** [[terpenoid]] biosynthesis

## Sources

- [[chen-2020-terpenoid-flavor]] (`12 terpenoid flavor and fragrance.pdf`): §Pathway Design, pp. 2–3;
  Table 1, p. 2; Table 2, p. 3; Figs. 1–2, pp. 2, 4
