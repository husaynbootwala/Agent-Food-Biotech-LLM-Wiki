# Fig. 4 — ren-2026-protein-generation

**Caption (verbatim):** Figure 4 The analysis results of the natural lysozyme sequence (above) and the
generated lysozyme sequence (below). The attention map, IDDT at each position, and 3D-structure
prediction from Alphafold2 are given in a and b. a. GO:0003796, GO:0009253, GO:0031640, GO:0042742. b.
GO:0003796 GO:0005576 GO:0008152 GO:0031640 GO:0042742.

**Page:** 7 (PDF page index) · **Image file:** `fig-4.png`
- read_via: visual
- read_via notes: visual (embedded raster `p007-xref22.jpeg`, 2000 × 2168 px ≈ 300 dpi at printed size),
  caption from the text layer.
- Layout: two panels (a, b), each a 2 × 3 grid — top row the natural sequence, bottom row the generated
  one; columns are attention map, 3D structure, predicted IDDT plot.

**Panel a** — headed by the pink GO string `GO:0003796, GO:0009253, GO:0031640, GO:0042742`.
- *Attention maps (column 1, both rows):* square heatmaps. Both axes are residue position, ticked 0 to
  184 in steps of 8 on the vertical axis and with a denser irregular tick set (0, 7, 14, 21, 28, 35,
  42, 49, 56, 63, 70, 77, 84, 91, 98, 105, 112, 119, 126, 133, 140, 147, 154, 161, 168, 175, 182) on
  the horizontal. A vertical colour bar runs from 0.0 (white) through yellow and red to 1.0 (near
  black); darker means higher, i.e. contact between residues (§Results, p. 5).
  Trends: both maps are dominated by a bright diagonal with a dense dark block in the first ~16
  positions, plus scattered off-diagonal dark points forming short arcs around positions 40–80 and
  110–160. The natural (upper) and generated (lower) maps show the same overall pattern; the lower map
  has slightly fewer strong off-diagonal points in the upper-left region and a few additional ones near
  positions 130–150.
- *3D structures (column 2):* AlphaFold2 ribbon models. The upper (natural) model is drawn entirely in
  dark blue; the lower (generated) model is mostly dark blue with a few light-blue, green and yellow
  segments at loops. Both are compact globular α-helix-rich folds of visibly the same shape and
  topology.
- *Predicted IDDT plots (column 3):* line plots titled `Predicted IDDT per position`. X axis
  `Positions` (linear; ticks 0, 25, 50, 75, 100, 125, 150, 175); Y axis labelled both
  `Sequence identity to query` and `Predicted IDDT` (linear; ticks 0, 20, 40, 60, 80, 100). Legend:
  `rank_1` … `rank_5`, one colour each (blue, orange, green, red, purple).
  Trends: in both rows all five ranks rise steeply from about 45–60 at position 0 to above 95 by about
  position 20, then stay near 95–100 with narrow dips. The upper (natural) plot has small dips around
  positions 85 and 165. The lower (generated) plot has a deeper dip near positions 150–165, reaching
  about 80 for some ranks, and the five ranks separate more there.
- Labelled values: none on the plot area; only axis ticks and the colour-bar scale are printed.

**Panel b** — headed by the purple GO string
`GO:0003796 GO:0005576 GO:0008152 GO:0031640 GO:0042742`.
- *Attention maps:* same construction, for a shorter sequence — vertical ticks 0 to 144 in steps of 6,
  horizontal ticks 0 to 144 in steps of 6. The colour bar runs 0.0 to about 0.8–1.0 (the lower map's
  colour-bar numbers are clipped at the right edge of the printed figure and only the leading digits
  are legible; see `gaps.md` item 2).
  Trends: both maps show a dense dark block over roughly the first 18 positions, a faint diagonal, and
  scattered off-diagonal points, most of them between positions 40 and 140. Natural and generated maps
  again agree in overall pattern, with the generated map showing somewhat stronger points around
  positions 100–140.
- *3D structures:* both models are multi-coloured (rainbow by position) and show the same architecture —
  a small α/β domain with a long extended helical tail projecting to the right. The two are visibly
  near-identical.
- *Predicted IDDT plots:* same axes and legend. X ticks 0, 20, 40, 60, 80, 100, 120, 140. In both rows
  the curves start around 40–60, fluctuate until about position 18, then jump to near 100 and stay
  there. The lower (generated) plot has one sharp dip to about 70–75 near position 105 for one rank,
  which the upper plot does not show.
- Labelled values: none.

**Cross-check against the text:** consistent with §Results (p. 5), which describes the attention maps
("darker colors indicate higher values, signifying contact between amino acid residues"), the IDDT
results and the AlphaFold2 3D comparison showing "a high degree of similarity between the generated and
natural protein structures". The body text calls the metric "IDDT (Identification of Directly
Determined Contacts [31])"; see `gaps.md` item 4 on that expansion.

**Unreadable content:** the colour-bar tick labels of the lower attention map in panel b are cut off at
the figure's right edge (`gaps.md` item 2).
