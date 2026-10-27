# Fig. 2 — du-2024-plm4alg

**Caption (verbatim):** Figure 2. Data set profile of protein/peptide length distribution. (Note: There are 1816 sequences with less than 50 residues in the 0−100 range.)

**Page:** 3 (PDF page index) · **Image file:** `fig-2.png` (embedded raster, 1420 × 780 px, exported losslessly)
- read_via: visual, text-layer
- read_via notes: the chart was read from the exported raster; the caption comes from the text layer

## What it shows

A grouped vertical bar chart, two series, nine categories. Linear axes, no error bars, no gridline
labels beyond the y ticks.

- **x axis:** `Protein/peptide length range`, nine bins of 100 residues: `0-100`, `100-200`,
  `200-300`, `300-400`, `400-500`, `500-600`, `600-700`, `700-800`, `800-900`.
- **y axis:** `Number of sequences`, linear, 0 to 3000, ticks every 500.
- **Legend (top right):** `Allergenic` (pale blue) and `Non-allergenic` (pale pink).

**What is plotted.** The two series are visually identical in every bin — each pair of bars is the
same height — which is the direct consequence of the design stated in Fig. 1a: the non-allergenic
set was "selected … based on the length distribution of allergenic sequences". The distribution is
strongly right-skewed: it rises from the `0-100` bin to a maximum at `100-200`, then falls steadily,
with the last two bins close to zero.

## Labelled values

**No value is printed on any bar.** The only number the figure states is in its caption: "There are
1816 sequences with less than 50 residues in the 0−100 range." Bar heights are therefore described
in words above and are not recorded as data (§8.1.1: never estimate an unlabelled value).

## Cross-check against the text

- The caption's 1816 agrees with the body: "Notably, there are 1816 sequences (22.5%) shorter than
  50 residues, which assures the model's ability in predicting small allergenic proteins/peptides"
  (§Data Set Construction, p. 4). The body adds the percentage, which the caption omits.
- The 0–900 range matches the stated filter — sequences longer than 900 residues were removed
  (Fig. 1a) — and the text: "Our data sets cover a wide range of lengths, spanning from 0 to 900
  residues, with most sequences having lengths below 400 residues" (§, p. 4). The chart supports
  "most below 400": the first four bins are visibly the tall ones (ingest observation).
- 1816 of 8029 allergenic sequences is 22.6%, against the 22.5% the text states; the difference is
  consistent with the percentage being taken over a different denominator, which the source does not
  give (`gaps.md` item 3; ingest observation).
