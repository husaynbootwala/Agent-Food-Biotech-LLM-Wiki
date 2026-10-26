---
title: "L-Rhamnose isomerase"
type: entity
category: enzyme
aliases: []
sources: [shi-2026-ai-enzyme-engineering]
engineering_approach: [Semi-rational design]
created: 2026-10-25
updated: 2026-10-25
---

# L-Rhamnose isomerase

**Definition:** The enzyme engineered in this review for rare-sugar synthesis: "redesign of flexible loops
via structure modeling & MSA" gave a "5.7-fold increased half-life at 75 °C" for D-allose production
([[shi-2026-ai-enzyme-engineering]] Table 2, p. 7).

## Profile

| Field | Value |
|---|---|
| EC number | not stated |
| Source organism | not stated (Table 2, p. 7) |
| Mutations | not stated; the target is given as flexible loops (Table 2, p. 7) |
| Screening or selection method | computational only: structure modelling combined with multiple sequence alignment (MSA) (Table 2, p. 7) |
| Library size | not stated |
| Rounds | not stated |
| Measured improvements | "5.7-fold increased half-life at 75 °C" (Table 2, p. 7) |
| Approach combination | two signals combined, as for [[beta-galactosidase]]: conservation from an alignment and flexibility from a structural model, used to choose which loops to redesign (Table 2, p. 7) |
| Source wording | the Table 2 row gives the objective as "rare sugar (D-allose) synthesis", the strategy as "redesign of flexible loops via structure modeling & MSA" and the result as "5.7-fold increased half-life at 75 °C" (Table 2, p. 7) |
| Classification rationale | `Semi-rational design`: structure and alignment narrow the target loops, with no library, screen or evolution round reported (ingest inference) |

## Key Details

### In [[shi-2026-ai-enzyme-engineering]] (Table 2, p. 7)

- **The application is a rare sugar.** D-allose is a low-calorie rare sugar of food interest; the review
  states only the synthesis target, with no yield, titre or process detail (Table 2, p. 7; ingest
  observation).
- **The strategy is the review's most common one.** Flexible-loop redesign guided by structure also
  underlies the [[xylanase]], [[formate-dehydrogenase]] and [[beta-galactosidase]] cases, which the
  review groups as evidence of "AI's ability to precisely locate and modify structural “hinges”"
  (§3.4.1, p. 7).
- **Stability only.** Unlike the [[nattokinase]] and [[beta-galactosidase]] rows, no activity or
  efficiency gain is reported alongside the half-life increase (Table 2, p. 7; ingest observation).
- **This enzyme appears only in Table 2;** the body text does not discuss it (ingest observation).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Increase in half-life after flexible-loop redesign | 5.7 | -fold | L-rhamnose isomerase; source organism not stated | in vitro | 75 °C; buffer, substrate and assay not stated | [[shi-2026-ai-enzyme-engineering]] Table 2, p. 7 |

## Relationships

- **improves** [[half-life]] at 75 °C
- **is-a** example of flexible-region engineering, with [[xylanase]] and [[beta-galactosidase]]
- **used-in-process** rare-sugar (D-allose) synthesis

## Sources

- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §3.4.1, p. 7; Table 2, p. 7
