---
title: "Unfolded protein response"
type: entity
category: pathway
aliases: ["UPR"]
sources: [guo-2026-milk-proteins, lu-2026-microbial-proteins]
created: 2026-10-22
updated: 2026-10-23
---

# Unfolded protein response

**Definition:** The stress response triggered when unfolded proteins accumulate in the endoplasmic
reticulum, "[p]articularly when the translation or transport rate exceeds the folding rate"
([[guo-2026-milk-proteins]] §3.2, p. 9). "The core of the UPR is the 'stress sensing—nonclassical mRNA
splicing—transcriptional reprogramming' signaling cascade" (§3.2, p. 9).

## Key Details

### The cascade in yeast ([[guo-2026-milk-proteins]] §3.2, p. 9)

- "In yeast, this process is primarily mediated by HAC1: Ire1 catalyzes the splicing of HAC1 mRNA,
  generating a translatable active transcript that induces the expression of molecular chaperones,
  folding enzymes, and ER homeostasis-related genes, thereby enhancing folding and secretion capacity"
  ([[messenger-rna]]).
- It becomes the limiting factor once resource bottlenecks are relieved: "protein folding, disulfide
  bond formation, and ER-Golgi transport often become the new limiting steps for secreted proteins",
  so "coexpression of molecular chaperones, folding enzymes, and regulation of the UPR are necessary
  to enhance folding and secretion capacity" (§3.2, p. 9).
- Fig. 2C places UPR modulation in systems-level metabolic and secretory-pathway rewiring, with
  chaperone coexpression, ER-Golgi trafficking and PTM optimization (Fig. 2, p. 6).

### Engineering it (§3.2, p. 9)

- **Coexpression with a folding enzyme.** Coexpressing "the UPR transcription factor HAC1 with the
  folding enzyme PDI1" alleviated ER folding stress and increased secretion "by approximately 2.2
  times" ([[disulfide-bond-engineering]]).
- **Strengthening the whole cascade.** UPR engineering "should not be limited to single-point
  overexpression of HAC1, but should focus on strengthening the entire UPR signaling cascade. By
  combining modifications in unfolded protein sensing, HAC1 mRNA splicing and ligation, mRNA
  degradation and translation, and Hac1p degradation, engineered strains improved the secretion of
  α-amylase and human serum albumin by approximately 3.3-fold and 15.3-fold, respectively,
  outperforming single HAC1 overexpression". The review's reading: "enhancing UPR signal transduction
  efficiency and homeostatic regulation is more effective in meeting high-load secretion demands".
- **Feedback-responsive circuits.** A proposed framework uses "the IRE1-mediated XBP1 nonclassical
  splicing product, XBP1s, as an endogenous signal for protein toxicity stress", incorporated "into an
  artificial genetic circuit to achieve dynamic on-demand regulation of the UPR, thereby avoiding the
  adaptive costs and cellular toxicity associated with sustained UPR activation, while improving the
  yield of secretory therapeutic proteins and cell viability" ([[synthetic-gene-circuit]]).

### Why it matters for milk proteins

- Milk proteins "have large molecular weights and complex spatial folding and modifications, often
  leading to high metabolic burdens on host cells and limitations in secretion and transport" (§3.2,
  p. 9).
- "Overall, efficient production of milk-derived proteins requires coordinated optimization of
  promoters, copy number, codons, and signal peptides, alongside reinforcement of central metabolism
  and chaperone-UPR-mediated folding capacity. This integrated strategy improves titer, quality, and
  robustness, with ER-Golgi interface optimization being particularly critical in large-scale
  fermentation where high-molecular-weight milk proteins impose substantial cellular stress" (§3.2,
  p. 9; [[codon-optimization]], [[signal-peptide]], [[promoter]], [[titer]],
  [[fermentation-scale-up]]).
- Beyond folding control, vesicle transport homeostasis depends on factors such as p24 proteins and
  Tango1, "important targets for secretion system engineering", and a tangled tubular network formed by
  ER extensions also participates in ER-Golgi transport, where "[e]nhancing the stability of this
  network improves protein transport efficiency, alleviates ER congestion, and reduces folding burden"
  (§3.2, p. 9).

## Quantitative Data

Every value below is reported second-hand by this review from a cited primary study; the review states
no further conditions, so `Conditions` is `not stated` except where the review gives one.

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Increase in secretion from HAC1 plus PDI1 coexpression | approximately 2.2 | times | not stated (yeast, per the section context) | not stated | not stated | [[guo-2026-milk-proteins]] §3.2, p. 9 |
| Improvement in alpha-amylase secretion from whole-cascade UPR engineering | approximately 3.3 | -fold | not stated (yeast, per the section context) | not stated | combined modifications in sensing, HAC1 mRNA splicing and ligation, mRNA degradation and translation, Hac1p degradation | [[guo-2026-milk-proteins]] §3.2, p. 9 |
| Improvement in human serum albumin secretion from whole-cascade UPR engineering | approximately 15.3 | -fold | not stated (yeast, per the section context) | not stated | as above | [[guo-2026-milk-proteins]] §3.2, p. 9 |

### In [[lu-2026-microbial-proteins]] (§2.2.1, p. 9; §2.4.2, p. 11)

- **Activated deliberately to raise secretion.** In [[komagataella-phaffii]] KM71H, "copy-number
  amplification and activation of the unfolded protein response via Hac1p coexpression increased HLY
  secretion from 437 mg/L and 61,900 U/mL to 520 mg/L and 78,600 U/mL" (§2.4.2, p. 11). See
  [[lysozyme]], [[chaperone-coexpression]].
- **Modulated for a difficult glycoprotein.** [[curculin]] production in [[aspergillus-oryzae]]
  required "sophisticated coexpression strategies involving glycosylated subunits and UPR
  modulation" to reach 2.0 mg/L (§2.2.1, p. 9).
- The review treats the response as a lever rather than a stress symptom: it is listed among the
  "[p]rocess optimisation strategies" of the secretory pathway, alongside chaperone coexpression and
  ER–Golgi trafficking engineering (ingest observation).

## Relationships

- **part-of** host secretory engineering within [[precision-fermentation]]
- **improves** secretion and [[titer]] when engineered
- **uses** [[messenger-rna]] splicing (HAC1, XBP1) as its signal
- **uses** [[synthetic-gene-circuit]] (the XBP1s feedback circuit)
- **contrasts-with** [[codon-optimization]] (translation-side lever) and [[signal-peptide]] adaptation
- **used-in-process** [[fermentation-scale-up]] (ER-Golgi optimization is called particularly critical
  at large scale)

## Sources

- [[guo-2026-milk-proteins]] (`rational design milk proteins.pdf`): Fig. 2, p. 6; §3.2, p. 9
- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §2.2.1, p. 9; §2.4.2, p. 11
