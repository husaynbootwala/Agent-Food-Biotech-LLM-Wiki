---
title: "Half-life"
type: entity
category: metric
aliases: ["t1/2"]
sources: [wu-2026-food-enzymes, shi-2026-ai-enzyme-engineering]
created: 2026-10-16
updated: 2026-10-26
---

# Half-life

**Definition:** The time an enzyme takes to lose half its activity at a stated temperature; the review's most
frequently reported stability measure ([[wu-2026-food-enzymes]] §2.1, p. 3; §3.1.1, p. 7).

## Key Details

### In [[wu-2026-food-enzymes]]

- It is the one stability measure the review usually reports with its temperature, which makes it the most
  interpretable of the three (ingest observation).
- Reported values span more than an order of magnitude in fold-change (a 26-fold span; ingest
  observation), from 2.1-fold ([[pullulanase]] at 70 °C) to
  55.1-fold ([[glutaminase]] at 60 °C) (§3.1.1, p. 7; §2.1, p. 3).
- Only [[xylanase]] TmxN3 is given in absolute units: 55 min to 330 min at 100 °C (Table 1, p. 2).
- Because each case uses a different temperature, the fold-changes cannot be compared directly across
  enzymes (§7.7; ingest observation).
- The review's economic argument rests on it: an unstable enzyme inactivates rapidly, raising production
  costs however high its initial catalytic efficiency (§2.1, p. 3).

### In [[shi-2026-ai-enzyme-engineering]] (§3.1.3, pp. 5–6; §3.4.1, p. 7; §3.5.1, pp. 8–9; Table 2, p. 7)

- **The largest half-life gains in this wiki come from this review's Table 2** (a comparison of the
  fold-changes recorded on this page; ingest observation) (p. 7; different enzymes and assay temperatures from the [[wu-2026-food-enzymes]] figures below, so not directly comparable, §7.7): 137.6-fold for
  [[xylanase]] xynAm1 at 50 °C, 20.7-fold for [[nattokinase]], 5.7-fold for
  [[l-rhamnose-isomerase]] at 75 °C, a doubling for [[superoxide-dismutase]] at 80 °C and 1.23-fold for
  [[protein-glutaminase]].
- **A general claim accompanies them:** AI-driven global redesign extends "operational half-life up to
  20-fold" in a single cycle (§3.5.1, pp. 8–9).
- **Two cases report it without a number:** [[formate-dehydrogenase]]'s "extended half-life" (Table 2,
  p. 7) and [[d-amino-acid-oxidase]]'s "significant increase in both half-life and Tm" (§3.1.3,
  pp. 5–6).
- The assay temperature is given for three of the five quantified cases and omitted for the rest, and no
  buffer or substrate is stated anywhere, so the fold-changes are not comparable (ingest observation).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Half-life gain, glutaminase mPG-5M | 55.1 | -fold increase | not stated | in vitro | 60 °C; not stated | [[wu-2026-food-enzymes]] §2.1, p. 3 |
| Half-life, xylanase TmxN3 | 55 → 330 | min | not stated | in vitro | 100 °C | [[wu-2026-food-enzymes]] Table 1, p. 2 |
| Half-life gain, mannanase mut5 | 7.8 | -fold increase | [[aspergillus-niger]] CBS513.8 | in vitro | not stated | [[wu-2026-food-enzymes]] §3.1.1, p. 7 |
| Half-life gain, nattokinase A15C-Q271C | 5.17 | -fold increase | not stated | in vitro | 55 °C | [[wu-2026-food-enzymes]] §3.1.2, p. 8 |
| Half-life gain, xylanase rMxylcd | > 5 | -fold increase | not stated | in vitro | 80 °C | [[wu-2026-food-enzymes]] §3.1.2, p. 8 |
| Half-life gain, nattokinase F50C-N109C | 2.50 | -fold increase | not stated | in vitro | 55 °C | [[wu-2026-food-enzymes]] §3.1.2, p. 8 |
| Half-life gain, pullulanase G692M | 2.1 | -fold increase | not stated | in vitro | 70 °C | [[wu-2026-food-enzymes]] §3.1.1, p. 7 |
| Half-life increase (xylanase xynAm1) | 137.6 | -fold | not stated (shi Table 2 gives no host) | in vitro | at 50 °C | [[shi-2026-ai-enzyme-engineering]] Table 2, p. 7 |
| Half-life increase (nattokinase) | 20.7 | -fold | not stated (shi Table 2 gives no host) | in vitro | temperature not stated | [[shi-2026-ai-enzyme-engineering]] §3.4.1, p. 7; Table 2, p. 7 |
| Half-life increase (L-rhamnose isomerase) | 5.7 | -fold | not stated (shi Table 2 gives no host) | in vitro | at 75 °C | [[shi-2026-ai-enzyme-engineering]] Table 2, p. 7 |
| Half-life increase (CuZnSOD) | doubled | -fold | not stated (shi Table 2 gives no host) | in vitro | at 80 °C | [[shi-2026-ai-enzyme-engineering]] Table 2, p. 7 |
| Half-life increase (protein-glutaminase) | 1.23 | -fold | not stated (shi Table 2 gives no host) | in vitro | temperature not stated | [[shi-2026-ai-enzyme-engineering]] Table 2, p. 7 |
| Operational half-life extension, AI-driven global redesign | up to 20 | -fold | not stated | not stated | single redesign cycle | [[shi-2026-ai-enzyme-engineering]] §3.5.1, pp. 8–9 |

## Relationships

- **improves** through [[disulfide-bond-engineering]], [[consensus-sequence-design]] and
  [[ancestral-sequence-reconstruction]]
- **contrasts-with** [[melting-temperature]] (kinetic versus thermodynamic stability)
- **part-of** [[stability-activity-tradeoff]]

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §2.1, p. 3; §3.1.1, p. 7;
  §3.1.2, p. 8; Table 1, p. 2
- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §3.1.3, pp. 5–6; §3.4.1, p. 7; §3.5.1, pp. 8–9; Table 2, p. 7
