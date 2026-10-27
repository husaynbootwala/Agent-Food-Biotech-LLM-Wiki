# Fig. 4 — du-2024-synthetic-promoter

**Caption (verbatim, with the en dashes and the ± restored from the render; see `audit.md`):**
Figure 4. The in vivo test of MDM-generated promoters and control promoters
MDM-generated promoters are named with prefix L and marked in blue, high-strength wild-type BBa_J23119
is named as W1 and marked in red, completely random sequences with CG content at 50% are named as
C1 – C4 and marked in green, sequences with low predicted value by predictor are named as N1 – N4 and
marked in gray. Data are represented as mean ± SD from triplicates. All measurements are detailed in
Table S1.

**Page:** 8 (PDF page index) · **Image file:** `fig-4.png` (987 × 815 px, embedded raster exported
losslessly; 300 dpi at its printed size) · - read_via: visual, text-layer
- read_via notes: the panels were read from 300 dpi renders of the page; the caption comes from the text layer

One panel. A bar chart with error bars, bars sorted from tallest to shortest.
- **Y axis:** "Fold change to BBa_J23119", linear, 0.0 to about 1.3, ticks every 0.2 from 0.0 to 1.2.
- **X axis:** one tick per construct, no axis title. Reading left to right, the 33 labels are:
  `L7, L6, W1, L21, L19, L18, L17, L11, L22, L2, L8, L20, L23, L5, L1, L24, L13, L16, L14, L3, L4,
  L15, L9, L10, L12, C2, C1, C3, C4, N3, N1, N2, N4`.
  That is 24 `L` constructs (L1–L24, each appearing once), `W1`, `C1`–`C4` and `N1`–`N4`.
- **Legend (top):** **Diffusion** blue, **BBa_J23119** dark red, **Control** green, **Low** gray.
- A horizontal dashed reference line is drawn at **1.0**.
- Every bar carries a black error bar (the caption says mean ± SD from triplicates).

**What it shows.** Two MDM-generated promoters stand above or at the reference line — `L7`, the tallest
bar, with its mean above 1.0 and its error bar spanning it, and `L6`, whose mean sits essentially on
1.0. `W1` (BBa_J23119) is the red bar at exactly 1.0 by construction. The remaining 22 `L` bars fall
away continuously from just under 0.9 to near zero. The four green `C` bars and the four gray `N` bars
are all at the far right and are indistinguishable from zero at this scale; the last three `L` bars
(`L10`, `L12`, and `L9` just before them) are already close to them.

**Labelled values:** none. No bar height, error-bar length or p value is printed on the figure; only
the y-axis ticks and the construct names. Nothing was read off the bars.

## Cross-check against the text
- "Twenty four MDM generated promoters … were selected to perform in vivo validation and all of them
  were experimentally demonstrated to be functional" (p. 7) — the figure shows exactly 24 `L` bars.
- "Two of the MDM-generated promoters, L7 and L6, showed comparable or even higher promoter activities
  compared to BBa_J23119" (p. 7) — matches the two leftmost bars.
- "The highest expression level of MDM-generated promoters achieved 119% activity of BBa_J23119"
  (p. 7) — consistent with L7 standing above the 1.0 line, but 1.19 is not printed on the figure and
  was not measured from it.
- **Naming mismatch.** The body calls the random-sequence controls "R1–R4" ("they exhibited low
  activities similar to random sequences (R1–R4)", p. 7) while the caption and the x axis call them
  **C1–C4**; the body's "N1–N4" for the low-predicted set agrees with the figure (ingest observation).
  Recorded in `gaps.md`.
- **Control length.** The body defines functional as "having a higher expression level than a 45 bp
  random DNA sequences that GC content controlled at 50%" (p. 7); the caption says only "completely
  random sequences with CG content at 50%" and gives no length, and every other sequence in the study
  is 50 bp (ingest observation). Recorded in `gaps.md`.
- "All measurements are detailed in Table S1" — Table S1 is in the supplemental information, which is
  not in `raw/`, so no numeric value behind this figure could be recovered.
