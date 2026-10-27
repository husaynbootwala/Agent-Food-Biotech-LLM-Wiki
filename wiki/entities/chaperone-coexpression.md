---
title: "Chaperone coexpression"
type: entity
category: engineering-method
aliases: ["folding helper coexpression", "chaperone engineering"]
sources: [lu-2026-microbial-proteins]
created: 2026-10-23
updated: 2026-10-26
---

# Chaperone coexpression

**Definition:** Expressing folding helpers alongside the target protein so that the host's secretory
machinery can keep up with it. It recurs more than any other single strategy in the review, appearing for
five different proteins in four hosts — *Aspergillus* (*awamori* and *oryzae*), [[komagataella-phaffii]],
[[bacillus-subtilis]] and [[escherichia-coli]] (count and ranking are ingest observations;
[[lu-2026-microbial-proteins]] §2.2.1–§2.5.3, pp. 8–12).

## Key Details

### Where it is used, and what it bought

| Target | Host | Helper coexpressed | Reported effect |
|---|---|---|---|
| [[thaumatin]] | *Aspergillus* (host disputed; see [[contradictions#thaumatin-host-awamori-vs-oryzae]]) | BiPA | 2- to 2.5-fold increase in secretion efficiency (§2.2.1, p. 8) |
| [[curculin]] | [[aspergillus-oryzae]] | glycosylated subunits, with UPR modulation | 2.0 mg/L achieved at all (§2.2.1, p. 9) |
| [[lysozyme]] | [[komagataella-phaffii]] | Hac1p (activating the [[unfolded-protein-response]]) | 437 → 520 mg/L; 61,900 → 78,600 U/mL (§2.4.2, p. 11) |
| [[lysozyme]] | [[komagataella-phaffii]] | Pdi1 and Ero1 | 220 → 340 mg/L in shake flask; 2340 mg/L after scale-up (§2.4.2, p. 11) |
| [[alpha-amylase]] | [[bacillus-subtilis]] | native peptidyl–prolyl cis–trans isomerase (PPIase), integrated by [[crispr-cas9]] | 3806.7 U/mL soluble activity (§2.5.2, p. 11) |
| [[alpha-amylase]] | [[komagataella-phaffii]] | 31 chaperones and 11 vesicle transport factors engineered | part of a 3.4-fold increase to 25,000 U/mL (§2.5.2, p. 11) |
| [[lipase]] | [[escherichia-coli]] Origami B | chaperone coexpression with a thioredoxin–CalB fusion | 61 U/mg (§2.5.3, p. 12; Table 1, p. 7) |

### What the pattern shows

- The helpers divide into **disulfide and redox machinery** (Pdi1, Ero1, thioredoxin fusion — used for
  the disulfide-rich targets lysozyme and CalB), **general ER folding capacity** (BiP/BiPA, and Hac1p,
  which switches on the whole unfolded-protein response rather than one chaperone), and
  **isomerases and trafficking** (PPIase; the 31-chaperone, 11-vesicle-factor sweep in
  *P. pastoris*) (ingest inference from the cases above).
- It is almost always combined with raising gene dosage; in the lysozyme and amylase cases
  [[multicopy-integration]] and chaperone coexpression are reported as one strategy, and the review
  does not separate their contributions (ingest observation).
- The *P. pastoris* amylase case is the only one of the five where the secretory machinery is
  engineered at scale rather than one helper at a time (ingest observation): "engineering of 31 chaperones and 11 vesicle transport factors"
  (§2.5.2, p. 11).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Thaumatin secretion efficiency, BiPA overexpression | 2- to 2.5 | -fold | *Aspergillus* (host disputed) | not stated | baseline not stated | [[lu-2026-microbial-proteins]] §2.2.1, p. 8 |
| Lysozyme titer, Hac1p coexpression | 437 → 520 | mg/L | [[komagataella-phaffii]] KM71H | not stated | with copy-number amplification | [[lu-2026-microbial-proteins]] §2.4.2, p. 11 |
| Lysozyme titer, Pdi1 and Ero1 coexpression | 220 → 340 | mg/L | [[komagataella-phaffii]] | flask | shake flask; six-copy construct | [[lu-2026-microbial-proteins]] §2.4.2, p. 11 |
| α-Amylase soluble activity, PPIase coexpression | 3806.7 | U/mL | [[bacillus-subtilis]] | not stated | plus heat treatment 90 °C, 15 min, and fermentation optimization | [[lu-2026-microbial-proteins]] §2.5.2, p. 11 |
| α-Amylase production, secretory-machinery engineering | 3.4 | -fold | [[komagataella-phaffii]] | bench | 3-L bioreactor; with signal-peptide screening and multicopy integration | [[lu-2026-microbial-proteins]] §2.5.2, p. 11 |

## Relationships

- **improves** secretion and soluble yield of [[thaumatin]], [[curculin]], [[lysozyme]],
  [[alpha-amylase]], [[lipase]]
- **uses** [[unfolded-protein-response]], [[crispr-cas9]] (to integrate the helper gene)
- **used-in-process** [[precision-fermentation]]
- **contrasts-with** [[multicopy-integration]] (raises dosage rather than folding capacity; the two
  are usually combined)
- **used-by** [[komagataella-phaffii]], [[bacillus-subtilis]], [[aspergillus-oryzae]],
  [[escherichia-coli]]

## Sources

- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §2.2.1, pp. 8–9; §2.4.2, p. 11;
  §2.5.2, p. 11; §2.5.3, p. 12; Table 1, pp. 5–7
