---
title: "Protein-glutaminase"
type: entity
category: enzyme
aliases: []
sources: [shi-2026-ai-enzyme-engineering]
engineering_approach: [Semi-rational design]
created: 2026-10-25
updated: 2026-10-25
---

# Protein-glutaminase

**Definition:** The enzyme the review uses as "a prime example of application-oriented design": engineered
by isothermal compressibility perturbation for soy protein processing in
[[plant-based-meat]] ([[shi-2026-ai-enzyme-engineering]] §3.4.3, p. 8; Table 2, p. 7).

This is a different enzyme from [[glutaminase]], which the wiki records from another source:
protein-glutaminase acts on protein-bound glutamine during food protein modification, whereas the
[[glutaminase]] page covers the enzyme of that name engineered by consensus analysis elsewhere. This
review discusses only protein-glutaminase, so the wiki keeps the two apart (ingest observation).

## Profile

| Field | Value |
|---|---|
| EC number | not stated |
| Source organism | not stated (§3.4.3, p. 8) |
| Mutations | not stated as residues; the review names their location — "mutation sites in the “distal shell”" (§3.4.3, p. 8) |
| Screening or selection method | in-silico simulation of industrial conditions: "By simulating the high-pressure environments of food processing in silico, they identified mutation sites" (§3.4.3, p. 8) |
| Library size | not stated |
| Rounds | not stated |
| Measured improvements | "a 4.28-fold increase in specific activity" (§3.4.3, p. 8); Table 2 adds "1.23-fold t1/2 increase" (p. 7) |
| Approach combination | one strategy: model the process stressor (compressive force), find distal-shell positions that stabilise the active site under it, and mutate those (§3.4.3, p. 8) |
| Source wording | "The use of isothermal compressibility perturbation by Zheng et al. to engineer Protein-glutaminase is a prime example of application-oriented design. By simulating the high-pressure environments of food processing in silico, they identified mutation sites in the “distal shell” that stabilized the active site under compressive force, leading to a 4.28-fold increase in specific activity." (§3.4.3, p. 8) |
| Classification rationale | `Semi-rational design`: computation narrows the choice to a structurally defined shell of positions, with no library or screen reported (ingest inference) |

## Key Details

### In [[shi-2026-ai-enzyme-engineering]] (§3.4.3, p. 8; Table 2, p. 7)

- **It is the review's example of "Environmental Mimicry"**, the heading under which it argues that
  "Industrial enzymes must perform under “unnatural” conditions" and that the simulation should
  reproduce the process, not physiological conditions (§3.4.3, p. 8).
- **The process simulated is food processing itself** — high pressure — which makes this the review's
  most directly food-relevant engineering case, together with [[beta-galactosidase]] (ingest
  observation).
- **The stated application is soy protein in plant-based meat:** Table 2's objective cell reads
  "plant-based meat (soy protein) processing" (p. 7). See [[plant-based-meat]].
- **The same logic is generalised in §5.3**, where the review calls for "Physics-Informed Machine
  Learning" that carries environmental parameters into the model for food matrices — see
  [[physics-informed-machine-learning]].

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Increase in specific activity after distal-shell engineering | 4.28 | -fold | protein-glutaminase; source organism not stated | in vitro | isothermal compressibility perturbation design; assay buffer, pH and temperature not stated | [[shi-2026-ai-enzyme-engineering]] §3.4.3, p. 8; Table 2, p. 7 |
| Increase in half-life (t1/2) | 1.23 | -fold | protein-glutaminase; source organism not stated | in vitro | not stated | [[shi-2026-ai-enzyme-engineering]] Table 2, p. 7 |

## Relationships

- **used-in-process** soy protein modification for [[plant-based-meat]]
- **is-a** example of [[distal-site-engineering]]
- **improves** specific activity and [[half-life]]
- **contrasts-with** [[glutaminase]] (a different enzyme of a similar name, recorded from another source)

## Sources

- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §3.4.3, p. 8; §5.3, pp. 11–12;
  Table 2, p. 7
