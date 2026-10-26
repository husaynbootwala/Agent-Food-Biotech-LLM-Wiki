---
title: "Gallic acid"
type: entity
category: compound-metabolite
aliases: ["GA"]
sources: [li-2024-phenolic-acids]
created: 2026-10-25
updated: 2026-10-25
---

# Gallic acid

**Definition:** A hydroxybenzoic-family [[phenolic-acid]] with three hydroxyls (R2, R3, R4), "an
important ingredient of traditional Chinese medicinal herbs … widely used in the pharmaceutical,
medicinal, and food industries, with broad market prospects" ([[li-2024-phenolic-acids]] §4.3, p. 6;
Table 1, p. 2).

## Key Details

### In [[li-2024-phenolic-acids]] (§4.3, p. 6)

- **Why not chemistry:** "Because of poor yield and less purity, its chemical synthesis is difficult to
  apply to commercial-scale production." The review also notes that "GA and its derivatives are potential
  therapeutics for coronavirus disease (COVID-19)".
- **The incumbent biological route** is bioconversion of tannic acid, e.g. by *Aspergillus tamarii*, and
  acid or alkaline hydrolysis of fruit juice; both are "hindered by the limited supply and expense of
  tannic acid, low yield and efficiency, and environmental pollution".
- **De novo route:** [[protocatechuic-acid]] →([[4-hydroxybenzoate-hydroxylase]] variant
  Y385F/T294A from *P. aeruginosa*) gallic acid. With aroL, ppsA, tktA and a feedback-resistant aroG
  overexpressed on a plasmid, this gave 1.3 g/L in shake flasks — the review's only de novo titer for
  this compound.
- **From lignin-derived substrates:** [[p-coumaric-acid]] and [[ferulic-acid]], "the largest natural
  reservoirs of renewable aromatic compounds", were used as substrates, giving 100 % and 97.9 % yields;
  Table 2 prints no titer for either row ([[extracted/li-2024-phenolic-acids/gaps.md|gaps]] item 3).
- [[pseudomonas-putida]] KT2440 was engineered for gallic acid from crude glycerol by "disrupting
  potential degradation pathways, and expressing a heterologous synthetic operon".

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Titer, de novo | 1.3 | g/L | [[escherichia-coli]] | flask | shake flasks; PobA Y385F/T294A; aroL, ppsA, tktA, aroG^fbr on plasmids | [[li-2024-phenolic-acids]] §4.3, p. 6; Table 2, p. 3 |
| Yield from p-coumaric acid | 100 | % | [[escherichia-coli]] | not stated | batch; fcs, ech, tktA, HFD1, pobA^Y385F, vanAB; no titer printed | [[li-2024-phenolic-acids]] Table 2, p. 3 |
| Yield from ferulic acid | 97.9 | % | [[escherichia-coli]] | not stated | batch; fcs, ech, tktA, HFD1, pobA^Y385F, hpaBC; no titer printed | [[li-2024-phenolic-acids]] Table 2, p. 3 |
| Titer from terephthalic acid | 2.7 (printed "2.7 mM/L") | mM | [[escherichia-coli]] | not stated | batch; tphAabc, tphB, pobA^mut; yield 92.5 % (mol/mol) | [[li-2024-phenolic-acids]] Table 2, p. 3 |

The "mM/L" unit is printed as such and is dimensionally redundant; unlike the cinnamic acid row, the text
never repeats this value, so the intended form cannot be decided
([[extracted/li-2024-phenolic-acids/gaps.md|gaps]] item 4).

## Relationships

- **produced-by** [[protocatechuic-acid]] through [[4-hydroxybenzoate-hydroxylase]] (Y385F/T294A)
- **produced-by** [[escherichia-coli]], [[pseudomonas-putida]]
- **substrate-of** — made from [[p-coumaric-acid]] and [[ferulic-acid]] as lignin-derived feedstocks
- **is-a** [[phenolic-acid]] of the hydroxybenzoic acid family

## Sources

- [[li-2024-phenolic-acids]] (`08 metabolic engineering phenolic acids.pdf`): §4.3, p. 6; Table 1, p. 2;
  Table 2, p. 3; Fig. 1, p. 4
