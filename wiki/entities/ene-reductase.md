---
title: "Ene-reductase"
type: entity
category: enzyme
aliases: ["SeER"]
sources: [shi-2026-ai-enzyme-engineering]
engineering_approach: [Semi-rational design]
created: 2026-10-25
updated: 2026-10-26
---

# Ene-reductase

**Definition:** The enzyme whose substrate-binding pocket was "reshaped" by structure-based semirational
design, giving the largest single kinetic gain in the review — the biggest of the three kcat/Km
figures in Table 2 (19.4-, 4.8- and 358-fold; ingest observation) — a 358-fold enhancement in kcat/Km with
inverted stereoselectivity ([[shi-2026-ai-enzyme-engineering]] §3.4.2, pp. 7–8; Table 2, p. 7).

## Profile

| Field | Value |
|---|---|
| EC number | not stated |
| Source organism | not stated; the enzyme is designated SeER (§3.4.2, pp. 7–8) |
| Mutations | not stated as residues; the modification is described as "targeted deletions" that create "a more “open” cavity" (§3.4.2, pp. 7–8) |
| Screening or selection method | not stated beyond "structure-based semirational design" (§3.4.2, pp. 7–8) |
| Library size | not stated |
| Rounds | not stated |
| Measured improvements | "a 358-fold enhancement in kcat/ Km" with stereoselectivity inverted for bulky cinnamic esters (§3.4.2, pp. 7–8); Table 2 repeats "358-fold enhancement in kcat/Km; inverted stereoselectivity" (p. 7) |
| Approach combination | one strategy: enlarge the binding pocket by deletion so that bulky substrates bind in the opposite orientation, changing both rate and stereochemistry (§3.4.2, pp. 7–8) |
| Source wording | "Huang et al. utilized structure-based semirational design to “reshape” the pocket of Ene-reductase (SeER). By creating a more “open” cavity through targeted deletions, they inverted the stereoselectivity for bulky cinnamic esters, achieving a 358-fold enhancement in kcat/ Km." (§3.4.2, pp. 7–8) |
| Classification rationale | `Semi-rational design`: the review names the method as such, and the change is structure-guided pocket reshaping rather than a single computed point mutation or a screened library (§3.4.2, pp. 7–8) |

## Key Details

### In [[shi-2026-ai-enzyme-engineering]] (§3.4.2, pp. 7–8; Table 2, p. 7)

- **The case illustrates "Geometric Pocket Reshaping"**, the heading under which the review groups work
  where "AI must move beyond global stability to model subangstrom movements within the substrate-binding
  pocket" (§3.4.2, pp. 7–8).
- **Inversion, not just acceleration.** The engineering changed which stereoisomer is produced, which the
  review reads as evidence of "AI's role in optimizing spatial preorganization" (§3.4.2, pp. 7–8).
- **The stated application is "stereocomplementary GABA synthesis"** (Table 2, p. 7); the substrates are
  bulky cinnamic esters (§3.4.2, pp. 7–8).
- **It is the largest fold-improvement in Table 2**, ahead of the 137.6-fold half-life gain for
  [[xylanase]] and the 19.4-fold kcat/Km gain for [[formate-dehydrogenase]] (Table 2, p. 7; ingest
  observation). The review states no reaction conditions for any of them, so the three are not
  comparable with one another (ingest observation).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Enhancement in kcat/Km after pocket reshaping | 358 | -fold | ene-reductase SeER; source organism not stated | in vitro | bulky cinnamic esters; buffer, pH, temperature and substrate concentration not stated | [[shi-2026-ai-enzyme-engineering]] §3.4.2, pp. 7–8; Table 2, p. 7 |

## Relationships

- **is-a** example of [[active-site-engineering]] by pocket reshaping
- **improves** [[catalytic-efficiency]] (kcat/Km) and inverts stereoselectivity
- **contrasts-with** [[amine-transaminase]] (the coevolution-guided case the review sets beside it in
  the same section)

## Sources

- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §3.4.2, pp. 7–8; Table 2, p. 7
