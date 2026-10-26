# Fig. 4 — ullah-2026-enzyme-engineering

**Caption (verbatim):** Figure 4. Artificial intelligence models in enzyme engineering. Overview of computational architectures used for predicting enzyme structure, stability, and catalytic performance. (A) Classical machine learning models (random forests, support vector machines, gradient boosting) for sequence−function correlation and property prediction. (B) Deep neural networks (CNNs, RNNs/LSTMs) for capturing nonlinear sequence patterns in protein sequences and structures. (C) Protein language models (transformer-based architectures) using attention mechanisms and embeddings to capture evolutionary and functional signals from large-scale sequence data. (D) Graph neural networks (GNNs) modeling protein residue interaction graphs for active-site structure prediction, allosteric modulation analysis, and ligand binding inference. Created with BioRender.com.

**Page:** 8 (PDF page index) · **Image file:** `fig-4.png`
- read_via: visual, text-layer
- read_via scope: figure read visually; caption from the text layer
- read_via notes: single embedded raster, 2088 × 1077 px, extracted losslessly (about 300 dpi at its printed width of 6.96 in).

**Type:** four schematic panels in a 2 × 2 grid, each a left-to-right flow from a sequence box to a column of output boxes.

**Panel (A) "Traditional Machine Learning"**
- "Protein Sequence" (box with placeholder letters "AMINOACIMO / HAVIMMOGPP / AZKIINAGSS") → "Feature Extraction" (gear) → "Feature Vector" (grid) → "Machine Learning Model" (box reading "Random Forest/ SVM") → output column headed "Prediction Outputs": "Enzyme Stability", "Catalytic Activity", "Substrate Specificity", "Folding".

**Panel (B) "Deep Learning"**
- "Protein Sequence" (same placeholder letters) → "Embeddings" (grid) → "Stacked Neural Network Layers" (four slabs, labelled above "Dense/Conv Layers") → "Prediction Outputs": the same four boxes.

**Panel (C) "Protein Language Models"**
- "Protein Sequence" (placeholder letters "AMINOACIMO / HXVIMMGGPP / A7KHINAGSS") → "Embeddings" → "Transformer Layers" (stacked layers with coloured attention lines) → two heat maps labelled "Attention Maps" → output column headed "Prediction": the same four boxes.

**Panel (D) "Graph Neural Networks"**
- "Protein Sequence" (placeholder letters "AMINOACIMO / HXVIMMGGPP / A7KNNAGSS") → "Protein Structure Graph" (nodes and edges) → "Graph Neural Network Layers" (a small network diagram) → output column headed "Prediction": the same four boxes.

**Labelled values:** none.

**Cross-check against the text and caption (ingest observations):**
- The caption lists gradient boosting for panel A and CNNs, RNNs/LSTMs for panel B; the panels themselves name only "Random Forest/ SVM" and "Dense/Conv Layers". Gradient boosting, RNNs and LSTMs are named in the caption and in §4.1 (p. 9), not in the drawing.
- The caption assigns GNNs to "active-site structure prediction, allosteric modulation analysis, and ligand binding inference"; the drawing gives all four architectures the same four outputs (stability, catalytic activity, substrate specificity, folding).
- The "protein sequences" are placeholder strings, not real sequences: they contain the letter O and, in panels C and D, the digit 7, and they differ slightly between panels. They carry no data.

**Unreadable content:** none.
