---
title: "Salicylic acid"
type: entity
category: compound-metabolite
aliases: ["SA"]
sources: [li-2024-phenolic-acids]
created: 2026-10-25
updated: 2026-10-26
---

# Salicylic acid

**Definition:** A hydroxybenzoic-family [[phenolic-acid]] with its hydroxyl at R1, "a key chemical
precursor for the synthesis of drugs, including acetylsalicylic acid (aspirin) and lamivudine", whose
market is "global and expanding annually at a rate of 8.6%" ([[li-2024-phenolic-acids]] §4.5, p. 7;
Table 1, p. 2).

## Key Details

### In [[li-2024-phenolic-acids]] (§4.5, p. 7)

- **Route:** chorismate →(isochorismate synthase) isochorismate →(isochorismate pyruvate lyase)
  salicylic acid (Fig. 1, p. 4). Coexpressing the two enzymes in a phenylalanine-overproducing strain
  gave 1.2 g/L in batch culture.
- **Precursor engineering raised it about tenfold across two separate studies** (different strains and cultivation modes, so the ratio is the wiki's own comparison, not the review's, §7.7; ingest inference): replacing the endogenous phosphotransferase system,
  deleting pykF and pykA, and "eliminating the carbon flux competing pathway via deletion of pheA and
  tyrA" gave "a titer up to 11.5 g/L, with up to 40% (mol/mol) yield solely from glucose in a 1 L
  reactor". See [[shikimate-pathway]].
- **Glycosidation against toxicity:** "Glycosidation is an efficient method for reducing toxicity and
  improving solubility." Salicylate 2-O-β-D-glucoside was made at 2.5 g/L by adding an SA
  glucosyltransferase from *Arabidopsis thaliana* to an SA-producing strain in coculture. The review's
  comparison case is [[vanillin]]: free vanillin "significantly affected the growth of *S. cerevisiae* at
  0.5 g/L", while its β-D-glucoside "showed no effect on biomass up to 25 g/L" — a 50-fold difference in
  tolerated concentration (ingest inference from the two printed values).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Titer, first construct | 1.2 | g/L | not stated (phenylalanine-overproducing strain) | not stated | batch; isochorismate synthase and pyruvate lyase coexpressed | [[li-2024-phenolic-acids]] §4.5, p. 7 |
| Titer after precursor engineering | 11.5 | g/L | [[escherichia-coli]] | bench | 1 L reactor, glucose only; ΔptsHI ΔpykAF ΔpheA ΔtyrA; yield up to 40 % (mol/mol) | [[li-2024-phenolic-acids]] §4.5, p. 7; Table 2, p. 3 |
| Salicylate 2-O-β-D-glucoside titer | 2.5 | g/L | n/a (coculture) | not stated | SA glucosyltransferase from *A. thaliana* | [[li-2024-phenolic-acids]] §4.5, p. 7 |
| Market growth rate | 8.6 | %/year | n/a (market figure) | not stated | as stated | [[li-2024-phenolic-acids]] §4.5, p. 7 |

## Relationships

- **produced-by** [[shikimate-pathway]] via isochorismate
- **produced-by** [[escherichia-coli]]
- **substrate-of** salicylate hydroxylase, which converts it to [[gentisate]]
- **is-a** [[phenolic-acid]] of the hydroxybenzoic acid family

## Sources

- [[li-2024-phenolic-acids]] (`08 metabolic engineering phenolic acids.pdf`): §4.5, p. 7; Table 1, p. 2;
  Table 2, p. 3; Fig. 1, p. 4
