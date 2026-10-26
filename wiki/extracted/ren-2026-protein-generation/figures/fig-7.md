# Fig. 7 — ren-2026-protein-generation

**Caption (verbatim):** Figure 7 The influence of latent representation r from LLM and hyperparameter β
on MRR and MMD. a. The MRR with and without LLM versus training steps; b. The MMD with and without LLM
versus training steps; c. The MRR with and without classifier versus training steps; d. The MMD with
and without classifier versus training steps.

**Page:** 10 (PDF page index) · **Image file:** `fig-7.png`
- read_via: visual
- read_via notes: visual (embedded raster `p010-xref34.jpeg`, 2000 × 361 px; panels re-read from a 500 dpi
  page crop because the printed strip is small), caption from the text layer.
- Four line plots in a row, labelled a, b, c, d.

**Panel a — MRR with and without LLM**
- Chart type: line plot. X axis `Training Step` (linear; ticks 0, 50000, 100000, 150000, 200000);
  Y axis `MRR` (linear; ticks 0.1 to 0.6 in steps of 0.1). Dimensionless.
- Legend: `With LLM` (blue), `Without LLM` (orange).
- Trends: both curves rise from about 0.09 at step 0. The orange curve rises faster at first, peaking
  near 0.42 around step 20 000 while the blue curve is still near 0.25. The blue curve then overtakes
  it at about step 30 000, climbs to roughly 0.6 by step 70 000 and continues to fluctuate between
  about 0.59 and 0.66 for the rest of training. The orange curve rises more slowly and noisily to
  roughly 0.55 at the end. Blue stays above orange from about step 30 000 onward.
- Labelled values: none (no printed data labels).

**Panel b — MMD with and without LLM**
- Chart type: line plot. X axis `Training Step` (same ticks); Y axis `MMD` (linear; ticks 0.1 to 0.7 in
  steps of 0.1).
- Legend: `With LLM` (blue), `Without LLM` (orange).
- Trends: the orange curve starts highest (about 0.76) and the blue at about 0.55, rising briefly to
  about 0.59. Both fall steeply to about step 40 000, where orange levels off near 0.13 and blue
  continues to decline. After the crossing at about step 30 000 the blue curve stays below the orange
  one, ending near 0.06 against about 0.10. Lower is better for MMD.
- Labelled values: none.

**Panel c — MRR with and without classifier**
- Chart type: line plot. X axis `Training Step` (ticks 0, 50000, 100000, 150000, 200000); Y axis `MRR`
  (ticks 0.1 to 0.6 in steps of 0.1).
- Legend: `With Classifier` (blue), `Without Classifier` (orange).
- Trends: both rise together to about 0.33–0.35 near step 50 000–60 000. The orange curve then falls
  back and oscillates between roughly 0.13 and 0.28 for the remainder. The blue curve continues
  climbing, with large oscillations, to about 0.58 at the end. The separation between the two is wide
  from about step 70 000 onward.
- Labelled values: none.

**Panel d — MMD with and without classifier**
- Chart type: line plot. X axis `Training Step` (same ticks); Y axis `MMD` (ticks 0.1 to 0.6 in steps
  of 0.1).
- Legend: `With Classifier` (blue), `Without Classifier` (orange).
- Trends: the orange curve starts about 0.62, holds near 0.58 to step ~20 000, then falls steeply to a
  minimum of about 0.07 near step 65 000 — and from there rises steadily again, reaching about 0.25 at
  the end. The blue curve starts about 0.59, declines more gradually and monotonically throughout, and
  ends near 0.07. The two cross at about step 130 000, after which the classifier version is better
  (lower MMD).
- Labelled values: none.

**Cross-check against the text:** the §Discussion text (p. 10) describes panels a and b as the MRR and
MMD "with and without LLM" and states that performance improves with the LLM representation, and that
label conditioning alone converges faster but with reduced quality — both visible in panels a and b.
However, the text introduces panels c and d as "the comparative analysis of different β values"
(p. 10), while the caption and the panels themselves label them `With Classifier` / `Without
Classifier`, not different β values. Recorded in `gaps.md` (item 9). The text's statement in the same
paragraph that "Fig. 7a illustrates the variation of the MRR value across training steps, and Fig. 7b
displays the changes in the MMD value" repeats the earlier description of a and b.

**Unreadable content:** none; the legend and axis text are small in print but legible at 500 dpi.
