# Figure 8

**Caption (verbatim):** Fig. 8. Integrated safety and regulatory framework for rationally designed food enzymes. The framework comprises three interconnected stages: (Section 1) proactive Safe-by-Design strategies that incorporate safety constraints during AI-driven sequence generation; (Section 2) in silico screening and production strain verification, including allergenicity assessment, toxicity prediction, and genomic safety evaluation; and (Section 3) empirical validation in food matrices alongside tiered regulatory assessment.

- page: 13
- read_via: visual, text-layer
- read_via notes: figure content read visually from the native-resolution raster; caption taken from the PDF text layer
- image: `fig-8.png`, the embedded raster extracted losslessly with PyMuPDF 1.28.2 (1890×1099 px, effective 300 dpi at its printed size)
- chart type: three-stage schematic pipeline, stacked top to bottom and joined by a funnel. No axes, no plotted data, no labelled values.

## Panels and labels

**Section 1 — "Proactive 'Safe-by-Design' Strategy":** an "Input:" box with two groups — "Functional Targets" ("Catalytic efficiency", "Stability") and "Safety Constraints" ("ADMET properties", "Zero allergenicity"). These feed "Multi-objective Optimization" (cyclic arrows), then a "Generative Model" (a small feedforward network). A "Control Mechanism" box offers two checkboxes: "Classifier-Free Guidance" and "Multi-objective Scoring Function". The output is a "High-safety Candidate Library" (a grid of protein cartoons).

**Section 2 — "In Silico Screening and Host Verification":** three sub-panels.
- "Allergenicity assessment": three staggered copies of one example sequence with a boxed window shifted along it, labelled "Sliding Window Approach"; "Databases: AllergenOnline"; "Prediction: AlgPred 2.0, SDAP" (sequence not transcribed, see gaps).
- "Toxicity Assessment" (on the funnel): a database icon, "Toxicity Exclusion", "Tools: ToxProt, BLASTp".
- "Production Strain Safety": "Whole Genome Sequencing", with prohibition symbols against "Antimicrobial Resistance genes" and "Toxic gene clusters"; examples given as "(e.g., *Bacillus subtilis*, *Pichia pastoris*)".

**Section 3 — "Empirical Validation and Modernized Regulation":** two sub-panels.
- "Food Matrix Effects": cooking icons (pot, steam, utensils) with arrows from a folded protein cartoon to a partially unfolded one.
- "Tiered Assessment": a four-level pyramid, top to bottom — "Risk Characterization", "Exposure Assessment", "Hazard Characterization", "Hazard Identification"; an FDA-style document stamp icon.

## Observations

- The figure's stage numbering ("Section 1/2/3") is the framework's own, not the article's section numbers; the text refers to it that way in §5 (p. 12–13) (ingest observation).
- The pyramid is drawn with risk characterization at the apex; the text describes the same four steps in the reverse order, starting from hazard identification (§5.4, p. 14) (ingest observation).
