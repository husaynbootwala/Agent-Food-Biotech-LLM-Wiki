---
title: "Zeaxanthin"
type: entity
category: compound-metabolite
aliases: []
sources: [chen-2020-terpenoid-flavor]
created: 2026-10-27
updated: 2026-10-27
---

# Zeaxanthin

**Definition:** A C40 xanthophyll carotenoid, and the review's worked example of what a
[[dynamic-regulation]] circuit is worth when it replaces static promoters
([[chen-2020-terpenoid-flavor]] §Transcriptional Control, p. 5; Table 2, p. 3).

## Key Details

### In [[chen-2020-terpenoid-flavor]]

- **Its gain came from letting the pathway sense its own intermediate.** FPP-responsive promoters PrstA
  and PgadE, found by whole-genome transcript assay, "would enhance or suppress gene expressions with
  FPP accumulation, respectively"; putting the upstream mevalonate enzymes under PgadE and the
  downstream synthase under PrstA balanced the pathway so that no FPP was detected. "By using a similar
  strategy, zeaxanthin concentration produced by *E. coli* was increased 2-fold" (§Transcriptional
  Control, p. 6).
- **722 mg/L in fed-batch**, the review's one zeaxanthin titer, with the Table 2 strategy given as
  "dynamic promoter control"; Table 2 prints it to two decimals (722.46 mg/L) where the text rounds
  (Table 2, p. 3; §Transcriptional Control, p. 5).
- The review uses it to make a general point about static promoter libraries: they "often require
  constructing many combinations of gene constructs to identify the optimal transcription levels",
  which dynamic promoters avoid (p. 5).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Titer | 722.46 | mg/L | [[escherichia-coli]] | not stated | glucose; dynamic promoter control | [[chen-2020-terpenoid-flavor]] Table 2, p. 3 |
| Titer (text, rounded) | 722 | mg/L | [[escherichia-coli]] | not stated | fed-batch | [[chen-2020-terpenoid-flavor]] §Transcriptional Control, p. 5 |
| Increase from FPP-responsive dynamic promoters | 2 | -fold | [[escherichia-coli]] | not stated | PrstA and PgadE on down- and upstream modules | [[chen-2020-terpenoid-flavor]] §Transcriptional Control, p. 6 |

## Relationships

- **produced-by** [[escherichia-coli]]
- **is-a** carotenoid, from [[geranylgeranyl-pyrophosphate]]
- **part-of** [[terpenoid]]
- **used-by** [[dynamic-regulation]] (the FPP-responsive promoter example)

## Sources

- [[chen-2020-terpenoid-flavor]] (`12 terpenoid flavor and fragrance.pdf`): §Transcriptional Control,
  p. 5; Table 2, p. 3; Fig. 2, p. 4
