---
title: "Catalytic efficiency"
type: entity
category: metric
aliases: ["kcat/Km"]
sources: [wu-2026-food-enzymes, shi-2026-ai-enzyme-engineering]
created: 2026-10-16
updated: 2026-10-26
---

# Catalytic efficiency

**Definition:** The ratio kcat/Km, used throughout the review as the primary measure of how well an enzyme
turns over its substrate ([[wu-2026-food-enzymes]] §2.3.2, p. 6).

## Key Details

### In [[wu-2026-food-enzymes]]

- It is one of the two properties food enzymes must combine, with robust stability under extreme processing
  conditions (§1, p. 1).
- The review reports it in several forms — kcat/Km, "catalytic efficiency", "enzyme activity",
  "specific activity" and "catalytic activity" — without stating assay conditions for most cases, so the
  values below are not directly comparable (ingest observation).
- Reported gains: [[glutamic-acid-decarboxylase]] 43.5-fold;
  [[amidase]] 6.2-fold; [[nattokinase]] specific activity 2.37-fold and 1.66-fold;
  [[maltogenic-amylase]] specific activity 2.16-fold; [[xylanase]] TmxN3 1.7-fold;
  [[beta-glucosidase]] 1.4–2.3-fold; [[transglutaminase]] +23.7%;
  [[formate-dehydrogenase]] +11% (§2.2–§3.2.3, pp. 4–9; Table 1, p. 2).
- Km appears as the complementary measure: [[beta-glucosidase]] mutants showed "markedly reduced Km value"
  (§3.2.1, p. 9), and Fig. 5b draws the shift as a downward arrow on K_m (Fig. 5b, p. 8).
- In [[safe-by-design]], catalytic efficiency is named as one of the functional targets that safety
  constraints must not sacrifice (§5.3, p. 14).

### In [[shi-2026-ai-enzyme-engineering]] (§3.4.2, pp. 7–8; §3.5.1, pp. 8–9; §4.6, pp. 9–10; Table 2, p. 7)

- **It is the measure that AI has not conquered.** Structural prediction is mature, but "a pronounced
  “performance ceiling” persists in “functional tasks”, particularly in the de novo design of catalytic
  activity and the precise prediction of kinetic parameters (kcat, Km)" (§4.6, pp. 9–10). See
  [[sequence-function-gap]].
- **Designed enzymes still lose to natural ones:** "natural enzymes still generally outperform artificial
  ones in terms of kcat and Km" (§3.3, pp. 6–7).
- **The largest single gain in the review** — the biggest of the three kcat/Km figures Table 2
  prints, 19.4-, 4.8- and 358-fold (ingest observation) — is a 358-fold kcat/Km enhancement for
  [[ene-reductase]] by
  pocket reshaping, with the stereoselectivity inverted (§3.4.2, pp. 7–8; Table 2, p. 7); AI-driven
  global redesign is claimed to improve catalytic efficiency "by over 40-fold" (the source's "single
  cycle" qualifier attaches to the Tm gain, not to this figure; ingest observation) (§3.5.1,
  pp. 8–9).
- Table 2 (p. 7) reports kcat/Km gains for three enzymes without buffer, pH, temperature or substrate
  concentration, so they cannot be compared with each other or with values from other sources
  (ingest observation).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Catalytic efficiency gain, glutamic acid decarboxylase mutant | 43.5 | -fold increase | not stated | in vitro | not stated | [[wu-2026-food-enzymes]] §3.1.1, p. 8 |
| Catalytic activity gain, amidase I97L/G195A | 6.2 | -fold increase | not stated | in vitro | not stated | [[wu-2026-food-enzymes]] §3.2.3, p. 9 |
| Catalytic efficiency gain, β-glucosidase Bgl3A mutants | 1.4–2.3 | -fold increase | not stated | in vitro | not stated | [[wu-2026-food-enzymes]] §3.2.1, p. 9 |
| Catalytic efficiency gain, xylanase TmxN3 | 1.7 | -fold improvement | not stated | in vitro | not stated | [[wu-2026-food-enzymes]] §2.2, p. 4 |
| Activity gain, transglutaminase TGm1 E28T | 23.7 | % increase | [[streptomyces-mobaraensis]] | in vitro | not stated | [[wu-2026-food-enzymes]] §3.2.1, p. 9 |
| Activity gain, formate dehydrogenase P68G | 11 | % increase | not stated | in vitro | not stated | [[wu-2026-food-enzymes]] §3.2.2, p. 9 |
| kcat/Km enhancement (ene-reductase SeER) | 358 | -fold | ene-reductase SeER | in vitro | pocket reshaping; bulky cinnamic esters; conditions not stated | [[shi-2026-ai-enzyme-engineering]] §3.4.2, pp. 7–8 |
| kcat/Km enhancement (formate dehydrogenase) | 19.4 | -fold | not stated (no host given) | in vitro | flexible-loop redesign; conditions not stated | [[shi-2026-ai-enzyme-engineering]] Table 2, p. 7 |
| kcat/Km increase (β-galactosidase) | 4.8 | -fold | β-galactosidase | in vitro | sequence alignment and flexible region modification | [[shi-2026-ai-enzyme-engineering]] Table 2, p. 7 |
| Catalytic efficiency gain, AI-driven global redesign | over 40 | -fold | not stated | not stated | single redesign cycle | [[shi-2026-ai-enzyme-engineering]] §3.5.1, pp. 8–9 |

## Relationships

- **measured-by** enzyme kinetic assays (conditions not stated in this source)
- **improves** through [[active-site-engineering]] and [[rational-design]]
- **contrasts-with** [[melting-temperature]] and [[half-life]] — see [[stability-activity-tradeoff]]

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §1, p. 1; §2.2, p. 4; §2.3.2, p. 6;
  §3.1.1, p. 8; §3.2.1–§3.2.3, p. 9; §5.3, p. 14; Table 1, p. 2; Fig. 5, p. 8
- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §3.3, pp. 6–7; §3.4.2, pp. 7–8; §3.5.1, pp. 8–9; §4.6, pp. 9–10; Table 2, p. 7
