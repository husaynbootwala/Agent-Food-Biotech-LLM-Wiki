# Fig. 4 — shi-2026-ai-enzyme-engineering

**Caption (verbatim):** Figure 4. AI algorithms and tools in enzyme engineering: from structure and
sequence to generative design.

**Page:** 8 (PDF page index) · **Image file:** `fig-4.png`
- image: the whole figure, extracted losslessly as the page's embedded raster (2088 × 1076 px, about
  300 dpi at printed size); confirmed against the 200 dpi page render.
- read_via: visual, text-layer
- read_via scope: panels read visually; caption from the text layer

**Type:** schematic in three titled panels across the top and one full-width band beneath. No axes and
no numbers.

**Panel 1 — "1. STRUCTURE-BASED LEARNING (Graph Neural Networks - GNNs)"**
- A ribbon structure with its residues expanded into a node-and-edge graph, labelled "Message
  Passing".
- Below: a stack of layers labelled "Graph Convolution Layers", and a graph fragment under a magnifier
  labelled "Local Feature Extraction".
- Bottom: a dial gauge labelled "Property Prediction (e.g., kcat, Stability)" (kcat printed with a
  subscript), a small molecular map labelled "Interpretable Interaction Maps", and
  "Examples: FP-GNN, DLKcat".

**Panel 2 — "2. SEQUENCE-BASED LEARNING (Protein Language Models - PLMs)"**
- A scroll of sequence lines ("M-S-Q-L-K", "E-F-I-A-R", …) feeds a stacked "Transformer Block" drawn
  with two "Self" attention boxes and a summation node; curved arrows loop back over it.
- To the right, "[MASK] → L" with the label "Self-Supervised Learning (Masked Modeling)".
- Below, a coloured bar labelled "Semantic Embedding (High-Dimensional Representation)", branching to
  a small tree "Function/Fold Classification" and a heat-map square "Zero-Shot Variant Effect
  Prediction".
- Bottom: "Examples: ESM-1b, ProtTrans".

**Panel 3 — "3. GENERATIVE DESIGN (Diffusion & Autoregressive Models)"**
- Top row: a noise cloud → progressively resolved backbones → an arrow labelled "Time steps T → 0",
  under "Random Gaussian noise" and "Denoising Diffusion (Backbone Generation)".
- Lower row: a bare backbone, a dashed region and a small network labelled "filling in", leading to a
  ribbon with a bound ligand, "De Novo Enzyme"; labels "Autoregressive/Graph-based Sequence Design
  (Sequence onto Structure)" and "Accessing Novel Functional Space".
- Bottom: "Examples: RFdiffusion, ProteinMPNN".

**Bottom band — "INTEGRATION & WORKFLOWS: Accelerating the DBTL Cycle"**
- Left to right under "Smart Screening & Selection": a funnel "Virtual Library" → test tubes
  "High-Confidence Hits" → a pipetting robot "Robotic Liquid Handler".
- These, together with arrows down from all three panels, converge on a central node "Hybrid AI
  Pipelines".
- Right, under "Precision Engineering & Design": a ribbon "Designed Enzyme" → a reactor vessel
  "Tailored Biocatalysts" → small product molecules.
- A wide arrow runs back along the bottom, labelled "Design-Build-Test-Learn (DBTL) Acceleration".

**Labelled values:** none — the figure prints no numbers.

**Cross-check against the text:** the figure is cited at the end of the §4 opening paragraph as the
summary of representative algorithms (p. 9). The figure names two models the body text does not: the
PLM examples are given as "ESM-1b, ProtTrans", while the text discusses ESM3 and ProtTrans (§4.2,
p. 9); and "FP-GNN" appears in both. The body text's other examples (CLEAN, SCUBA-D, ProteinGAN) are
not in the figure. The difference between "ESM-1b" in the figure and "ESM3" in the text is recorded in
`gaps.md`.

**Unreadable content:** none.
