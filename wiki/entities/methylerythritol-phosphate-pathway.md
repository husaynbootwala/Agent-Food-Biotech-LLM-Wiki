---
title: "Methylerythritol phosphate pathway"
type: entity
category: pathway
aliases: ["nonmevalonate pathway", "non-mevalonate pathway", "MEP pathway", "DXP pathway"]
sources: [chen-2020-terpenoid-flavor]
created: 2026-10-27
updated: 2026-10-27
---

# Methylerythritol phosphate pathway

**Definition:** The route to the C5 terpenoid precursors that "is unique to eubacteria and plant
plastids: it converts glyceraldehype-3-phosphate (G3P) and pyruvate to IPP and DMAPP through seven
enzymatic steps" ([[chen-2020-terpenoid-flavor]] §Pathway Design, p. 2; the spelling
"glyceraldehype" is the source's, [[extracted/chen-2020-terpenoid-flavor/gaps.md|gaps]] item 5).

## Key Details

### In [[chen-2020-terpenoid-flavor]]

- **It is the only one of the four routes that delivers both C5 units directly** (comparison across all four columns of Table 1; ingest observation), which Table 1 records as "initial
  isoprenyl precursor: IPP and DMAPP" against IPP or DMAPP alone for the other three routes (Table 1,
  p. 2).
- **Steps, as drawn** (Fig. 1, p. 2): G3P + pyruvate → Dxs → DXP → Dxr → MEP → IspD, IspE, IspF → MEC
  → [[ispg]], IspH → IPP and DMAPP.
- **Four enzymes were found rate-limiting first, and a fifth turned out to matter more.** "Four of
  which (Dxs, IspD, IspF, and Idi (SIDF)) were initially identified as the rate-limiting enzymes in
  *E. coli*"; metabolite profiling of a SIDF-overexpressing strain then showed MEC being exported to
  the medium, "suggesting that the [4Fe-4S] cluster-containing IspG enzyme is a major bottleneck
  enzyme" (§Pathway Design, p. 2).
- **Its bottleneck resists the obvious fix.** Overexpressing IspG "resulted in limited improvement in
  cellular productivity, partly because of the cytotoxicity of … (HMBPP), the product of IspG, but also
  due to the poor cellular solubility of IspG" (§Pathway Design, p. 2).
- **It does not transplant into yeast.** "Because of the absence of an efficient [4Fe-4S] cluster
  system in *S. cerevisiae*, heterologous overexpression of the nonmevalonate pathway in
  *S. cerevisiae* has not been commercially successful despite significant engineering efforts"
  (§Pathway Design, p. 2) — the reason the [[mevalonate-pathway]] is the yeast route.
- **A precursor-rich strain built on it became a discovery platform.** Mischko and coauthors used "an
  *E. coli* strain with overexpressed nonmevalonate pathway enzymes as a screening platform" and found
  the [[beta-copaene]] and [[cubebol]] synthases with it (§Diversification…, pp. 3–4).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Enzymatic steps | 7 | steps | n/a (pathway accounting) | not stated | from pyruvate and G3P to IPP and DMAPP | [[chen-2020-terpenoid-flavor]] Table 1, p. 2 |
| Carbon efficiency | 0.83 | dimensionless | n/a (pathway accounting) | not stated | same as the mevalonate route | [[chen-2020-terpenoid-flavor]] Table 1, p. 2 |
| ATP balance | −3 | ATP | n/a (pathway accounting) | not stated | per the review's energetic analysis | [[chen-2020-terpenoid-flavor]] Table 1, p. 2 |
| Redox balance | −3 | NAD(P)H | n/a (pathway accounting) | not stated | the costliest of the four routes in redox terms | [[chen-2020-terpenoid-flavor]] Table 1, p. 2 |

## Relationships

- **produces** [[isopentenyl-pyrophosphate]], [[dimethylallyl-pyrophosphate]]
- **part-of** [[terpenoid]] biosynthesis
- **contrasts-with** [[mevalonate-pathway]], [[isoprenoid-alcohol-pathway]]
- **uses** [[ispg]]
- **used-in-process** [[metabolic-engineering]]

## Sources

- [[chen-2020-terpenoid-flavor]] (`12 terpenoid flavor and fragrance.pdf`): §Pathway Design, p. 2;
  §Diversification of Terpenoid Structures, pp. 3–4; Table 1, p. 2; Fig. 1, p. 2
