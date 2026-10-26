---
title: "Solid-state fermentation"
type: entity
category: process
aliases: ["SSF", "solid-state simulated fermentation"]
sources: [li-2026-baijiu-yeasts]
approach: [One-factor-at-a-time, ML-guided]
created: 2026-10-25
updated: 2026-10-25
---

# Solid-state fermentation

**Definition:** Fermentation of moist solid substrate rather than liquid medium; in Fengxiang Taibai
[[baijiu]] it is the "natural solid-state fermentation of grains" driven by the [[daqu]] microbiota,
carried out in earthenware pits ([[li-2026-baijiu-yeasts]] §1, p. 2; §2.1, p. 2).

## Profile

| Field | Value |
|---|---|
| Steps or unit operations | industrial: 30-day fermentation of grains with Daqu in earthenware pits; laboratory simulation: sorghum soaked, held at 60°C overnight, steamed at 115°C for 20 min and soaked three times, mixed with sterilized rice husks and starter powder (20:3:4), packed into sterile 20 kg ceramic jars, then distilled (500 g to about 200 mL) ([[li-2026-baijiu-yeasts]] §2.1, p. 2; §2.6, pp. 3–4) |
| Key parameters | inoculum volume (12%–20% starter powder), ethanol (2%–10% v/v) and acetic acid (0.05%–0.25% v/v) as stress factors; jar fermentation time and temperature not stated ([[li-2026-baijiu-yeasts]] §2.7, p. 4) |
| Scale | `industrial` for the pit fermentation that was sampled; `bench` for the 20 kg jar simulation ([[li-2026-baijiu-yeasts]] §2.1, p. 2; §2.6, p. 4) |
| Approach combination | a single-factor design (each factor varied with the others fixed), profiled by PCA/OPLS-DA/HCA, then an XGBoost model trained on the 315 runs predicted total volatiles over an ethanol × acetic acid grid and guided strain choice and inoculum (14%–16%), followed by a fermentation check ([[li-2026-baijiu-yeasts]] §2.7, p. 4; §2.9, p. 4; §3.9–3.10, pp. 14–15) |
| Source wording | "a laboratory-scale solid-state simulated fermentation system was established"; "integrating machine learning with experimental validation enables efficient strain selection and fermentation optimization" ([[li-2026-baijiu-yeasts]] §2.6, p. 3; Abstract, p. 1) |
| Classification rationale | `One-factor-at-a-time` for the stated "single-factor experimental design" (§2.7, p. 4); `ML-guided` for the XGBoost-guided strain ranking and inoculation range (§3.9, p. 14) (unambiguous) |

## Key Details

### In [[li-2026-baijiu-yeasts]]

- **Why simulate:** to study "the influence of function-specific microorganisms on the fermentation
  flavor of FTB under controlled conditions" (§2.6, p. 3).
- **Factor effects:** moderate acetic acid (around 0.10%) and ethanol (6%–8%) raised ester synthesis;
  higher levels suppressed it; acetic acid explained the most aroma variance (PERMANOVA R² 0.57), then
  inoculum volume (0.55) and ethanol (0.40) (§3.4, p. 8; §3.5, p. 10; §3.8, p. 14).
- **Inoculum:** 14%–16% "generally favored a balance between biomass and metabolic efficiency" (§3.6,
  p. 12).
- **Model guidance:** see [[gradient-boosting]]; the validated strains beat the traditional process,
  F12D-38 by 15.0% in total volatiles, but only at laboratory scale (§3.10, p. 15).
- The ethanol and acetic acid stresses were never varied together, so the model's combined-stress
  predictions extrapolate (ingest observation; §2.7, p. 4).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Pit fermentation time | 30 | days | Daqu microbiota | industrial | earthenware pits | [[li-2026-baijiu-yeasts]] §2.1, p. 2 |
| Jar capacity | 20 | kg | n/a | bench | sterile ceramic jars | [[li-2026-baijiu-yeasts]] §2.6, p. 4 |
| Distillate from 500 g fermented grains | approximately 200 | mL | n/a | bench | conventional distillation | [[li-2026-baijiu-yeasts]] §2.6, p. 4 |
| Optimal inoculation range | 14%–16% | % (v/v) | *W. anomalus* strains | bench | model-guided | [[li-2026-baijiu-yeasts]] Abstract, p. 1 |
| PERMANOVA R²: acetic acid; inoculum; ethanol | 0.57; 0.55; 0.40 | dimensionless | seven strains | bench | single-factor designs | [[li-2026-baijiu-yeasts]] §3.8, p. 14 |

## Relationships

- **produces** [[baijiu]]
- **uses** [[daqu]]; **used-by** [[wickerhamomyces-anomalus]]
- **contrasts-with** [[fed-batch-fermentation]] (submerged liquid culture with feeding, as in [[precision-fermentation]])

## Sources

- [[li-2026-baijiu-yeasts]] (`07 Fengxiang Taibai Baijiu Fermentation.pdf`): Abstract, p. 1; §1, p. 2;
  §2.1, p. 2; §2.6–2.9, pp. 3–4; §3.4–3.10, pp. 8–15
