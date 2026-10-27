---
title: "Wickerhamomyces anomalus"
type: entity
category: organism-strain
aliases: ["W. anomalus"]
sources: [li-2026-baijiu-yeasts]
engineering_approach: [Natural isolate]
created: 2026-10-25
updated: 2026-10-26
---

# Wickerhamomyces anomalus

**Definition:** A yeast that, in [[li-2026-baijiu-yeasts]], is the species of all seven isolates the paper
reports as high ester producers from Fengxiang Taibai [[baijiu]] fermentation; earlier work it cites found that
it can "boost ethyl ester synthesis (e.g., ethyl lactate, ethyl hexanoate, ethyl acetate)" in baijiu,
alone or in co-fermentation with *Saccharomyces cerevisiae* (§1, p. 2).

## Profile

| Field | Value |
|---|---|
| Species | *Wickerhamomyces anomalus*; seven isolates assigned by D1/D2 LSU rRNA sequencing, 99.14%–99.82% identity to reference strains ([[li-2026-baijiu-yeasts]] §3.3, p. 6) |
| Food role | ester-producing (aroma) yeast of baijiu fermentation; candidate starter for flavour modulation and process control ([[li-2026-baijiu-yeasts]] §1, p. 2; §3.10, p. 15) |
| Parent strain | n/a (wild isolates from Daqu of Fengxiang Taibai baijiu fermentation, Days 6–18) ([[li-2026-baijiu-yeasts]] §3.2, p. 5) |
| Genetic modifications | none (natural isolates) ([[li-2026-baijiu-yeasts]] §2.2, p. 2) |
| Products | esters, chiefly [[ethyl-acetate]], plus ethyl lactate, higher and aromatic alcohols, acetoin and acids; total esters ≥ 1.16 g/L in flask screening; per-strain values in Variants and Quantitative Data ([[li-2026-baijiu-yeasts]] §3.2, p. 5; §3.7, p. 13) |
| Approach combination | isolation on selective WLN agar, flask ester screen, sequencing, then volatile profiling under ethanol, acetic acid and inoculum-volume stress and an XGBoost model to rank strains ([[li-2026-baijiu-yeasts]] §2, pp. 2–5) |
| Source wording | "seven Wickerhamomyces anomalus strains exhibited high ester-producing capacity (> 1.15 g/L)" ([[li-2026-baijiu-yeasts]] Abstract, p. 1) |
| Classification rationale | unambiguous: all strains are wild isolates, characterised but not engineered (`Natural isolate`) |

## Key Details

### In [[li-2026-baijiu-yeasts]]

- **Origin and selection.** Of 156 yeast isolates from nine sampling days, the seven with ester
  production ≥ 1.16 g/L were F15D-20, F18D-18, F6D-1, F15D-28, F9D-19, F12D-39 and F12D-38, most from
  the peak-diversity phase (Days 9–15) (§3.2, p. 5; Fig. 1D, p. 6). Strain names encode the sampling day
  (e.g. F12D = Day 12) (ingest inference from the sampling scheme, §2.1, p. 2).
- **Stress tolerance.** F12D-38 is the strain the paper presents as most robust: high total volatiles
  across acetic acid levels and "The most ethanol-tolerant strain", with the smallest loss at 10%
  ethanol. The paper reports F6D-1 and F18D-18 as most sensitive to 10% ethanol, and F6D-1 to 0.25%
  acetic acid (§3.4, p. 7; §3.5, pp. 8–9).
- **Strain-specific aroma.** By hierarchical clustering: F12D-39 favours ethyl lactate and phenethyl
  alcohol; F6D-1 resembles the traditional process; F18D-18 and F12D-38 favour [[ethyl-acetate]]; F9D-19,
  F15D-28 and F15D-20 favour acetoin and acids. The authors call the pathway reasons (lactic acid
  esterification, pyruvate bypass, acetyl-CoA supply) a hypothesis (§3.7, pp. 13–14).

> [!uncertain] The strain PCA does not show the groupings the text reads from it
> The text attributes these strain groupings to the PCA as well as the clustering (§3.7, p. 13), but in
> the PCA plot all eight groups are separate and TT and F6D-1 lie at opposite ends of PC1; the groupings
> match the hierarchical clustering only (Fig. 5D-1 and D-3, p. 11; ingest observation;
> [[extracted/li-2026-baijiu-yeasts/gaps.md|gaps]] item 9).

- **Model-guided use.** XGBoost ([[gradient-boosting]]) ranked F12D-38, F15D-28, F15D-20, F18D-18 and
  F9D-19 as the top candidates; all five beat the traditional process in a laboratory fermentation, F12D-38
  by 15.0% in total volatiles (§3.9, p. 14; §3.10, p. 15). Suggested uses: F12D-38 for overall aroma
  intensity and stability, F15D-20 or F18D-18 for complexity, F15D-28 for fruity character (§3.10,
  p. 15).

> [!contradiction] F12D-38's optimum and inoculum response
> The text puts F12D-38's predicted peak at 6.00% ethanol and 0.09% acetic acid, while Fig. 7A's highest
> cell is 4% ethanol and 0.15% acetic acid ([[li-2026-baijiu-yeasts]] §3.9, p. 14; Fig. 7A, p. 16); and
> its total volatiles are said both to peak at 16% inoculum and to rise linearly to 20% (§3.6, p. 12).
> See [[contradictions#f12d-38-predicted-optimum-text-versus-figure]] and
> [[contradictions#inoculum-volume-peak-stated-two-ways]].

## Variants

| Variant | Mutations or genotype | Parent | Approach | Measured change | Conditions & scale | Source |
|---|---|---|---|---|---|---|
| F12D-38 | wild isolate (Day 12) | n/a | Natural isolate | most stress-tolerant; highest predicted yield; +15.0% total volatiles vs. traditional process in validation | bench simulated SSF | [[li-2026-baijiu-yeasts]] §3.5, p. 8; §3.10, p. 15 |
| F15D-28 | wild isolate (Day 15) | n/a | Natural isolate | high Tol at 4%–6% ethanol; strong ethyl acetate; shortlisted | bench | [[li-2026-baijiu-yeasts]] §3.5, p. 10; §3.10, p. 15 |
| F15D-20 | wild isolate (Day 15) | n/a | Natural isolate | medium- and long-chain esters; highest 2-hexenal, 2-hexenol and 4-terpineol; shortlisted | bench | [[li-2026-baijiu-yeasts]] §3.7, p. 13; §3.10, p. 15 |
| F18D-18 | wild isolate (Day 18) | n/a | Natural isolate | sensitive to 10% ethanol; lowest ethyl lactate; shortlisted | bench | [[li-2026-baijiu-yeasts]] §3.5, p. 9; §3.7, p. 13 |
| F9D-19 | wild isolate (Day 9) | n/a | Natural isolate | highest acetoin; lowest ethyl acetate; shortlisted | bench | [[li-2026-baijiu-yeasts]] §3.7, p. 13; §3.10, p. 15 |
| F12D-39 | wild isolate (Day 12) | n/a | Natural isolate | highest ethyl lactate and phenethyl alcohol; distinct profile; not shortlisted | bench | [[li-2026-baijiu-yeasts]] §3.7, p. 13 |
| F6D-1 | wild isolate (Day 6) | n/a | Natural isolate | closest to the traditional profile; most sensitive to high stress | bench | [[li-2026-baijiu-yeasts]] §3.4, p. 7; §3.7, p. 13 |

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Total ester production, seven selected strains | ≥ 1.16 | g/L (ethyl acetate equivalents) | the seven strains | flask | ester-production medium, 27°C, 3 days | [[li-2026-baijiu-yeasts]] §3.2, p. 5 |
| Identity to *W. anomalus* references | 99.14–99.82 | % | the seven strains | in silico | BLASTn, D1/D2 LSU rRNA, 578–602 bp | [[li-2026-baijiu-yeasts]] §3.3, p. 6 |
| Total volatiles at 4% ethanol | 1972349.80 | µg/L | F12D-38 | bench | simulated SSF; acetic acid 0.125%; inoculum 15% | [[li-2026-baijiu-yeasts]] §3.5, p. 10 |
| Total volatiles at 10% ethanol | 1506386.96; 1161560.41; 1152767.10 | µg/L | F12D-38; F6D-1; F18D-18 | bench | as above | [[li-2026-baijiu-yeasts]] §3.5, pp. 8–9 |
| Total volatiles at 0.10% acetic acid | 1998434.07 | µg/L | F12D-38 | bench | ethanol 5%; inoculum 15% | [[li-2026-baijiu-yeasts]] §3.4, p. 7 |
| Total volatiles at 16% inoculum | 2103671.66 | µg/L | F12D-38 | bench | no added ethanol or acid (also given as its 20% value) | [[li-2026-baijiu-yeasts]] §3.6, p. 12 |
| Ethyl acetate | 750177.67; 594804.00; 244873.00 | µg/L | F12D-38; F6D-1; F9D-19 | bench | strain comparison | [[li-2026-baijiu-yeasts]] §3.7, p. 13 |
| Ethyl lactate | 4579.79; 375.08 | µg/L | F12D-39; F18D-18 | bench | strain comparison | [[li-2026-baijiu-yeasts]] §3.7, p. 13 |
| Acetoin | 427472.73; 27408.07 | µg/L | F9D-19; F12D-38 | bench | strain comparison | [[li-2026-baijiu-yeasts]] §3.7, p. 13 |
| Increase in total volatiles over the traditional process | 15.0 | % | F12D-38 | bench | validation under optimized inoculation | [[li-2026-baijiu-yeasts]] §3.10, p. 15 |
| Share of volatile variance explained by strain identity | 48.6 | % | the seven strains | in silico | PERMANOVA R² 0.49 | [[li-2026-baijiu-yeasts]] §3.7, p. 13 |

## Agreements & Contradictions

Register entries that involve this page:
- [[contradictions#f12d-38-predicted-optimum-text-versus-figure]]: contradiction (within one source); status open
- [[contradictions#inoculum-volume-peak-stated-two-ways]]: contradiction (within one source); status open

## Relationships

- **produces** [[ethyl-acetate]]
- **used-in-process** [[solid-state-fermentation]] of [[baijiu]]
- **part-of** the microbiota of [[daqu]] (isolation source)
- **contrasts-with** [[saccharomyces-cerevisiae]] (the co-fermentation partner in the cited earlier work, §1, p. 2)

## Sources

- [[li-2026-baijiu-yeasts]] (`07 Fengxiang Taibai Baijiu Fermentation.pdf`): Abstract, p. 1; §1, p. 2;
  §2.1–2.2, p. 2; §3.2–3.10, pp. 5–15; Fig. 1D, p. 6; Fig. 5, p. 11; Fig. 7A, p. 16
