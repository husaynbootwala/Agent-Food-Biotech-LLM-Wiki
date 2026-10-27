# Gaps — du-2024-plm4alg

Discrepancies and losses found during extraction that are not resolved by the source itself. Numbered
so that pages can cite them (`gaps.md` item N).

- **(1) The printed MCC formula has a product where it should have a sum** (p. 4). The denominator
  reads `√((TP + FN)*(TN + FP)*(TP + FP)*(TN*FN))`: three factors are sums and the fourth,
  `(TN*FN)`, is a product. The standard Matthews correlation coefficient has `(TN + FN)` there.
  Transcribed as printed in `equations.md` and not corrected, since the source gives no erratum. The
  MCC values the paper reports come from its own code, not from this expression, so no reported
  number depends on it.
- **(2) "portability distribution" for "probability distribution"** (p. 4): "The AUC is calculated
  using the sklearn 'roc_auc_score' function through the portability distribution of the model
  prediction in the test data set."
- **(3) The percentage of short sequences does not quite match the count** (p. 4 and Fig. 2
  caption). The text says "there are 1816 sequences (22.5%) shorter than 50 residues"; 1816 of the
  8029 allergenic sequences is 22.6%. The source does not say which denominator the percentage is
  over, so the small difference cannot be resolved here.
- **(4) Figure 2 labels no bar** (p. 3). The length distribution is given as a chart with a y axis
  from 0 to 3000 and no printed value on any bar, so only the caption's 1816 is recoverable as data;
  every other bin count would have to be estimated from bar height, which this extraction does not
  do.
- **(5) The five pLM4Alg rows of Table 2 carry a standard deviation and most comparator rows do
  not** (Table 2, p. 5). The comparators are single published figures, several marked `N/A`, and
  four used imbalanced data sets (footnote c). The table places all of them in one grid, so a reader
  comparing a pLM4Alg row with a comparator row is comparing a mean over ten splits with a single
  reported number on a different data set.
- **(6) Supporting Information is referenced but is not in `raw/`.** The article cites "SI Document
  S2" for the CD-HIT preliminary experiments (p. 5) and carries the ACS Supporting Information
  mark on page 1. None of it is in `raw/`, so the CD-HIT results, and anything else the SI holds,
  were not read.

All 45 references are listed in full on pp. 8–9, numbered 1–45 with no gaps.
