---
title: "Adaptive laboratory evolution"
type: entity
category: engineering-method
aliases: ["ALE", "adaptive evolution"]
sources: [li-2024-phenolic-acids]
created: 2026-10-25
updated: 2026-10-26
---

# Adaptive laboratory evolution

**Definition:** Serial cultivation under a selective pressure so that the population acquires the wanted
phenotype without a designed genetic change; in this review one of the "[n]onrational engineering
strategies, such as physical and chemical mutagenesis and adaptive evolution, [that] are considered
important additions to rational engineering methods in metabolic engineering"
([[li-2024-phenolic-acids]] §6.2, p. 9).

## Key Details

### Where it is used ([[li-2024-phenolic-acids]])

- **To recover growth after a designed deletion.** The phosphotransferase system that imports glucose
  consumes phosphoenolpyruvate; after deleting ptsH, ptsI and crr, "adaptive laboratory evolution (ALE)
  was performed to ensure that the PTS⁻Glucose⁺ strain imported glucose without a PEP donor to achieve
  fast growth rates in *E. coli*" (§3.1, p. 2). The rational edit creates the defect; evolution repairs
  the growth cost.
- **To beat product toxicity.** For [[4-hydroxyphenylacetic-acid]], whose toxicity "is regarded as the
  main factor limiting the increase in productivity", "a series of nonrational strategies, including
  atmospheric and room temperature plasma mutagenesis, ALE, and genome shuffling were performed to
  generate mutant strain GS-2-4, which produced up to 25.4 g/L 4-HPA in a 2 L reactor" — the higher of the
  two 4-HPA titres the review tabulates, 25.4 against 17.4 g/L (§6.2, p. 9; Table 2, p. 3; ingest
  observation).
- **As a recommended next step** for [[4-hydroxybenzoic-acid]], alongside solvent-resistance mechanisms
  and efflux pumps (§4.1, p. 6), and in the closing outlook, where mutagenesis, high-throughput
  screening, adaptive evolution and genome shuffling "should be further performed to explore new
  engineered target genes for developing high-productivity strains" (§8, p. 11).

The review reports no evolution conditions anywhere: no generations, passages, selection pressure or
population size is given for any ALE result (ingest observation).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| 4-HPA titer of mutant GS-2-4 | 25.4 | g/L | [[escherichia-coli]] GS-2-4 | bench | 2 L reactor; ARTP mutagenesis, ALE and genome shuffling combined; generations not stated | [[li-2024-phenolic-acids]] §6.2, p. 9 |

## Relationships

- **improves** host tolerance to toxic [[phenolic-acid]]s, and growth after phosphotransferase-system
  deletion
- **used-in-process** [[metabolic-engineering]] in [[escherichia-coli]]
- **contrasts-with** [[rational-design]] and targeted pathway engineering, which the review calls the
  rational methods this complements
- **contrasts-with** [[directed-evolution]], which evolves one enzyme rather than the whole organism

## Sources

- [[li-2024-phenolic-acids]] (`08 metabolic engineering phenolic acids.pdf`): §3.1, p. 2; §4.1, p. 6;
  §6.2, p. 9; §8, p. 11
