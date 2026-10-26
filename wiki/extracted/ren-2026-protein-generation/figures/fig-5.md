# Fig. 5 — ren-2026-protein-generation

**Caption (verbatim):** Figure 5 The general analysis results of the natural MDH sequence and the
generated MDH sequence. a. The t-SNE result is about 500 natural MDH sequences and 500 generated MDH
sequences. b. The Shannon entropy result with 10 natural MDH sequences and 10 generated MDH sequences.
c. The MSA result is obtained by the MEGA software.

**Page:** 8 (PDF page index) · **Image file:** `fig-5.png`
- read_via: visual
- read_via notes: visual (embedded raster `p008-xref26.jpeg`, 2000 × 1345 px ≈ 300 dpi at printed size;
  panels re-read from 300–600 dpi page crops), caption from the text layer.
- Subject: malate dehydrogenase (MDH) sequences.

**Panel a (top-left) — t-SNE of natural vs. generated MDH sequences**
- Chart type: scatter plot. X axis `t-SNE 1` (linear; ticks −50 to 50 in steps of 10); Y axis
  `t-SNE 2` (linear; ticks −50 to 50 in steps of 10). Dimensionless.
- No legend is printed on this panel. Two colours are plotted, blue and red; from the caption and the
  parallel panel in Fig. 3, they are the natural and generated sets (the figure does not say which is
  which — see `gaps.md` item 5).
- What is plotted: 500 natural and 500 generated MDH sequences (caption).
- Trends in words: the points form one broad cloud roughly between −40 and +40 on both axes, with a
  denser core around (−10, 0) and a separate lobe on the right at about x = 20–35. Blue points
  dominate the outer extent of the cloud; red points sit mostly in the interior, concentrated in the
  upper-centre region around (0, 10) to (10, 25) and scattered through the right-hand lobe. The two
  colours overlap substantially but are not identically distributed.
- Labelled values: none.

**Panel b (top-right) — Shannon entropy per MSA position**
- Chart type: line plot with dense per-position traces, titled `Shannon Entropy per Position in MSA`.
  X axis `Nucleotide Position` (linear; ticks 0, 50, 100, 150, 200, 250, 300, 350); Y axis
  `Shannon Entropy` (linear; ticks 0.00 to 2.00 in steps of 0.25).
- Legend: `Natural Shannon Entropy` (green), `Generated Shannon Entropy` (yellow),
  `Natural mean Entropy` (blue line), `Generated mean Entropy` (red line).
- Trends in words: the two mean curves track each other closely over the whole alignment, both
  oscillating mainly between about 0.2 and 1.6. They fall to a minimum around position 150 (the red
  curve reaching roughly 0.15–0.2, the blue slightly higher), rise together to about 1.5 near position
  200, dip again near position 235, and rise to about 1.5–1.6 at the right-hand end. The blue (natural)
  mean sits above the red (generated) mean over roughly positions 190–270 and the two are nearly
  coincident elsewhere. The per-position traces of both groups span the full plot height with frequent
  excursions to 2.00.
- Labelled values: none.
- (ingest observation) As in Fig. 3b, the x axis reads `Nucleotide Position` for an amino acid
  alignment (`gaps.md` item 6).

**Panel c (bottom) — MSA of MDH sequences**
- Chart type: multiple sequence alignment as a coloured residue grid, about twenty rows, one-letter
  amino acid codes on class-coloured backgrounds, `-` for gaps. No axis or legend.
- What is shown: per the caption, the MSA produced with MEGA software; per the body text the entropy
  analysis used 10 natural and 10 generated MDH sequences (§Results, p. 6).
- Trends in words: most rows share a long, strongly conserved pattern that runs the full width, visible
  as many unbroken vertical colour bands. A minority of rows (five by eye) begin with a long gap region
  spanning roughly the first half of the alignment and only join the conserved pattern in the right-hand
  portion. Conservation is markedly higher than in the lysozyme alignment of Fig. 3c, with large blocks
  identical across nearly all rows.
- Labelled values: none. Individual residues are legible in the image but are not reproduced here; the
  sequences are not printed in the article text (the data are in the external repository, `gaps.md`
  item 3).

**Cross-check against the text:** the caption and the body text agree on panel a (500 + 500) and on
panel b (10 + 10 sequences). The body text also states that the sequence conservation analysis is
"based on the MSA and MEGA" (p. 6), matching panel c. Note that Fig. 3c's lysozyme MSA was made with
Clustal Omega while this MDH MSA is attributed to MEGA; both statements are in the source.

**Unreadable content:** none.
