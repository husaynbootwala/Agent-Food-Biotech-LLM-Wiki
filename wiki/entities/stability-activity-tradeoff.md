---
title: "Stability–activity trade-off"
type: entity
category: concept
aliases: ["stability-activity trade-off"]
sources: [wu-2026-food-enzymes]
created: 2026-10-16
updated: 2026-10-16
---

# Stability–activity trade-off

**Definition:** The core challenge of enzyme engineering as the review states it: mutations at the active
site may enhance catalytic ability but often weaken the overall stability of the protein
([[wu-2026-food-enzymes]] §3.1, p. 6).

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

## Relationships

- **contrasts-with** [[nattokinase]] (a case where both properties improved)
- **part-of** the rationale for [[distal-site-engineering]]
- **measured-by** [[catalytic-efficiency]], [[melting-temperature]], [[half-life]]
- **used-in-process** multi-objective optimisation — see [[safe-by-design]]

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §1, p. 1; §2.1, p. 3; §3.1, p. 6;
  §3.1.2, p. 8; §3.3.3, p. 11; §5.3, p. 14
