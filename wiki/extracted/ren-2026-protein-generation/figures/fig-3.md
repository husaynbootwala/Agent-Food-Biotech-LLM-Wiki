# Fig. 3 — ren-2026-protein-generation

**Caption (verbatim):** Figure 3 a.t-SNE visualization of natural protein from validation dataset and
the generated protein. The top layer is natural protein sequences and the bottom layer is generated
protein sequences. b. Shannon's entropy at each position of the MSA results. c. MSA results of five
generated lysozyme sequences and five natural lysozyme sequences randomly sampled from both lysozyme C
and lysozyme G.

**Page:** 6 (PDF page index) · **Image file:** `fig-3.png`
- read_via: visual
- read_via notes: visual (embedded raster `p006-xref18.jpeg`, 2000 × 1165 px ≈ 300 dpi at printed size;
  panels re-read from 300–600 dpi page crops), caption from the text layer.
- Subject: lysozyme sequences.

**Panel a (top-left) — t-SNE of natural vs. generated lysozyme sequences**
- Chart type: scatter plot. X axis `t-SNE 1` (linear; ticks −45, −30, −15, 0, 15, 30, 45);
  Y axis `t-SNE 2` (linear; ticks −45, −30, −15, 0, 15, 30, 45). Both axes are dimensionless.
- Legend: `natural protein` (orange), `generated protein` (teal).
- What is plotted: the validation set of ∼500 natural lysozyme sequences and an equal number of
  generated sequences, embedded with ESM-2 to 480 dimensions and reduced to 2D (§Results, p. 5).
- Trends in words: the points form several clusters rather than one cloud — a small group near
  (−40, 0), an elongated diagonal band running from about (−30, 10) down to (0, −20), and a larger
  cluster on the right between about 5 and 35 on the x axis. Orange and teal points overlap closely in
  every cluster, with teal somewhat denser in the central band and orange extending a little further at
  the cluster edges. No region is occupied by one colour alone.
- Labelled values: none — no point or cluster carries a printed number.

**Panel b (top-right) — Shannon entropy per MSA position**
- Chart type: line plot with a dense background of thin vertical lines. X axis `Nucleotide Position`
  (linear; ticks 0, 50, 100, 150, 200); Y axis `Shannon Entropy` (linear; ticks 0.00 to 2.00 in steps
  of 0.25).
- Legend: `Natural Shannon Entropy` (pale green, per-position), `Generated Shannon Entropy` (pale
  yellow, per-position), `Natural mean Entropy` (red line), `Generated mean Entropy` (blue line).
- A horizontal dotted reference line runs across the plot at about 0.30; the source does not say what
  it marks (ingest observation).
- Trends in words: both mean curves start near 0.75–0.85 and stay flat to about position 25, then rise
  and oscillate between roughly 1.0 and 1.6 for the rest of the alignment. The red (natural) mean runs
  above the blue (generated) mean over roughly positions 40–110, the two cross repeatedly after about
  position 120, and from about position 150 onward the blue curve is at or slightly above the red one.
  The per-position traces for both groups span the full height of the plot, with many excursions to the
  2.00 ceiling. The two mean curves track each other closely in shape throughout.
- Labelled values: none — only axis ticks are printed.
- (ingest observation) The x axis is labelled `Nucleotide Position`, although the alignment is of amino
  acid sequences; see `gaps.md`.

**Panel c (bottom) — MSA of lysozyme sequences**
- Chart type: a multiple sequence alignment rendered as a coloured residue grid: ten rows (one per
  sequence), each cell a one-letter amino acid code on a background colour by residue class, with `-`
  for gaps. No axis, scale or legend is printed.
- What is shown: per the caption, five generated and five natural lysozyme sequences sampled from both
  lysozyme C and lysozyme G, aligned with Clustal Omega (§Results, p. 5).
- Trends in words: the ten rows fall into two visibly different groups. Four rows share an almost
  identical pattern with a long leading gap region, and the remaining rows begin with residues from the
  first column and share a different conserved pattern; several columns are identical down most rows
  (visible as unbroken vertical colour bands), while other regions differ row by row. Within each
  group, the natural and generated rows are not distinguishable by eye, which is the alignment the text
  reads as homologous (§Results, p. 5).
- Labelled values: none. Individual residue identities are present in the image but are not reproduced
  here; the alignment itself is the figure's content, and the sequences are not listed in the article
  text (the underlying sequence data are in the external repository, `gaps.md` item 3).

**Cross-check against the text:** the caption says panel b is the entropy of an MSA and panel c shows
*five* generated and *five* natural sequences, while the body text (§Results, p. 5) says the entropy
was calculated for an MSA that "includes six natural lysozyme sequences and six synthetically generated
lysozyme sequences". Panel c shows ten rows, matching the caption's 5 + 5 and not the body text's
6 + 6. Recorded in `gaps.md` (item 1).

**Unreadable content:** none.
