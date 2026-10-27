---
title: "α-Amylase"
type: entity
category: enzyme
aliases: ["alpha-amylase", "amylase"]
sources: [lu-2026-microbial-proteins]
engineering_approach: [Natural/unengineered]
created: 2026-10-23
updated: 2026-10-26
---

# α-Amylase

**Definition:** A starch-hydrolysing enzyme; amylases "rank as the second most widely produced enzymes
globally, with thermostable variants being particularly valuable for industrial applications"
([[lu-2026-microbial-proteins]] §2.5.2, p. 11).

## Profile

| Field | Value |
|---|---|
| EC number | not stated |
| Source organism | two cases: the hyperthermophilic α-amylase of *Pyrococcus furiosus*, produced in [[bacillus-subtilis]]; and a deep-sea-derived acid-resistant α-amylase, produced in [[komagataella-phaffii]] ([[lu-2026-microbial-proteins]] §2.5.2, p. 11) |
| Mutations | none stated; neither case alters the enzyme sequence (§2.5.2, p. 11) |
| Screening or selection method | screening of efficient signal peptides in the *P. pastoris* case; no screen in the *B. subtilis* case (§2.5.2, p. 11) |
| Library size | 31 chaperones and 11 vesicle transport factors were engineered in the *P. pastoris* case — a defined set, not a random library (§2.5.2, p. 11) |
| Rounds | not stated |
| Measured improvements | 3806.7 U/mL soluble activity in *B. subtilis*; 25,000 U/mL in *P. pastoris*, a 3.4-fold increase (§2.5.2, p. 11) |
| Approach combination | *B. subtilis*: coexpress the native PPIase chaperone via [[crispr-cas9]] genomic integration, then heat-treat the culture (90 °C, 15 min) and optimize fermentation. *P. pastoris*: screen signal peptides, add gene copies, then engineer the secretory machinery (31 chaperones, 11 vesicle transport factors) (§2.5.2, p. 11) |
| Source wording | "a multifaceted optimization strategy"; "screening of efficient signal peptides, multicopy integration, and engineering of 31 chaperones and 11 vesicle transport factors collectively increased production 3.4-fold" ([[lu-2026-microbial-proteins]] §2.5.2, p. 11) |
| Classification rationale | `Natural/unengineered`: both enzymes are wild-type sequences from their source organisms; all engineering is of the host, its chaperones and its secretion pathway (ingest inference) |

## Key Details

### Two routes, two hosts ([[lu-2026-microbial-proteins]] §2.5.2, p. 11; Table 1, p. 7)

- **[[bacillus-subtilis]], 3806.7 U/mL.** "Coexpression of the native chaperone peptidyl–prolyl
  cis–trans isomerase via Clustered Regularly Interspaced Short Palindromic Repeats-associated protein
  9 (CRISPR/Cas9) genomic integration, combined with culture heat treatment (90°C for 15 min) and
  fermentation optimization." The heat step exploits the enzyme's hyperthermophilic origin: it
  denatures host protein while the target survives (ingest inference).
- **[[komagataella-phaffii]], 25,000 U/mL in a 3-L bioreactor,** a 3.4-fold increase, from signal
  peptide screening, [[multicopy-integration]] and secretory-machinery engineering.
- The review's class verdict: *P. pastoris* achieved "exceptionally high titers for proteases
  (12,870 mg/L) and amylases (25,000 U/mL)", while *B. subtilis* "demonstrated strong potential for
  amylase production (3806.7 U/mL) through chaperone coexpression and heat treatment" (§2.5.3, p. 12).
  The two activity figures are not comparable: different enzymes, different assays, and no unit
  definition anywhere in the article (ingest observation;
  [[extracted/lu-2026-microbial-proteins/gaps.md|gaps]] item 8).

### Regulatory position

"The regulatory pathway for these enzymes is well-established, with multiple GRAS notifications granted
by the FDA, such as GRAS Notice (GRN) No. 1097 and GRAS Notice (GRN) No. 1011, confirming their safety
for use in food processes" (§2.5.2, p. 11). GRN 1011 covers an α-amylase from *Thermoactinomyces
vulgaris* expressed in *Bacillus subtilis* strain AR-651, and GRN 1097 a maltogenic α-amylase from
*Geobacillus stearothermophilus* expressed in *E. coli* (reference list, p. 25). Table 2 lists "Amylase
approved" for the United States (p. 21). See [[gras]], [[maltogenic-amylase]].

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Soluble activity of *Pyrococcus furiosus* α-amylase | 3806.7 | U/mL | [[bacillus-subtilis]] | not stated | PPIase coexpressed via CRISPR/Cas9 integration; heat treatment 90 °C, 15 min; fermentation optimization; unit not defined | [[lu-2026-microbial-proteins]] §2.5.2, p. 11; Table 1, p. 7 |
| Activity of a deep-sea acid-resistant α-amylase | 25,000 | U/mL | [[komagataella-phaffii]] | bench | 3-L bioreactor; signal-peptide screening, multicopy integration, 31 chaperones and 11 vesicle transport factors; unit not defined | [[lu-2026-microbial-proteins]] §2.5.2, p. 11; Table 1, p. 7 |
| Increase from that strategy | 3.4 | -fold | [[komagataella-phaffii]] | bench | baseline strain not described | [[lu-2026-microbial-proteins]] §2.5.2, p. 11 |

## Relationships

- **produced-by** [[bacillus-subtilis]], [[komagataella-phaffii]]
- **part-of** the processing and enabling class of [[alternative-protein]]
- **uses** [[chaperone-coexpression]], [[multicopy-integration]], [[crispr-cas9]], [[signal-peptide]]
- **catalyzes** starch hydrolysis
- **contrasts-with** [[maltogenic-amylase]]
- **regulated-by** [[gras]]

## Sources

- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §2.5.2, p. 11; §2.5.3, p. 12;
  Table 1, p. 7; Table 2, p. 21
