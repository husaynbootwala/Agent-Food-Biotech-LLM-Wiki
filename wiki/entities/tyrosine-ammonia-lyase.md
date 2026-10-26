---
title: "Tyrosine ammonia lyase"
type: entity
category: enzyme
aliases: ["TAL"]
sources: [li-2024-phenolic-acids]
engineering_approach: [Natural/unengineered]
created: 2026-10-25
updated: 2026-10-25
---

# Tyrosine ammonia lyase

**Definition:** The enzyme that "catalyzes the non-oxidative deamination reaction of tyrosine" to
[[p-coumaric-acid]], the gateway from the [[shikimate-pathway]] into the hydroxycinnamic acid family
([[li-2024-phenolic-acids]] §5.2, p. 8).

## Profile

| Field | Value |
|---|---|
| EC number | not stated |
| Source organism | *Saccharothrix espanaensis*, *Flavobacterium johnsoniae* and *Rhodobacter capsulatus* in the strains reported; always heterologous ([[li-2024-phenolic-acids]] §5.2, p. 8; §5.3, p. 8) |
| Mutations | none; the enzyme is used as found. Table 2 lists one codon-optimized allele, `tal^opt` (Table 2, p. 3) |
| Screening or selection method | n/a (no variant library); the variation reported is in the source organism chosen, not in the sequence |
| Library size | n/a |
| Rounds | n/a |
| Measured improvements | the choice of source organism and host moves the titer from 0.97 g/L (*S. espanaensis* TAL in [[escherichia-coli]]) to 1.93 g/L (*F. johnsoniae* TAL in [[saccharomyces-cerevisiae]]) to 12.5 g/L once precursor supply is balanced (§5.2, p. 8) |
| Approach combination | the enzyme is held constant and the cell is changed around it: host choice, then precursor balancing through the [[pentose-phosphate-pathway]], then, for [[caffeic-acid]], pairing with a hydroxylase in one strain (§5.2–5.3, p. 8) |
| Source wording | "a tyrosine ammonia lyase (TAL) from *Saccharothrix espanaensis*, which catalyzes the non-oxidative deamination reaction of tyrosine, was introduced into an *E. coli* strain" (§5.2, p. 8) |
| Classification rationale | `Natural/unengineered`: every reported use is of a wild-type enzyme from one organism expressed in another; no mutation, variant or design is reported (unambiguous) |

## Key Details

### The gateway enzyme ([[li-2024-phenolic-acids]] §5.2–5.3, p. 8)

- Everything in the hydroxycinnamic family except [[cinnamic-acid]] passes through TAL: it makes
  [[p-coumaric-acid]], which is hydroxylated to [[caffeic-acid]] and methylated on to
  [[ferulic-acid]].
- **Dual-pathway use:** overexpressing TAL from *R. capsulatus* together with endogenous HpaBC in one
  *E. coli* strain gave YL-5, producing caffeic acid directly at 50.2 mg/L (§5.3, p. 8).
- **Its counterpart** on the phenylalanine branch is [[phenylalanine-ammonia-lyase]]; the two differ in
  substrate but occupy the same position as the committed step out of the aromatic amino acid pool
  (Fig. 2, p. 5).
- The abbreviation TAL is also used in this review for transaldolase in the
  [[pentose-phosphate-pathway]] (Fig. 1, p. 4) — the same three letters for two unrelated enzymes
  (ingest observation).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| p-Coumaric acid titer, TAL from *S. espanaensis* | 0.97 | g/L | [[escherichia-coli]] | flask | M9 minimal medium, shake flask | [[li-2024-phenolic-acids]] §5.2, p. 8 |
| p-Coumaric acid titer, TAL from *F. johnsoniae* | 1.93 | g/L | [[saccharomyces-cerevisiae]] | not stated | with further unspecified strategies | [[li-2024-phenolic-acids]] §5.2, p. 8 |
| Caffeic acid titer, TAL from *R. capsulatus* with HpaBC | 50.2 | mg/L | [[escherichia-coli]] YL-5 | flask | shake flask, dual pathway | [[li-2024-phenolic-acids]] §5.3, p. 8 |

## Relationships

- **catalyzes** L-tyrosine → [[p-coumaric-acid]]
- **part-of** the [[shikimate-pathway]]'s tyrosine branch
- **expressed-in** [[escherichia-coli]], [[saccharomyces-cerevisiae]]
- **contrasts-with** [[phenylalanine-ammonia-lyase]] (the phenylalanine-branch counterpart)

## Sources

- [[li-2024-phenolic-acids]] (`08 metabolic engineering phenolic acids.pdf`): §5.2, p. 8; §5.3, p. 8;
  Table 2, p. 3; Fig. 1, p. 4; Fig. 2, p. 5
