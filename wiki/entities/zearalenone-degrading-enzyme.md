---
title: "Zearalenone-degrading enzyme"
type: entity
category: enzyme
aliases: ["ZD7"]
sources: [wu-2026-food-enzymes]
engineering_approach: [Other]
created: 2026-10-16
updated: 2026-10-23
---

# Zearalenone-degrading enzyme

**Definition:** An enzyme that degrades the mycotoxin [[zearalenone]], discovered by mining metagenomes with a
deep graph neural network rather than by engineering an existing enzyme
([[wu-2026-food-enzymes]] Table 1, p. 2).

## Profile

| Field | Value |
|---|---|
| EC number | not stated |
| Source organism | not stated; the enzyme was mined from metagenomic data (Table 1, p. 2) |
| Mutations | none: ZD7 is described as an "AI-mined novel enzyme", not a variant of a parent enzyme (Table 1, p. 2) |
| Screening or selection method | computational mining with [[caclens]], a deep multi-task graph neural network, combined with metagenomic mining; wet-lab screening not described (Table 1, p. 2) |
| Library size | not stated |
| Rounds | not stated |
| Measured improvements | n/a (no parent enzyme to improve on); activity reported as exceptionally high catalytic turnover and specificity in buffer, and > 80% degradation of ZEN and α-ZOL in real wheat flour (Table 1, p. 2) |
| Approach combination | discovery by model-guided search over metagenomic sequence space, then characterisation; the review names no design or mutagenesis step (Table 1, p. 2) |
| Source wording | "ZD7 (AI-mined novel enzyme)"; "Deep multi-task graph neural network (CACLENS) combined with metagenomic mining" (Table 1, p. 2) |
| Classification rationale | `Other`: the enzyme was found, not engineered, so none of the engineering values apply; `Natural/unengineered` would understate the AI-driven discovery step (ingest inference) |

## Key Details

### In [[wu-2026-food-enzymes]] (Table 1, p. 2)

- This is the review's example of AI used for enzyme discovery rather than enzyme modification; the same
  capability appears in Fig. 3 as "Large-scale Enzyme Mining" (Table 1, p. 2; Fig. 3, p. 5).
- The matrix result is framed as overcoming masking effects and matrix interference, problems specific to
  mycotoxin analysis in real cereal products (Table 1, p. 2).
- The enzyme acts on both [[zearalenone]] and its metabolite α-ZOL, in buffer and in wheat flour
  (Table 1, p. 2).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| ZEN and α-ZOL degraded | > 80 | % | not stated | not stated | real wheat flour; not stated | [[wu-2026-food-enzymes]] Table 1, p. 2 |

## Relationships

- **catalyzes** degradation of [[zearalenone]]
- **introduced-in** [[wu-2026-food-enzymes]] (as a reported case)
- **uses** [[caclens]] (the model that mined it)
- **used-in-process** [[food-matrix-effects]] (toxin-contaminated cereal matrix)
- **contrasts-with** [[deoxynivalenol-degrading-enzyme]] (the other mycotoxin case, obtained by ancestral reconstruction instead of mining)

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): Table 1, p. 2; Fig. 3, p. 5
