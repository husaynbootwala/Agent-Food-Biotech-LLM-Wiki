---
title: "Data scarcity"
type: entity
category: concept
aliases: ["small sample size"]
sources: [ren-2026-protein-generation, kim-2026-genai-synbio, shi-2026-ai-enzyme-engineering, ullah-2026-enzyme-engineering]
created: 2026-10-26
updated: 2026-10-26
---

# Data scarcity

**Definition:** Too few labelled sequences of a given functional type to train a deep generative model:
"the scarcity of functional protein sequence data for certain types can hinder the training of these
models, which often require large datasets" ([[ren-2026-protein-generation]] Abstract, p. 1). It is one
of the paper's keywords, as "small sample size" (Keywords, p. 1).

## Key Details

### In [[ren-2026-protein-generation]] (Abstract, p. 1; §Introduction, pp. 1–2; §Key Points, p. 11)

- **It is the binding constraint, stated as such:** "The scarcity of functional protein sequence data
  limits the effectiveness of deep generative models for protein sequence design, as these models
  typically require large datasets for training" (§Key Points, p. 11).
- **Two counts make it concrete.** A cited study "highlighted the limited availability of unique hexon
  sequences, with only 711 unique full-length sequences from the UniprotKB database, which hampers
  efficient training"; and "The UniProtKB database contains ∼2650 unique full-length sequences for
  Lysozyme, comprising 1163 sequences for Lysozyme C and 1490 sequences for Lysozyme G, and some lack
  essential keywords. This limited dataset poses a significant challenge for effectively training
  generative models" (§Introduction, pp. 1–2). See [[lysozyme]], [[uniprot]].
- **Scarcity is of labels, not only sequences.** Annotations are missing too: "Due to the occasional
  absence of protein keywords in the UniProtKB database, we have utilized GO annotations to ascertain
  the functions of protein sequences" (§Datasets, p. 2). See [[gene-ontology]].
- **It compounds with dimensionality.** The difficulty is the pair, not either alone: with X of
  dimension 43 008, "Training a generative model in such a high-dimensional space with limited data is
  extremely difficult" (§Method, p. 2).
- **The paper's answer is architectural, not more data.** Pretraining plus fine-tuning is named as the
  remedy: "This approach involves pretraining on a vast corpus of unlabeled data followed by fine-tuning
  on a smaller set of labeled data, effectively addressing the challenge of data scarcity"
  (§Introduction, p. 2). See [[transfer-learning]], [[regeneration-learning]], [[proteinrg]].
- **It also sets the benchmark design.** The paper could not compare models on its own two datasets:
  "Since these methods are designed for protein sequence data with large sample sizes, they are not
  suitable for the Lysozyme and MDH datasets used in our analysis, as the sample sizes of these two
  datasets are too small for these existing methods to be effective" (§Comparative analysis, p. 8).
- **A second kind of scarcity is named in the limitations:** for many families at once, "the GO
  annotations database must contain a substantial number of labels to facilitate effective embedding
  and classification" (§Conclusion, p. 11).

### In [[kim-2026-genai-synbio]] (p. 10)

- Named as the field-level constraint on generative design: "Data-centric limitations remain a primary
  constraint in advancing generative AI-enabled synthetic biology. Mapping molecular features to
  biological function is essential for achieving functional designs, yet datasets with robust functional
  annotations remain limited. This scarcity is compounded by issues of data quality, imbalance, and
  bias."
- Its proposed answer is the opposite of this wiki's other sources: not only better models but more
  data, made deliberately — synthetic biology "provides molecular tools and design principles to build
  large-scale programmable libraries and systematically characterize their function, expanding the
  functionally annotated space beyond naturally evolved biomolecular elements", with "inclusive
  reporting of suboptimal outcomes" and computational mitigations including "transfer learning,
  systematic debiasing, reweighting, and experimentally benchmarked data augmentation".

### In [[shi-2026-ai-enzyme-engineering]] (§5.1, p. 11; §1, pp. 1–3)

- The same diagnosis for enzymes: "The primary constraint for almost all deep learning (DL) models
  remains the scarcity and quality of experimental data", with structural databases grown while
  "high-quality, standardized functional data—specifically kinetic parameters (kcat, Km) and substrate
  specificity profiles-remain relatively sparse" (§5.1, p. 11).
- **Negative data are missing**, which bounds what a model can learn: "the lack of 'negative data'-
  experimental results where mutations led to a loss of function-limits the ability of models to learn
  the boundaries of protein fitness" (§5.1, p. 11).
- **Training on natural sequences imports a bias:** models "may inherit 'evolutionary biases', making
  them less effective at designing proteins that occupy the vast, unexplored uncharacterized sequence
  space" (§1, p. 1).
- Its remedy is [[active-learning]], reported as finding high-performance variants "by screening less
  than 1% of the potential sequence space" (§5.1, p. 11).

### In [[ullah-2026-enzyme-engineering]] (§5, p. 12)

- The same constraint, with the gaps named: "the lack of quality experimental data that can be used for
  training predictive models, especially for noncommon reactions, harsh conditions, or non-natural
  substrates".
- **Skew, not only shortage:** "Many current data sets are skewed toward common enzyme families,
  hindering machine learning models' ability to make generalizable predictions."
- Its remedies are procedural: tighter integration of computation and experiment through
  [[design-build-test-learn-cycle]] loops, and "Establishing standardized, publicly available data sets
  and challenge problems" to improve reproducibility.

**Across the four sources** (synthesis of the citations above): all four name data rather than model
architecture as the binding constraint, and they diverge on the remedy — make the model need less data
([[ren-2026-protein-generation]]), choose the next experiment better ([[shi-2026-ai-enzyme-engineering]]),
standardize and share what exists ([[ullah-2026-enzyme-engineering]]), or build the missing data on
purpose ([[kim-2026-genai-synbio]]).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Unique full-length hexon sequences in UniProtKB | 711 | sequences | n/a (database) | in silico | cited as the motivating example | [[ren-2026-protein-generation]] §Introduction, p. 1 |
| Sequence space screened by active learning | less than 1 | % | n/a | in silico | identification of high-performance variants | [[shi-2026-ai-enzyme-engineering]] §5.1, p. 11 |
| Unique full-length lysozyme sequences in UniProtKB | ∼2650 | sequences | n/a (database) | in silico | 1163 lysozyme C and 1490 lysozyme G; some lack keywords | [[ren-2026-protein-generation]] §Introduction, pp. 1–2 |
| Benchmark set needed instead: sequences; GO labels | 157 890; 50 | sequences; labels | n/a | in silico | the lysozyme and MDH sets were too small for the baselines | [[ren-2026-protein-generation]] §Comparative analysis, p. 8 |

> [!tension] One diagnosis, four remedies
> [[ren-2026-protein-generation]], [[shi-2026-ai-enzyme-engineering]],
> [[ullah-2026-enzyme-engineering]] and [[kim-2026-genai-synbio]] all name data rather than
> architecture as the binding constraint, and each proposes a different remedy.
> See [[contradictions#data-versus-architecture-remedy-divergence]].

## Agreements & Contradictions

Register entries that involve this page:
- [[contradictions#data-versus-architecture-remedy-divergence]]: tension; status open


## Relationships

- **contrasts-with** the large pretraining corpora that make the remedy possible — [[esm|ESM-2]] was
  pretrained "on a dataset comprising over 60 million protein sequences" ([[ren-2026-protein-generation]]
  §Method, p. 4)
- **used-by** [[regeneration-learning]] and [[proteinrg]] as the problem they are designed for
- **uses** — its remedies here are [[transfer-learning]] and representation learning from a
  [[protein-language-model]]
- **part-of** the wider gap between sequence data and functional data that
  [[sequence-function-gap]] records from another source
- **uses** [[active-learning]] and [[design-build-test-learn-cycle]] as the other sources' remedies
- **contrasts-with** [[sequence-function-gap]] — that page is about what cannot be predicted even with
  data; this one is about not having the data

## Sources

- [[ren-2026-protein-generation]] (`11 data scarcity in LLMs.pdf`): Abstract, p. 1; Keywords, p. 1;
  §Introduction, pp. 1–2; §Datasets, p. 2; §Method, p. 2; §Comparative analysis, p. 8;
  §Conclusion, p. 11; §Key Points, p. 11
- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): p. 10
- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §1, pp. 1–3; §5.1, p. 11
- [[ullah-2026-enzyme-engineering]] (`10 AI driven biocatalyst design.pdf`): §5, p. 12
