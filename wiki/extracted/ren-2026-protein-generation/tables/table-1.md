# Table 1 — ren-2026-protein-generation

**Caption (verbatim):** Table 1 Comparison of the performance of our model with the existing methods
OpL−GAN, ProGen, CVAE, and ProteoGAN in terms of MMD (similarity), MRR (conditional consistency), AED
(average entropy difference between real and generated sequences), and distance between the
distributions of real and generated sequences.

**Page:** 10 (PDF page index)
- read_via: visual, text-layer
- read_via notes: visual (200 dpi render of page 10, cells checked one by one) and text-layer
- tool: Docling table structure, then every cell verified against the render; the dotted leader rules
  that Docling had appended to each header cell were removed, and the minus signs restored.

| Model | MMD (Similarity) | MRR (Conditional consistency) | AED (Diversity) | Distance |
|---|---|---|---|---|
| OpLGAN | 0.036 | 0.597 | −0.062 | 0.022 |
| ProGen | 0.048 | 0.394 | −0.156 | 0.037 |
| CVAE | 0.232 | 0.301 | 0.247 | 0.145 |
| ProteoGAN | 0.043 | 0.554 | −0.010 | 0.012 |
| Our model | **0.034** | **0.603** | **0.006** | **0.001** |

**Footnotes and abbreviations:** none printed. The table has no footnote markers and no units column;
all four metrics are dimensionless.

**Formatting as printed:** the "Our model" row is set in bold for all four values; no other cell is
bold. The table is ruled only by the dotted leader lines above the header, below the header and below
the last row. Negative values are printed with a true minus sign (−), kept here.

**Notes (ingest observations):**
- The caption and the body text write the baseline as "OpL−GAN" (with a minus sign) and as "OpL-GAN",
  while the table's own row label reads "OpLGAN" and the §Results prose also writes "OpLGAN"
  (p. 8). All spellings are as printed; see `gaps.md` item 10.
- `AED (Diversity)` is the average entropy difference between real and generated sequences, so a value
  near zero means diversity closest to the real data, and the sign indicates direction. The source
  reads the small positive 0.006 of its own model as "diversity levels comparable with, and slightly
  higher than, those of the real sequences" (§Results, p. 8).
- The body text names the CVAE baseline "CVAE" in the method list and the table, but "CAVE" once in
  the §Results sentence about excessive diversity (p. 8); see `gaps.md` item 10.
