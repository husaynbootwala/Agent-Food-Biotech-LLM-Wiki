---
title: "Ribosome-binding site"
type: entity
category: gene-protein
aliases: ["RBS", "RBSs"]
sources: [kim-2026-genai-synbio]
created: 2026-10-22
updated: 2026-10-22
---

# Ribosome-binding site

**Definition:** One of the "regulatory control elements" of the RNA toolkit of synthetic biology,
listed together with untranslated regions ([[kim-2026-genai-synbio]] p. 5); in bacterial systems its
exposure is what initiates translation (p. 8).

## Key Details

### In [[kim-2026-genai-synbio]] (pp. 5–6, 8)

- **Designed by a predictor coupled to a generator.** "[A study] integrated a convolutional neural
  network (CNN)-based activity predictor with a generative adversarial network (GAN)-based generator
  to design bacterial regulatory RNA sequences, including RBSs that achieved targeted experimental
  outputs" (p. 5). What the targeted outputs were, and how close the designs came, are not stated.
  See [[convolutional-neural-network]], [[generative-adversarial-network]].
- **One of the two best-served contexts.** "Although high-throughput, functionally annotated datasets
  have enabled function-guided RNA design, progress remains limited to a few well-characterized
  contexts, such as bacterial RBSs and human UTRs" (p. 6). See [[untranslated-region]].
- **The switchable RBS.** Optimized [[rna-toehold-switch]]es "reconfigure their secondary structure
  upon hybridization with a complementary RNA target, exposing a previously inaccessible RBS in
  bacterial systems to initiate translation" (p. 8). Fig. 4A labels "Ribosome binding site" on the
  loop of the hairpin, with "Target binding site" on the 5′ arm, "Translation start site" on a short
  segment and "Coding gene" on the box downstream (Fig. 4A, p. 8; image).
- The article gives no RBS sequences, strengths or translation-rate values, and does not say which
  bacterium the designed RBSs were tested in — only that the sequences were bacterial
  `(ingest observation)`.

## Agreements & Contradictions

Register entries that involve this page:

- [[contradictions#gan-limitations-versus-proteingan-success]]: tension (within one source); status open

## Relationships

- **part-of** [[rna-toehold-switch]] — the element the switch hides and then exposes (p. 8)
- **used-in-process** translation initiation in bacterial systems (p. 8)
- **contrasts-with** [[untranslated-region]], its mammalian counterpart in the article's pairing of
  "bacterial RBSs and human UTRs" (p. 6)
- **uses** [[generative-adversarial-network]] generation steered by a
  [[convolutional-neural-network]] activity predictor, in the framework that designed it (p. 5)
- **validated-by** reporter experiments in bacteria; the toehold-switch work was tested in
  [[escherichia-coli]] (pp. 5, 8)

## Sources

- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): pp. 5–6; Fig. 4A, p. 8
