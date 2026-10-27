---
title: "Sequence logo"
type: entity
category: analytical-method
aliases: ["sequence logos", "WebLogo"]
sources: [du-2024-synthetic-promoter]
created: 2026-10-27
updated: 2026-10-27
---

# Sequence logo

**Definition:** "graphical representations of multiple DNA/protein sequence alignments, with one stack
for each position in the sequence. The height of the symbols at each position represents the relative
frequency of each amino acid or nucleotide, and a region where each position has a dominant amino acid
or nucleotide represents a conserved region" ([[du-2024-synthetic-promoter]] §Analysis of sequence
logos, p. 13).

## Key Details

### As a knowledge-based criterion for generated DNA ([[du-2024-synthetic-promoter]])

- **The test.** Draw one logo for 10,000 natural *E. coli* promoters and one for 10,000
  [[multinomial-diffusion-model]] outputs, and see whether the same positions are conserved
  (§Analysis of sequence logos, p. 13; Fig. 2A, p. 5).
- **The settings, in full:** 10,000 sequences each from the 50 bp *E. coli* benchmark and from MDM;
  WebLogo 3, from Crooks et al. at Berkeley; logo range −50 to −1, with −50 set as the starting position number
  (p. 13). The x axis is therefore distance upstream of the transcription start site, not sequence
  index.
- **The result.** "The highly conserved regions in both the −35 and −10 regions of natural sequences
  are precisely captured, while the occurrence of other conserved positions is also efficiently
  captured in the region near the TSS" (p. 13). In the figure the natural and generated logos are
  visually the same: a tall green A and a tall red T dominating the −10 window above a low TATAAT-like
  stack, a small T at the left edge of the −35 window, and a small T/C stack at position 0
  ([[extracted/du-2024-synthetic-promoter/figures/fig-2.md|Fig. 2A description]]).
- **It is a qualitative criterion.** Letter heights are not labelled and no divergence between the two
  logos is computed; the comparison is by eye, and the paper presents it that way (ingest observation).
  The panel's printed title is "Seuqence logos", with that misspelling.

### What it can and cannot show

- A logo is a per-position marginal, so two sets with identical logos can differ completely in which
  bases co-occur. The paper's own control makes the point from the other side:
  [[position-specific-scoring-matrix]] sampling, which reproduces per-position frequencies by
  construction, fails the [[k-mer-frequency]] criterion (p. 14). A matching logo is therefore necessary
  and not sufficient, which is why it is one of six criteria rather than the criterion (ingest
  inference, from the logo definition and the PSSM result read together).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Sequences in the natural and generated logos | 10,000 + 10,000 | sequences | *Escherichia coli* K12 MG1655; 50 bp σ70 promoter benchmark and MDM output | in silico | WebLogo 3; logo range −50 to −1, starting position number −50 | [[du-2024-synthetic-promoter]] §Analysis of sequence logos, p. 13 |
| The −10 consensus the logos are checked against | TATAAT | motif | *Escherichia coli* | in silico | stated in Results as the motif found in both the natural and the generated set | [[du-2024-synthetic-promoter]] p. 4 |

## Relationships

- **used-in-process** evaluation of [[multinomial-diffusion-model]] output
- **measured-by** n/a (qualitative; no score is computed from the logo in this source)
- **contrasts-with** [[k-mer-frequency]] (a per-position view against a joint one)
- **part-of** the evaluation criteria set of [[du-2024-synthetic-promoter]]
- **used-in-process** description of [[promoter]] conservation

## Sources

- [[du-2024-synthetic-promoter]] (`15 synthetic promoter e.coli.pdf`): §MDM generates sequences capturing essential biological features of high quality, p. 4; key resources table, p. 11; §Analysis of sequence logos, p. 13; Fig. 2A, p. 5
