---
title: "Carotenoid cleavage dioxygenase"
type: entity
category: enzyme
aliases: ["CCD"]
sources: [chen-2020-terpenoid-flavor]
engineering_approach: [Rational design, Natural/unengineered]
created: 2026-10-27
updated: 2026-10-27
---

# Carotenoid cleavage dioxygenase

**Definition:** The enzyme that cuts C40 carotenoids into the C13 apocarotenoid flavour compounds:
"Carotenoids can be further oxidized to form the apocarotenoids by CCD enzymes"
([[chen-2020-terpenoid-flavor]] Fig. 2 caption, p. 4), cleaving [[beta-carotene]] to
[[beta-ionone]] and ε-carotene to [[alpha-ionone]].

## Profile

| Field | Value |
|---|---|
| EC number | not stated |
| Source organism | not stated for any CCD in the review; the hosts it was expressed in are *E. coli* and *S. cerevisiae* ([[chen-2020-terpenoid-flavor]] §Translational…, p. 6) |
| Mutations | no residue is named. The engineered region is identified only as "a membrane-interacting α-helical sequence" (§Translational…, p. 6) |
| Screening or selection method | screening for a more active CCD in *E. coli*, which "led to an improved production of β-ionone by significantly diminishing carbon loss into secondary reactions" (§Translational…, p. 7); no library or assay is described |
| Library size | not stated |
| Rounds | not stated |
| Measured improvements | 2-fold α-ionone and 4-fold β-ionone from mutating the α-helical sequence (printed as "2- and 4- fold"); 183 mg/L β-ionone in *S. cerevisiae* from "enzyme engineering to increase CCD activity" (§Translational…, p. 6; Table 2, p. 3) |
| Approach combination | two routes are described separately and not combined: altering the membrane-interacting helix, and screening homologues for higher activity (§Translational…, p. 6) |
| Source wording | "The carotenoid cleavage dioxygenase (CCD) enzymes are found to be limiting in both recombinant *E. coli* and *S. cerevisiae* to produce the apocarotenoids"; "By mutating a membrane-interacting α-helical sequence of CCD" the production of the two ionones "were increased by 2- and 4- fold, respectively" (§Translational…, p. 6) |
| Classification rationale | `Rational design`: the target is chosen for a stated structural reason — a membrane-interacting helix on an enzyme whose substrate sits in the membrane — rather than by random library screening. `Natural/unengineered` covers the separate homologue-screening result (ingest inference) |

## Key Details

### In [[chen-2020-terpenoid-flavor]]

- **It is the limiting step for both apocarotenoids, in both hosts**: CCDs "are found to be limiting in
  both recombinant *E. coli* and *S. cerevisiae* to produce the apocarotenoids" (§Translational…,
  p. 6).
- **The engineering target was chosen from where the substrate is.** The modified region is "a
  membrane-interacting α-helical sequence", which fits the review's wider argument that carotenoid
  chemistry happens at the membrane and that enzymes must be brought to it — the same reasoning behind
  the GlpF-CrtW-CrtZ fusion for [[astaxanthin]] (§Translational…, pp. 6–7). See [[enzyme-fusion]].
- **Fusing it to a membrane protein worked too, and linker length mattered.** Fusing CCD to LcyE, which
  is a membrane protein producing ε-carotene, "would localize the CCD enzyme to the membrane and bring
  the enzyme closer to its substrate"; "longer linker length were preferred and resulted in a 2.5-fold
  improvement in the overall productivity" (§Translational…, p. 7).
- **Carbon loss, not just rate, is what a better CCD fixes** (§Translational…, p. 7).
- The source writes the modified region as "αhelical" at a line break; it is read here as "α-helical"
  (§Translational…, p. 6; see [[extracted/chen-2020-terpenoid-flavor/audit.md|audit]], text fidelity).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| α-Ionone increase from mutating the α-helical sequence | 2 | -fold | not stated (cited as reference 7) | not stated | printed as "2- and 4- fold" | [[chen-2020-terpenoid-flavor]] §Translational…, p. 6 |
| β-Ionone increase from mutating the α-helical sequence | 4 | -fold | not stated (cited as reference 97) | not stated | printed as "2- and 4- fold" | [[chen-2020-terpenoid-flavor]] §Translational…, p. 6 |
| β-Ionone titer from CCD activity engineering | 183 | mg/L | [[saccharomyces-cerevisiae]] | not stated | glucose | [[chen-2020-terpenoid-flavor]] Table 2, p. 3 |
| Productivity improvement from longer linkers in a CCD–LcyE fusion | 2.5 | -fold | not stated | not stated | linker length regulates fusion protein activity | [[chen-2020-terpenoid-flavor]] §Translational…, p. 7 |

## Relationships

- **catalyzes** the cleavage of [[beta-carotene]] and ε-carotene to the ionones
- **produces** [[alpha-ionone]], [[beta-ionone]]
- **expressed-in** [[escherichia-coli]], [[saccharomyces-cerevisiae]]
- **part-of** [[terpenoid]] biosynthesis
- **used-by** [[enzyme-fusion]] (the CCD–LcyE fusion)

## Sources

- [[chen-2020-terpenoid-flavor]] (`12 terpenoid flavor and fragrance.pdf`): §Translational and
  Post-Translational Control…, pp. 6–7; Table 2, p. 3; Fig. 2, p. 4
