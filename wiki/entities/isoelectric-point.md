---
title: "Isoelectric point"
type: entity
category: metric
aliases: ["pI"]
sources: [guo-2026-milk-proteins]
created: 2026-10-22
updated: 2026-10-22
---

# Isoelectric point

**Definition:** The pH at which a protein carries no net charge, used throughout this review as a
readout of how faithfully a precision-fermented protein reproduces its native counterpart: recombinant
β-casein shows "an isoelectric point shifted upward from approximately 4.5 to approximately 5.5,
altering solubility across a critical pH window and reducing calcium sensitivity"
([[guo-2026-milk-proteins]] §5.1, p. 13).

## Key Details

### As a fidelity readout, protein by protein

- **[[beta-casein]]** ([[guo-2026-milk-proteins]] §5.1, p. 13). A comparative study of native and
  recombinant β-casein found that the recombinant protein "closely resembles its native counterpart at
  the monomeric structural level" but shows "systematic deviations in charge and colloidal behavior":
  a lower absolute ζ-potential and the pI shift from approximately 4.5 to approximately 5.5. The review
  attributes the charge deviation to absent [[phosphorylation]], which in native casein "markedly
  increase[s] the negative charge density of the protein" (§5.1, p. 13).
- **[[beta-lactoglobulin]]** (§5.2, p. 15). Recombinant β-lactoglobulin "closely resembles the native
  protein in secondary structure, dimer state, and acid solubility, though subtle physicochemical
  deviations persist. Specifically, the isoelectric point of the recombinant variant is elevated by
  approximately 12.5% relative to native β-LG, and thermal stability is marginally higher, with a
  denaturation temperature of approximately 78–80.5°C compared to approximately 77°C for the native
  protein, representing an increase of roughly 1.3%–4.6%."
- **[[lactoferrin]]** (§5.3, p. 15). Recombinant bovine lactoferrin "matches native bLF in core
  amino-acid sequence and isoelectric point", diverging instead in molecular weight and
  [[glycosylation]].

### As a handle for purification (§3.4, p. 10)

- [[isoelectric-precipitation]] "is selective for casein, bringing it down near pH 4.5 at about 77%
  purity without resolving the other targets".
- Charge decides which chromatography works: [[lactoferrin]] "is strongly basic, binds tightly to
  cation exchangers, and is recovered at high purity by [[ion-exchange-chromatography]]", whereas
  [[alpha-lactalbumin]] and β-lactoglobulin "are harder to separate from one another, since
  [they] are close in size and both acidic".
- α-Lactalbumin is described as "a small acidic calcium-binding protein" (§2.2, p. 4).

## Quantitative Data

Every value below is reported second-hand by this review from a cited primary study; the review states
no further conditions, so `Conditions` is `not stated` except where the review gives one.

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Isoelectric point of native beta-casein | approximately 4.5 | pH units | bovine (native milk protein) | not stated | not stated | [[guo-2026-milk-proteins]] §5.1, p. 13 |
| Isoelectric point of recombinant beta-casein | approximately 5.5 | pH units | precision-fermented bovine beta-casein (host not stated) | not stated | not stated | [[guo-2026-milk-proteins]] §5.1, p. 13 |
| Elevation of recombinant beta-lactoglobulin isoelectric point vs native | approximately 12.5% | % relative to native | recombinant beta-lactoglobulin (host not stated) | not stated | not stated | [[guo-2026-milk-proteins]] §5.2, p. 15 |
| Denaturation temperature of recombinant beta-lactoglobulin | approximately 78–80.5 | °C | recombinant beta-lactoglobulin (host not stated) | not stated | not stated | [[guo-2026-milk-proteins]] §5.2, p. 15 |
| Denaturation temperature of native beta-lactoglobulin | approximately 77 | °C | bovine (native milk protein) | not stated | not stated | [[guo-2026-milk-proteins]] §5.2, p. 15 |
| Increase in denaturation temperature, recombinant vs native beta-lactoglobulin | roughly 1.3%–4.6% | % increase | recombinant beta-lactoglobulin (host not stated) | not stated | not stated | [[guo-2026-milk-proteins]] §5.2, p. 15 |
| pH of isoelectric precipitation of casein | near pH 4.5 | pH units | not stated | not stated | about 77% purity | [[guo-2026-milk-proteins]] §3.4, p. 10 |

## Agreements & Contradictions

Register entries that involve this page:

- [[contradictions#beta-casein-excluded-then-analysed]]: tension (within one source); status open

## Relationships

- **is-a** physicochemical metric of milk proteins ([[milk]])
- **measured-by** not stated in this source (no analytical method is given for the pI values)
- **used-by** [[isoelectric-precipitation]], [[ion-exchange-chromatography]]
- **part-of** the fidelity comparison of [[precision-fermentation]] products
- **part-of** the charge consequences of [[phosphorylation]] (the beta-casein shift is attributed to
  its absence)
- **contrasts-with** [[titer]] (an expression metric, not a fidelity one)

## Sources

- [[guo-2026-milk-proteins]] (`rational design milk proteins.pdf`): §2.2, p. 4; §3.4, p. 10;
  §5.1, p. 13; §5.2, p. 15; §5.3, p. 15
