---
title: "Yarrowia lipolytica"
type: entity
category: organism-strain
aliases: ["Y. lipolytica"]
sources: [guo-2026-milk-proteins, lu-2026-microbial-proteins, li-2024-phenolic-acids, ullah-2026-enzyme-engineering]
engineering_approach: [Computational/ML-guided, Random mutagenesis]
created: 2026-10-23
updated: 2026-10-26
---

# Yarrowia lipolytica

**Definition:** A yeast that appears in [[guo-2026-milk-proteins]] as the host of a machine-learning-decoded
signal-peptide library: "Wu et al. constructed a library of 447 variants based on the XPR2-presignal
peptide in *Yarrowia lipolytica* and applied machine learning to decode the sequence determinants of high
secretion" (§6.2, p. 18).

## Profile

| Field | Value |
|---|---|
| Species | *Yarrowia lipolytica* ([[guo-2026-milk-proteins]] §6.2, p. 18; [[lu-2026-microbial-proteins]] §2.5.3, p. 12; [[li-2024-phenolic-acids]] §3.2, p. 4) |
| Sources reviewed | [[guo-2026-milk-proteins]], [[lu-2026-microbial-proteins]], [[li-2024-phenolic-acids]], [[ullah-2026-enzyme-engineering]] |
| Food role | secretion host in the cited signal-peptide engineering study, not listed among the milk-protein chassis; [[ullah-2026-enzyme-engineering]] adds one pathway-level use, "AI-driven flux balance analysis … for enhanced production of fatty acids" in this organism (§4.3, p. 12) ([[guo-2026-milk-proteins]] §6.2, p. 18); in [[lu-2026-microbial-proteins]] it is not a host at all but the **source organism** of the Lip2 lipase that [[komagataella-phaffii]] produces, and the organism named in a GRAS notice for a lipase expressed in that yeast (§2.5.3, p. 12; reference list, p. 26); in [[li-2024-phenolic-acids]] it is named once, in a list of "eukaryotic and prokaryotic cell factories" in which the heterologous phosphoketolase pathway has been used to raise erythrose-4-phosphate supply (§3.2, p. 4) |
| Parent strain | not stated |
| Genetic modifications | a 447-member variant library "based on the XPR2-presignal peptide"; individual sequences and mutations are not given (§6.2, p. 18). See [[signal-peptide]] |
| Products | reporter and enzyme secretion rather than milk proteins: extracellular NanoLuc, with transferability to β-galactosidase ([[guo-2026-milk-proteins]] §6.2, p. 18); as a gene donor, the Lip2 [[lipase]], which reached 38,500 U/mL when expressed in [[komagataella-phaffii]] ([[lu-2026-microbial-proteins]] §2.5.3, p. 12) |
| Approach combination | directed-evolution-style library construction followed by machine learning: "Machine learning can also be integrated with directed evolution to identify transferable sequence features underlying high-secretion phenotypes"; the library of 447 XPR2-presignal variants was then mined by ML to "decode the sequence determinants of high secretion", identifying signal peptides that raised extracellular NanoLuc activity up to 2.91-fold (§6.2, p. 18). See [[directed-evolution]], [[machine-learning]] |
| Source wording | "Wu et al. constructed a library of 447 variants based on the XPR2-presignal peptide in Yarrowia lipolytica and applied machine learning to decode the sequence determinants of high secretion. This approach identified signal peptides that increased extracellular NanoLuc activity by up to 2.91-fold, with demonstrated transferability to β-galactosidase, α-amylase, and PET hydrolase" (§6.2, p. 18) |
| Classification rationale | `Computational/ML-guided` and `Random mutagenesis` from [[guo-2026-milk-proteins]], whose only engineering of this organism is an ML-guided variant library of its native XPR2 presignal peptide (§6.2, p. 18). [[lu-2026-microbial-proteins]] engineers the *gene* rather than this organism — Lip2 is codon-optimized as syn-lip and expressed elsewhere — so it adds no value here (ingest inference). [[li-2024-phenolic-acids]] names the organism only in a list and describes no engineering of it, so it adds no value either (ingest inference) |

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

### In [[lu-2026-microbial-proteins]] (§2.5.3, p. 12)

- This source uses the species as a **gene donor, not a host**: "*Yarrowia lipolytica* lipase (Lip2)
  has been efficiently produced in *P. pastoris* through comprehensive strain engineering. Codon
  optimization via de novo gene design generated syn-lip, which demonstrated significantly enhanced
  expression compared to the native lip2 gene" (§2.5.3, p. 12). See [[lipase]],
  [[codon-optimization]].
- The resulting process reached 38,500 U/mL with 2820 mg/L protein at a wet cell weight of 262 g/L,
  after 96-h methanol induction under PAOX1 (§2.5.3, p. 12).
- A GRAS notice for a lipase "Produced by *Komagataella phaffii* Expressing a Gene Encoding Lipase
  From *Yarrowia lipolytica*" (GRN No. 1201) is in the reference list (p. 26), so the donor–host
  split is recognised in the regulatory record too. See [[gras]].

### In [[li-2024-phenolic-acids]] (§3.2, p. 4)

- Named once, among the "several eukaryotic and prokaryotic cell factories" — with
  [[saccharomyces-cerevisiae]], [[escherichia-coli]] and [[pseudomonas-putida]] — in which "the
  heterologous phosphoketolase (PHK) pathway has been employed to increase the E4P supply" for aromatic
  compounds. No result, strain or engineering detail is given for this organism. See
  [[pentose-phosphate-pathway]], [[shikimate-pathway]].

## Variants

| Variant | Mutations or genotype | Parent | Approach | Measured change | Conditions & scale | Source |
|---|---|---|---|---|---|---|
| 447-member XPR2-presignal variant library (individual variants unnamed) | signal-peptide sequence variants of the XPR2 presignal; substitutions not listed | native XPR2 presignal peptide of *Yarrowia lipolytica* | Computational/ML-guided (ML applied to a directed-evolution library) | extracellular NanoLuc activity up to 2.91-fold higher | not stated; scale not stated | [[guo-2026-milk-proteins]] §6.2, p. 18 |

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Activity of its Lip2 lipase, expressed in another host | 38,500 | U/mL | [[komagataella-phaffii]] | bench | codon-optimized syn-lip; PAOX1; 96-h methanol induction; unit not defined | [[lu-2026-microbial-proteins]] §2.5.3, p. 12 |
| Size of the XPR2-presignal variant library | 447 | variants | *Yarrowia lipolytica* (strain not stated) | not stated | machine learning applied to decode secretion determinants | [[guo-2026-milk-proteins]] §6.2, p. 18 |
| Increase in extracellular NanoLuc activity | up to 2.91 | fold | *Yarrowia lipolytica* (strain not stated) | not stated | best variants of the 447-member library; transferable to β-galactosidase, α-amylase and PET hydrolase; temperature, pH, medium and time not stated | [[guo-2026-milk-proteins]] §6.2, p. 18 |

### In [[ullah-2026-enzyme-engineering]] (§4.3, p. 12)

- **Named for one pathway-level result:** "AI-driven flux balance analysis has aided in selecting enzyme
  candidates for enhanced production of fatty acids in Yarrowia lipolytica through choosing
  nonconventional enzyme candidates" (§4.3, p. 12). See [[genome-scale-metabolic-model]].
- As in the two earlier sources that name this organism, no titer, strain or condition is reported
  (ingest observation). This is the organism's fourth single-mention appearance in the wiki.

## Relationships

- **used-in-process** [[precision-fermentation]] (as a secretion host in the cited study, §6.2, p. 18)
- **produces** secreted heterologous proteins via engineered [[signal-peptide]]s (§6.2, p. 18)
- **contrasts-with** [[komagataella-phaffii]] and [[saccharomyces-cerevisiae]], the review's yeast chassis
  for milk proteins (§3.1, pp. 7–8) (ingest observation)
- **used-by** [[machine-learning]] and [[directed-evolution]] in the combined workflow (§6.2, p. 18)

## Sources

- [[guo-2026-milk-proteins]] (`rational design milk proteins.pdf`): §6, p. 16; §6.2, p. 18; Fig. 5, p. 16
- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §2.5.3, p. 12
- [[li-2024-phenolic-acids]] (`08 metabolic engineering phenolic acids.pdf`): §3.2, p. 4
- [[ullah-2026-enzyme-engineering]] (`10 AI driven biocatalyst design.pdf`): §4.3, p. 12
