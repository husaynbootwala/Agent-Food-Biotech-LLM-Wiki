# Table 2

- pages: 17-18 (PDF page index); printed rotated 90° (landscape)
- data file: `table-2.csv`
- read_via: text-layer, visual
- read_via notes: cell text comes from the PDF text layer; because the table is printed rotated,
  every cell was laid out and verified against 230 dpi renders of the upright table, and a script
  then checked that every rotated word on the table pages occurs in the CSV.

## Caption (verbatim)

> **TABLE 2** | Representative recent AI/ML applications relevant to bottlenecks in recombinant milk protein production and broader recombinant-protein biomanufacturing.

## Table

| Precision fermentation stage | Challenge addressed | AI/ML method | Reported outcome | References |
|---|---|---|---|---|
| Sequence and codon optimization | Codon–host mismatch lowers expression; generic optimization tools can cause misfolding | RNN-based deep-learning model trained on cell-type-specific transcript profiles to guide codon optimization for secreted proteins | Increased expression of secreted recombinant proteins compared with commonly available codon-optimization tools | Ravi et al. (2025) |
| Sequence and codon optimization | Capturing context-dependent codon preferences for stable, high expression | CodonBERT, a BERT-based model using cross-attention between amino-acid queries and codon sequences | Achieved near-perfect median codon-prediction accuracy and outperformed BiLSTM-CRF baselines | Ren et al. (2024) |
| Sequence and codon optimization | Codon optimization must generalize across host species | CodonTransformer, a context-aware transformer for codon optimization across multiple species | Produced host-appropriate, natural-like codon usage patterns and could be fine-tuned for specific expression hosts | A. Fallahpour et al. (2025) |
| Sequence and codon optimization | Low-secretion efficiency, inclusion bodies | Machine-learning-guided signal-peptide screening | Predicted signal-peptide cleavage and host-dependent secretion performance | F. Teufel et al. (2022) |
| Secretion engineering | Signal-peptide efficiency limits secretory titer; reliance on natural variants constrains sequence space | SPgo, combining rule-based domain assembly with a Transformer-based generative model for de novo Sec-type signal peptides | Designed signal peptides that consistently outperformed natural counterparts across fluorescent proteins, industrial enzymes, and bioactive peptides | X.-p. Dai et al. (2025) |
| Protein engineering | Inefficient search of sequence space for active, well-folded variants | EVOLVEpro, a few-shot active-learning framework combining protein language models with activity predictors | Improved protein activity within approximately four rounds of in silico-guided evolution | Jiang et al. (2025) |
| Protein engineering | Designed or native proteins often express, fold, or solubilize poorly | ProteinMPNN, an inverse-folding neural network for protein sequence design | Generated protein sequences with improved expression, stability, and functional performance | Sumida et al. (2024) |
| Protein engineering | Predicting whether AI-generated proteins will fold and function | Computational filtering based on 20 design metrics across three generative models, followed by expression testing of over 500 enzymes | Increased the experimental success rate by approximately 50%–150% | Johnson et al. (2025) |
| Media optimization | Design of experiments explores media space inefficiently | Batch Bayesian optimization in high-throughput microbioreactors | Achieved a 28% higher maximum biomass titer than design-of-experiments approaches, with the advantage maintained at 2 L scale | Lapierre et al. (2025) |
| Media optimization | Jointly optimizing titer and product quality (glycosylation) | Active-learning workflow using a Gaussian-process surrogate model across a 76-dimensional CHO cell design space | Enabled joint optimization of titer and glycosylation beyond what is practical with low-dimensional DoE strategies | Walsh et al. (2025) |

## Notes

- Printed **rotated 90°** across pages 17 and 18, with the header repeated on page 18 under
  "TABLE 2 | (Continued)".
- The "Precision fermentation stage" column groups the rows: four rows of sequence and codon
  optimization, one of secretion engineering, three of protein engineering, two of media optimization.

## Footnotes and abbreviations

No footnotes or abbreviation key are printed with this table.
