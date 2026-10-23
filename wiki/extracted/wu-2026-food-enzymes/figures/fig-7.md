# Figure 7

**Caption (verbatim):** Fig. 7. Overview of de novo enzyme design strategies. To meet specific design requirements, computational pipelines divide into two primary strategies. The structure-based approach (top) relies on physical energy and spatial constraints, matching predefined theozymes to scaffolds before iterative energy minimization. Conversely, the sequence-based approach (bottom) leverages deep generative models to produce functional sequences from random vectors. Both pathways culminate in experimental characterization.

- page: 11
- read_via: visual, text-layer
- read_via notes: figure content read visually from the native-resolution raster; caption taken from the PDF text layer
- image: `fig-7.png`, the embedded raster extracted losslessly with PyMuPDF 1.28.2 (2129×916 px, effective 300 dpi at its printed size). A 216 dpi enlargement of the lower-right sequence tiles was also read.
- chart type: flowchart with two parallel pathways. No axes, no plotted data, no labelled values.

## Panels and labels

**Entry:** a triangle labelled "Design Requirement" (an icon of a shape transformed into a heart), branching into the two pathways.

**Top pathway, "Structure-Based Strategy" ("Physical Energy & Spatial Constraints"):** two parallelogram inputs, "scaffold library" and "theozyme definition", feed a diamond labelled "match". An arrow leads to a cycle of three boxes: "optimize catalytic interactions", "design active site with catalytic restraints" and "minimize active site with catalytic restraints" (curved arrows show iteration). The cycle leads to "repack and minimize without catalytic restraints", then to two diamonds, "evaluate" and "inspect", and down to "experimental characterization".

**Bottom pathway, "Sequence-Based Strategy" ("Deep Generative Models"):** a grid of coloured single-letter residue circles; "Random vectors" (grey noise matrices) feed a large trapezoid marked "G / Generate". Above it, "Natural protein sequences" (rows of residue tiles) also feed the model. The generator outputs "Generated protein sequences" (stacked coloured sequence bars), which pass to a trapezoid marked "D / Discriminator". Sequence strings in both groups are not transcribed (see gaps).

**Exit:** both pathways converge on a protein cartoon labelled "Function Protein" [sic].

**Bottom labels:** "Active site and scaffold design" (under the structure-based branch) and "Generated protein sequences" (under the sequence-based branch).

## Observations

- The generator/discriminator pair depicts a GAN; the text names ProteinGAN in this context (§4, p. 12), though the figure itself does not name the model (ingest observation).
- The figure prints "Function Protein"; "Functional protein" is presumably intended (ingest observation).
