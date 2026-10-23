---
title: "Discovery Studio"
type: entity
category: computational-model
aliases: []
sources: [wu-2026-food-enzymes]
model_class: [Physics-based/Molecular Simulation]
validation: experimentally validated
code_or_weights_available: Not stated
created: 2026-10-16
updated: 2026-10-23
---

# Discovery Studio

**Definition:** A commercial molecular modelling suite used in the review for interaction analysis, energy
scoring, virtual saturation mutagenesis and docking
([[wu-2026-food-enzymes]] §3.1.1, p. 7; §3.2.1, p. 9; Table 3, p. 7).

## Profile

| Field | Value |
|---|---|
| Architecture | molecular modelling software with energy scoring and docking; internal methods not described (§3.1.1, p. 7) |
| Task | detailed interaction analysis, energy scoring, virtual saturation mutagenesis, virtual docking and mutation screening (§3.1.1, p. 7; §3.2.1, p. 9) |
| Inputs | protein structures, substrates, candidate mutations (§3.2.1, p. 9) |
| Outputs | ΔΔG values, docking poses and ranked mutation candidates (§3.1.1, p. 7; §3.2.1, p. 9) |
| Training data | n/a (not a learned model) |
| Performance | not quantified in the review (ingest observation) |
| Validation details | experimentally validated through its applications: [[mannanase]] mut5 (thermal stability +70% at 70 °C) and [[transglutaminase]] TGm1 E28T (activity +23.7%) (§3.1.1, p. 7; §3.2.1, p. 9) |
| Code or weights | not stated; Table 3 lists it as "Local installation" (Table 3, p. 7) |
| Source wording | "Discovery Studio … and Molecular Operating Environment … enable more detailed interaction analyses and energy scoring, which facilitate the identification of optimal mutation sites" (§3.1.1, p. 7) |
| Classification rationale | `Physics-based/Molecular Simulation`: force-field-based modelling and docking; no learned component is described (ingest inference) |

## Key Details

### In [[wu-2026-food-enzymes]]

- It is the only tool in the review used for both distal-site and active-site work, and the only one behind
  two experimentally confirmed variants (§3.1.1, p. 7; §3.2.1, p. 9; ingest observation).
- In the [[mannanase]] case it ran virtual saturation mutagenesis scored by ΔΔG of hydrogen-bonding
  interactions (§3.1.1, p. 7).
- In the [[transglutaminase]] case it ran virtual [[molecular-docking|docking]] and mutation screening
  restricted to residues within 15 Å of the catalytic residue Cys64 (§3.2.1, p. 9).
- Table 3 lists it under the method "Docking" with glutaminase and amidase applications (Table 3, p. 7),
  and Fig. 4 shows it among the non-covalent interaction tools (Fig. 4, p. 7).

> [!contradiction] Which enzyme the Table 3 docking row refers to
> Table 3's Discovery Studio row lists "Glutaminase (Wang et al., 2021)" as a docking application
> (Table 3, p. 7), but the text says Wang et al. (2021) docked "glutamine transaminase TGm1 from
> *Streptomyces mobaraenesis*", i.e. [[transglutaminase]] (§3.2.1, p. 9). The Table 3 label is most
> likely an error (ingest inference), so the `used-by [[glutaminase]]` relationship below is uncertain.
> See [[contradictions#wu-wang-2021-glutaminase-versus-transglutaminase]].

## Agreements & Contradictions

Register entries that involve this page:
- [[contradictions#wu-wang-2021-glutaminase-versus-transglutaminase]]: contradiction (within one source); status open

## Relationships

- **used-by** [[mannanase]], [[transglutaminase]], [[glutaminase]] (uncertain, see the callout above),
  [[amidase]]
- **uses** [[molecular-docking]] (one of the docking tools in Table 3, p. 7)
- **part-of** [[distal-site-engineering]] and [[active-site-engineering]] workflows
- **contrasts-with** [[foldx]] (suite with docking versus single-purpose energy function)

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §3.1.1, p. 7; §3.2.1, p. 9;
  Table 3, p. 7; Fig. 4, p. 7
