---
title: "Saturation mutagenesis"
type: entity
category: engineering-method
aliases: ["site-saturation mutagenesis", "iterative saturation mutagenesis", "ISM"]
sources: [ullah-2026-enzyme-engineering]
created: 2026-10-26
updated: 2026-10-26
---

# Saturation mutagenesis

**Definition:** "One of the most common types of semirational strategies is saturation mutagenesis at
specific positions of interest within the active site or substrate-binding pocket of proteins"
([[ullah-2026-enzyme-engineering]] §2.3, p. 5).

## Key Details

### In [[ullah-2026-enzyme-engineering]] (§2.3, p. 5; Table 1, p. 4)

- **Exhaustive at a few positions, rather than sparse everywhere.** "by systematically screening all
  possible amino acids at specific residues within the active or substrate-binding sites of proteins,
  it is possible to generate a wide variety of functional variants while keeping the library size
  manageable" (§2.3, p. 5). That compromise is what makes [[semi-rational-design]]'s medium libraries of
  10²−10⁵ possible (Table 1, p. 4).
- **It needs the positions chosen first,** by structural analysis, homology or computation — the
  semirational premise that engineering should target "positions within an enzyme that are likely to
  affect its activity" (§2.3, p. 5). See [[active-site-engineering]].
- **Table 1 names its variants** among the semirational methods: "CAST; ISM; FRISM; B-factor analysis;
  EVcouplings; site-saturation mutagenesis at active-site residues" (Table 1, p. 4). The review cites
  the iterative form, "Iterative saturation mutagenesis (ISM) for rapid directed evolution of
  functional enzymes" (reference 108, p. 16).
- **Its stated risk** is the one Table 1 gives for the whole strategy: "combinatorial explosion at
  multiple sites", since saturating several positions at once multiplies the library (Table 1, p. 4).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Library size of semirational design, which this method sizes | Medium (10²−10⁵) | variants | n/a | in vitro | as tabulated against other strategies | [[ullah-2026-enzyme-engineering]] Table 1, p. 4 |

## Relationships

- **part-of** [[semi-rational-design]]
- **used-in-process** [[active-site-engineering]] and substrate-binding-pocket redesign
- **contrasts-with** [[error-prone-pcr]] (random across the whole gene) and
  [[site-directed-mutagenesis]] (one chosen substitution rather than all twenty)
- **used-by** [[high-throughput-screening]]

## Sources

- [[ullah-2026-enzyme-engineering]] (`10 AI driven biocatalyst design.pdf`): §2.3, p. 5; Table 1, p. 4;
  reference 108, p. 16
