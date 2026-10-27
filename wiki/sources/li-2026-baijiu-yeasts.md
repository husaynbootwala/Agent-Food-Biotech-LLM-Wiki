---
title: "Screening and Identification of Ester-Producing Strains From Fengxiang Taibai Baijiu Fermentation: Machine Learning-Assisted Evaluation Under Ethanol-Acetic Acid Co-Stress"
type: source
source_type: paper
aliases: ["Li et al. 2026", "Fengxiang Taibai baijiu ester-producing yeasts"]
sources: [li-2026-baijiu-yeasts]
raw_file: "07 Fengxiang Taibai Baijiu Fermentation.pdf"
authors: [Xian Li, Junhe Wang, Qiliang Pan, Tian Gao, Min Shen, Jiao Jiang, Yi Qin, Yanlin Liu, Dongqing Ye, Yuyang Song]
year: 2026
venue: "Journal of Food Science 91:e71100"
doi: "10.1111/1750-3841.71100"
article_type: "Original Article (Integrated Food Science)"
created: 2026-10-25
updated: 2026-10-26
---

# Screening and Identification of Ester-Producing Strains From Fengxiang Taibai Baijiu Fermentation: Machine Learning-Assisted Evaluation Under Ethanol-Acetic Acid Co-Stress

**One-line summary:** 156 yeasts isolated across a 30-day [[baijiu]] fermentation were screened for ester
production; seven high producers, all [[wickerhamomyces-anomalus]], were profiled under ethanol, acetic
acid and inoculum-volume stress in a laboratory [[solid-state-fermentation]], and an XGBoost
([[gradient-boosting]]) model (R² 0.89) was used to rank strains and pick an inoculum range of 14%–16%,
with strain F12D-38 giving about 15.0% more total volatiles than the traditional process (Abstract, p. 1).

**Extraction:** [[extracted/li-2026-baijiu-yeasts/fulltext.md|full text]] ·
[[extracted/li-2026-baijiu-yeasts/audit.md|audit]] ·
[[extracted/li-2026-baijiu-yeasts/gaps.md|gaps]]

## Overview

Fengxiang Taibai baijiu (FTB) is a Chinese distilled spirit made by natural solid-state fermentation of
grains with a [[daqu]] starter; its aroma is described as "dominated by ethyl acetate and hexyl acetate"
and shaped by ester-producing microorganisms (§1, pp. 1–2). The paper isolates yeasts from nine sampling
days of an industrial 30-day pit fermentation, screens them for total esters, identifies seven by
D1/D2 LSU rRNA sequencing, measures their volatile profiles by HS-SPME-[[gc-ms]] under single-factor
stress designs, and trains nine regression algorithms on 315 fermentation samples to predict total
volatiles (§2, pp. 2–5). It calls itself "an exploratory application of XGBoost-based predictive modeling"
for this purpose (§1, p. 2).

The whole 18-page article was read, text and all seven figures. The supplement (Figures S1–S2, Tables
S1–S9) is not in `raw/`, and the data are available only on request, so per-condition volatile tables and
the validation data are not in the wiki ([[extracted/li-2026-baijiu-yeasts/gaps.md|gaps]] items 1–3).

## Key Contributions

- A stage-resolved isolation of 156 yeasts from FTB fermentation, with the 30 days divided into early
  adaptation (Days 1–6), peak diversity (Days 9–15) and stability selection (Days 18–30)
  (§3.1, p. 5; Fig. 1A, p. 6).
- Seven high ester-producing isolates (F15D-20, F18D-18, F6D-1, F15D-28, F9D-19, F12D-39, F12D-38),
  all identified as [[wickerhamomyces-anomalus]] (§3.2, p. 5; §3.3, p. 6).
- Volatile profiles of the seven strains under five acetic acid, five ethanol and five inoculum-volume
  levels, each compared with the traditional process (TT) by [[principal-component-analysis]], OPLS-DA
  ([[partial-least-squares]]), [[hierarchical-cluster-analysis]] and PERMANOVA (§§3.4–3.8, pp. 6–14).
- A comparison of nine regressors under strain-grouped 5-fold cross-validation, in which XGBoost
  ([[gradient-boosting]]) was selected over [[random-forest]] and Extra Trees (§3.9, p. 14; Fig. 6C,
  p. 15).
- A model-guided strain shortlist (F12D-38, F15D-28, F15D-20, F18D-18, F9D-19) and a laboratory
  validation in which all five exceeded the traditional process (§3.9, p. 14; §3.10, p. 15).

## Experimental System

- **Organisms and strains:** [[wickerhamomyces-anomalus]] — the seven ester-producing isolates, studied
  as aroma-producing starter candidates (§3.3, p. 6). Other organisms (*Saccharomycopsis fibuligera*,
  *Saccharomyces cerevisiae*, *Bacillus* strains) appear only in the cited literature (§1, p. 2).
- **Enzymes and proteins:** none studied; lipase/esterase and acyl-transfer routes to esters are named
  as background (§1, p. 2).
- **Computational models:** [[gradient-boosting]] (XGBoost, the selected predictor; also CatBoost, GBRT
  and AdaBoost among the compared regressors); [[random-forest]] and Extra Trees (runners-up); KNN, Ridge
  and ElasticNet (§2.9, p. 4). For profiling: [[principal-component-analysis]], OPLS-DA
  ([[partial-least-squares]]), [[hierarchical-cluster-analysis]] (§2.10, p. 5).
- **Substrates and products:** sorghum (raw material), rice husks (auxiliary material) and
  Fengxiang-style starter culture powder ([[daqu]]) (§2.6, pp. 3–4); products measured are total esters
  (as [[ethyl-acetate]] equivalents) and 71 named volatile compounds plus their total ("Tol")
  (§2.4, p. 3; Fig. 3, p. 9).

## Conditions & Scale

- **Sampling:** `industrial` — FTB production workshop of Taibai Liquor Industry Co. Ltd., Baoji,
  Shaanxi; traditional solid-state fermentation in earthenware pits for 30 days; samples on Days 1, 3, 6,
  9, 12, 15, 18, 24 and 30, from four depths (0.5–2 m) × five points per depth, pooled per day and stored
  at −80°C (§2.1, p. 2).
- **Isolation:** `in vitro` — Daqu powder (5.0 g) dispersed in 45 mL YPD with glass beads, 28°C,
  180 rpm, 24 h; serial dilution to 10⁻⁶; Wallerstein Laboratory Nutrient (WLN) agar, pH 4.5, 28°C, 48 h;
  three rounds of streak purification (§2.2, pp. 2–3).
- **Ester screening:** `flask` — activation in YPD at 30°C for 24 h; 5 mL into 50 mL ester-production
  medium (8% glucose, 1% yeast extract, 2% peptone); 27°C, 3 days; total esters by saponification
  back-titration (GB/T 10345-2022), expressed as ethyl acetate equivalents (g/L) (§2.4, p. 3).
- **Simulated fermentation:** `bench` — sorghum soaked, held overnight at 60°C, steamed at 115°C for
  20 min and soaked three times; sorghum : sterilized rice husks : starter powder = 20:3:4 in sterile
  20 kg ceramic jars; 500 g of fermented grains distilled to about 200 mL for analysis (§2.6, pp. 3–4).
  Fermentation time and temperature in the jars are not stated.
- **Stress design (single-factor):** ethanol 2%–10% (v/v) with acetic acid 0.125% and inoculum 15%;
  acetic acid 0.05%–0.25% with ethanol 5% and inoculum 15%; inoculum 12%–20% (as the volume fraction of
  starter powder) with no added ethanol or acid; yeast grown in YPD to OD600 0.8 before ethanol or acetic
  acid was added (§2.7, p. 4).
- **Volatiles:** HS-SPME (50/30 µm DVB/CAR/PDMS, 40°C, 30 min) then GC-MS (Agilent 7890B/5975B,
  HP-INNOWAX 60 m column, 50°C to 220°C at 3°C/min), identification by retention index on three columns
  and library matching, quantification against internal standards; triplicates (§2.8, p. 4).
- **Modelling:** `in silico` — 315 samples (7 strains × 15 conditions × 3 replicates); response
  Total_Volatiles; features with polynomial, ratio, log and interaction terms, one-hot strain identity,
  Z-score scaling; grouped 5-fold cross-validation with folds defined by strain; grid search; permutation
  test (n = 200); Python 3.10 (§2.9, p. 4; §2.10, p. 5).

## Methods

1. **Isolate and screen.** WLN selective plating of each sampling day, morphological picking, then a
   flask screen of all 156 isolates for total esters (§2.2–2.4, pp. 2–3; §3.1–3.2, p. 5).
2. **Identify.** PCR of the D1/D2 domain of the LSU rRNA gene with primers NL1/NL4, bidirectional
   sequencing and BLASTn against GenBank (§2.5, p. 3).
3. **Profile under stress.** Each strain in the bench [[solid-state-fermentation]] under the single-factor
   design; volatiles by HS-SPME-GC-MS; per factor, PCA (UV scaling), OPLS-DA with VIP > 1 (Pareto
   scaling), HCA of the VIP compounds, and PERMANOVA (§2.7–2.10, pp. 4–5; §3.4, p. 7).
4. **Model.** Nine regressors compared on total volatiles; the paper keeps the one with the highest mean R²
   across folds, checked by permutation test, then used to predict each strain over an ethanol × acetic acid grid and to rank
   strains by predicted tolerance (§2.9, p. 4; §3.9, p. 14).
5. **Validate.** The five top-ranked strains fermented "under optimized inoculation conditions" and
   compared with TT (§3.10, p. 15).

## Results

- **Succession.** Isolate numbers rose from 25 (Days 1–6) to 92 (Days 9–15, 59.0% of the total, with
  39 on Day 12 alone) and fell to 39 (Days 18–30); mean ester production followed the same rise and fall
  (0.76, 0.81, 0.73 g/L), which the authors attribute to rising ethanol and nutrient depletion late in
  fermentation (§3.1–3.2, p. 5; Fig. 1, p. 6).
- **Identity.** The seven best producers matched *W. anomalus* reference strains at 99.14%–99.82%
  identity over 578–602 bp (§3.3, p. 6).
- **Acetic acid.** "Moderate levels (around 0.10%) enhance metabolic activity and ester synthesis, whereas
  higher concentrations (≥ 0.20%) suppress ester production and promote the accumulation of higher
  alcohols" (§3.4, p. 8). F12D-38 kept high total volatiles across acetic acid levels; F6D-1 was most
  sensitive (§3.4, p. 7).
- **Ethanol.** 6%–8% ethanol raised [[ethyl-acetate]], phenethyl alcohol and acetoin; 10% suppressed
  aroma production; F12D-38 was "The most ethanol-tolerant strain", F6D-1 and F18D-18 the most sensitive
  (§3.5, pp. 8–10).
- **Inoculum volume.** 14%–16% favoured ester and aromatic-alcohol accumulation for most strains; 12% was
  limited by biomass and 18%–20% by competition or inhibition (§3.6, pp. 12–13). How F12D-38's maximum
  relates to inoculum is stated two ways (see the callout below).
- **Strains.** HCA grouped the strains into F12D-39 alone; TT with F6D-1; F18D-18 with F12D-38; and
  F9D-19 with F15D-28 and F15D-20 — read by the authors as F12D-39 favouring ethyl lactate and phenethyl
  alcohol, F6D-1 resembling the traditional profile, F18D-18/F12D-38 favouring ethyl acetate, and the
  third group acetoin and acids (§3.7, pp. 13–14; Fig. 5D-3, p. 11). Strain identity explained "less than
  half (48.6%)" of the volatile variance (§3.7, p. 13).
- **Factor ranking.** PERMANOVA R² was 0.57 for acetic acid, 0.55 for inoculum volume and 0.40 for
  ethanol; acetic acid is called "the primary factor influencing aroma composition" (§3.8, p. 14;
  Fig. 5F, p. 11). Eight VIP compounds were shared by all four factors (Fig. 5E, p. 11).
- **Model.** XGBoost, [[random-forest]] and Extra Trees led, with mean R² 0.89, 0.88 and 0.87; XGBoost was
  chosen for its residuals "centered near zero and no systematic bias" (§3.9, p. 14). Predicted yields
  rose then fell with stress for every strain; the paper reports F12D-38 with the highest predicted yield (§3.9, p. 14).
- **Validation.** All five shortlisted strains gave higher total volatiles than TT; F12D-38 gave a 15.0%
  increase. The authors caution that "these results are based on laboratory-scale validation" and that
  pilot-scale studies are needed (§3.10, p. 15).

> [!contradiction] Where F12D-38's predicted optimum lies
> The text says F12D-38's peak predicted yield "occurred under moderate conditions (6.00% ethanol and
> 0.09% acetic acid)" (§3.9, p. 14). In Fig. 7A the highest predicted cell, read off the heat map (image; ingest observation), is at 4% ethanol and 0.15%
> acetic acid, and 0.09% is not a level of the plotted grid (Fig. 7A, p. 16; image).
> See [[contradictions#f12d-38-predicted-optimum-text-versus-figure]].

> [!contradiction] F12D-38's inoculum-volume maximum is stated two ways
> §3.6 says F12D-38 reached "a peak at 16% (2103671.66 µg/L)" and, three sentences later, "a continuous
> linear increase (from 1593929.11 µg/L to 2103671.66 µg/L)" as inoculum rose from 12% to 20%; F15D-28 is
> likewise given a peak "at 14%" and then "peak levels at 20% IV" with the same upper value
> (§3.6, p. 12). See [[contradictions#inoculum-volume-peak-stated-two-ways]].

## Quantitative Results

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Yeast isolates obtained | 156 | count | yeasts from FTB fermentation | in vitro | WLN agar, 28°C, 48 h; Days 1–30 | §3.1, p. 5 |
| Isolates, early adaptation phase | 25 | count | yeasts from FTB | in vitro | Days 1–6 | §3.1, p. 5 |
| Isolates, peak diversity phase | 92 (59.0% of total) | count | yeasts from FTB | in vitro | Days 9–15 | §3.1, p. 5 |
| Isolates on Day 12 | 39 | count | yeasts from FTB | in vitro | Day 12 | §3.1, p. 5 |
| Isolates, stability selection phase | 39 | count | yeasts from FTB | in vitro | Days 18–30 | §3.1, p. 5 |
| Total ester production across isolates | 0.21 to 1.23 | g/L (ethyl acetate equivalents) | 156 isolates | flask | ester-production medium (8% glucose), 27°C, 3 days | §3.2, p. 5; §2.4, p. 3 |
| Mean ester production by phase | 0.76; 0.81; 0.73 | g/L | isolates of Days 1–6; 9–15; 18–30 | flask | as above | §3.2, p. 5 |
| Ester production of the seven selected strains | ≥ 1.16 (abstract: > 1.15) | g/L | [[wickerhamomyces-anomalus]] (seven strains) | flask | as above | §3.2, p. 5; Abstract, p. 1 |
| D1/D2 sequence length | 578 to 602 | bp | the seven strains | in vitro | LSU rRNA D1/D2, NL1/NL4 primers | §3.3, p. 6 |
| Identity to *W. anomalus* references | 99.14–99.82 | % | the seven strains | in silico | BLASTn vs. GenBank | §3.3, p. 6 |
| Ethyl acetate, 0.10% acetic acid | 546192.67 | µg/L | strain average (seven strains) | bench | simulated SSF; inoculum 15%; ethanol not stated for this series | §3.4, p. 8 |
| Ethyl acetate, TT (acetic-acid comparison) | 446760.33 | µg/L | traditional process | bench | control | §3.4, p. 8 |
| Ethyl acetate, 0.15%–0.25% acetic acid | 449861.33–498438.67 | µg/L | strain average | bench | inoculum 15% | §3.4, p. 8 |
| Ethyl lactate, TT vs. 0.20% acetic acid | 1765.24; 1186.94 | µg/L | strain average | bench | highest / lowest | §3.4, p. 8 |
| 3-(Methylthio)-1-propanol, 0.10% acetic acid vs. TT | 4132.92; 703.45 | µg/L | strain average | bench | inoculum 15% | §3.4, p. 8 |
| 4-Terpineol, 0.20% acetic acid vs. TT | 6804.46 (+80.0%); 3785.61 | µg/L | strain average | bench | inoculum 15% | §3.4, p. 8 |
| Total volatiles (Tol), F12D-38 | 1630955.90; 1998434.07; 1810381.60 | µg/L | W. anomalus F12D-38 | bench | acetic acid 0.05%; 0.10%; 0.15% | §3.4, p. 7 |
| Tol, F6D-1 at 0.25% acetic acid | 1245313.36 | µg/L | W. anomalus F6D-1 | bench | lowest of the strains | §3.4, p. 7 |
| Ethyl acetate, 6% ethanol vs. TT | 566465.33; 446893.73 | µg/L | strain average | bench | acetic acid 0.125%, inoculum 15% | §3.5, p. 8 |
| Ethyl acetate, 8% ethanol | 436361.67 | µg/L | strain average | bench | as above | §3.5, p. 8 |
| Phenethyl alcohol, 6% ethanol vs. TT | 170852.33 (1.80-fold); 94895.47 | µg/L | strain average | bench | as above | §3.5, p. 8 |
| 3-(Methylthio)-1-propanol, 8% ethanol | 5641.13 | µg/L | strain average | bench | as above | §3.5, p. 8 |
| Acetoin, 8% ethanol vs. TT | 130249.33 (+28.96%); 101002.43 | µg/L | strain average | bench | as above | §3.5, p. 8 |
| Tol, F12D-38 at 2%; 4%; 10% ethanol | 1583215.14; 1972349.80; 1506386.96 | µg/L | W. anomalus F12D-38 | bench | acetic acid 0.125%, inoculum 15% | §3.5, pp. 8, 10 |
| Tol, F6D-1 at 4%; 10% ethanol | 1408886.90; 1161560.41 | µg/L | W. anomalus F6D-1 | bench | as above | §3.5, pp. 9–10 |
| Tol increase of F12D-38 over F6D-1 at 4% ethanol | 40.00 | % | F12D-38 vs. F6D-1 | bench | as above | §3.5, p. 10 |
| Tol, F15D-28 at 4%; 6% ethanol | 1811838.34; 1795776.73 | µg/L | W. anomalus F15D-28 | bench | as above | §3.5, pp. 8, 10 |
| Tol, F18D-18 at 10% ethanol | 1152767.10 | µg/L | W. anomalus F18D-18 | bench | as above | §3.5, p. 9 |
| Ethyl acetate; phenethyl alcohol, F12D-38 at 6% ethanol | 567248.00; 176309.00 | µg/L | W. anomalus F12D-38 | bench | as above | §3.5, p. 10 |
| 3-(Methylthio)-1-propanol; acetoin, F15D-28 at 8% ethanol | 5673.46; 135618.00 | µg/L | W. anomalus F15D-28 | bench | as above | §3.5, p. 10 |
| Ethyl acetate VIP (inoculum-volume OPLS-DA) | 4.28 | dimensionless | strain average | in silico | VIP from OPLS-DA | §3.6, p. 12 |
| Ethyl acetate at 14%; 16% inoculum | 538068.05–582710.06; 565163.03–574872.11 | µg/L | strain average | bench | no added ethanol or acid | §3.6, p. 12 |
| Ethyl acetate at 12%, 18%, 20% inoculum; TT | 461135.32–489818.69; 421449.25–477400.09 | µg/L | strain average; traditional process | bench | as above | §3.6, p. 12 |
| Acetoin, TT vs. 14%–20% inoculum | 205416.04–224888.03; 103284.12–120237.09 | µg/L | traditional process; strain average | bench | as above | §3.6, p. 12 |
| Tol, F12D-38 at 16% inoculum (also given as its 20% value; see callout) | 2103671.66 | µg/L | W. anomalus F12D-38 | bench | as above | §3.6, p. 12 |
| Tol, F12D-38 at 12% inoculum | 1593929.11 | µg/L | W. anomalus F12D-38 | bench | as above | §3.6, p. 12 |
| Tol, F15D-28 peak | 2034491.04 | µg/L | W. anomalus F15D-28 | bench | at 14% or 20% inoculum (stated both ways) | §3.6, p. 12 |
| Ethyl acetate by strain: F12D-38; F6D-1; F9D-19 | 750177.67; 594804.00; 244873.00 | µg/L | W. anomalus strains | bench | strain comparison (conditions pooled, not stated) | §3.7, p. 13 |
| Ethyl lactate: F12D-39; F18D-18 | 4579.79 (12.2×); 375.08 | µg/L | W. anomalus strains | bench | as above | §3.7, p. 13 |
| Phenethyl alcohol: F12D-39; F6D-1 | 444181.67; 74069.43 | µg/L | W. anomalus strains | bench | as above | §3.7, p. 13 |
| Acetoin: F9D-19; F12D-38 | 427472.73 (15.6×); 27408.07 | µg/L | W. anomalus strains | bench | as above | §3.7, p. 13 |
| PCA variance explained, PC1 + PC2 | 64.09; 63.16; 66.01; 67.57 | % | strain averages | in silico | acetic acid; ethanol; inoculum; strain datasets | §3.4–3.7, pp. 7–13 |
| OPLS-DA Q² | 0.5151; 0.5448; 0.5069; 0.42 | dimensionless | — | in silico | acetic acid; ethanol; inoculum; strain models; 3 PLS components; permutation p = 0.0050 | §3.4–3.7, pp. 8–13 |
| PERMANOVA R² | 0.57; 0.55; 0.40; 0.49 | dimensionless | — | in silico | acetic acid; inoculum volume; ethanol; strain | §3.7–3.8, pp. 13–14 |
| Modelling dataset | 315 | samples | seven strains | in silico | 15 conditions × 3 replicates | §2.9, p. 4 |
| R², XGBoost; RF; Extra Trees | 0.89 (± 0.03); 0.88 (± 0.04); 0.87 (± 0.04) [Fig. 6C: 0.86] | dimensionless | seven strains | in silico | grouped 5-fold CV by strain; target Tol | §3.9, p. 14; Fig. 6C, p. 15 |
| MAE, XGBoost; RF; Extra Trees | 66613 (± 4521); 64661 (± 4892); 70247 (± 5123) | not stated (presumably µg/L, the unit the source uses for total volatiles, Tol; ingest inference) | seven strains | in silico | as above | §3.9, p. 14 |
| R² / MAE, CatBoost; GBRT; AdaBoost; KNN; Ridge; ElasticNet | 0.85/70624; 0.84/71472; 0.71/101043; 0.51/126012; 0.35/154068; 0.32/161844 | dimensionless / not stated | seven strains | in silico | as above | Fig. 6C, p. 15; image |
| XGBoost hyperparameters | learning_rate 0.10; max_depth 6; n_estimators 100; subsample 0.80 | n/a | — | in silico | grid search | §3.9, p. 14 |
| Predicted yield, F12D-38 | 1.52 × 10⁶; 1.48 × 10⁶; 1.48 × 10⁶ | not stated | W. anomalus F12D-38 | in silico | 10% ethanol; 0.25% acetic acid; both | §3.9, p. 14 |
| Optimal inoculation range | 14%–16% | % (v/v) | the seven strains | bench | model-guided | Abstract, p. 1; §3.6, p. 13 |
| Increase in Tol over TT, validation | 15.0 | % | W. anomalus F12D-38 | bench | five strains tested "under optimized inoculation conditions" | §3.10, p. 15 |
| Tol, F12D-38, validation (as given in the conclusion) | 2103671.66 | µg/L | W. anomalus F12D-38 | bench | see gaps item 6 | §4, p. 16 |

Concentrations labelled "strain average" are from analyses the figure captions describe as comparing "the
average volatile compound production of different yeast strains" (Fig. 5 caption, p. 13); the text does
not say so for each number (ingest inference). Ranges are the triplicate ranges as printed.

## Figures & Tables

- **Fig. 1** (p. 6): isolates per sampling day, mean ester production, strains above 0.8 g/L, and the
  seven top producers. Read via: visual, text-layer. → [[extracted/li-2026-baijiu-yeasts/figures/fig-1.md|description]]
- **Fig. 2** (p. 7): radial charts of inoculum volume × strain, and per-strain total-volatile curves under
  acetic acid and ethanol. Read via: visual, text-layer. → [[extracted/li-2026-baijiu-yeasts/figures/fig-2.md|description]]
- **Fig. 3** (p. 9): circular heatmap of 71 volatiles plus Tol, by strain. Read via: visual, text-layer.
  → [[extracted/li-2026-baijiu-yeasts/figures/fig-3.md|description]]
- **Fig. 4** (p. 10): the same heatmap grouped by condition. Read via: visual, text-layer.
  → [[extracted/li-2026-baijiu-yeasts/figures/fig-4.md|description]]
- **Fig. 5** (p. 11; legend p. 13): PCA, VIP pin plots and VIP heatmaps for each factor, a four-set Venn
  diagram, and PERMANOVA R² by factor. Read via: visual, text-layer.
  → [[extracted/li-2026-baijiu-yeasts/figures/fig-5.md|description]]
- **Fig. 6** (p. 15): stress tolerance, model R²/MAE comparison (values printed), predicted-vs-actual and
  residual plots. Read via: visual, text-layer. → [[extracted/li-2026-baijiu-yeasts/figures/fig-6.md|description]]
- **Fig. 7** (p. 16): predicted response surfaces for each strain over ethanol × acetic acid, and a
  tolerance summary. Read via: visual, text-layer. → [[extracted/li-2026-baijiu-yeasts/figures/fig-7.md|description]]
- No tables or equations; Tables S1–S9 are in the supplement, not in `raw/`.

![[extracted/li-2026-baijiu-yeasts/figures/fig-6.png]]

## Limitations & Open Questions

- **Stated by the authors:** strain identity explains under half the volatile variance, so strain
  differences "should be interpreted with appropriate caution regarding effect size" (§3.7, p. 13); the
  pathway explanations are a "hypothesis … based on product profile differences" needing molecular
  validation (§3.8, p. 14); the validation is laboratory-scale and pilot studies are required (§3.10,
  p. 15).
- **Small modelling set** (ingest observation): seven strains, each a fold of the grouped
  cross-validation, and a single-factor design in which ethanol and acetic acid were never varied
  together; the combined-stress predictions (10% ethanol + 0.25% acetic acid) and the response surfaces
  of Fig. 7 therefore extrapolate beyond the measured conditions (§2.7, p. 4; §3.9, p. 14; Fig. 7, p. 16).
- **How the yeasts entered the jars is not described** (ingest observation): inoculum volume is defined as
  the volume fraction of starter powder, and the stress step is described in YPD liquid culture; how each
  isolate was added to the solid-state system is not stated (§2.6–2.7, pp. 3–4; gaps item 19).
- **Within-source inconsistencies** (ingest observation), all in [[extracted/li-2026-baijiu-yeasts/gaps.md|gaps]]:
  the two register entries above (items 4, 5); the conclusion's "156 strains isolated during the peak
  fermentation period" against 92 in the results (item 7); the strain PCA plot does not show the
  groupings the text reads from it, which match the HCA instead (item 9); Fig. 7H ranks F12D-39 above
  the shortlisted F18D-18 (item 10); Extra Trees R² 0.87 in the text and 0.86 in Fig. 6C (item 11);
  p = 0.003 for all three PERMANOVAs against unequal p-value bars in Fig. 5F (item 12); TT control values
  that differ between sections, acetoin by about a factor of two (item 13); "Tol" never defined
  (item 14); "4-pinene" (item 15); an undefined "ester ratio" (item 16).
- **Not in `raw/`:** the supplement and the data (gaps items 1–3).

- **Further within-source problems** (ingest observation), all in
  [[extracted/li-2026-baijiu-yeasts/gaps.md|gaps]]: the ester threshold for the seven top producers is
  given as "> 1.15 g/L" in the abstract and conclusion but "≥ 1.16 g/L" in §3.2 (item 8); the conclusion
  makes strain claims the results do not show, naming F15D-20 and F12D-39 for medium- and long-chain
  esters where §3.10 names only the first and F12D-39 was not among the validated strains (item 17); the
  ethyl-acetate ranking says "followed by F6D-1" and then cites "higher ethyl acetate levels in F18D-18
  and F12D-38", with no F18D-18 value printed (item 18); several figure captions describe axes the panels
  do not carry, and Fig. 6's caption cites panels D–I for a comparison shown in panel C (item 20); Fig. 5
  carries a stray clipped "10(" in the panel A-1 margin (item 21); and single glyphs in the Fig. 3/4
  labels are at the limit of legibility in the raster, though every row and column is identifiable from
  its position (item 22).

## Entities

- [[wickerhamomyces-anomalus]]: organism-strain, the seven isolates studied (natural isolates)
- [[baijiu]]: food-product, the product whose fermentation is studied (Fengxiang Taibai type)
- [[daqu]]: substrate-ingredient, the starter the yeasts were isolated from and the inoculum
- [[solid-state-fermentation]]: process, the industrial pit fermentation and the bench simulation
- [[ethyl-acetate]]: compound-metabolite, the dominant ester and the unit of total esters
- [[gradient-boosting]]: computational-model, XGBoost, the selected predictor
- [[random-forest]]: computational-model, a runner-up regressor
- [[principal-component-analysis]], [[partial-least-squares]] (OPLS-DA), [[hierarchical-cluster-analysis]]:
  computational-model, the volatile-profile analyses
- [[coefficient-of-determination]]: metric, model selection and PERMANOVA
- [[gc-ms]]: analytical-method, HS-SPME-GC-MS of volatiles
- [[flavor-prediction]]: concept, the paper's application

Mentioned without a page: Extra Trees, CatBoost, GBRT, AdaBoost, K-nearest neighbors, Ridge,
ElasticNet, PERMANOVA, OPLS-DA as a named variant, variable importance in projection (VIP), mean absolute
error, odor activity value, SHAP, HCA-MLP, GMM-Random Forest, Wallerstein Laboratory Nutrient medium, YPD,
D1/D2 LSU rRNA sequencing, BLASTn, SIMCA-P, TBtools, *Saccharomycopsis fibuligera* Y162, *W. anomalus*
YM001, *Bacillus* YR-3/YR-5/YR-12, tetramethylpyrazine (TTMP), ethyl lactate, phenethyl alcohol,
acetoin, isoamyl alcohol, isobutanol, 3-(methylthio)-1-propanol, 4-terpineol, hexyl acetate, sorghum,
rice husk, Taibai Liquor Industry Co. Ltd.

## Relation to Other Sources

- This is the wiki's first source on a traditional spontaneous food fermentation and its first on a
  non-conventional yeast as a flavour culture rather than a production host; earlier sources treat yeasts
  such as [[saccharomyces-cerevisiae]] and [[komagataella-phaffii]] as hosts for
  [[precision-fermentation]] ([[lu-2026-microbial-proteins]], [[guo-2026-milk-proteins]]).
- It is a worked example of the ML-for-flavour uses surveyed by [[xiao-2025-ml-omics]]: that review cites
  XGBoost predicting wine sensory scores with R² above 0.5 across 15 descriptors (§5.3, p. 13), whereas
  this paper predicts a total volatile concentration with R² 0.89. Different targets (sensory scores vs.
  a chemical sum), products (wine vs. baijiu) and validation (not stated vs. strain-grouped 5-fold
  cross-validation), so not comparable (§7.7).
- Both papers pair [[gc-ms]] volatile data with PCA, PLS-type discriminant analysis and clustering, the
  "foundational tools" [[xiao-2025-ml-omics]] says "often remain descriptive" (§2.1, p. 3); here they
  are followed by a predictive model and a fermentation check.
- **Register entries involving this source:** [[contradictions#f12d-38-predicted-optimum-text-versus-figure]],
  [[contradictions#inoculum-volume-peak-stated-two-ways]]
