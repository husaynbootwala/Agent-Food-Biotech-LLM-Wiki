---
title: "Gene Ontology"
type: entity
category: dataset
aliases: ["GO", "GO annotations"]
sources: [ren-2026-protein-generation]
created: 2026-10-26
updated: 2026-10-26
---

# Gene Ontology

**Definition:** The annotation vocabulary that supplies the conditioning labels in
[[ren-2026-protein-generation]]: "The GO knowledge base is recognized globally as the definitive resource
for the comprehensive description of gene functions. GO annotations provide insights into a gene's
molecular function, its cellular location, and the biological processes or pathways it is involved in"
(§Datasets, p. 2).

## Key Details

### In [[ren-2026-protein-generation]] (§Datasets, p. 2; §Comparative analysis, p. 8; Figs. 4 and 6)

- **Why it was used instead of keywords.** "Due to the occasional absence of protein keywords in the
  UniProtKB database, we have utilized GO annotations to ascertain the functions of protein sequences"
  (§Datasets, p. 2). See [[uniprot]].
- **It is the conditioning variable Y.** [[proteinrg]] generates from a GO label: the model's
  downstream fine-tuning task "is to classify protein functions. The model receives a set of protein
  sequences as input and produces multi-class GO annotations as output" (§Method, p. 4), and generation
  proceeds "for a given annotation Y = y" (§Method, p. 4).
- **Scale of the benchmark:** the comparison set "consists of 157 890 protein sequences, each annotated
  with one of 50 distinct GO functions" (§Comparative analysis, p. 8).
- **Worked examples of the labels used.** For one MDH panel, "the input GO annotations include
  Tricarboxylic acid cycle (GO:0006099), Oxaloacetate metabolic process (GO:0006107), Malate metabolic
  process (GO:0006108), NADH metabolic process (GO:0006734), Chloroplast (GO:0009507), L-MDH activity
  (GO:0030060), MDH activity (GO:0046554)" (§Malate dehydrogenase sequences, p. 6). For lysozyme, the
  Fig. 4 caption lists "GO:0003796, GO:0009253, GO:0031640, GO:0042742" (Fig. 4, p. 7).
- **Its completeness is a stated limitation.** "the GO annotations database must contain a substantial
  number of labels to facilitate effective embedding and classification. This requirement can pose
  challenges related to data completeness and may incur additional costs due to the increased
  dimensionality of the input and output for classification" (§Conclusion, p. 11). See
  [[data-scarcity]].
- **The representation beat the labels.** The paper's ablation found that conditioning on a learned
  representation rather than on GO labels alone gives better quality, and suggests the ESM-2
  representations "might already encapsulate functional information about the protein sequences,
  potentially offering a broader perspective than that provided by GO annotations alone"
  (§Discussion, p. 10).
- **A counting discrepancy in one figure** (ingest observation): the Fig. 6 caption lists seven GO
  identifiers for panel b where the body text lists six
  ([[extracted/ren-2026-protein-generation/gaps.md|gaps]] item 7).
- The article gives no version, release date, size or licence for the GO knowledge base, and no URL for
  it (ingest observation).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Distinct GO functions in the benchmark set | 50 | labels | n/a (database) | in silico | one label per sequence, 157 890 sequences | [[ren-2026-protein-generation]] §Comparative analysis, p. 7 |
| GO identifiers conditioning one MDH panel | 7 | identifiers | n/a (MDH sequences) | in silico | GO:0006099, 0006107, 0006108, 0006734, 0009507, 0030060, 0046554 | [[ren-2026-protein-generation]] §Malate dehydrogenase sequences, p. 6 |
| GO identifiers conditioning one lysozyme panel | 4 | identifiers | n/a (lysozyme) | in silico | GO:0003796, GO:0009253, GO:0031640, GO:0042742 | [[ren-2026-protein-generation]] Fig. 4, p. 7 |

## Relationships

- **used-by** [[proteinrg]] as its conditioning input, and by [[proteogan]], which "takes discrete
  labels as input rather than representations"
- **contrasts-with** [[uniprot]] keywords, which were too often missing to be used
- **part-of** the training pairs behind [[de-novo-protein-design]] in this paper
- **contrasts-with** [[protein-data-bank]] and [[bps-1000]], the wiki's other dataset pages — this one
  supplies labels rather than structures or sequences

## Sources

- [[ren-2026-protein-generation]] (`11 data scarcity in LLMs.pdf`): §Datasets, p. 2; §Method, p. 4;
  §Lysozyme sequences, p. 5; §Malate dehydrogenase sequences, pp. 5–7; §Comparative analysis, p. 8;
  §Discussion, p. 10; §Conclusion, p. 11; Fig. 4, p. 7; Fig. 6, p. 9
