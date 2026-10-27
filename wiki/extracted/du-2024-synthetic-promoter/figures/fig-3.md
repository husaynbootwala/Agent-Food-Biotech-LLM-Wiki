# Fig. 3 — du-2024-synthetic-promoter

**Caption (verbatim):** Figure 3. The MDM exhibits robustness and competence in decoupling weak signals
(A) The horizontal axis represents the number of epochs trained, the vertical axis represents the intra
class diversity of the sampled sequence, the yellow triangle represents the MDM, the blue dot
represents the DDSM, and the green cross represents the WGAN. (B) The design of pseudo sequences. (C)
The pipeline for comparing different model-generated sequences, each box represents the similarity
metric val between the generated and original sequences of a combination. (D) Heatmap of the
differences in results between MDM-generated and DDSM-generated sequences, each box represents the
val_MDM minus val_DDSM of a combination. Red dots indicate higher similarity for MDM, while blue dots
indicate higher similarity for DDSM.

**Page:** 7 (PDF page index) · **Image file:** `fig-3.png` (1335 × 1557 px, embedded raster exported
losslessly; 300 dpi at its printed size). Panel D was additionally re-rendered from the page at 600 dpi
to read its cell labels. · - read_via: visual, text-layer
- read_via notes: the panels were read from 300 dpi renders of the page; the caption comes from the text layer

## A — training-trajectory line plot
X axis **Epoch**, 0–~58, ticks every 10. Y axis **Inner Distance**, ticks at 18, 19, 20, 21. Linear.
- Legend: **mdm** orange triangles, **ddsm** blue circles, **wgan** green crosses.
- mdm sits highest and almost flat across all epochs; ddsm runs just below it, also flat; wgan starts
  far below (below 18 at epoch 1), climbs steeply to about epoch 6, then oscillates well below the
  other two for the rest of training.
- **Labelled values:** axis ticks only; no point is labelled.
- Note: the caption calls the y axis "the intra class diversity of the sampled sequence", while the
  axis itself is labelled "Inner Distance" (ingest observation).

## B — schematic of the simulated sequences
No axes. Reading order:
- Legend: **Motif A** blue, **Motif B** orange, **Random sequence** light gray.
- A horizontal gray bar with a blue block and an orange block set into it; a dimension arrow between
  the two blocks is labelled **13bp**; a dimension arrow under the whole bar is labelled **50bp**.
- Below, two dashed boxes of six sequence logos each (the same six in both boxes), joined by a large
  gray ✕. Each logo is a short motif; reading top to bottom the visible consensus letters are
  `CCCcT`, `tCTAGA`, `cCAGC`, `AAAAGaaa`, `CCGGa`, `GATAAg`.
- Below the pair: **6 × 6 = 36 pairs**.
- **Labelled values:** `13bp`, `50bp`, `6 × 6 = 36 pairs`.

## C — the comparison pipeline
No axes. A monitor icon containing a small "Generator" network sketch and four arrows labelled
"Generated promoters"; three coloured wedges fan down from it to three 6 × 6 heat maps labelled
**MDM**, **DDSM** and **WGAN**. Each heat map has its own vertical colour bar running 0 to 12 (ticks
2, 4, 6, 8, 10, 12), blue at the bottom and dark red at the top.
- MDM's map is predominantly red/orange with a few blue cells; DDSM's is paler red with more white and
  a few blue cells; WGAN's is almost entirely dark blue.
- Below, three dashed arrows lead from the three maps to a density plot. X axis **Distance**, 0–30,
  ticks every 5; Y axis **Density**, 0.0100–0.0300, ticks every 0.0025.
- Legend: **WGAN** pink, **MDM** green, **DDSM** blue, **Original Promoter** dark gray.
- MDM, DDSM and Original Promoter are nearly superimposed, with a peak just below Distance 15; WGAN is
  displaced — higher at small distances, a lower and flatter peak, and higher again past 20.
- **Labelled values:** colour-bar ticks and axis ticks only; no cell of the three maps is labelled.

## D — "MDM − DDSM" difference heat map
A 6 × 6 matrix, x axis **Motif2**, y axis **Motif1**, both with the six JASPAR motif identifiers
**266, 267, 277, 280, 300, 306** (i.e. MA0266, MA0267, MA0277, MA0280, MA0300, MA0306; the figure
prints only the numeric part). Colour bar −3 (blue) to 3 (dark red), ticks every 1.
Every cell is labelled, and the labels are transcribed here exactly as printed:

| Motif1 \ Motif2 | 266 | 267 | 277 | 280 | 300 | 306 |
|---|---|---|---|---|---|---|
| **266** | -0.8 | -1.1 | -1.7 | 2.9 | 0.8 | 2.9 |
| **267** | -0.2 | 0.4 | 2.2 | 3.5 | 1.1 | 0.1 |
| **277** | -0.2 | -0.4 | -0.0 | 0.8 | 1.2 | 1.1 |
| **280** | 1.1 | 2.3 | 2.9 | 0.9 | 2.4 | 2.0 |
| **300** | -2.4 | 0.5 | -0.8 | 1.3 | -1.7 | 0.6 |
| **306** | 0.3 | 1.2 | -0.4 | 0.1 | -1.0 | *(blank)* |

The (306, 306) cell is left white and carries no number: 35 of the 36 pairs are drawn. Recorded in
`gaps.md`.

## Cross-check against the text
- "MDM outperforms DDSM on 24/36(66.7%) motif pairs" (§MDM decouples the weak signal mixing, p. 6).
  Of the 35 cells that carry a value, 23 are positive, 11 are negative and one is `-0.0`. The text's 24
  is reached only if the undrawn (306, 306) cell is positive — the figure as printed supports 23 of 35
  (ingest observation; counted from the table above). Recorded in `gaps.md`.
- "MDM outperforms WGAN on 34/36(94.4%) motif pairs" is not shown in this panel; panel D compares MDM
  with DDSM only. The MDM-vs-WGAN comparison is said to be in Figures S6 and S7, which are in the
  supplemental information and not in `raw/`.
- Panel B's "6 × 6 = 36 pairs" agrees with "All motifs are paired, resulting in a total of 36 unique
  motif pairs" (§Simulations for decoupling mixed weak signals, p. 14), and the six identifiers in
  panel D agree with "MA0266, MA0267, MA0277, MA0280, MA0300, and MA0306" there.
- Panel B's "13bp" and "50bp" agree with "randomly generate a 13 bp sequence G" and "randomly generate
  a 50 bp template H" (p. 14).
- Panel C's colour bars run 0–12, while the method says "The minimum value is set to 5.5, and the
  maximum value is set to 18" for the heat maps (p. 14). The three maps in panel C are drawn on a 0–12
  scale instead (ingest observation). Recorded in `gaps.md`.
