---
title: "Quorum sensing"
type: entity
category: concept
aliases: ["QS", "quorum-sensing circuit"]
sources: [li-2024-phenolic-acids]
created: 2026-10-25
updated: 2026-10-26
---

# Quorum sensing

**Definition:** Cell-density-dependent gene regulation, used in engineering as a timer: "Quorum-sensing
circuits (QS) are widely used in the construction of dynamic regulatory systems"
([[li-2024-phenolic-acids]] §7, p. 10).

## Key Details

### As a switch between growth and production ([[li-2024-phenolic-acids]] §7, p. 10; Fig. 4, p. 10)

The Esa system from *Pantoea stewartii*, built around the repressor EsaR and the signalling molecule
3-oxohexanoyl-homoserine lactone made by EsaI:

- **Growth phase.** "the transcriptional repressor EsaR_I70V will repress the expression of gene
  aro10_6D5-TIGR-feaB_2E1 and prompt a rapid growth during the phase of growth".
- **Production phase.** "Once the threshold level of cell density is reached, sufficient
  3-oxohexanoyl-homoserine lactone can activate the transcription of the fusion gene by binding to
  EsaR_I70V, resulting in an efficient product synthesis."
- The result for [[4-hydroxyphenylacetic-acid]] was a 46.4 % increase from the circuit alone, and
  17.4 g/L in combination with [[directed-evolution]] of the fused enzymes and the Lux system (§6.2,
  p. 9; §7, p. 10).
- The EsaR variant is printed with I70V as a subscript in §7 and as a superscript in the Fig. 4 caption
  ([[extracted/li-2024-phenolic-acids/gaps.md|gaps]] item 12).

### Earlier use cited

Esa circuit variants "dynamically controlled the metabolic flux between glycolysis and the
[[shikimate-pathway]]", raising myo-inositol 5.5-fold and glucaric acid 4-fold (§7, p. 9).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| 4-HPA increase from the Esa circuit | 46.4 | % | [[escherichia-coli]] | not stated | dynamic control by cell density | [[li-2024-phenolic-acids]] §7, p. 10 |
| myo-Inositol; glucaric acid increase from Esa circuit variants | 5.5; 4 | -fold | not stated | not stated | flux split between glycolysis and the shikimate pathway | [[li-2024-phenolic-acids]] §7, p. 9 |

## Relationships

- **used-by** [[dynamic-regulation]] circuits
- **improves** production of [[4-hydroxyphenylacetic-acid]]
- **used-in-process** [[metabolic-engineering]] in [[escherichia-coli]]
- **part-of** [[synthetic-biology]]'s regulatory-part repertoire

## Sources

- [[li-2024-phenolic-acids]] (`08 metabolic engineering phenolic acids.pdf`): §6.2, p. 9; §7,
  pp. 9–10; Fig. 4, p. 10
