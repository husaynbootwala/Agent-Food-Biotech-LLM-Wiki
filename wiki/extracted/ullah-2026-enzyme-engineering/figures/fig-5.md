# Fig. 5 — ullah-2026-enzyme-engineering

**Caption (verbatim):** Figure 5. Generative AI for De Novo enzyme design. Computational pipeline for designing novel enzymes using generative models, structure prediction, energy filtering, and experimental validation to create new catalytic proteins. Created with BioRender.com.

**Page:** 9 (PDF page index) · **Image file:** `fig-5.png`
- read_via: visual, text-layer
- read_via scope: figure read visually; caption from the text layer
- read_via notes: single embedded raster, 2088 × 656 px, extracted losslessly (about 300 dpi at its printed width of 6.96 in).

**Type:** linear pipeline schematic, six stages left to right joined by blue arrows; stage names printed along the bottom.

**Stages, labels verbatim:**
1. "Target Reaction & Transition State" — an energy diagram (unlabelled axes, no units) with a single peak and an arrow labelled "Transition State Energy Barrier"; below it a reaction scheme: a structure labelled "A" / "Substrate A" (a benzene ring bearing a carboxylic acid group, C(=O)OH) plus a bracketed cationic structure (a bicyclic ring with an N–H and two H labels, bracket marked "+") → a structure labelled "C" / "Product C" (a benzene ring bearing an ester group, C(=O)O–CH₃ drawn as a line ending). The compounds are not named in the figure or the text; read as benzoic acid → a methyl ester is an ingest observation from the drawing only.
2. "Generative AI Model (VAE / GAN / Diffusion)" — a fully connected network diagram.
3. "Sequence Generation" — six identical bead strings "MAGLEKRSIV", one row "⋮", and a sequence logo reading "MAAGLKRSV".
4. "Structure Prediction (AlphaFold)" — a ribbon structure with circular arrows above and below.
5. "Energy Filtering" — a funnel taking many structures and passing one; below it a curve labelled "Energy Landscape" (unlabelled axes, no units).
6. "Experimental Validation" — tubes, a microplate, a pipette, an enzyme-substrate icon and a plate reader showing a saturation curve.

**Labelled values:** none (the energy diagram and landscape have no scale or units).

**Cross-check against the text:** §4.2 (p. 10) describes the de novo pipeline as RFdiffusion backbone generation → ProteinMPNN inverse folding → AlphaFold2/3 validation by pLDDT and RMSD. The figure instead names "VAE / GAN / Diffusion" for generation, shows no inverse-folding step, and adds an "Energy Filtering" stage the text's three-step list does not have (ingest observation; a schematic difference, not a factual conflict). The caption capitalises "De Novo".

**Unreadable content:** none.
