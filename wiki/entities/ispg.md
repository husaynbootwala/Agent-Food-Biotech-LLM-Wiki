---
title: "IspG"
type: entity
category: enzyme
aliases: ["(E)-4-hydroxy-3-methyl-but-2-enyl pyrophosphate synthase", "HMBPP synthase"]
sources: [chen-2020-terpenoid-flavor]
engineering_approach: [Natural/unengineered]
created: 2026-10-27
updated: 2026-10-27
---

# IspG

**Definition:** The penultimate step of the [[methylerythritol-phosphate-pathway]], converting MEC to
HMBPP, and "a major bottleneck enzyme" of that pathway
([[chen-2020-terpenoid-flavor]] §Pathway Design, p. 2).

## Profile

| Field | Value |
|---|---|
| EC number | not stated |
| Source organism | *E. coli* for the bottleneck work; heterologous expression in *S. cerevisiae* is discussed and reported unsuccessful ([[chen-2020-terpenoid-flavor]] §Pathway Design, p. 2) |
| Mutations | none given. The review reports engineering effort "to marginally functionalize IspG and IspH in the eukaryotic cell" without naming a variant |
| Screening or selection method | not a screen: the bottleneck was found by metabolite profiling — "Metabolite profiling of a SIDF-overexpressing *E. coli* strain discovered that … (MEC), the precursor to IspG, was actively exported to the media" (§Pathway Design, p. 2) |
| Library size | n/a |
| Rounds | not stated |
| Measured improvements | none. Overexpressing it "resulted in limited improvement in cellular productivity", and the review states that "improvement of IspG and IspH activities remains a significant bottleneck" (§Pathway Design, p. 2) |
| Approach combination | n/a (the review reports no successful engineering of this enzyme) |
| Source wording | "suggesting that the [4Fe-4S] cluster-containing IspG enzyme is a major bottleneck enzyme"; "partly because of the cytotoxicity of 1-hydroxy-2-methyl-2-(E)-butenyl-4-diphosphate (HMBPP), the product of IspG, but also due to the poor cellular solubility of IspG" (§Pathway Design, p. 2) |
| Classification rationale | `Natural/unengineered`: no variant, library or design is reported — the enzyme appears as an unsolved bottleneck (ingest inference) |

## Key Details

### In [[chen-2020-terpenoid-flavor]]

- **It is the review's example of a bottleneck that overexpression does not fix**, for two independent
  reasons: its product HMBPP is cytotoxic, and the enzyme itself has "poor cellular solubility"
  (§Pathway Design, p. 2). See [[product-toxicity]].
- **How it was found is itself the lesson.** Overexpressing the four previously identified
  rate-limiting enzymes (SIDF) pushed the bottleneck downstream, and metabolite profiling then caught
  MEC being exported to the medium — a flux problem visible outside the cell (§Pathway Design, p. 2).
- **Its iron–sulfur cofactor is why the whole pathway will not move into yeast.** "Because of the
  absence of an efficient [4Fe-4S] cluster system in *S. cerevisiae*, heterologous overexpression of
  the nonmevalonate pathway in *S. cerevisiae* has not been commercially successful despite
  significant engineering efforts to marginally functionalize IspG and IspH in the eukaryotic cell"
  (§Pathway Design, p. 2).
- **Figure 1 colours it red**, the caption's mark for a rate-limiting enzyme, together with IspH
  (Fig. 1, p. 2).

## Quantitative Data

No quantitative result is reported for this enzyme in [[chen-2020-terpenoid-flavor]]; the pathway-level
numbers are on [[methylerythritol-phosphate-pathway]].

## Relationships

- **part-of** [[methylerythritol-phosphate-pathway]]
- **catalyzes** the conversion of MEC to HMBPP
- **expressed-in** [[escherichia-coli]]
- **produces** [[isopentenyl-pyrophosphate]], [[dimethylallyl-pyrophosphate]] (with IspH, as the
  pathway's final steps)

## Sources

- [[chen-2020-terpenoid-flavor]] (`12 terpenoid flavor and fragrance.pdf`): §Pathway Design, p. 2;
  Fig. 1, p. 2; §ABBREVIATIONS USED, p. 9
