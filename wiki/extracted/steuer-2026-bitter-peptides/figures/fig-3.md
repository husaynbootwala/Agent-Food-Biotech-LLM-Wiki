# Fig. 3 — steuer-2026-bitter-peptides

**Caption (verbatim):** Fig. 3 | Confusion matrix of the BitterPep-GCN model performance on the total of the
31 peptides, including 26 peptides reported in Table 2, excluding the 4 peptides without consensus, and the
selected peptides for human sensory tests reported in Table 1. Both these sets of peptides are external to
the training set of the BitterPep-GCN model.

**Page:** 5 (PDF page index) · **Image file:** `fig-3.png`
- read_via: visual, text-layer
- read_via notes: the matrix is drawn as vector graphics with no extractable text layer for its cells, so it
  was read from a 300 dpi render of the page region (clip 40,40–300,205 pt); the caption comes from the PDF
  text layer.

**Panel:** a single 2 × 2 confusion matrix.
- Axes: columns are headed `Predicted Label` with sub-labels `Bitter` and `Non bitter`; rows are headed
  `True Label` with sub-labels `Bitter` and `Non bitter`.
- Cell colours: true-bitter/predicted-bitter is green, true-non-bitter/predicted-non-bitter is blue, the two
  off-diagonal cells are grey.

**Labelled values (printed in the cells):**

| | Predicted Bitter | Predicted Non bitter |
|---|---|---|
| **True Bitter** | 15 | 5 |
| **True Non bitter** | 1 | 10 |

**Cross-check against the text (ingest observation):** the four cells sum to 31, the number of peptides the
caption states. The text's figures follow from this matrix: 15 + 10 = 25 correct out of 31 = 80.6%
("accuracy of 80%", p. 5); precision 15/(15+1) = 93.75% ("93%", p. 5); F1 = 2 × 15/(2 × 15 + 1 + 5) = 0.833
("0.83", p. 5). The matrix is internally consistent with the reported metrics. It implies 20 peptides were
true bitter and 11 true non-bitter; the 11 true non-bitter must all come from Table 2, since all five
Table 1 peptides were confirmed bitter (p. 2). How that count of 11 is reached from Table 2 under the
paper's own n ≤ 4 criterion is examined in `gaps.md`.

**Unreadable content:** none.
