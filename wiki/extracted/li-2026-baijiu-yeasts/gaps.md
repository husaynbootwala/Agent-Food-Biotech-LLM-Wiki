# Gaps — li-2026-baijiu-yeasts

Discrepancies and losses that extraction did not resolve. Nothing here was filled from memory.

- **(1) Supplementary material is not in `raw/` (pp. 5, 6, 7, 9, 12, 13, 17).** The article cites Figure S1
  (panels A–T, ester production of all 156 isolates), Figure S2 (A–O), Table S1 (sequence lengths and
  GenBank matches of the seven isolates) and Tables S2–S9 (volatile-compound data), all in
  "jfds71100-sup-0001-SuppMat.docx". Only the 18-page article is in `raw/`; none of this is extracted.
- **(2) Underlying data are available only on request (p. 17).** "The data that support the findings of this
  study are available from the corresponding author upon reasonable request." The 315-sample modelling
  dataset, the model code and the per-condition volatile tables are therefore not in the wiki.
- **(3) Validation results (§3.10, pp. 15–16) are reported without data.** The text gives no figure, table
  or value for the five validated strains or the TT control, except F12D-38's "15.0% increase over TT"; the
  conclusion adds "(2103671.66 µg/L)" (p. 16). The TT Tol value behind the 15.0 % is not printed.
- **(4) F12D-38's predicted optimum: text vs. Fig. 7A (p. 14, p. 16).** The text says the peak predicted
  yield of F12D-38 "occurred under moderate conditions (6.00% ethanol and 0.09% acetic acid)". In Fig. 7A
  the highest predicted cell is ethanol 4 % × acetic acid 0.15 %, and 0.09 % is not a level of the plotted
  grid. Unresolved in the source.
- **(5) F12D-38's response to inoculum volume is stated two ways (§3.6, p. 12).** "strain F12D-38 reaching a
  peak at 16% (2103671.66 µg/L)", but also "High-potential strains like F12D-38 showed a continuous linear
  increase (from 1593929.11 µg/L to 2103671.66 µg/L)" as IV rose from 12 % to 20 %. Likewise F15D-28 is said
  to peak "at 14% (2034491.04 µg/L)" and, in the next sentences, F9D-19, F15D-20 and F15D-28 "also reached
  peak levels at 20% IV (1988463.30–2034491.04 µg/L)". Which IV level the maxima belong to cannot be
  decided from the article.
- **(6) The conclusion's validation value repeats the §3.6 peak (p. 16).** The conclusion attributes
  "2103671.66 µg/L" to the validation experiment ("under these conditions, … F12D-38 achieving a 15.0%
  increase (2103671.66 µg/L)"); the same number is F12D-38's Tol at 16 % IV in the inoculum-volume
  experiment (§3.6, p. 12). Whether the validation run and the 16 % IV run are the same data is not stated.
- **(7) The conclusion misstates the isolate count (p. 16).** "Among 156 strains isolated during the peak
  fermentation period (Days 9–15, 59.0% of isolates)" — the results give 156 isolates in total and 92
  (59.0 %) from Days 9–15 (§3.1, p. 5).
- **(8) Threshold for the seven top ester producers (pp. 1, 5, 16).** Abstract and conclusion: "> 1.15 g/L" /
  "exceeding 1.15 g/L"; §3.2: "≥ 1.16 g/L". Compatible, but not identical; Fig. 1D labels no values.
- **(9) Strain PCA (Fig. 5D-1, p. 11) vs. its description (§3.7, p. 13).** The text says that in the PCA
  "F12D-39 separated distinctly", "TT and F6D-1 clustered together", "F18D-18 clustered with F12D-38" and
  "F9D-19 clustered with F15D-28/F15D-20". In D-1 all eight groups are separate; TT and F6D-1 lie at
  opposite ends of PC1, F15D-20 is the most isolated group, and F18D-18 is not next to F12D-38. The
  groupings match the hierarchical clustering of Fig. 5D-3, not the PCA plot.
- **(10) Top candidates vs. Fig. 7H (p. 14, p. 16).** The text names "F12D-38, F15D-28, F15D-20, F18D-18, and
  F9D-19" as top candidates "(Figure 7H)"; Fig. 7H orders the strains F12D-38, F15D-28, F15D-20, F9D-19,
  F12D-39, F18D-18, F6D-1, i.e. F12D-39 above F18D-18. No reason is given for choosing F18D-18.
- **(11) Extra Trees R²: text 0.87 vs. Fig. 6C 0.86 (p. 14, p. 15).** The other printed R² and MAE values
  agree between text and figure.
- **(12) PERMANOVA p-values (pp. 8, 12, 14; Fig. 5F p. 11).** The text gives p = 0.003 for the acetic acid,
  ethanol and inoculum-volume PERMANOVAs; the p-value bars of Fig. 5F are of clearly unequal height. No
  value is printed on the bars, so the figure's values cannot be read.
- **(13) Traditional-process (TT) control values differ between sections.** Ethyl acetate in TT is 446760.33
  µg/L in §3.4 (p. 8) and 446893.73 µg/L in §3.5 (p. 8); acetoin in TT is 101002.43 µg/L in §3.5 but
  205416.04–224888.03 µg/L in §3.6 (p. 12); phenethyl alcohol in TT is 94895.47 µg/L in §3.5 and
  91536.21–101002.05 µg/L in §3.6. The article does not say whether each experiment had its own TT control.
- **(14) "Tol" is never defined.** It is used from §3.4 on for a total volatile concentration (µg/L); §2.9 names
  the model response "total volatile concentration (Total_Volatiles)", and §3.8 says "Using the Tol yield
  as the response variable". Taken as the same quantity (ingest inference).
- **(15) "4-pinene" (§3.8, p. 14).** Named as a terpene affected by inoculum volume; no compound of that name
  appears in any VIP list, heatmap or in Figs. 3–4, where the terpene in the inoculum-volume VIP set is
  4-terpineol.
- **(16) Undefined "ester ratio" (§3.4, p. 8).** "The ester ratio in the 0.15% group was 383.9, closest to that
  of the TT (253.1)" — which esters form the ratio is not stated.
- **(17) Strain-specific claims in the conclusion not shown in the results (p. 16).** "F15D-20 and F12D-39 were
  associated with increased medium- and long-chain esters" (§3.10 names only F15D-20, and F12D-39 was not
  among the five validated strains) and "F6D-1 exhibited relatively high phenethyl acetate levels" (no
  phenethyl acetate value is printed anywhere).
- **(18) Ethyl acetate ranking among strains (§3.7, p. 13).** Highest in F12D-38, "followed by F6D-1", but the
  next sentence says "The higher ethyl acetate levels in F18D-18 and F12D-38". No F18D-18 value is printed.
- **(19) Stress medium (§2.7, p. 4).** The design says yeast was grown in YPD to OD600 0.8, "after which ethanol
  and/or acetic acid were added to the YPD medium", while the stress results (§§3.4–3.6) are reported for
  the solid-state simulated fermentation. How the liquid-culture stress step relates to the solid-state runs
  is not stated.
- **(20) Figure captions vs. panels.** Fig. 1C's y axis is titled "Strain Types" although the caption describes
  a count of strains above 0.8 g/L; Fig. 2B's caption describes "Tol concentrations" but the panel has no
  value axis; Fig. 6's caption names "(G, I)" for three printed residual panels G, H, I and calls MAE "MEA";
  the text cites "Figure 6D–I" for the R²/MAE comparison that is in panel C.
- **(21) Printing artefact in Fig. 5 (p. 11).** A stray, partly clipped "10(" overlaps the top-left margin of
  panel A-1. No content is lost.
- **(22) Fig. 3/4 labels at the limit of legibility.** One letter of "Nonana(l)" and single glyphs of some sample
  labels are blurred in the JPEG raster; all rows and columns are identifiable from their position.
