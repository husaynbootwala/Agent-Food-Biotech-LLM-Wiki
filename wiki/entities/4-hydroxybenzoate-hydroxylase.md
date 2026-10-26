---
title: "4-Hydroxybenzoate hydroxylase"
type: entity
category: enzyme
aliases: ["PobA"]
sources: [li-2024-phenolic-acids]
engineering_approach: [Rational design]
created: 2026-10-25
updated: 2026-10-25
---

# 4-Hydroxybenzoate hydroxylase

**Definition:** The enzyme that hydroxylates [[4-hydroxybenzoic-acid]] to [[protocatechuic-acid]],
encoded by pobA; a double variant of it, from *Pseudomonas aeruginosa*, "was confirmed to effectively
convert PCA to [[gallic-acid]]" ([[li-2024-phenolic-acids]] §4.2, p. 6; §4.3, p. 6).

## Profile

| Field | Value |
|---|---|
| EC number | not stated |
| Source organism | [[pseudomonas-putida]] KT2440 for the wild-type used in the autoregulatory circuit (Fig. 3, p. 9); *P. aeruginosa* for the Y385F/T294A variant (§4.3, p. 6) |
| Mutations | Y385F/T294A, which shifts the reaction from 4-HBA→PCA to PCA→GA; Table 2 also lists a single Y385F in two gallic acid rows and an unspecified pobA^mut in a third (§4.3, p. 6; Table 2, p. 3) |
| Screening or selection method | not stated |
| Library size | not stated |
| Rounds | not stated |
| Measured improvements | with the variant plus aroL, ppsA, tktA and aroG^fbr overexpressed, 1.3 g/L gallic acid de novo in shake flasks; from p-coumaric acid and ferulic acid, 100 % and 97.9 % yields with the single Y385F variant (§4.3, p. 6; Table 2, p. 3). No activity or kinetic measurement is given for any variant |
| Approach combination | the variant supplies the new reaction; flux is then pushed to its substrate by overexpressing shikimate-pathway genes, and in the authors' own work the wild-type enzyme is instead placed under substrate-responsive [[dynamic-regulation]] (§4.3, p. 6; §7, p. 10) |
| Source wording | "the PobA enzyme (Y385F/T294A) from *P. aeruginosa* was confirmed to effectively convert PCA to GA" (§4.3, p. 6); "Through overexpression of CPL and 4-hydroxybenzoate hydroxylase (PobA) encoding genes, Okai et al. first developed a de novo PCA biosynthesis pathway from precursor 4-HBA" (§4.2, p. 6) |
| Classification rationale | `Rational design` (ingest inference): two defined substitutions that change substrate preference, reported as a confirmed design; the review states no library, screen or evolution round, so the label follows the character of the change rather than a stated method |

## Key Details

### Two reactions, one enzyme ([[li-2024-phenolic-acids]])

- **Wild type:** 4-HBA → PCA, the second step of the 4-HBA route to [[protocatechuic-acid]]. The review
  notes this route "only produced 1.1 g/L", and that the shorter 3-dehydroshikimate route was preferred
  (§4.2, p. 6).
- **Y385F/T294A:** PCA → GA, which is how [[gallic-acid]] is reached de novo (§4.3, p. 6).
- **In the autoregulatory circuit:** pobA sits with vanAB^opt and the transporter hcnK on the construct
  driven by the p-CA-responsive promoter P_padC, so the enzyme is expressed only when substrate is
  present (Fig. 3, p. 9; §7, p. 10).
- Deleting pobA is equally a strategy: the 4-HBA strains delete it to stop their product being consumed
  (Table 2, p. 3).

## Variants

| Variant | Mutations | Parent | Approach | Measured change | Conditions & scale | Source |
|---|---|---|---|---|---|---|
| PobA Y385F/T294A | Y385F, T294A | PobA (*P. aeruginosa*) | Rational design | converts PCA to GA; 1.3 g/L GA de novo with pathway overexpression | shake flasks, [[escherichia-coli]] | [[li-2024-phenolic-acids]] §4.3, p. 6; Table 2, p. 3 |
| PobA Y385F | Y385F | PobA | Rational design | 100 % yield of GA from p-CA; 97.9 % from FA; no titer printed | batch, [[escherichia-coli]] | [[li-2024-phenolic-acids]] Table 2, p. 3 |
| PobA^mut | not specified | PobA | Not stated | 2.7 mM/L GA from terephthalic acid at 92.5 % (mol/mol) | batch, [[escherichia-coli]] | [[li-2024-phenolic-acids]] Table 2, p. 3 |

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Gallic acid titer with the Y385F/T294A variant | 1.3 | g/L | [[escherichia-coli]] | flask | shake flasks; aroL, ppsA, tktA, aroG^fbr co-overexpressed | [[li-2024-phenolic-acids]] §4.3, p. 6 |
| Gallic acid yield from p-coumaric acid; from ferulic acid (Y385F) | 100; 97.9 | % | [[escherichia-coli]] | not stated | batch; no titer printed | [[li-2024-phenolic-acids]] Table 2, p. 3 |
| Protocatechuic acid titer via the 4-HBA route (wild type) | 1.1 | g/L | not stated | not stated | CPL and PobA overexpressed | [[li-2024-phenolic-acids]] §4.2, p. 6 |

## Relationships

- **catalyzes** [[4-hydroxybenzoic-acid]] → [[protocatechuic-acid]]; as the Y385F/T294A variant,
  [[protocatechuic-acid]] → [[gallic-acid]]
- **part-of** the [[shikimate-pathway]] branches to the hydroxybenzoic acid family
- **expressed-in** [[escherichia-coli]], [[pseudomonas-putida]]
- **used-in-process** the [[dynamic-regulation]] circuit of strain KT17

## Sources

- [[li-2024-phenolic-acids]] (`08 metabolic engineering phenolic acids.pdf`): §4.2, p. 6; §4.3, p. 6;
  §7, p. 10; Table 2, p. 3; Fig. 1, p. 4; Fig. 3, p. 9
