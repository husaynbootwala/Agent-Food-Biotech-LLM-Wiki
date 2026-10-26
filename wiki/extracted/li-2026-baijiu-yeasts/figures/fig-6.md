# Fig. 6 — li-2026-baijiu-yeasts

**Caption (verbatim):** FIGURE 6. (A) Acetic acid and ethanol stress tolerance of different yeast strains. (B) Dual acetic acid and ethanol stress tolerance and total score of different yeast strains. (C) Model fitting performance and MEA values for different models. (D–F) Scatter plots of real versus predicted values for XGBoost, RF, and Extra Trees models. (G, I) Distribution plots of real values and residuals.

**Page:** 15 (PDF page index) · **Image file:** `fig-6.png`
- read_via: visual, text-layer
- read_via scope: panels read visually; caption from the text layer
- read_via notes: embedded JPEG raster (2050 × 1510 px), extracted losslessly; read at native resolution.

**Panel A — single-stress tolerance**
- Chart type: grouped bar chart. X axis: strains F12D-38, F15D-20, F15D-28, F9D-19, F6D-1, F12D-39, F18D-18, each with an `Ethanol` (orange) and an `Acetic acid` (green) bar. Y axis: ticks 0–1600000, no title or unit.
- Trends: for every strain the ethanol bar is taller than the acetic-acid bar; F12D-38 has the tallest pair.
- Labelled values: none.

**Panel B — radar chart**
- Seven axes (F12D-38, F15D-20, F15D-28, F9D-19, F6D-1, F12D-39, F18D-18); radial ticks 1000000–1600000. Legend: `Dual_Stress_Max` (green), `Overall_Max` (orange).
- Trends: Overall_Max encloses Dual_Stress_Max for every strain; both reach furthest on F12D-38, with F15D-28 and F15D-20 next for Overall_Max.
- Labelled values: none.

**Panel C — model comparison (labelled values)**
- Dual-axis bar chart. X axis `Model`; left axis `R*2` (orange bars, ticks 0.00–0.95), right axis `MAE` (green bars, ticks 0–170000). Printed values:

| Model | R² (as printed "R*2") | MAE |
|---|---|---|
| XGBoost | 0.89 | 66613 |
| RF | 0.88 | 64661 |
| ExtraTrees | 0.86 | 70247 |
| CatBoost | 0.85 | 70624 |
| GBRT | 0.84 | 71472 |
| AdaBoost | 0.71 | 101043 |
| KNN | 0.51 | 126012 |
| Ridge | 0.35 | 154068 |
| ElasticNet | 0.32 | 161844 |

- Cross-check (ingest observation): the text gives Extra Trees an average R² of 0.87 (± 0.04) (§3.9, p. 14); the figure prints 0.86. The XGBoost and RF R² and the three MAE values in the text agree with the figure. The caption calls the error metric "MEA"; the panel and text call it MAE. The text cites "Figure 6D–I" for the model comparison, while the R²/MAE comparison is panel C.

**Panels D–F — predicted vs. actual**
- Scatter plots with marginal rug plots, titled `XGBoost` (D), `RF` (E), `ExtraTrees` (F). X axis `Actual_Total_Volatiles` (ticks 1400000–2000000), y axis `Predicted_Total_Volatiles` (D ticks 1380000–2070000; E 1350000–2100000; F 1400000–2100000). No units printed.
- Trends: all three show points along a rising diagonal; F shows the widest scatter at low actual values.
- Labelled values: none.

**Panels G–I — residuals**
- Scatter plots with rug plots, titled `XGBoost` (G), `RF` (H), `ExtraTrees` (I). X axis `Actual_Total_Volatiles`; y axis `Residual` (G and H ticks −148000 to 148000; I ticks −200000 to 200000).
- Trends: residuals in G and H scatter about zero within roughly the ±148000 tick range; I has a wider axis range and one point at the +200000 tick.
- Note (ingest observation): the caption names only "(G, I)", but three residual panels (G, H, I) are printed.
- Labelled values: none.

**Unreadable content:** none.
