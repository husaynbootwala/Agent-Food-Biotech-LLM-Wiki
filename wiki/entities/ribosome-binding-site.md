---
title: "Ribosome-binding site"
type: entity
category: gene-protein
aliases: ["RBS", "RBSs"]
sources: [kim-2026-genai-synbio, lu-2026-microbial-proteins, chen-2020-terpenoid-flavor]
created: 2026-10-22
updated: 2026-10-27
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

### In [[lu-2026-microbial-proteins]] (§3.3.1, p. 15)

- Listed among the "core genetic parts" that genetic module engineering tunes, with promoters,
  untranslated regions, terminators and regulatory proteins (§3.3.1, p. 15).
- **One designed-RBS result, with a number:** "a deep learning-based RBS design tool demonstrated
  high predictive accuracy and generated a novel RBS variant that enhanced gene expression by 35%
  compared to a conventional strong RBS" (§3.3.1, p. 15). The tool is not named, the host is not
  stated, and "high predictive accuracy" is not quantified (ingest observation). See
  [[machine-learning]].


### In [[chen-2020-terpenoid-flavor]]

- **An RBS library is the translational counterpart of a promoter library**, drawn as a graded stack of
  RBS elements on otherwise identical genes (Fig. 3, middle row, p. 4).
- **It can carry a result on its own.** Table 2's 1.12 g/L geraniol row in [[escherichia-coli]] records
  the whole strategy as "RBS tuning of GPPS" — no promoter change, no enzyme change (Table 2, p. 3).
  See [[prenyltransferase]] and [[geraniol]].
- **The review reports that the relationship is not understood**, and says so against the intuition
  that it should be simple: "the mechanistic details of this type of modification appear to be
  incomplete as recent titration studies fail to detect a clear linear response between RBS strength
  and pathway flux" (§Translational and Post-Translational Control…, p. 6). RBS tuning works in
  practice without a usable dose-response rule, which is why the results on this page are reported as
  outcomes rather than as settings.
- **It is paired with transcriptional control, not substituted for it**: the strategies behind the
  480 and 500 mg/L ionone rows, the 25.7 g/L viridiflorol row and the 320 mg/L astaxanthin row all
  read "with transcription and translation control" (count of the four Table 2 rows carrying that
  phrase; ingest observation) (Table 2, p. 3). See [[multidimensional-heuristic-process]].

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Gene expression from a deep-learning-designed RBS | 35 | % increase | not stated | not stated | against a conventional strong RBS | [[lu-2026-microbial-proteins]] §3.3.1, p. 15 |
| Geraniol titer from RBS tuning of GPPS alone | 1.12 | g/L | [[escherichia-coli]]; strain not stated | not stated | carbon source not printed | [[chen-2020-terpenoid-flavor]] Table 2, p. 3 |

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
- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §3.3.1, p. 15
- [[chen-2020-terpenoid-flavor]] (`12 terpenoid flavor and fragrance.pdf`): §Translational and Post-Translational Control…, p. 6; Table 2, p. 3; Fig. 3, p. 4
