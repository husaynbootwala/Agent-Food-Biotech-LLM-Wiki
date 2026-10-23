# Figure 2

- page: 3 (PDF page index)
- image: `fig-2.png` (1993 × 856 px, extracted losslessly from the embedded raster; about 300 dpi at the
  printed size 478 × 205 pt)
- read_via: visual, text-layer
- read_via notes: caption from the PDF text layer; all panel labels read from the image at native
  resolution.

## Caption (verbatim)

> **Figure 2. Overview of deep generative models for generative biology**
>
> Deep generative models encompass variational autoencoders (VAEs), generative adversarial networks (GANs),
> autoregressive models such as sequence-to-sequence (seq2seq) encoder-decoder transformers, and diffusion
> models. When scaled through large-scale pretraining, these frameworks give rise to generative foundation
> models, including autoregressive language models such as generative pre-trained transformers (GPTs).
> These models learn latent representations from training data and generate de novo synthetic biological
> sequences, structures, and compositions within higher-order systems designed for context-specific
> functionality and modularity. For in-depth discussion of these architectures and their strengths and
> limitations, we direct readers to several comprehensive reviews. 4–10

## Type

Four boxed architecture schematics (no axes, no data, no numerical values). Layout: two stacked boxes on
the left, one tall box in the centre, two stacked boxes on the right.

## Panel contents (every label, in reading order)

**Top left — "Variational autoencoders (VAEs)"**
Left-to-right chain of blocks: dashed arrow in → **X** ("Input") → trapezoid "Encoder" → yellow square
**Z** ("Latent space") → trapezoid "Decoder" → **X'** ("Output") → dashed arrow out.

**Bottom left — "Generative adversarial networks (GANs)"**
**X** labelled "Real sample" and **X'** labelled "Generated sample" both feed a rounded box
"Discriminator", whose output is a pink circle "0 / 1". A square **Z** ("Latent vector") feeds a rounded
box "Generator", which produces **X'**.

**Centre — "Autoregressive models: seq2seq encoder–decoder transformers"**
Two stacks drawn as layered cards.
- Encoder stack (marked "× L"): "Embedding" ← "Input", a circled sine wave ⊕ (positional encoding) added
  before the stack, then "Multi-Head Attention" → "Feed Forward".
- Decoder stack (marked "× N"): "Embedding" ← "Output (shifted right)" with the same ⊕ positional
  encoding, then "Masked Multi-Head Attention" → "Multi-Head Attention" → "Feed Forward".
- An arrow labelled "Cross attention" runs from the encoder's Feed Forward into the decoder's
  Multi-Head Attention.
- Above the decoder: "Linear-Softmax (LSM)" → "Output probabilities".
- Braces beneath label the two stacks "Encoder" and "Decoder".

**Top right — "Diffusion models"**
A chain of shaded rectangles **X₀ → X₁ → X₂ → … → X_{T−1} → X_T**, left to right. Solid arrows pointing
right are labelled "Noising" (legend, solid arrow); dashed arrows pointing left are labelled "Denoising"
(legend, dashed arrow). The shading darkens from X₀ (light blue) to X_T (dark grey). **X₀** is bracketed
as "Observed variables"; **X₁ … X_T** are bracketed as "Latent variables".

**Bottom right — "Autoregressive language models: generative pre-trained transformers (GPTs)"**
Bottom row "Input tokens": `<start>`, x₁, …, x_N, each into an "Embedding" box with a circled sine wave ⊕
positional encoding. These feed a layered yellow "Masked transformer layer" (marked "× M"). Above it, each
position passes through an "LSM" box to "Output tokens" y₁, y₂, …, y_{N+1}.

## Values

No numbers are printed in this figure other than the subscript indices of the variables and the layer
multipliers "× L", "× N" and "× M", which are symbolic, not measured values.
