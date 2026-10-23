---
title: "Transglutaminase"
type: entity
category: enzyme
aliases: ["glutamine transaminase", "TGm1"]
sources: [wu-2026-food-enzymes]
engineering_approach: [Rational design, Semi-rational design]
created: 2026-10-16
updated: 2026-10-23
---

# Transglutaminase

**Definition:** A protein cross-linking enzyme used in food; the review reports a virtual-docking screen of
TGm1 from *Streptomyces mobaraensis* and names the enzyme among disulfide-engineering successes
([[wu-2026-food-enzymes]] §3.2.1, p. 9; §3.1.2, p. 8).

## Profile

| Field | Value |
|---|---|
| EC number | not stated |
| Source organism | [[streptomyces-mobaraensis]] for TGm1 (§3.2.1, p. 9) |
| Mutations | E28T (single substitution) (§3.2.1, p. 9) |
| Screening or selection method | virtual docking and mutation screening in [[discovery-studio]], restricted to residues within 15 Å of the catalytic residue Cys64 (§3.2.1, p. 9) |
| Library size | not stated; the search space is defined geometrically (residues within 15 Å of Cys64) rather than as a library size (§3.2.1, p. 9) |
| Rounds | not stated |
| Measured improvements | enzyme activity 23.7% above wild type (§3.2.1, p. 9) |
| Approach combination | virtual screening of a geometrically bounded residue set, then characterisation of the selected variant; a separate line of work applies [[disulfide-bond-engineering]] to transglutaminase (§3.2.1, p. 9; §3.1.2, p. 8) |
| Source wording | "used Discovery Studio to perform virtual docking and mutation screening of glutamine transaminase TGm1 from *Streptomyces mobaraenesis*, focusing on residues within 15 Å of the catalytic residue Cys64" (§3.2.1, p. 9) |
| Classification rationale | `Semi-rational design` for the bounded virtual screen (a defined region explored broadly) and `Rational design` for the disulfide work, which targets specific positions (ingest inference) |

## Key Details

### In [[wu-2026-food-enzymes]] (§3.2.1, p. 9; §3.1.2, p. 8)

- The review presents binding-free-energy calculation as a screening strategy for refining binding pockets,
  especially where a pocket is too large or too flexible for well-oriented substrate binding (§3.2.1, p. 9).
- Transglutaminase is also listed, with *Rhizopus oryzae* lipase and carrageenase, among enzymes whose
  activity and thermostability have been improved by disulfide bond engineering (§3.1.2, p. 8).
- The source spells the organism "*Streptomyces mobaraenesis*"; the accepted spelling is *Streptomyces
  mobaraensis* (ingest observation).

> [!contradiction] Which enzyme Wang et al. (2021) engineered
> The text attributes the [[discovery-studio]] docking screen of TGm1 to "Wang et al. (Wang et al., 2021)"
> ([[wu-2026-food-enzymes]] §3.2.1, p. 9), while Table 3 lists the same reference under docking as
> "Glutaminase (Wang et al., 2021)" (Table 3, p. 7). [[glutaminase]] and glutamine transaminase
> (transglutaminase) are different enzymes; the text and the reference title agree on transglutaminase,
> so the Table 3 label is most likely an error (ingest inference).
> See [[contradictions#wu-wang-2021-glutaminase-versus-transglutaminase]].

## Variants

| Variant | Mutations or genotype | Parent | Approach | Measured change | Conditions & scale | Source |
|---|---|---|---|---|---|---|
| E28T | E28T | TGm1 from [[streptomyces-mobaraensis]] | Semi-rational (virtual docking screen within 15 Å of Cys64) | enzyme activity +23.7% | not stated; in vitro | [[wu-2026-food-enzymes]] §3.2.1, p. 9 |

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Enzyme activity of E28T vs. wild type | 23.7 | % increase | [[streptomyces-mobaraensis]] | in vitro | not stated | [[wu-2026-food-enzymes]] §3.2.1, p. 9 |
| Screening radius around catalytic residue Cys64 | 15 | Å | [[streptomyces-mobaraensis]] | in silico | Discovery Studio virtual docking | [[wu-2026-food-enzymes]] §3.2.1, p. 9 |

## Agreements & Contradictions

Register entries that involve this page:
- [[contradictions#wu-wang-2021-glutaminase-versus-transglutaminase]]: contradiction (within one source); status open

## Relationships

- **produced-by** [[streptomyces-mobaraensis]]
- **uses** [[discovery-studio]]
- **is-a** example of [[active-site-engineering]] and of [[disulfide-bond-engineering]]

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §3.1.2, p. 8; §3.2.1, p. 9
