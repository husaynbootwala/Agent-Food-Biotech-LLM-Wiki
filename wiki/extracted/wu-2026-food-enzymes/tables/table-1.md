# Table 1

**Caption (verbatim):** Table 1. Performance of computed enzymes in purified versus complex matrices.

- page: 2
- read_via: text-layer, visual
- tool: cell text from the PDF text layer (PyMuPDF 1.28.2); structure from Docling 2.140.0, corrected against a 200 dpi render
- CSV: `table-1.csv` (5 data rows, 6 columns)
- illegible cells: none

| Target enzyme | Variant | AI and computational tools | Complex food matrix | Performance in purified laboratory conditions | Performance in complex food matrices |
|---|---|---|---|---|---|
| Maltogenic amylase (Ruan et al., 2022) | V296F/K418I | Language model Pro-PRIME | Wheat flour rheological system | Specific activity increased 2.16-fold, optimal temperature shifted from 60 °C to 65 °C, and > 60% residual activity was retained after 30 min at 55–80 °C. | Delayed staling at a lower dose (45 ppm vs. 60 ppm wild-type), effectively reducing crumb hardness and improving elasticity. |
| Protease (Priyadharshini et al., 2025) | M84(Structure-guided multi-point variant) | AlphaFold2 and virtual mutagenesis | High-acid fruit pulp and juice system | The thermal denaturation limit (assessed via thermal shift assay) increased substantially from 85 °C to 92 °C. | Maintained high degradation efficiency during thermal processing despite low pH, high viscosity, and endogenous inhibitors. |
| Mycotoxin-degrading enzyme (Yi et al., 2026) | ZD7 (AI-mined novel enzyme) | Deep multi-task graph neural network (CACLENS) combined with metagenomic mining | Toxin-contaminated cereal matrix | Demonstrated exceptionally high catalytic turnover and specificity for zearalenone and α-ZOL in purified buffer. | Overcame potential masking effects and matrix interference, successfully degrading >80% of ZEN and α-ZOL directly in real wheat flour. |
| Pectin lyase (Li et al., 2024a) | S514D/S538E | AlphaFold2, Rosetta and GROMACS | Orange/apple juice | Optimal pH shifted to 4.0, retaining >90% activity after a 2-h incubation in pH 3.0–5.0 purified buffer. | Increased orange juice transmittance (8.39-fold) and yield (3.73-fold); achieved 99.2% transmittance in apple juice and reduced viscosity |
| Thermophilic xylanase (Hu et al., 2024) | TmxN3 (Ancestral variant) | FastML, Swiss-Model and AutoDock | Wheat dough/bread | Exhibited extreme thermostability with an optimal temperature of 100 °C; half-life at 100 °C was extended from 55 min to 330 min. | Increased bread height (~30%), reduced hardness/gumminess (>50%), and extended shelf life, overcoming thermal inactivation. |

**Notes:**
- No footnotes. Citations in the first column are hyperlinks in the PDF (author–year, resolved in the reference list).
- Docling put the first words of the pectin lyase row's last cell ("Increased orange juice") into the row above; corrected from the render (visual).
