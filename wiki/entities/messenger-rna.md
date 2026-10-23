---
title: "Messenger RNA"
type: entity
category: gene-protein
aliases: ["mRNA"]
sources: [kim-2026-genai-synbio]
created: 2026-10-22
updated: 2026-10-22
---

# Messenger RNA

**Definition:** One of the "core translational enablers" of the RNA toolkit of synthetic biology,
listed with transfer RNA and ribosomal RNA ([[kim-2026-genai-synbio]] p. 5). Fig. 3B draws the
construct as a 5′ cap circle followed by boxes "5′ UTR", "CDS" and "3′ UTR", ending in "Poly (A)"
(Fig. 3B, p. 4; image).

## Key Details

### In [[kim-2026-genai-synbio]] (pp. 4–6)

- **The design framework.** "GEMORNA introduced a multimodal transformer framework for de novo mRNA
  design, combining an encoder-decoder model that generates coding sequences (CDSs) from protein
  inputs with a decoder-only model producing UTRs fine-tuned using experimental metrics of
  translational efficiency and stability" (p. 6). See [[gemorna]], [[untranslated-region]].
- **How it was validated.** "Experimental validation demonstrated robust antibody responses in mice
  vaccinated with COVID-19 mRNAs incorporating the designed CDSs, along with cellular validation of
  full-length and circular mRNAs exhibiting improved durability and protein expression" (p. 6). The
  antibody titres, the comparator, the cell type and the size of the durability and expression gains
  are all not stated.
- **Why the design space moved.** "Growing interest in RNA therapeutics has accelerated the design
  space from microbial to mammalian systems and clinical applications" (p. 6) — the article's stated
  reason why mRNA design, unlike most RNA element design, reaches in vivo and clinical contexts.
- **Where it sits among RNA foundation models.** The article places GEMORNA among the generative RNA
  foundation models that "have progressed toward de novo RNA element design", after GPT-style
  autoregressive frameworks for rRNAs and protein-binding RNAs and masked discrete diffusion models
  for computationally validated tRNAs (pp. 5–6). See [[rna-foundation-model]].
- **Related classes left out.** Pre-mRNAs are named among the "underexplored regulatory RNA classes"
  for which datasets are still missing, with internal ribosome entry sites and long non-coding RNAs
  (p. 6). None has a page here.
- No sequence lengths, titres, expression levels or half-lives are given for any designed mRNA, so no
  quantitative row can be recorded `(ingest observation)`.

## Relationships

- **is-a** core translational enabler of the RNA toolkit (p. 5)
- **used-by** [[gemorna]], the framework that designs its CDS and UTR components (p. 6)
- **used-in-process** translation — it carries the coding sequence the ribosome reads (p. 5)
- **validated-by** antibody-response experiments in mice and cellular durability and
  protein-expression assays (p. 6)
- **part-of** [[rna-foundation-model]] design targets, and of the RNA element layer of
  [[synthetic-biology]] (pp. 5–6)

Parts with their own pages: [[untranslated-region]]. The 5′ cap, CDS and poly(A) tail are drawn in
Fig. 3B but have no pages here.

## Sources

- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): Fig. 3B, p. 4; pp. 5–6
