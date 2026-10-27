---
title: "Caffeic acid"
type: entity
category: compound-metabolite
aliases: ["CaA"]
sources: [li-2024-phenolic-acids]
created: 2026-10-25
updated: 2026-10-26
---

# Caffeic acid

**Definition:** A hydroxycinnamic-family [[phenolic-acid]] with hydroxyls at R3 and R4, "a methylated
phenolic acid initially found in traditional Chinese medicinal herbs … extensively utilized in the
pharmaceutical and food industries" for "antioxidant, anticancer, and antivirus properties"
([[li-2024-phenolic-acids]] §5.3, p. 8; Table 1, p. 2).

The review calls it "methylated", although the structure it gives in Table 1 carries two hydroxyls and no
methoxy group — the methoxy appears only in its product [[ferulic-acid]] (ingest observation).

## Key Details

### Three routes ([[li-2024-phenolic-acids]] §5.3, p. 8)

1. **Via [[p-coumaric-acid]]:** tyrosine →([[tyrosine-ammonia-lyase]]) p-CA →(a cytochrome P450
   monooxygenase, 4-hydroxyphenylacetate 3-hydroxylase HpaBC, or 4-coumarate 3-hydroxylase C3H) caffeic
   acid. "Among these, the pathway that depends on the p-CA intermediate … has been fully investigated."
2. **Via L-DOPA** from tyrosine.
3. **By hydrolysis of caffeoyl-CoA** by CoA thioesterases.

The P450 is printed `CYP199A2` in this section and in the cited reference's title, but `CYP1992A2` in
Fig. 2 and its caption ([[extracted/li-2024-phenolic-acids/gaps.md|gaps]] item 9).

### Cofactors set the ceiling

- A C3H (Sam5) from *Saccharothrix espanaensis* in a tyrosine-overproducing strain gave 150 mg/L;
  a dual-pathway *E. coli* strain YL-5, with TAL from *R. capsulatus* plus endogenous HpaBC, gave
  50.2 mg/L in shake flasks (§5.3, p. 8).
- "Cofactors, such as NADPH and FADH₂ … are key compounds for CaA biosynthesis": enhancing their supply
  and recycling gave [[saccharomyces-cerevisiae]] RB209HU 5.5 g/L.
- The highest value the review reports for this compound anywhere, 7.9 g/L from strain CA20 in a
  5 L fermenter (against 5.5 g/L and 50.2 mg/L, the only other CaA figures, both in Table 2;
  ingest observation), "was the highest fermentation titer
  until now" — but it is absent from Table 2, whose best caffeic acid row is the 5.5 g/L strain
  ([[extracted/li-2024-phenolic-acids/gaps.md|gaps]] item 5).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Titer, strain CA20 (highest stated) | 7.9 | g/L | not stated | bench | 5 L fermenter; not listed in Table 2 | [[li-2024-phenolic-acids]] §5.3, p. 8 |
| Titer, strain RB209HU | 5.5 | g/L | [[saccharomyces-cerevisiae]] RB209HU | not stated | fed-batch; cofactor supply and recycling; yield 31.8 mg/g | [[li-2024-phenolic-acids]] §5.3, p. 8; Table 2, p. 3 |
| Titer | 150 | mg/L | not stated (tyrosine-overproducing strain) | not stated | batch; C3H-encoding Sam5 from *S. espanaensis* | [[li-2024-phenolic-acids]] §5.3, p. 8 |
| Titer, strain YL-5 | 50.2 | mg/L | [[escherichia-coli]] YL-5 | flask | shake flask; TAL from *R. capsulatus* plus endogenous HpaBC | [[li-2024-phenolic-acids]] §5.3, p. 8; Table 2, p. 3 |

## Relationships

- **produced-by** [[p-coumaric-acid]] through a P450, HpaBC or C3H
- **produced-by** [[saccharomyces-cerevisiae]], [[escherichia-coli]]
- **substrate-of** caffeic acid O-methyltransferase on the way to [[ferulic-acid]]
- **is-a** [[phenolic-acid]] of the hydroxycinnamic acid family

## Sources

- [[li-2024-phenolic-acids]] (`08 metabolic engineering phenolic acids.pdf`): §5.3, p. 8; Table 1, p. 2;
  Table 2, p. 3; Fig. 2, p. 5
