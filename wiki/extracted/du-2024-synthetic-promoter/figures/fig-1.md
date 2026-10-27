# Fig. 1 — du-2024-synthetic-promoter

**Caption (verbatim):** Figure 1. The noising and denoising process of multinomial diffusion model
In the noise-adding process, a DNA sequence is step-by-step contaminated with noise until it becomes a
random sequence. Here, the four base distribution probabilities are averaged. During the denoising
process, a sequence is sampled from the random space and then step-by-step purged of noise through
multiple transformer layers, until it adheres to the biological feature distribution. Here, N or a gray
box represents an undetermined position. As the denoising process progresses, all undetermined bases
will eventually transform into known bases.

**Page:** 3 (PDF page index) · **Image file:** `fig-1.png` (1335 × 861 px, the figure's own embedded
raster exported losslessly; 300 dpi at its printed size) · - read_via: visual, text-layer
- read_via notes: the panels were read from 300 dpi renders of the page; the caption comes from the text layer

A schematic in two registers; no axes, no plotted data, no numeric values anywhere. One panel, no panel
letters.

**Upper register — the denoising network, left to right.**
- `x_T`: a vertical column of seven gray boxes, each holding `N`.
- an arrow, then a dotted ellipsis, then another arrow.
- `Input x_t`: a column of seven boxes reading, top to bottom, `T` (pink), `N`, `N`, `N`, `N`,
  `C` (blue), `N` — i.e. two positions already determined, five still `N`.
- Under the group heading **Embeddings**, three stacks joined by `+` signs:
  - `Token`: `E_T, E_N, E_N, E_N, E_N, E_C, E_N` (one per position, matching the input bases).
  - `Position`: `E_0, E_1, E_2, E_3, E_4, E_5, E_6`.
  - `Time`: `E_t` repeated seven times, inside a pale-yellow block.
- The yellow block is a dashed box labelled **× 12** at the top, containing, left to right:
  `MHA` → `Add & Norm` → `Dense` → `Add & Norm`, with two skip arrows arcing over `MHA` and over
  `Dense` into the respective `Add & Norm` boxes.
- `Last Hidden State`: a column `O_T, O_N, O_N, O_N, O_N, O_C, O_N`.
- → `Classifier` (a single blue box) →
- `Output x_{t−1}`: a column `T` (pink), `N`, `A` (green), `N`, `T` (pink), `C` (blue), `N` — i.e. one
  more position determined than in the input.

**Lower register — the diffusion trajectory.**
- A row of circled states joined by double arrows in both directions:
  `x_T` ⇄ ⋯ ⇄ `x_t` ⇄ `x_{t−1}` ⇄ ⋯ ⇄ `x_0`.
- A large gray wedge labelled **Denoise** points from the trajectory up to the network above, narrowing
  from `x_T`…`x_t` toward the `x_{t−1}` end; the word **Noise** sits between `x_t` and `x_{t−1}` on the
  left-to-right (forward) direction.
- Under four of the states sits a grid of one-hot probability matrices, columns headed `A C G T`,
  seven rows each:
  - under `x_T`: every cell gray (all positions undetermined);
  - under `x_t`: one pink cell in the `T` column of row 1 and one blue cell in the `C` column of row 6;
    the rest gray or white;
  - under `x_{t−1}`: as `x_t`, plus a green cell in the `A` column of row 3 and a second pink `T` cell
    in row 5;
  - under `x_0`: every row has exactly one coloured cell, and the resolved sequence is printed to the
    right of the grid as a coloured column: `T G A C T C A`.

**Colour key used throughout:** gray = undetermined; pink = T, green = A, blue = C, orange = G.

**Labelled values:** none. The figure prints no numbers except the embedding indices `E_0`–`E_6` and
the repetition count `× 12`.

**Cross-check against the text.** The `× 12` block agrees with "a 12-layer transformer with 16 heads per
layer" (§MDM training process, p. 12); the number of heads is not shown in the figure. The schematic is
the "model's architecture … illustrated in Figure 1" referred to on p. 13. No discrepancy found.
