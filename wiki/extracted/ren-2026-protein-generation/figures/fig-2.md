# Fig. 2 — ren-2026-protein-generation

**Caption (verbatim):** Figure 2 Overview of the proposed hierarchical functional protein generation
model. Our model comprises three modules: (a) the latent feature capture module, (b) the first-stage
generative module, and (c) the second-stage generative module. It begins by generating a latent
representation of a protein sequence before producing a functional protein sequence.

**Page:** 4 (PDF page index) · **Image file:** `fig-2.png`
- read_via: visual
- read_via notes: visual (embedded raster `p004-xref11.jpeg`, 2000 × 843 px ≈ 300 dpi at printed size; panels
  re-read from 400 dpi page crops because the printed figure is small), caption from the text layer.
- Architecture schematic: no axes, no plotted data, no numerical values.

**Left block — "Functions of Protein" (input illustration, no panel letter)**
A rounded orange frame headed `Functions of Protein`, containing three stacked illustrations:
1. Top: a red rod-shaped bacterium with flagella and yellow dots, a black arrow, and a grey bacterium
   labelled `Dead Bacteria`; the left one is labelled `Bacteria`. Beneath: `Antibacterial activity`.
2. Middle, rotated label on the left edge: `peptidoglycan catabolic process`. It shows a bacterial cell
   with a magnified dashed box headed `Peptidoglycan`: two rows of hexagons joined by coloured chains,
   with enzyme glyphs and red arrows labelled `Amidase`, `Endopeptidase`, `4-3 cross-link`,
   `3-3 cross-link`, `D,D-Carboxypeptidase` and `Lytic transglycosylase`. A legend at the right names
   `GlcNAc`, `MurNAc`, `L-Alanine`, `D-isoGlutamine`, `meso-diaminopimelic acid`, `D-Alanine`.
3. Bottom: two chemical structure rows of a sugar chain, the upper one cleaved into two products by an
   arrow labelled `H₂O`; sugar units are labelled `NAG` and `NAM`. To the right: `lysozyme activity`.
Below the frame, a ribbon diagram of a folded protein feeds into module a.

**Panel a — Latent Feature Capture Module** (dash-dot frame, red heading
`Latent Feature Capture Module`), left to right:
`Pretrained LLM for Protein` (purple box) → `Residual Block` (dark box) → a vertical strip of blue-shaded
cells labelled beneath `r ∈ ℝᵐ` → `Fully-connected Layer` (grey box) → a strip of orange-shaded cells
labelled beneath `y ∈ ℝⁿ` → a grey arrow to a stack of yellow label boxes reading `binding`, `cell`,
a vertical ellipsis, `membrane`, `Catabolic process`.

**Panel b — First Stage Module** (dashed frame, red heading `First Stage Module`)
- An input strip of coloured cells enters from the left (from the `Embedding Layer`, a yellow box that
  sits between the function illustration and this module and takes the GO-annotation input).
- A blue box labelled `Diffusion Process` spans the top, with a black line running from the input strip
  along the top of the module to the output strip.
- Below it, a bordered box holds repeated transformer blocks: columns of blue circles with dashed
  connections, each column headed `Q, K, V`, with a horizontal ellipsis between the second and third
  group (four groups shown).
- Beneath, a chain of light-blue ellipses labelled `r^T` → (ellipsis) → `r^t` → `r^{t−1}` → (ellipsis)
  → `r^0`, connected by arrows pointing right, i.e. the reverse diffusion trajectory.
- A grey arrow points up from panel a into this module (the latent representation feeds the diffusion
  model).
- At the right edge, a vertical strip of blue cells (the generated representation) leads to a circled
  `⊗` symbol labelled `CONCAT`.

**Panel c — Second Stage Module** (dash-dot frame, red heading `Second Stage Module`), two branches
fed from the `CONCAT`:
- Upper (pink-shaded) branch: `Linear` → `Convolutional Layer` → `Convolutional Layer` → `Softmax` → an
  orange 3-D bar labelled `x ∈ ℝ^{L×A}` → a grey arrow → a ribbon diagram of a folded protein. This is
  the generator producing the sequence.
- Lower (green-shaded) branch: `Convolutional Layer` → `Convolutional Layer`, then splitting to
  `Linear` → a white circle labelled `real/fake`, and to `Classifier` → a strip of coloured cells
  labelled `y⁺ or y⁻ (real or fake)`. This is the discriminator with the auxiliary discriminative
  classifier.

- Labelled values: none. The only mathematical labels are the dimension annotations `r ∈ ℝᵐ`,
  `y ∈ ℝⁿ` and `x ∈ ℝ^{L×A}` and the diffusion step indices `r^T … r^0`.

**Cross-check against the text:** consistent with §Method. Module 1 = panel a (ESM-2 + residual block +
fully connected layers, representation extracted from the residual block, GO annotations as output,
p. 4); Module 2 = panel b (DDPM with a transformer-based network, decoder-only transformer $R_\theta$,
reverse chain $r^T \to r^0$, pp. 4–5); Module 3 = panel c (CWGAN-GP with an auxiliary discriminative
classifier producing `real/fake` and `y⁺ / y⁻`, p. 5). The `Embedding Layer` box and the `CONCAT`
operator are shown only in the figure and are not named in the body text (ingest observation).

**Unreadable content:** the smallest annotations inside the peptidoglycan inset (the coloured-chain
residue labels) are legible at 400 dpi and are transcribed above; nothing in this figure was left
unread.
