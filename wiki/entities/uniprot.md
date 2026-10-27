---
title: "UniProt"
type: entity
category: dataset
aliases: ["Universal Protein knowledgebase", "UniProtKB"]
sources: [kim-2026-genai-synbio, guo-2026-milk-proteins, wu-2026-food-enzymes, ren-2026-protein-generation, khan-2026-water-kefir]
created: 2026-10-23
updated: 2026-10-27
---

# UniProt

**Definition:** A public protein sequence repository named in [[kim-2026-genai-synbio]] as one of the
"large-scale repositories" that drove AI integration in protein design: advances in proteins have been
"driven by large-scale repositories such as UniProt and the Protein Data Bank (PDB)" (p. 2).

## Key Details

### In [[kim-2026-genai-synbio]] (p. 2; Fig. 1, p. 2; ref. 49, p. 12)

- **Role:** it is one of the two data foundations the review credits for protein-side progress, cited
  together with the [[protein-data-bank]] (p. 2). The sentence attributes to these repositories the fact
  that "proteins have seen some of the earliest and most transformative advances in AI integration"
  (p. 2).
- **In the conceptual overview:** Fig. 1 box 1, "Synthetic biology datasets", lists under "Public
  databases and repositories" the examples "e.g., Uniprot, PDB, RNAcentral, NCBI"
  ([[extracted/kim-2026-genai-synbio/figures/fig-1.md|Fig. 1 description]], p. 2; image). The box is the
  input to the "Learn" arrow that feeds generative models (Fig. 1, p. 2; image).
- Its reference entry is "UniProt: the Universal Protein knowledgebase", *Nucleic Acids Research* 32,
  D115–D119 (2004) (ref. 49, p. 12).
- The review gives no size, version, release or licence for it, and no model on these pages is said to be
  trained on UniProt specifically (ingest observation).

### In [[guo-2026-milk-proteins]] (Fig. 1, p. 3)

- Used as the source of the sequences compared in the milk-protein figure: "Milk protein amino-acid
  sequences were retrieved from the UniProt database and visualized using Protter (v1.0)" (Fig. 1
  caption, p. 3).
- The sequences shown are those of [[alpha-s1-casein]], [[alpha-lactalbumin]],
  [[beta-lactoglobulin]] and [[lactoferrin]] across human, bovine, goat and camel milk (Fig. 1 caption,
  p. 3). No accession numbers are printed, and the figure description notes that the individual residue
  letters "would reproduce the UniProt sequences rather than read the figure" and were not transcribed
  ([[extracted/guo-2026-milk-proteins/figures/fig-1.md|Fig. 1 description]], p. 3; image).

### In [[wu-2026-food-enzymes]] (§2.3.2, p. 6; §5.2, p. 13; reference list, p. 16)

- Not UniProt itself, but two derived resources: protein language models learn "on large-scale databases
  such as UniRef50" (§2.3.2, p. 6), and de novo sequences are screened against the toxin database
  "ToxProt" (§5.2, p. 13), whose reference entry is "The UniProtKB/Swiss-Prot Tox- Prot program: a central
  hub of integrated venom protein data" (reference list, p. 16). The review names these derived resources
  rather than UniProt itself (ingest observation). See [[protein-language-model]],
  [[toxicity-assessment]].

### In [[ren-2026-protein-generation]] (§Introduction, pp. 1–2; §Datasets, p. 2; §Method, p. 4)

- **It is the source of both case-study datasets:** "we apply the proposed method to two protein
  sequence datasets available from the UniProt Knowledgebase [22]: the Lysozyme sequence dataset and the
  MDH sequence dataset. These datasets consist of protein sequences and protein keywords. They can be
  accessed online at https://www.uniprot.org/" (§Datasets, p. 2). See [[lysozyme]],
  [[malate-dehydrogenase]].
- **The paper uses it to quantify [[data-scarcity]]**, which is the wiki's only set of counts for how
  little sequence data a specific functional class has: 711 unique full-length hexon sequences, and
  "∼2650 unique full-length sequences for Lysozyme, comprising 1163 sequences for Lysozyme C and 1490
  sequences for Lysozyme G" (§Introduction, pp. 1–2).
- **Its keyword annotation is incomplete, and that changed the method:** "Due to the occasional absence
  of protein keywords in the UniProtKB database, we have utilized GO annotations to ascertain the
  functions of protein sequences" (§Datasets, p. 2). The same gap is given earlier as the reason
  keyword-conditioned generation is fragile — keywords "are not always available or complete in the
  UniProtKB database" (§Introduction, p. 2). See [[gene-ontology]].
- **UniRef50, its clustered derivative, is the pretraining corpus** behind the representation model:
  ESM-2 was "pretrained with 15 billion parameters on a dataset comprising over 60 million protein
  sequences from the UniRef50 database" (§Method, p. 4). See [[esm]].


### In [[khan-2026-water-kefir]]

- **It is a reference database behind the reconstruction tools**, named in Table 3 as the base of
  [[gapseq]]'s own databases ("Own databases, built on UniProt and TCDB as well as the ModelSEED
  database") and among Merlin 4.0's (UniProtKB) (Table 3, p. 9).
- **Its curated subset is the review's recommended remedy for bad annotation**: "the use of less
  rapid annotation tools for functional annotation of predicted proteins, in combination with manual
  curation and possibly using curated databases like SwissProt, can improve the quality of GEMs in
  such cases" (§Challenges…, p. 13).
- **The underlying problem is coverage, not quality.** Fermented-food taxa "are not well
  characterized to date and are underrepresented in publicly available databases", which is why the
  review also proposes "development of a sample-specific custom database for WK" (§Key challenges…,
  p. 5).

## Relationships

- **used-by** [[protein-language-model]]s and de novo protein design workflows, as the data foundation
  credited in [[kim-2026-genai-synbio]] (p. 2)
- **part-of** the "Public databases and repositories" class of training data in Fig. 1
  ([[kim-2026-genai-synbio]] p. 2; image)
- **contrasts-with** [[protein-data-bank]] (sequence repository versus structure repository)
  (background, not from sources)
- **used-in-process** the sequence comparison of milk proteins in [[guo-2026-milk-proteins]] (Fig. 1,
  p. 3)

## Sources

- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): p. 2; Fig. 1, p. 2; ref. 49, p. 12
- [[guo-2026-milk-proteins]] (`rational design milk proteins.pdf`): Fig. 1 caption, p. 3
- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §2.3.2, p. 6 (UniRef50); §5.2,
  p. 13 (ToxProt); reference list, p. 16
- [[ren-2026-protein-generation]] (`11 data scarcity in LLMs.pdf`): §Introduction, pp. 1–2;
  §Datasets, p. 2; §Method, p. 4
- [[khan-2026-water-kefir]] (`13 water kefir multi omics.pdf`): §Key challenges…, p. 5; §Challenges…, p. 13; Table 3, p. 9
