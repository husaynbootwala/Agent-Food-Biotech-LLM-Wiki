# Fig. 6 — ren-2026-protein-generation

**Caption (verbatim):** Figure 6 The analysis results of the natural MDH sequence (above) and the
generated MDH sequence (below). The attention map, IDDT at each position, and 3D-structure prediction
from Alphafold2 are given in a and b. a. The input GO annotations for the protein sequence include
GO:0006099, 0006107, 0006108, 0006734, 0009507, 0030060, and 0046554. b. The input GO annotations
include GO:0005739, 0005829, 0006099, 0006107, 0006108, 0006734, and 0030060.

**Page:** 9 (PDF page index) · **Image file:** `fig-6.png`
- read_via: visual
- read_via notes: visual (embedded raster `p009-xref30.jpeg`, 2000 × 2433 px ≈ 300 dpi at printed size),
  caption from the text layer.
- Layout: as Fig. 4 — two panels, each a 2 × 3 grid with the natural sequence above and the generated
  one below; columns are attention map, 3D structure, predicted IDDT plot.

**Panel a** — headed by the blue GO string
`GO:0006099, GO:0006107, GO:0006108, GO:0006734, GO:0009507, GO:0030060, GO:0046554`.
- *Attention maps:* square heatmaps, both axes residue position; vertical ticks 0 to 240 in steps of
  10, horizontal ticks 0, 9, 18, 27, … 243. Colour bar from 0.0 (white) through yellow and red to a
  maximum near 1.0 (near black, top tick printed as 0.8 with the bar continuing above it).
  Trends: both maps show a faint diagonal, a dark cluster in the first ~20 positions, and a prominent
  closed loop of off-diagonal contacts spanning roughly positions 20–110, with sparse scattered points
  beyond position 120. The natural (upper) and generated (lower) maps are closely similar; the lower
  one has slightly denser points along the diagonal between positions 80 and 120.
- *3D structures:* AlphaFold2 ribbon models. The upper (natural) model is dark blue with one light-blue
  helix at the lower left; the lower (generated) model is drawn in green. Both show the same
  two-lobed α/β fold with a central sheet, visibly the same architecture.
- *Predicted IDDT plots:* titled `Predicted IDDT per position`. X axis `Positions` (linear; ticks 0,
  50, 100, 150, 200, 250); Y axis labelled `Sequence identity to query` / `Predicted IDDT` (ticks 0,
  20, 40, 60, 80, 100). Legend `rank_1` … `rank_5`.
  Trends: in both rows all five ranks sit near 95–100 across the sequence, with a conspicuous common
  dip to about 75–80 near positions 40–50, smaller dips around positions 80, 150, 190 and 220, and a
  sharp fall at the C-terminal end. The upper and lower plots are closely similar; the ranks separate a
  little more in the lower (generated) plot at the position-40 dip.
- Labelled values: none beyond axis ticks and the colour-bar scale.

**Panel b** — headed by the orange GO string
`GO:0005739, GO:0005829, GO:0006099, GO:0006107, GO:0006108, GO:0006734, GO:0030060`.
- *Attention maps:* for a shorter sequence; vertical ticks 0 to 132 in steps of 6, horizontal ticks
  0, 5, 10, … 135. Colour bar 0.0 to about 0.8+.
  Trends: both maps show a dense dark block over the first ~20 positions and a strong, well-defined
  ring of off-diagonal contacts spanning roughly positions 20–130 — a more pronounced contact pattern
  than in panel a. Natural and generated maps agree closely in the position of these features.
- *3D structures:* the upper (natural) model is dark blue, the lower (generated) green; both show an
  extended N-terminal helix with a compact helical bundle below, the same overall shape in both.
- *Predicted IDDT plots:* X axis ticks 0, 20, 40, 60, 80, 100, 120, 140; same Y axis and legend.
  Trends: both start near 95, dip to about 80–85 over positions 38–55, recover to 95–100, show a
  smaller dip near position 80, and fall sharply at the end (to about 68 in the upper plot, about 72 in
  the lower). The two rows are near-identical in shape.
- Labelled values: none.

**Cross-check against the text:** the body text (§Results, p. 6) lists the panel-a GO annotations as
GO:0006099, 0006107, 0006108, 0006734, 0009507, 0030060, 0046554 — matching. For panel b the caption
lists seven identifiers ending in 0030060, while the body text lists only six for Fig. 6b
(GO:0005739, 0005829, 0006099, 0006107, 0006108, 0006734), omitting 0030060; the figure's own heading
shows seven. Recorded in `gaps.md` (item 7). The body text additionally describes a "Fig. 6c" with
four GO annotations, but the figure has only panels a and b (`gaps.md` item 8).

**Unreadable content:** none.
