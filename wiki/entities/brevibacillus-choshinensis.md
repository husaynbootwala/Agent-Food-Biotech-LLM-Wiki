---
title: "Brevibacillus choshinensis"
type: entity
category: organism-strain
aliases: ["B. choshinensis"]
sources: [lu-2026-microbial-proteins]
engineering_approach: [Heterologous expression]
created: 2026-10-23
updated: 2026-10-23
---

# Brevibacillus choshinensis

**Definition:** A bacterial production host that "has demonstrated superior efficiency for RLP
production", secreting Rec1 resilin "regardless of signal peptide type"
([[lu-2026-microbial-proteins]] §2.6.2, p. 13).

## Profile

| Field | Value |
|---|---|
| Species | *Brevibacillus choshinensis*; the review writes it in full once and *B. choshinensis* in Table 1 ([[lu-2026-microbial-proteins]] §2.6.2, p. 13; Table 1, p. 8) |
| Food role | production host for a special functional protein ([[resilin-like-protein]]), whose food uses the review describes as prospective; no food-grade or GRAS status is claimed for the organism (§2.6.2, p. 13) |
| Parent strain | not stated (Table 1, p. 8) |
| Genetic modifications | expression of the Rec1 resilin gene; no host modification is described, and secretion was obtained "regardless of signal peptide type" (§2.6.2, p. 13) |
| Products | Rec1 resilin, 530 mg/L, extracellular (§2.6.2, p. 13; Table 1, p. 8) |
| Approach combination | process rather than genetics: jar fermenter cultivation under pH control, then a "simplified, column-free purification protocol employing ammonium sulfate and ethanol precipitation" (§2.6.2, p. 13) |
| Source wording | "A streamlined production process utilizing *Brevibacillus choshinensis* as an expression host has demonstrated superior efficiency for RLP production. This system achieved extracellular secretion of Rec1 resilin regardless of signal peptide type, with jar fermenter cultivation under pH control yielding 530 mg/L, surpassing productivities reported in other host systems" ([[lu-2026-microbial-proteins]] §2.6.2, p. 13) |
| Classification rationale | `Heterologous expression`: a foreign gene expressed in an unmodified host, with the gains coming from cultivation and purification (ingest inference) |

## Key Details

- **Secretion without signal-peptide engineering.** Everywhere else in this review the signal peptide
  is a lever that has to be pulled — the α-Mat V50A mutant for [[soy-leghemoglobin]], Sec-pathway
  sequence selection for [[silk-protein]] in [[bacillus-megaterium]], signal-peptide engineering for
  [[protease]] in [[escherichia-coli]], screening for the *P. pastoris* α-amylase. Here secretion
  worked "regardless of signal peptide type" (ingest observation). See [[signal-peptide]].
- **Column-free purification.** Ammonium sulfate and ethanol precipitation sufficed to recover
  functional protein, which was then "fabricated into ring-shaped 3D hydrogels while maintaining
  their elastic properties" — in a review that calls downstream processing "a major cost driver" and
  chromatography unavoidable for high purity (§3.5, p. 17), this is the exception it holds up. See
  [[downstream-processing]], [[isoelectric-precipitation]].
- The review's verdict: "Brevibacillus provides advantages for RLP production with simplified
  processing" (§2.6.2, p. 13).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Titer of Rec1 resilin | 530 | mg/L | [[brevibacillus-choshinensis]] | bench | jar fermenter under pH control; extracellular secretion | [[lu-2026-microbial-proteins]] §2.6.2, p. 13; Table 1, p. 8 |

## Relationships

- **produces** [[resilin-like-protein]]
- **used-in-process** [[precision-fermentation]], [[downstream-processing]]
- **contrasts-with** [[bacillus-megaterium]], [[escherichia-coli]] (the other special-functional-protein
  hosts)

## Sources

- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §2.6.2, p. 13; §3.5, p. 17;
  Table 1, p. 8
