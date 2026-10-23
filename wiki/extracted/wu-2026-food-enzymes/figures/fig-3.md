# Figure 3

**Caption (verbatim):** Fig. 3. AI-driven workflow from sequence data to food industry applications. Top: Evolution of sequence-to-function models from traditional ML to advanced DL and PLMs. Bottom: Implementation of downstream tasks, progressing from enzyme classification and property regression to advanced offline model-based optimization (MBO). During MBO, structural and physics-based guardrails are employed to prevent out-of-distribution (OOD) misfolding. The engineered biocatalysts are finally deployed in diverse food processing scenarios.

- page: 5
- read_via: visual, text-layer
- read_via notes: figure content read visually from the native-resolution raster; caption taken from the PDF text layer
- image: `fig-3.png`, the embedded raster extracted losslessly with PyMuPDF 1.28.2 (2125×1105 px, effective 300 dpi at its printed size)
- chart type: two-tier schematic. The small inset plots are illustrative sketches with unlabelled axes; no data values are printed anywhere in the figure.

## Panels and labels

**Top tier.**
- "Sequence Data": a block of aligned example sequences with two highlighted columns marked "Conserved Motifs" (rows not transcribed, see gaps); below it the label "MSA and Evolutionary Information".
- "AI Models: Sequence-to-Function", split into two boxes:
  - "Traditional ML Approaches": a gear-and-magnifier icon labelled "Engineered Features"; three method sketches labelled "SVM" (scatter with separating line), "Decision Tree", "Random Forest" (ensemble of trees feeding a box labelled "Final result").
  - "Advanced DL & PLMs": "Local Motif Extraction" over a residue-tile strip with a sliding window, labelled "1D convolution"; and "Self-Attention" over a ring of nodes joined by arcs, labelled "Global Context Attention".

**Bottom tier, "Downstream Tasks and Industrial Applications"**, four panels:
- "Classification (Discovery and Mining)": three buckets labelled "Psychrophilic", "Acidophilic", "Thermostable" under "Functional Family / Adaptation Determination"; a database-and-pickaxe icon labelled "Large-scale Enzyme Mining"; a lock-and-key shape pair labelled "Guiding Rational Design".
- "Regression (Prediction and Optimization)": a gauge and thermometer labelled "Predicting Optimal Conditions"; a rising line chart labelled "Predicting Catalytic Properties" (axes unlabelled); an arrow to a cyclic-arrows gear labelled "Accelerating Enzyme Engineering Cycle".
- "Advanced Enzyme Design (Offline MBO and OOD Mitigation)": a folded protein cartoon labelled "Well-folded" versus a tangled chain labelled "Misfolding/Structural collapse", joined by "VS"; below, a bell curve on axes labelled only "Y" and "X" captioned "Uncertainty Quantification"; a protein in a box captioned "Structural Constraints"; a funnel-shaped energy surface with both axes labelled "Energy", captioned "Physics-based Scoring".
- "Food Industry Applications": four icon groups with captions — "Acrylamide Mitigation in Baked/Fried Foods" (bread, fries); "Cold-active Processing for Juice Clarification and Dairy" (milk, juice, snowflake); "Synthesis of Prebiotics and Novel Sweeteners" (intestine, gut bacteria, sugar cubes); "Enhanced Brewing and Distilling in Acidic Conditions" (barrel, grain, still).

## Observations

- The four food applications in the lower right panel (acrylamide mitigation, cold-active juice and dairy processing, prebiotics and sweeteners, brewing and distilling) are named only in this figure. The body text of §2.3 does not list them (ingest observation).
- All inset plots are schematic: the axes carry no units or tick values, so no quantities can be read from them.
