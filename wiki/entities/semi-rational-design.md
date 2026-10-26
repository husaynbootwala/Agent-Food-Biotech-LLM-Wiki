---
title: "Semirational design"
type: entity
category: engineering-method
aliases: ["semirational engineering", "semi-rational design", "semirational hotspot mutagenesis"]
sources: [ullah-2026-enzyme-engineering]
created: 2026-10-26
updated: 2026-10-26
---

# Semirational design

**Definition:** "an emergent design paradigm that integrates the precision of rational design with the
combinatorial capacity of directed evolution"; it "targets areas or positions within an enzyme that are
likely to affect its activity based on analysis of the enzyme's three-dimensional structure, its
similarity with other enzymes, or through computational approaches"
([[ullah-2026-enzyme-engineering]] §2.3, p. 5).

## Key Details

### In [[ullah-2026-enzyme-engineering]] (§2.3, p. 5; Table 1, p. 4; Fig. 2, p. 3)

- **The hinge between the two classical strategies.** It is introduced as the third classical method
  after [[rational-design]] and [[directed-evolution]], "where the advantages of both rational design and
  random mutagenesis are capitalized upon" (§1, p. 2). Table 1 classes it as `Computational` in type,
  between the two `Traditional` strategies and the `AI-assisted` ones (Table 1, p. 4).
- **Its methods:** [[saturation-mutagenesis]] "at specific positions of interest within the active site
  or substrate-binding pocket of proteins" is named as "One of the most common types of semirational
  strategies", and consensus sequence analysis using homologous proteins as another (§2.3, p. 5). See
  [[consensus-sequence-design]], [[active-site-engineering]].
- **Why it pays:** "By restricting mutational screening to the functionally significant region of the
  protein sequence, it is possible to reduce the experimental burden while increasing the likelihood of
  identifying beneficial mutations" (§2.3, p. 5).
- **Its library size sits between the extremes:** medium, 10²−10⁵ variants, against under 100 for
  rational design and 10⁶−10⁹ for directed evolution, needing only "Moderate (sequence/structure data
  needed)" prior knowledge (Table 1, p. 4).
- **Stated limits:** "Still requires some structural knowledge; combinatorial explosion at multiple
  sites; may miss mutations outside targeted regions" (Table 1, p. 4).
- **Two food applications are named:** "improving phosphate liberation in the application of phytases in
  animal feed and for improving enantioselectivity in the synthesis of flavor esters using lipases"
  (§2.3, p. 5). See [[phytase]], [[lipase]].
- Table 1 lists further named methods for this strategy — "CAST; ISM; FRISM; B-factor analysis;
  EVcouplings; site-saturation mutagenesis at active-site residues" — and its representative
  applications as "Lipase A enantioselectivity (Reetz group); amine transaminase substrate scope
  broadening" (Table 1, p. 4).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Library size | Medium (10²−10⁵) | variants | n/a | in vitro | as tabulated against other strategies | [[ullah-2026-enzyme-engineering]] Table 1, p. 4 |

## Relationships

- **extends** [[rational-design]] and [[directed-evolution]], combining the precision of one with the
  combinatorial reach of the other
- **uses** [[saturation-mutagenesis]], [[consensus-sequence-design]], [[high-throughput-screening]]
- **used-by** [[phytase]] and [[lipase]] engineering in the two food cases named
- **contrasts-with** [[mlde]], the AI-assisted successor that Table 1 places in the next row

## Sources

- [[ullah-2026-enzyme-engineering]] (`10 AI driven biocatalyst design.pdf`): §1, p. 2; §2, pp. 2–3;
  §2.3, p. 5; Table 1, p. 4; Fig. 2, p. 3
