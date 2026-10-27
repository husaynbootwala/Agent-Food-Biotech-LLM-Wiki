---
title: "Protein Data Bank"
type: entity
category: dataset
aliases: ["PDB"]
sources: [kim-2026-genai-synbio, wu-2026-food-enzymes]
created: 2026-10-23
updated: 2026-10-26
---

# Protein Data Bank

**Definition:** A public repository of protein structures, named in [[kim-2026-genai-synbio]] as one of
the "large-scale repositories such as UniProt and the Protein Data Bank (PDB)" that drove the early
advances of AI in protein design (p. 2), and in [[wu-2026-food-enzymes]] as the origin of the "static
crystal structures" used as input to structure-based design (§3.2.1, p. 9).

## Key Details

### In [[kim-2026-genai-synbio]] (p. 2; Fig. 1, p. 2; ref. 50, p. 12)

- **Role:** one of the two data foundations credited for protein-side progress, cited with [[uniprot]]:
  "proteins have seen some of the earliest and most transformative advances in AI integration, driven by
  large-scale repositories such as UniProt and the Protein Data Bank (PDB)" (p. 2).
- Fig. 1 box 1, "Synthetic biology datasets", lists "e.g., Uniprot, PDB, RNAcentral, NCBI" under "Public
  databases and repositories" ([[extracted/kim-2026-genai-synbio/figures/fig-1.md|Fig. 1 description]],
  p. 2; image).
- The same reference (ref. 50) is cited again for [[rhodesign]], which used "transformer architectures
  trained on large-scale structural datasets" (p. 5) — the review's only statement of a model trained on
  PDB-derived data, and it names the dataset only through the citation (ingest observation).
- Its reference entry is "The Protein Data Bank", *Nucleic Acids Research* 28, 235–242 (2000) (ref. 50,
  p. 12).

### In [[wu-2026-food-enzymes]] (§3.2.1, p. 9; reference list, pp. 18–19)

- **As a structure source, with a caveat:** "Static crystal structures obtained from the Protein Data Bank
  often fail to resolve the fine hydrogen bonding networks at the binding interface" (§3.2.1, p. 9). The
  review's remedy is [[qm-mm]] structural optimization, which "can precisely reconstruct" these
  overlooked interaction networks (§3.2.1, p. 9). See [[molecular-docking]].
- Two cited studies are themselves PDB analyses: a "protein data bank survey and quantum chemical
  calculations" of carbohydrate–protein aromatic ring interactions, and "Underestimated noncovalent
  interactions in protein data bank" (reference list, pp. 18–19).
- No size, version or release of the archive is given in either source, and neither reports a model
  trained directly on it (ingest observation).

## Relationships

- **used-by** [[molecular-docking]] and structure-based [[rational-design]] workflows, as the source of
  input structures ([[wu-2026-food-enzymes]] §3.2.1, p. 9)
- **used-by** structure-prediction and generative design models, as a data foundation
  ([[kim-2026-genai-synbio]] p. 2)
- **trained-on** relation reported only indirectly: [[rhodesign]] used "large-scale structural datasets"
  cited to this archive ([[kim-2026-genai-synbio]] p. 5)
- **contrasts-with** [[uniprot]] (structure repository versus sequence repository)
  (background, not from sources)
- **contrasts-with** [[qm-mm]] refinement, which the review applies because PDB structures miss fine
  hydrogen-bonding networks ([[wu-2026-food-enzymes]] §3.2.1, p. 9)

## Sources

- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): p. 2; Fig. 1, p. 2; p. 5; ref. 50, p. 12
- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §3.2.1, p. 9; reference list,
  pp. 18–19
