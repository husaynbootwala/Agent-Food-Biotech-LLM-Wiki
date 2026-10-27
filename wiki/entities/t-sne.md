---
title: "t-SNE"
type: entity
category: computational-model
aliases: ["t-distributed stochastic neighbor embedding"]
sources: [ren-2026-protein-generation]
model_class: [Statistical]
validation: computational only
code_or_weights_available: code only
created: 2026-10-26
updated: 2026-10-26
---

# t-SNE

**Definition:** A dimensionality-reduction technique used here to compare whole sets of sequences
visually: in [[ren-2026-protein-generation]] it is the 2D level of the three-level evaluation, "at the
2D level through t-SNE distribution analysis [29]" (§Results, p. 5).

## Profile

| Field | Value |
|---|---|
| Architecture | non-linear dimensionality reduction by t-distributed stochastic neighbour embedding; no architecture beyond the algorithm is described, and the implementation is "the scikit-learn t-SNE package with its default settings" ([[ren-2026-protein-generation]] §Results, p. 5) |
| Task | reduce high-dimensional sequence embeddings to two dimensions so that whole sets of natural and generated sequences can be compared visually — the 2D level of the paper's three-level evaluation (§Results, p. 5) |
| Inputs | 480-dimensional [[esm|ESM-2]] embeddings of protein sequences (§Results, p. 5) |
| Outputs | a two-component embedding plotted as a scatter of natural against generated sequences; no printed data values, both axes dimensionless (Figs. 3a, 5a) |
| Training data | n/a (an unsupervised method fitted to each set of embeddings) |
| Performance | not reported as a number: the method supports a qualitative verdict that the generated distribution "closely resembles that of the real sequences" (§Lysozyme sequences, p. 5) |
| Validation details | computational only; it is a visual check, whose numerical counterpart in the same paper is [[maximum-mean-discrepancy]] (§Evaluation metrics, p. 2; ingest inference) |
| Code or weights | `code only`: the paper names the scikit-learn implementation and its settings but deposits nothing of its own (§Results, p. 5) |
| Source wording | "at the 2D level through t-SNE distribution analysis [29]" (§Results, p. 5); "we employ the t-SNE technique, utilizing the scikit-learn t-SNE package with its default settings" (§Results, p. 5) |
| Classification rationale | `Statistical`: an unsupervised projection algorithm with no learned parameters carried between datasets, filed as [[principal-component-analysis]] and [[k-means-clustering]] are. Recategorised from `analytical-method` to `computational-model` because §0 reserves `analytical-method` for laboratory or sensory measurement, while this is an algorithm used for analysis (ingest inference) |

## Key Details

### In [[ren-2026-protein-generation]] (§Results, pp. 5–8; Figs. 3a and 5a)

- **It runs on embeddings, not on sequences.** "We initially embed the protein sequences using ESM-2,
  which yields a 480D representation. These high-dimensional data are then condensed to a 2D space for
  visualization purposes" (§Results, p. 5). See [[esm]].
- **Settings as stated:** "we employ the t-SNE technique, utilizing the scikit-learn t-SNE package with
  its default settings" (§Results, p. 5), and "We set the number of components, n_components, to 2, and
  retain the default settings for other parameters, which are unlikely to significantly affect the
  t-SNE results" (§Lysozyme sequences, p. 5).
- **What it is used to conclude.** For lysozyme: "Our findings indicate that the distribution of the
  generated lysozyme sequences closely resembles that of the real sequences, suggesting that the
  generative model has successfully learned the underlying distribution of the data"
  (§Lysozyme sequences, p. 5).
- **Set sizes:** about 500 natural and an equal number of generated sequences per plot, for both
  lysozyme and MDH (§Lysozyme sequences, p. 5; Fig. 5 caption, p. 8).
- **It is a visual check, not a statistic.** The quantitative counterpart in the same paper is
  [[maximum-mean-discrepancy]], computed on the same kind of feature vectors
  (§Evaluation metrics, p. 2; ingest inference).
- **A reading limitation** (ingest observation): Fig. 5a plots two colours with no legend, so which is
  natural and which generated cannot be read from the panel, where the equivalent lysozyme panel
  Fig. 3a does carry one ([[extracted/ren-2026-protein-generation/gaps.md|gaps]] item 5).
- No t-SNE plot in the article carries a printed data value; both axes are dimensionless
  (Fig. 3a, p. 6; ingest observation).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Input embedding dimension; output dimension | 480; 2 | dimensions | n/a (sequence datasets) | in silico | ESM-2 embedding reduced with scikit-learn defaults, n_components = 2 | [[ren-2026-protein-generation]] §Results, p. 5; §Lysozyme sequences, p. 5 |
| Sequences per plot, lysozyme | ∼500 natural + an equal number generated | sequences | n/a (lysozyme) | in silico | validation dataset | [[ren-2026-protein-generation]] §Lysozyme sequences, p. 5 |
| Sequences per plot, MDH | 500 natural + 500 generated | sequences | n/a (MDH sequences) | in silico | as stated in the Fig. 5 caption | [[ren-2026-protein-generation]] Fig. 5, p. 8 |

## Relationships

- **uses** [[esm]] embeddings as its input
- **validated-by** — it is one of the three checks applied to [[proteinrg]]'s output, with
  [[multiple-sequence-alignment]] and [[alphafold2]]
- **contrasts-with** [[maximum-mean-discrepancy]], the numerical test of the same question
- **contrasts-with** [[multiple-sequence-alignment]], which works position by position rather than on
  whole-set distributions
- **used-in-process** evaluation of [[de-novo-protein-design]]

## Sources

- [[ren-2026-protein-generation]] (`11 data scarcity in LLMs.pdf`): §Evaluation metrics, p. 2;
  §Results, p. 5; §Lysozyme sequences, p. 5; §Malate dehydrogenase sequences, pp. 5–7; Fig. 3, p. 6;
  Fig. 5, p. 8
