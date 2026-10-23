# Fig. 1 — steuer-2026-bitter-peptides

**Caption (verbatim):** Fig. 1 | Chemical space of the generated tripeptide (TP) dataset. Tripeptides are
represented as orange dots as projected on the BPS-1000 molecular space in green for bitter peptides and in
blue for non-bitter peptides (left). The BPS-1000 space is colored in light grey in the background, and TP
are colored according to bitter taste prediction (right).

**Page:** 3 (PDF page index) · **Image file:** `fig-1.png`
- read_via: visual, text-layer
- read_via notes: the plotted content was read from the embedded raster (2000 × 859 px, extracted losslessly
  = about 300 dpi at printed size); the caption comes from the PDF text layer.

**Panels:** two scatter plots side by side, labelled A (left) and B (right) in the body text, though no
panel letters are printed on the image itself.

**Panel A (left) — BPS-1000 space with the tripeptide library overlaid**
- Chart type: scatter plot.
- X axis: `LogP`, linear, ticks at −20, −15, −10, −5, 0; no unit (LogP is dimensionless).
- Y axis: `Molecular Weight`, linear, ticks at 0, 1000, 2000, 3000, 4000, 5000, 6000; unit not printed on
  the axis (Da, per the body text).
- Legend: `BPS-bitter` (light green), `BPS-non_bitter` (blue), `TP` (orange).
- What is plotted: every BPS-1000 peptide and every generated tripeptide as one dot, positioned by
  hydrophobicity and size.
- Trends in words: the BPS-1000 points form a wedge running from high molecular weight at strongly negative
  LogP down to low molecular weight near LogP 0; green (bitter) points sit on average at higher LogP than
  blue (non-bitter) points at comparable molecular weight. The orange tripeptide points form a single
  narrow, dense horizontal band at the bottom of the cloud, at the low end of the molecular-weight range and
  spanning roughly the right-hand part of the LogP range. A handful of isolated BPS points lie far to the
  upper left (the largest near LogP ≈ −21 at the top of the MW axis).
- Labelled values: none. No data value is printed on the plot, so no numeric value is recorded from it.

**Panel B (right) — the same space, tripeptides coloured by prediction**
- Chart type: scatter plot, same axes and ranges as panel A.
- Legend: `BPS` (white/light grey), `TP-pred.bitter` (light green), `TP-pred.non_bitter` (blue).
- What is plotted: the BPS-1000 cloud greyed out in the background, with the tripeptides coloured by the
  BitterPep-GCN prediction.
- Trends in words: within the narrow tripeptide band, the blue (predicted non-bitter) points sit mostly at
  the left (lower LogP) end and the green (predicted bitter) points at the right (higher LogP) end, with
  broad overlap between them; both classes occupy the same molecular-weight range. This is consistent with
  the body text's statement that no significant separation is observed between the two predicted classes on
  these axes (p. 2).
- Labelled values: none.

**Cross-check against the text:** the body text says the tripeptides span LogP from approximately −5 to 0
(p. 2); the orange band in panel A extends from about −5 to slightly above 0, which matches. The text's MW
range for tripeptides (231–530 Da, p. 2) is not readable from the figure, since the Y axis is scaled for the
whole BPS-1000 range. No contradiction found.

**Unreadable content:** none.
