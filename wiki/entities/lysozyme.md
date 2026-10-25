---
title: "Lysozyme"
type: entity
category: enzyme
aliases: ["HLY", "human lysozyme", "hLYZ"]
sources: [lu-2026-microbial-proteins]
engineering_approach: [Natural/unengineered]
created: 2026-10-23
updated: 2026-10-23
---

# Lysozyme

**Definition:** "A safe antimicrobial enzyme that hydrolyzes β-1,4-glycosidic linkages in bacterial
peptidoglycan, leading to cell lysis"; human lysozyme (HLY) "exhibits a threefold higher bactericidal
activity and thermal stability than egg-derived lysozyme"
([[lu-2026-microbial-proteins]] §2.4.2, p. 11).

## Profile

| Field | Value |
|---|---|
| EC number | not stated |
| Source organism | human (HLY), expressed in [[komagataella-phaffii]]; compared with egg-derived lysozyme ([[lu-2026-microbial-proteins]] §2.4.2, p. 11) |
| Mutations | none: the enzyme sequence is unaltered. Every reported gain comes from gene copy number and host folding capacity, not from residue changes (§2.4.2, p. 11) |
| Screening or selection method | not stated; constructs were built rather than screened (§2.4.2, p. 11) |
| Library size | n/a (no library) |
| Rounds | n/a (no iterative selection) |
| Measured improvements | 437 → 520 mg/L and 61,900 → 78,600 U/mL with copy-number amplification and Hac1p coexpression; a six-copy construct gave 220 mg/L, rising to 340 mg/L with Pdi1 and Ero1 coexpression and to 2340 mg/L (1.76 × 10⁵ U/mL, ∼2.3-fold over single-copy) in a 5-L bioreactor (§2.4.2, p. 11; see Quantitative Data) |
| Approach combination | two host-side levers used together: raise gene dosage ([[multicopy-integration]]), then raise folding and secretion capacity by coexpressing Hac1p to activate the [[unfolded-protein-response]], or the chaperones Pdi1 and Ero1; finally scale up by high-density fermentation (§2.4.2, p. 11) |
| Source wording | "copy-number amplification and activation of the unfolded protein response via Hac1p coexpression"; "coexpression of Pdi1 and Ero1 further enhanced production" ([[lu-2026-microbial-proteins]] §2.4.2, p. 11) |
| Classification rationale | `Natural/unengineered`: the protein itself is wild-type human lysozyme throughout. The engineering is of the host and the expression cassette, which the §0 vocabulary places under the organism's `engineering_approach`, not the enzyme's (ingest inference) |

## Key Details

### Production in [[komagataella-phaffii]] ([[lu-2026-microbial-proteins]] §2.4.2, p. 11)

- In strain KM71H, "copy-number amplification and activation of the unfolded protein response via Hac1p
  coexpression increased HLY secretion from 437 mg/L and 61,900 U/mL to 520 mg/L and 78,600 U/mL".
- A separate line: "an optimized six-copy construct (opt-hLYZ-6C) reached 220 mg/L and 14,680 U/mL in
  shake-flask culture, and coexpression of Pdi1 and Ero1 further enhanced production to 340 mg/L and
  21,200 U/mL. High-density fermentation of the engineered strain in a 5-L bioreactor yielded 2340 mg/L
  and 1.76 × 10⁵ U/mL, representing ∼2.3-fold improvements compared to the single-copy strain."
- The review's class verdict puts lysozyme with [[lactoferrin]] as proof that *P. pastoris* "offers
  high-yield secretory expression, eukaryotic PTMs, and established regulatory pathways" (§2.4.2,
  p. 11).

### Regulatory position and the allergen label ([[lu-2026-microbial-proteins]] §2.4.2, p. 11)

- GRAS in the United States (GRAS Notice (GRN) No. 853) "for use as an enzyme in the production of
  ingredients produced by microbial PF such as xanthan gum, gellan gum, and yeast extracts to assist in
  the removal of cellular debris"; §4.5.2.2 (p. 22) adds "for use in cheese". The GRAS notice names
  *Trichoderma reesei* as the production organism (reference list, p. 26) — a host the body text does
  not mention for lysozyme (ingest observation). See [[trichoderma-reesei]], [[gras]].
- "Due to the allergenic potential of lysozyme, the FDA has concluded that 'egg white lysozyme'
  labeling is mandatory for bulk and packaged foods containing lysozyme." This is the review's one
  worked example of an allergen-driven labeling rule surviving a change of production organism. See
  [[allergenicity-assessment]].
- Table 2 lists "Lysozyme approved" for the United States only (p. 21).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Titer, copy-number amplification + Hac1p | 520 | mg/L | [[komagataella-phaffii]] KM71H | not stated | from 437 mg/L before the modification | [[lu-2026-microbial-proteins]] §2.4.2, p. 11; Table 1, p. 7 |
| Activity at that titer | 78,600 | U/mL | [[komagataella-phaffii]] KM71H | not stated | from 61,900 U/mL; unit not defined by the article | [[lu-2026-microbial-proteins]] §2.4.2, p. 11 |
| Titer, six-copy construct opt-hLYZ-6C | 220 | mg/L | [[komagataella-phaffii]] | flask | shake flask; 14,680 U/mL | [[lu-2026-microbial-proteins]] §2.4.2, p. 11 |
| Titer, with Pdi1 and Ero1 coexpression | 340 | mg/L | [[komagataella-phaffii]] | flask | shake flask; 21,200 U/mL | [[lu-2026-microbial-proteins]] §2.4.2, p. 11 |
| Titer, high-density fermentation | 2340 | mg/L | [[komagataella-phaffii]] | bench | 5-L bioreactor; 1.76 × 10⁵ U/mL; ∼2.3-fold over single-copy | [[lu-2026-microbial-proteins]] §2.4.2, p. 11; Table 1, p. 7 |
| Bactericidal activity and thermal stability of human vs. egg lysozyme | threefold | higher | n/a (purified enzyme) | not stated | no assay conditions given | [[lu-2026-microbial-proteins]] §2.4.2, p. 11 |
| Permitted use | GRAS | n/a (regulatory status) | n/a | not stated | GRAS Notice (GRN) No. 853; debris removal in PF ingredient production, and cheese | [[lu-2026-microbial-proteins]] §2.4.2, p. 11; §4.5.2.2, p. 22 |

Table 1 lists two *P. pastoris* entries in the host cell of the lysozyme row against a single secretion
value ("Yes"), so the table alone does not say whether both studies secreted
([[extracted/lu-2026-microbial-proteins/gaps.md|gaps]] item 6).

## Relationships

- **produced-by** [[komagataella-phaffii]]
- **part-of** the nutritional and functional class of [[alternative-protein]]
- **uses** [[unfolded-protein-response]], [[chaperone-coexpression]], [[multicopy-integration]]
- **catalyzes** hydrolysis of β-1,4-glycosidic linkages in bacterial peptidoglycan
- **used-in-process** cheese production and debris removal in [[precision-fermentation]]
- **regulated-by** [[gras]], [[allergenicity-assessment]]

## Sources

- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §2.4.2, p. 11; §4.5.2.2, p. 22;
  Table 1, p. 7; Table 2, p. 21
