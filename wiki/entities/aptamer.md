---
title: "Aptamer"
type: entity
category: gene-protein
aliases: ["aptamers", "RNA aptamer"]
sources: [kim-2026-genai-synbio]
created: 2026-10-22
updated: 2026-10-22
---

# Aptamer

**Definition:** One of the "small functional elements" of the RNA regulatory toolkit of synthetic
biology, listed together with ribozymes ([[kim-2026-genai-synbio]] p. 5). Fig. 3B draws one as a
stem-loop with a small cube bound in the loop, labelled "Ligand" (Fig. 3B, p. 4; image).

## Key Details

### In [[kim-2026-genai-synbio]] (pp. 4–5)

- **Structure-aware design.** [[rhodesign]] "represented a key advance toward tertiary structure-aware
  RNA design, employing geometric representation learning with transformer architectures trained on
  large-scale structural datasets and DL-predicted tertiary structures. This approach enabled de novo
  generation of fluorescent aptamers that maintained fold integrity and ligand responsiveness, with
  experimental validation confirming activity" (p. 5). The aptamer is therefore the article's main
  example of an experimentally validated de novo RNA element from a structure-driven framework.
- **Sequence-centric design.** "Early demonstrations include RaptGen, which generated novel aptamers
  by interpolating across functional sequence space from SELEX (systematic evolution of ligands by
  eponential enrichment) enriched libraries, retaining high target affinity in vitro" (p. 5; the
  misprint "eponential" is the article's own). See [[raptgen]].
- **Why structure matters here.** "Regulatory RNA elements are often defined by their structural
  conformations, which determine functional specificity", which is the stated rationale for
  structure-driven generative RNA frameworks (p. 5).
- **What is not quantified.** "High target affinity" and "ligand responsiveness" are not given as
  numbers: no dissociation constants, fluorescence values, ligand identities or assay conditions
  appear anywhere in the article, so no quantitative row can be recorded for aptamers
  `(ingest observation)`.
- **The field-level caveat.** For RNA generally, "most advances to date remain computational and
  validated primarily in silico" (p. 5); the aptamer results above are among the exceptions, being
  validated experimentally and in vitro respectively.

## Relationships

- **is-a** small functional RNA element of the synthetic biology toolkit (p. 5)
- **used-by** [[rhodesign]], [[raptgen]] — the frameworks that generated de novo aptamers
- **contrasts-with** [[ribozyme]], the catalytic member of the same "small functional elements" group
  (p. 5)
- **validated-by** in vitro binding and fluorescence activity assays; conditions not stated (p. 5)
- **part-of** the RNA element layer of [[synthetic-biology]] design (p. 5)

## Sources

- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): Fig. 3B, p. 4; p. 5
