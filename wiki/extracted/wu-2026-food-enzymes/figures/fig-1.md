# Figure 1

**Caption (verbatim):** Fig. 1. AI-driven framework for the rational design of food enzymes. This integrated continuum spans sequence-based, structure-based, and de novo design paradigms. Sequence-centric approaches harness evolutionary history. By utilizing consensus design and ancestral sequence reconstruction, these methods efficiently enhance enzyme stability and natural function. In contrast, structure-based strategies rely on high-precision 3D models to target active-site engineering and molecular interactions. Beyond modifying existing scaffolds, de novo design constructs entirely novel architectures. Generative tools—such as diffusion models and PLMs—enable custom backbone generation and the precise embedding of functional motifs. Crucially, AI algorithms unify these distinct strategies. By bridging evolutionary insights, strict geometric constraints, and generative modeling, this cohesive pipeline facilitates highly efficient enzyme engineering.

- page: 3
- read_via: visual, text-layer
- read_via notes: figure content read visually from the native-resolution raster; caption taken from the PDF text layer
- image: `fig-1.png`, the embedded raster extracted losslessly with PyMuPDF 1.28.2 (1417×1436 px, effective 300 dpi at its printed size)
- chart type: schematic concept diagram (three concentric rings), with protein cartoon renderings. No axes, no plotted data, no labelled values.

## Panels and labels

**Centre:** a protein cartoon (mixed α/β fold) under the label "Rational Design".

**Inner ring**, three sectors: "Sequence-based" (upper left), "Structure-based" (upper right), "*De novo* design" (bottom).

**Middle ring:**
- Sequence sector: "Consensus Sequence Design", illustrated with a small block of example aligned sequences and the label "Consensus" (strings not transcribed, see gaps). "Ancestral Squence Reconstruction" [sic], illustrated with a phylogenetic tree whose internal nodes are labelled "Anc 1", "Anc2", "Anc3", "Anc…".
- Structure sector: "Active Site Design" (enzyme cartoon with bound spheres); "Interactions Optimization" (side chains joined by dashed and dotted lines).
- De novo sector: loose fragments (side chains, a helix, arrows for strands) assembling into a fold, with an arrow labelled "Match, Remodel, Fixbb".

**Outer ring:**
- Sequence side: an arc labelled "AI-driven design"; a node graph of single-letter residue circles labelled "SVM" and "Random forests"; a second residue graph.
- Structure side: an arc labelled "AI-driven design" running from "RoseTTAFold" to "AlphaFold", with an inset of two triangles joined by dashed lines (vertices labelled C, Cα, N).
- Bottom: an arc labelled "AI-driven design" linking "ProtGPT2" and "Diffusion-based", around a stacked graph-network icon; protein cartoons at both ends.

## Observations

- The label "Ancestral Squence Reconstruction" is misspelt in the figure; the text and caption use "Ancestral sequence reconstruction" (ingest observation).
- The figure names tools not otherwise listed in a table: SVM, random forests, RoseTTAFold, AlphaFold, ProtGPT2, diffusion models, and the Rosetta protocols Match, Remodel and Fixbb. Rosetta Match is discussed in §4, p. 11.
