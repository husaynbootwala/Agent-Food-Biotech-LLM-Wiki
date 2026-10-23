---
title: "Cis-regulatory element"
type: entity
category: gene-protein
aliases: ["CRE", "CREs"]
sources: [kim-2026-genai-synbio]
created: 2026-10-22
updated: 2026-10-22
---

# Cis-regulatory element

**Definition:** The class of DNA regulatory elements, "including promoters, enhancers, silencers, and
insulators", that "govern spatiotemporal gene expression and form the foundation of synthetic gene
circuit design" ([[kim-2026-genai-synbio]] p. 6).

## Key Details

### In [[kim-2026-genai-synbio]] (pp. 4, 6–7)

- **Why DNA design differs from protein and RNA design.** "Unlike protein and RNA design, which often
  emphasize structural objectives, DNA element design operates primarily within a sequence-defined
  landscape" (p. 6).
- **How much is unexplored.** "Despite the abundance of resources and the relative simplicity of DNA
  sequence-function principles, current generative AI frameworks remain limited in scope, leaving
  much of the vast regulatory landscapes, spanning a million annotated elements across human and
  mouse genomes, largely unexplored" (p. 6; see the table below).
- **What makes the problem hard.** "Challenges arise from the intrinsic complexity of cis-regulatory
  logic, governed by chromatin state, transcription factor binding, epigenetic landscapes, and
  higher-order architectural features that vary across biological contexts" (p. 6).
- **The enabling resources.** AI integration at the DNA level is credited to large-scale sequence
  repositories (GenBank, RefSeq, the Sequence Read Archive) together with genomics and epigenomics
  consortia (ENCODE, Roadmap Epigenomics), plus "advances in genome, epigenome, and regulome
  profiling, high-throughput functional assays, and DL-driven inference of regulatory grammar"
  (p. 6). None of these resources has a page here.
- **First generation of designs.** "Early applications of generative AI for de novo DNA element design
  largely concentrated on constructing functionally plausible synthetic CRE variants in bacterial and
  yeast systems" — a WGAN trained on native *E. coli* [[promoter]]s and a GAN-based
  activation-maximizing framework for [[enhancer]]s. These "established the feasibility of generative
  AI-guided synthetic CRE variant designs but remained confined to functional plausibility within
  isolated elements without capturing long-range or combinatorial dependencies" (p. 6).
- **Second generation: conditioning on objectives.** "Subsequent advances have shifted from generating
  plausible variants to the guided design of functional DNA regulatory elements conditioned on
  specific objectives in synthetic biology", beginning with conditional GANs such as [[deepseed]]
  (p. 6), then discrete diffusion and flow-matching models "advancing beyond unconditional generation
  toward guided, context-aware CRE design conditioned on functional properties", most of which remain
  "primarily computationally validated" (p. 7).
- **Chromatin-aware design.** "A notable development is a discrete diffusion-based framework that
  enables guided de novo generation of cell-type-specific DNA regulatory sequences within
  chromatin-accessible DNase I hypersensitive sites (DHSs)" (p. 7).
- **Predictive optimization still dominates.** "Despite growing efforts in generative AI to incorporate
  more sophisticated design objectives, predictive DL-guided optimization remains one of the most
  widely adopted approaches for context-specific regulatory DNA design in synthetic biology", and
  although "not explicitly generative, these methods have proven effective in producing functional
  CREs within synthetic biological systems" (p. 7) — see [[coda]] and [[promodgde]].
- **The standing limit.** "Yet the scope and function of truly de novo regulatory sequences remain
  constrained by the multilayered complexity of the cis-regulatory code" (p. 7). The stated frontier
  is "genomic language models trained on large-scale genomic corpora to generate de novo regulatory
  DNA sequences with defined functional profiles" (p. 7).
- **In the figure.** Fig. 3C puts a dashed sub-box labelled "Cis regulatory elements (CREs)" around
  three cartoons — "Promoter" (boxes "Proximal" and "Core" with a transcription-start arrow),
  "Enhancer" (a looped nucleosome fibre contacting a promoter, with transcription factors) and
  "Terminator" (a box with a flat-headed stop symbol). The DHS and the
  [[untranslated-region]] are drawn in the same panel but outside the CRE box
  (Fig. 3C, p. 4; image).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Annotated regulatory elements in human and mouse genomes | a million | elements | human; mouse | not stated | database count; ENCODE and Roadmap Epigenomics consortia | [[kim-2026-genai-synbio]] p. 6 |

## Relationships

- **part-of** [[synthetic-gene-circuit]] design — CREs "form the foundation" of it (p. 6)
- **used-by** [[deepseed]], [[coda]], [[promodgde]] — the frameworks that design CREs
- **contrasts-with** protein and RNA design, which "emphasize structural objectives" rather than a
  sequence-defined landscape (p. 6)
- **measured-by** [[massively-parallel-reporter-assay]] and other high-throughput functional assays
  (pp. 6–7)
- **validated-by** reporter experiments in [[escherichia-coli]], [[saccharomyces-cerevisiae]] and
  human cells; most diffusion-based frameworks remain in silico only (pp. 6–7)

Members with their own pages: [[promoter]], [[enhancer]]. Silencers, insulators and terminators are
mentioned by the article without pages here.

## Sources

- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): Fig. 3C, p. 4; pp. 6–7
