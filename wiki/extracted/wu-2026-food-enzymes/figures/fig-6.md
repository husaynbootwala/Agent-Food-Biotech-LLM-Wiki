# Figure 6

**Caption (verbatim):** Fig. 6. Structure-based AI approaches for enzyme design. (a) Structure prediction models infer high-accuracy 3D structures and complexes from sequences, establishing the structural basis for functional analysis. (b) Structure generation models construct novel protein backbones via continuous diffusion or discrete token-based representations, exposing a fundamental trade-off between global foldability and local geometric precision. (c) Inverse folding models map structures to sequences, while preference optimization imposes structure-derived constraints to mitigate misfolding and stabilize the folding landscape. (d) Holistic approaches integrate generative design, physics-based constraints, molecular dynamics, and experimental validation into a closed-loop framework, enabling robust and scalable enzyme engineering for industrial applications.

- page: 10
- read_via: visual, text-layer
- read_via notes: figure content read visually from the native-resolution raster; caption taken from the PDF text layer
- image: `fig-6.png`, the embedded raster extracted losslessly with PyMuPDF 1.28.2 (2008×1564 px, effective 300 dpi at its printed size)
- chart type: four-panel schematic with network diagrams, a 3D energy-landscape sketch and a bar sketch. No tick values or data labels anywhere.

## Panels and labels

**(a) "Structure prediction models":** "Input Amino Acid Sequence" (a bead chain) feeds two boxes — a left box listing "AlphaFold2", "RoseTTAFold", "ESMFold", "OmegaFold", and a right box "AlphaFold3", which additionally takes "Inputs: DNA, RNA, and Small Molecules" (DNA helix and ligand icons). Outputs below: "Predicted Protein Structure" and "Predicted Complex Structure" (the latter with a bound ligand).

**(b) "Structure generation models":** two routes.
- "Continuous Space Diffusion Models": a noise cloud labelled "Noise" → a chain labelled "Protein" → a folded cartoon labelled "Protein".
- "Discretized Token Models": a folded protein → a row of coloured "Tokens" → "Token-based LLM".
Both routes lead to a balance scale headed "The Global vs. Local Precision Trade-off", with pans labelled "Global Foldability" (a protein cartoon) and "Local Precision" (a ball-and-stick active-site fragment).

**(c) "Inverse folding models":** a rugged 3D energy surface, axes labelled "Energy" (vertical) and "Sequence" (both horizontal axes), with a blue ball descending to a red ball circled and labelled "Trapped in Local Minima". Below, "Deep Learning-based (e.g., ProteinMPNN, ESM-IF)": a structural fragment labelled "Fragment is at Local geometry" feeding a fully connected network labelled "Pattern Recognition". To the right, a cycle labelled "Preference Optimization Process": "Sequence Generated" → "Structure Prediction" (a protein in a box, annotated "Regularization to Prevent Misfolding") → "Score" → "Reward Signal" → "Optimization" → back to the start.

**(d) "Holistic approaches":** a closed loop. "Protein hallucination" (chains passing through an "AI" chip icon) at the top; "Experimental expression" at the left with a test tube and a three-bar sketch (bars rising left to right, error bars shown, no axis labels or values); "MD" (a protein in a simulation box) at the bottom; "Per-residue Microenvironment" at the right (a coloured residue cluster). The inner circle is labelled "Robustness", "Heat-resistance" and "Global Stability", with icons for milk, grain, a crown, a flame, and a thermometer pair marked "°C" and "pH".

## Observations

- Panel (a) lists ESMFold and OmegaFold, which the text names once (§3.3.1, p. 9); AlphaFold3's extra input types (DNA, RNA, small molecules) are stated in the figure and match the text's "ligands, ions, and chemical modifications" (§3.3.1, p. 9).
- The bar sketch in (d) carries no axis labels or values, so no quantities are recorded (values not labelled).
