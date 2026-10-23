---
title: "Yarrowia lipolytica"
type: entity
category: organism-strain
aliases: ["Y. lipolytica"]
sources: [guo-2026-milk-proteins]
engineering_approach: [Computational/ML-guided, Random mutagenesis]
created: 2026-10-23
updated: 2026-10-23
---

# Yarrowia lipolytica

**Definition:** A yeast that appears in [[guo-2026-milk-proteins]] as the host of a machine-learning-decoded
signal-peptide library: "Wu et al. constructed a library of 447 variants based on the XPR2-presignal
peptide in *Yarrowia lipolytica* and applied machine learning to decode the sequence determinants of high
secretion" (§6.2, p. 18).

## Profile

| Field | Value |
|---|---|
| Species | *Yarrowia lipolytica* (§6.2, p. 18) |
| Food role | secretion host in the cited signal-peptide engineering study; the review does not list it among its milk-protein production chassis (§3.1, pp. 7–8; §6.2, p. 18) (ingest observation) |
| Parent strain | not stated |
| Genetic modifications | a 447-member variant library "based on the XPR2-presignal peptide"; individual sequences and mutations are not given (§6.2, p. 18). See [[signal-peptide]] |
| Products | reporter and enzyme secretion, not milk proteins: extracellular NanoLuc (the assay readout), with "demonstrated transferability to β-galactosidase, α-amylase, and PET hydrolase" (§6.2, p. 18) |
| Approach combination | directed-evolution-style library construction followed by machine learning: "Machine learning can also be integrated with directed evolution to identify transferable sequence features underlying high-secretion phenotypes"; the library of 447 XPR2-presignal variants was then mined by ML to "decode the sequence determinants of high secretion", identifying signal peptides that raised extracellular NanoLuc activity up to 2.91-fold (§6.2, p. 18). See [[directed-evolution]], [[machine-learning]] |
| Source wording | "Wu et al. constructed a library of 447 variants based on the XPR2-presignal peptide in Yarrowia lipolytica and applied machine learning to decode the sequence determinants of high secretion. This approach identified signal peptides that increased extracellular NanoLuc activity by up to 2.91-fold, with demonstrated transferability to β-galactosidase, α-amylase, and PET hydrolase" (§6.2, p. 18) |
| Classification rationale | `Computational/ML-guided` and `Random mutagenesis`: the only engineering described is a variant library of the native XPR2 presignal mined by machine learning, which the review frames as ML integrated with directed evolution (§6.2, p. 18). The review gives no strain-level genome engineering for this organism (ingest inference) |

## Key Details

### In [[guo-2026-milk-proteins]] (§6.2, p. 18; Fig. 5, p. 16)

- The study is one of two signal-peptide examples in §6.2, the other being [[spgo]], a deep generative
  model whose designed peptide secreted a snake-venom peptide at 154 mg/L (§6.2, p. 18).
- The review's conclusion from both: "these studies establish that signal-peptide performance encodes
  learnable and reconstructible sequence logic" (§6.2, p. 18).
- The transferability of the identified peptides to β-galactosidase, α-amylase and PET hydrolase is the
  review's evidence that the learned features are portable across cargo proteins (§6.2, p. 18).
- Fig. 5 panel B illustrates the region-specific partitioned signal-peptide design but carries none of
  these numbers; the figure "names only two of the models the text discusses" and attaches no name to the
  partitioned-design block ([[extracted/guo-2026-milk-proteins/figures/fig-5.md|Fig. 5 description]],
  p. 16; image).

  > [!uncertain] Not a milk-protein result
  > The 2.91-fold gain is an extracellular NanoLuc reporter activity in this yeast, not a milk-protein
  > titer, and the review states generally that the tools in §6 "were developed in broader
  > recombinant-protein or biomanufacturing systems rather than in milk-protein-specific workflows"
  > (§6, p. 16).

## Variants

| Variant | Mutations or genotype | Parent | Approach | Measured change | Conditions & scale | Source |
|---|---|---|---|---|---|---|
| 447-member XPR2-presignal variant library (individual variants unnamed) | signal-peptide sequence variants of the XPR2 presignal; substitutions not listed | native XPR2 presignal peptide of *Yarrowia lipolytica* | Computational/ML-guided (ML applied to a directed-evolution library) | extracellular NanoLuc activity up to 2.91-fold higher | not stated; scale not stated | [[guo-2026-milk-proteins]] §6.2, p. 18 |

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Size of the XPR2-presignal variant library | 447 | variants | *Yarrowia lipolytica* (strain not stated) | not stated | machine learning applied to decode secretion determinants | [[guo-2026-milk-proteins]] §6.2, p. 18 |
| Increase in extracellular NanoLuc activity | up to 2.91 | fold | *Yarrowia lipolytica* (strain not stated) | not stated | best variants of the 447-member library; transferable to β-galactosidase, α-amylase and PET hydrolase; temperature, pH, medium and time not stated | [[guo-2026-milk-proteins]] §6.2, p. 18 |

## Relationships

- **used-in-process** [[precision-fermentation]] (as a secretion host in the cited study, §6.2, p. 18)
- **produces** secreted heterologous proteins via engineered [[signal-peptide]]s (§6.2, p. 18)
- **contrasts-with** [[komagataella-phaffii]] and [[saccharomyces-cerevisiae]], the review's yeast chassis
  for milk proteins (§3.1, pp. 7–8) (ingest observation)
- **used-by** [[machine-learning]] and [[directed-evolution]] in the combined workflow (§6.2, p. 18)

## Sources

- [[guo-2026-milk-proteins]] (`rational design milk proteins.pdf`): §6, p. 16; §6.2, p. 18; Fig. 5, p. 16
