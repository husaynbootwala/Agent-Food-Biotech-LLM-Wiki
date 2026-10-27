---
title: "Stability–activity trade-off"
type: entity
category: concept
aliases: ["stability-activity trade-off"]
sources: [wu-2026-food-enzymes, shi-2026-ai-enzyme-engineering]
created: 2026-10-16
updated: 2026-10-26
---

# Stability–activity trade-off

**Definition:** The core challenge of enzyme engineering as the review states it: mutations at the active
site may enhance catalytic ability but often weaken the overall stability of the protein
([[wu-2026-food-enzymes]] §3.1, p. 6). [[shi-2026-ai-enzyme-engineering]] states the same trade-off from
the stability side: "In natural evolution, increased protein robustness frequently comes at the cost of
catalytic turnover, as rigid structures may impede the conformational flexibility required for
transition-state stabilization" (§3.1, p. 5).

## Key Details

### In [[wu-2026-food-enzymes]]

- It is given as the reason for [[distal-site-engineering]]: by modifying residues far from the catalytic
  centre, stability and dynamics improve indirectly, achieving "the dual improvement of activity and
  stability without directly interfering with the active center" (§3.1, p. 6).
- It recurs in [[inverse-folding]]: regularisation is most needed near active sites, "where functional
  improvements often introduce destabilizing effects" (§3.3.3, p. 11).
- It also underlies the consensus-design caveat: mutations chosen on conservation alone may reduce catalytic
  efficiency, particularly near active sites (§2.1, p. 3).
- And it frames the food requirement itself: food enzymes must achieve both exceptional catalytic efficiency
  and robust stability under extreme processing conditions (§1, p. 1).
- Counter-example in the same review: both [[nattokinase]] disulfide variants gained half-life and specific
  activity together, so the trade-off is a tendency rather than a law (§3.1.2, p. 8; ingest observation).
- In safety design the same shape of problem recurs: safety constraints "cannot entirely sacrifice primary
  functional targets, such as catalytic efficiency or thermal stability", which the review says requires
  multi-objective scoring and Pareto-aware search (§5.3, p. 14).

### In [[shi-2026-ai-enzyme-engineering]] (§3.1, p. 5; §3.4.1, p. 7; §3.5, p. 8; §3.5.1, pp. 8–9; §3.5.3, p. 9)

This review makes the trade-off its organising problem for redesign, and reframes the standard answer.

- **Rigidification is the dogma it attacks.** "A historical dogma in enzyme engineering suggested that
  thermostability is best achieved through global rigidification. However, recent breakthroughs provide a
  sophisticated counter-narrative, viewing the enzyme as a dynamic system where entropy must be managed
  rather than simply suppressed" (§3.4.1, p. 7).
- **Three dynamics-based tactics** replace it: targeting the "transition zone" between rigid scaffold and
  flexible loop, which [[carbonyl-reductase]] identifies as "the primary “weakest link”"; relocating
  flexible regions instead of rigidifying them ([[nattokinase]]); and reshaping the pocket or the
  substrate channel for selectivity ([[ene-reductase]], [[nitrilase]]) (§3.4.1, p. 7; §3.5.3, p. 9).
- **From local hotspots to global networks.** Early work targeted local flexibility found by B-factors;
  the current trend "treats the enzyme as a dynamic communication network", finding distal mutations that
  act as "hubs" for allosteric signals (§3.5.1, pp. 8–9). See [[distal-site-engineering]], [[icase]],
  [[dccna]].
- **The margin it claims for that shift:** "Unlike the incremental 2−5 °C Tm gains of traditional
  mutagenesis, AI-driven global redesign leverages multimodal data and graph neural networks (GNNs) to
  achieve 20−25 °C increases in a single cycle, while extending operational half-life up to 20-fold and
  improving catalytic efficiency by over 40-fold" (§3.5.1, pp. 8–9). The baseline strains, enzymes and
  conditions behind those ranges are not given (ingest observation).
- **AI is cast as the instrument of precision:** rigidifying a xylanase N-terminus or redesigning a
  nitrilase substrate channel is "a surgical approach to the stability−activity trade-off" (§3.5.3,
  p. 9).
- Both sources treat the trade-off as a tendency to be engineered around rather than a law: this one
  lists [[nattokinase]] under the objective "counteracting the stability−activity trade-off" (Table 2,
  p. 7), matching the counter-example [[wu-2026-food-enzymes]] gives (ingest observation).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Tm gain, traditional mutagenesis | 2−5 | °C | not stated | not stated | per cycle; enzymes not specified | [[shi-2026-ai-enzyme-engineering]] §3.5.1, pp. 8–9 |
| Tm gain, AI-driven global redesign | 20−25 | °C | not stated | not stated | single cycle; multimodal data and GNNs | [[shi-2026-ai-enzyme-engineering]] §3.5.1, pp. 8–9 |
| Operational half-life extension, AI-driven global redesign | up to 20 | -fold | not stated | not stated | as stated | [[shi-2026-ai-enzyme-engineering]] §3.5.1, pp. 8–9 |
| Catalytic efficiency improvement, AI-driven global redesign | over 40 | -fold | not stated | not stated | as stated | [[shi-2026-ai-enzyme-engineering]] §3.5.1, pp. 8–9 |

> [!tension] The 20−25 °C claim against the Tm gains actually reported
> [[shi-2026-ai-enzyme-engineering]]'s "20−25 °C increases in a single cycle" (§3.5.1, p. 8) names no
> enzyme or assay, and every computation-assisted Tm gain [[wu-2026-food-enzymes]] reports is below it
> (+2 °C, +3.8 °C, +16.3 °C as T50^10). Different enzymes, methods and measures (§7.7).
> See [[contradictions#ai-tm-gain-claim-versus-reported-values]].

## Agreements & Contradictions

Register entries that involve this page:
- [[contradictions#ai-tm-gain-claim-versus-reported-values]]: tension; status open


## Relationships

- **contrasts-with** [[nattokinase]] (a case where both properties improved, in both sources)
- **part-of** the rationale for [[distal-site-engineering]] and [[active-site-engineering]]
- **improves** with [[icase]] and [[dccna]], the two strategies
  [[shi-2026-ai-enzyme-engineering]] names for balancing it (§3.5.1, pp. 8–9)
- **contrasts-with** [[carbonyl-reductase]] and [[ene-reductase]], the transition-zone and
  pocket-reshaping cases
- **measured-by** [[catalytic-efficiency]], [[melting-temperature]], [[half-life]]
- **used-in-process** multi-objective optimisation — see [[safe-by-design]]

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §1, p. 1; §2.1, p. 3; §3.1, p. 6;
  §3.1.2, p. 8; §3.3.3, p. 11; §5.3, p. 14
- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §3.1, p. 5; §3.4.1, p. 7;
  §3.5, p. 8; §3.5.1, pp. 8–9; §3.5.3, p. 9; Table 2, p. 7
