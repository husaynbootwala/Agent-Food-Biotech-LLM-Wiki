---
title: "Multiple sequence alignment"
type: entity
category: analytical-method
aliases: ["MSA"]
sources: [ren-2026-protein-generation]
created: 2026-10-26
updated: 2026-10-26
---

# Multiple sequence alignment

**Definition:** Aligning several sequences column by column so that conservation and divergence can be
read off position by position. In [[ren-2026-protein-generation]] it is the 1D level of a three-level
evaluation: "We evaluate the generated protein sequences from three distinct angles: at the 1D level
using MSA, at the 2D level through t-SNE distribution analysis [29], and at the 3D level via AlphaFold2"
(§Results, p. 5).

## Key Details

### In [[ren-2026-protein-generation]] (§Results, pp. 5–8; Figs. 3 and 5)

- **Tools used:** "The MSA is performed using Clustal Omega [30]" for the lysozyme alignment
  (§Results, p. 5), while the MDH alignment of Fig. 5c was "obtained by the MEGA software"
  (Fig. 5 caption, p. 8). Neither tool has its own page here; both are mentions.
- **Conservation is read from it quantitatively.** "we further compute Shannon's entropy for the MSA
  results at each position to assess sequence conservation" (§Results, p. 5), with the entropy per
  position plotted alongside each alignment (Fig. 3b, p. 6; Fig. 5b, p. 8).
- **What it is used to conclude.** For lysozyme: "The outcomes of the MSA, depicted in Fig. 3c, suggest
  that the sequences are homologous", and the entropy plot "reveals that the entropy levels of both
  natural and generated sequences are comparable, indicating that our model is capable of learning the
  conditional distribution and retaining the characteristic features of lysozyme sequences"
  (§Lysozyme sequences, p. 5).
- **Paired with local identity, it separates constrained from flexible positions:** "positions with high
  identity and low entropy correspond to tightly constrained sites, whereas positions with lower
  identity and higher entropy mark flexible regions where diversity is tolerated and generated"
  (§Malate dehydrogenase sequences, p. 6).
- **A labelling problem on both entropy panels** (ingest observation): the x axis of Fig. 3b and Fig. 5b
  reads `Nucleotide Position` although the alignments are of amino acid sequences, and the article
  reconciles this nowhere ([[extracted/ren-2026-protein-generation/gaps.md|gaps]] item 6).
- **How many sequences were aligned is unsettled for lysozyme** (ingest observation): the body text says
  the entropy used "six natural lysozyme sequences and six synthetically generated lysozyme sequences"
  (§Results, p. 5) while the Fig. 3 caption says five and five, and the panel shows ten rows
  ([[extracted/ren-2026-protein-generation/gaps.md|gaps]] item 1).
- The aligned sequences themselves are not printed in the article; the alignments exist only as images,
  and the underlying data are in an external repository not retrieved here
  ([[extracted/ren-2026-protein-generation/gaps.md|gaps]] item 3; ingest observation).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Sequences aligned, lysozyme (body text); (Fig. 3 caption) | 6 natural + 6 generated; 5 natural + 5 generated | sequences | n/a (lysozyme C and G) | in silico | Clustal Omega; the two counts disagree | [[ren-2026-protein-generation]] §Results, p. 5; Fig. 3, p. 6 |
| Sequences in the MDH entropy analysis | 10 natural + 10 generated | sequences | n/a (MDH sequences) | in silico | MEGA software for the alignment | [[ren-2026-protein-generation]] §Malate dehydrogenase sequences, p. 6; Fig. 5, p. 8 |
| Sliding window for local identity along the alignment | 3 | residues | n/a (MDH sequences) | in silico | percent identity to the nearest training sequence | [[ren-2026-protein-generation]] §Malate dehydrogenase sequences, p. 6 |

## Relationships

- **validated-by** — it is one of the three checks applied to [[proteinrg]]'s output, with [[t-sne]]
  and [[alphafold2]]
- **measured-by** Shannon entropy per position, used here as the conservation measure
- **used-in-process** evaluation of [[de-novo-protein-design]]
- **contrasts-with** [[t-sne]], which compares whole-set distributions rather than positions

## Sources

- [[ren-2026-protein-generation]] (`11 data scarcity in LLMs.pdf`): §Results, p. 5;
  §Lysozyme sequences, p. 5; §Malate dehydrogenase sequences, pp. 5–7; Fig. 3, p. 6; Fig. 5, p. 8
