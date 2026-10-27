---
title: "Untranslated region"
type: entity
category: gene-protein
aliases: ["UTR", "UTRs", "5' UTR", "3' UTR"]
sources: [kim-2026-genai-synbio, lu-2026-microbial-proteins, chen-2020-terpenoid-flavor]
created: 2026-10-22
updated: 2026-10-27
---

# Untranslated region

**Definition:** One of the "regulatory control elements" of the RNA toolkit of synthetic biology,
listed together with ribosome-binding sites ([[kim-2026-genai-synbio]] p. 5). Fig. 3C draws UTRs as
the yellow ends of a linear gene model, labelled "5′UTR" and "3′UTR", inside the bracket for
"Transcribed regions" and flanking the "Open reading frame" (Fig. 3C, p. 4; image).

## Key Details

### In [[kim-2026-genai-synbio]] (pp. 4–6)

- **Position in the construct.** Fig. 3B draws the [[messenger-rna]] as a 5′ cap circle followed by
  boxes "5′ UTR", "CDS", "3′ UTR" and ending in "Poly (A)" (Fig. 3B, p. 4; image).
- **GAN-based design from MPRA data.** "In mammalian systems, [a study] used massively parallel
  reporter assay (MPRA) datasets with a CNN-based activity predictor in a GAN-based iterative
  framework to produce short fragments (25 or 50 nt) within 5′ UTRs that enhanced translation of a
  gene-editing enzyme in human cells" (p. 5; see the table below). See
  [[massively-parallel-reporter-assay]], [[convolutional-neural-network]],
  [[generative-adversarial-network]]. The size of the translation gain is not stated.
- **Predictive RNA foundation model used for design.** "UTR-LM, pre-trained on endogenous 5′ UTR
  datasets and fine-tuned to predict ribosome loading, enabled the identification of functional
  5′ UTRs. These sequences were subsequently optimized through iterative model-guided mutagenesis,
  with experimental validation confirming modulation of protein expression in human cells" (p. 5).
  The article classes UTR-LM as "not explicitly generative" but with "design-guiding potential"
  (p. 5). See [[utr-lm]].
- **Generative UTR design.** [[gemorna]] combines "an encoder-decoder model that generates coding
  sequences (CDSs) from protein inputs with a decoder-only model producing UTRs fine-tuned using
  experimental metrics of translational efficiency and stability" (p. 6).
- **UTRs inside multi-component DNA architectures.** Models trained on native yeast genomic sequences
  and fine-tuned across the full transcriptional dynamic range "enabled the de novo synthesis of
  multi-component regulatory architectures comprising promoters, UTRs, and terminators" (p. 6). See
  [[promoter]], [[saccharomyces-cerevisiae]].
- **How far this has got.** "Although high-throughput, functionally annotated datasets have enabled
  function-guided RNA design, progress remains limited to a few well-characterized contexts, such as
  bacterial RBSs and human UTRs" (p. 6) — so the UTR is one of only two element classes the article
  names as well served. See [[ribosome-binding-site]].
- **Adjacent classes still unexplored.** Future work is said to depend on datasets "encompassing
  underexplored regulatory RNA classes, such as internal ribosome entry sites (IRESs), pre-mRNAs, and
  long non-coding RNAs" (p. 6). None of these has a page here.
- No UTR sequences, expression values or ribosome-loading numbers are given; only the fragment lengths
  below `(ingest observation)`.


### In [[chen-2020-terpenoid-flavor]]

- **The 5′ UTR is treated as a separate control point from the RBS**, and the two are varied together:
  Fig. 3 labels the panel "RBS and 5′ UTR library" (Fig. 3, p. 4).
- **Its effect is not only on initiation rate.** "The 5′ untranslated region (UTR) between promoter and
  RBS seems to have other influences" beyond the near-linear RBS-strength relationship
  (§Translational and Post-Translational Control…, p. 6).
- **In yeast it acts through structure**: "studies have demonstrated that engineering the mRNA
  secondary structure around the 5′ UTR regions in *S. cerevisiae* is effective to reduce protein
  translation" (§Translational…, p. 6) — used here to turn expression down rather than up, which is
  what pathway balancing needs.
- **It does give one measured result**: "The 5′ UTR regions of Dxs, Idi, and β-carotene biosynthetic
  enzymes were systematically optimized, resulting in 13-fold increase in β-carotene yield"
  (§Translational…, p. 6). No sequence and no design tool is given anywhere (ingest observation).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Length of designed 5′ UTR fragments | 25 or 50 | nt | not stated (human cells) | not stated | MPRA-derived training data; gene-editing enzyme as reporter; no other conditions stated | [[kim-2026-genai-synbio]] p. 5 |

## Agreements & Contradictions

Register entries that involve this page:

- [[contradictions#gan-limitations-versus-proteingan-success]]: tension (within one source); status open

### In [[lu-2026-microbial-proteins]] (§3.3.1, p. 15)

- Named only as one of the "core genetic parts such as promoters, ribosome binding sites (RBSs),
  untranslated regions, terminators, and regulatory proteins" that genetic module engineering tunes
  (§3.3.1, p. 15). The review's two ML-designed-part results are for a promoter and an RBS; it
  reports no UTR design case (ingest observation). See [[machine-learning]], [[promoter]],
  [[ribosome-binding-site]].

## Relationships

- **part-of** [[messenger-rna]] (Fig. 3B, p. 4; image)
- **used-by** [[utr-lm]], [[gemorna]] — the models that identify or generate UTRs
- **measured-by** [[massively-parallel-reporter-assay]]; ribosome loading is the fine-tuning target of
  [[utr-lm]] (p. 5)
- **contrasts-with** [[ribosome-binding-site]], its bacterial counterpart in the article's pairing of
  "bacterial RBSs and human UTRs" (p. 6)
- **part-of** multi-component regulatory architectures together with [[promoter]]s and terminators
  (p. 6)
- **validated-by** protein-expression experiments in human cells (p. 5)

## Sources

- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): Figs. 3B and 3C, p. 4; pp. 5–6
- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §3.3.1, p. 15
- [[chen-2020-terpenoid-flavor]] (`12 terpenoid flavor and fragrance.pdf`): §Translational and Post-Translational Control…, p. 6; Fig. 3, p. 4
