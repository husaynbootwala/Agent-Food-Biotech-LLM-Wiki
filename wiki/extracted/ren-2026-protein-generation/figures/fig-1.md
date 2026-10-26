# Fig. 1 — ren-2026-protein-generation

**Caption (verbatim):** Figure 1 The concept of ProteinRG. a. The regeneration process is a concept
designed for mapping complex distributions from Y to X. The process begins by transforming X into an
abstract representation R(X), followed by regenerating R(X) from Y, and ultimately generating X from
R(X). b. Our proposed ProteinRG for functional protein sequence generation adheres to this regeneration
process. It commences with the generation of a representation of protein sequences, which is derived
from a large protein sequence model, and subsequently generates the actual protein sequence. c. On the
left, we have the pretrained LLM for natural language processing, while on the right is the pretrained
large model specifically for proteins. Both models utilize multiple self-attention encoder blocks from
the transformer architecture. The concept of ProteinRG illustrates a regeneration process in which
abstract representations derived from large pretrained models—natural language on the left and proteins
on the right, both built on transformer encoder blocks—are sequentially transformed and regenerated to
produce functional protein sequences.

**Page:** 3 (PDF page index) · **Image file:** `fig-1.png`
- read_via: visual
- read_via notes: visual (embedded raster `p003-xref7.jpeg`, 1900 × 2351 px, extracted losslessly ≈ 300 dpi
  at printed size), caption from the text layer.
- The figure is a schematic; it has no axes, no data series and no numerical values.

**Panel a — the regeneration process (flow diagram, left to right)**
Elements in reading order:
- An ellipse labelled `Y`.
- A thick black arrow from `Y` to a rectangle labelled `R(X)`.
- A rectangle labelled `R(X)`.
- From the right-hand ellipse `X`, a thick black arrow pointing left into `R(X)`, and above it a grey
  outlined arrow pointing right from `R(X)` towards `X`.
- An ellipse labelled `X`.
- A curly brace spanning the three elements, labelled `Regeneration process`.

So the diagram shows two directions: X → R(X) (abstraction) and Y → R(X) → X (regeneration then
generation), matching the caption.

**Panel b — ProteinRG as a pipeline (flow diagram, left to right)**
Boxes and labels in reading order:
- A rounded yellow box headed `Protein function descriptions`, containing the GO terms
  `GO:0051887`, `GO:0000137`, `GO:0005488`, `GO:0005196` and an ellipsis `… …`.
- Arrow → a green rounded box `First Generative Model`.
- Arrow → a vertical strip of coloured cells (orange/white/brown), labelled above as
  `Protein embedding`.
- Arrow → a green rounded box `Second Generative Model`.
- Arrow → a ribbon diagram of a folded protein, labelled above `Generated Protein`.
- A feedback line runs from the right-hand side back to the embedding strip, labelled
  `LLM Representation`.

(ingest observation) The four GO identifiers printed in this panel are read from the image; the body
text does not list them.

**Panel c — the two pretrained models (two parallel column diagrams)**
Left column, top to bottom: a dashed box `Diverse text sequence data`; a blue arrow down; a shaded box
headed `Pre-trained LLM` containing five stacked boxes each labelled `Self-attention Encoder`, with a
vertical ellipsis between the third and fourth; a blue arrow down; a dashed box
`Representation of text sequence`.

Right column, same structure: `Universal protein sequence data`; arrow; a shaded box headed
`Pre-trained LLM for Protein` containing five `Self-attention Encoder` boxes with a vertical ellipsis;
arrow; `Representation of protein sequence`.

- Labelled values: none — the figure prints no numbers other than the four GO identifiers in panel b.

**Cross-check against the text:** consistent. The two-stage structure (first generative model →
representation → second generative model → sequence) matches §Method (p. 2) and the Module 1–3
description (p. 4), and the left/right split of panel c matches the caption.

**Unreadable content:** none. The small chemical and bacterial artwork inside panel b of Fig. 2 (not
this figure) is addressed in `fig-2.md`.
