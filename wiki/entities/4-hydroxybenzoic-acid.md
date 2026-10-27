---
title: "4-Hydroxybenzoic acid"
type: entity
category: compound-metabolite
aliases: ["4-HBA"]
sources: [li-2024-phenolic-acids]
created: 2026-10-25
updated: 2026-10-26
---

# 4-Hydroxybenzoic acid

**Definition:** A member of the hydroxybenzoic acid family of [[phenolic-acid]]s, "considered a typical
phenolic acid" because of "the presence of carboxyl and hydroxyl groups on the benzene ring"
([[li-2024-phenolic-acids]] §4.1, p. 5); one hydroxyl at R3 on the shared skeleton (Table 1, p. 2).

## Key Details

### In [[li-2024-phenolic-acids]] (§4.1, pp. 5–6; Table 2, p. 3)

- **Uses and incumbent route:** "antiviral, antioxidative, and antimicrobial properties"; currently
  "manufactured by petrochemical methods, which are highly polluting and energy-wasting", with
  biotechnological production proposed as "a feasible alternative used in the food or pharmaceutical
  industry".
- **Route:** chorismate →(chorismate pyruvate lyase, CPL) 4-HBA (Fig. 1, p. 4). It is also the
  intermediate of one of the two routes to [[protocatechuic-acid]], via
  [[4-hydroxybenzoate-hydroxylase]].
- **Engineering:** overexpressing CPL and deleting the phenylalanine, tyrosine and tryptophan branches
  gave 12 g/L in [[escherichia-coli]]. In [[pseudomonas-putida]] KT2440, strain S6 added disruption of
  degradation and competing pathways, overexpression of ubiC and aroG^D146N and deletion of the glucose
  repressor hexR, for 1.7 g/L fed-batch.
- **Toxicity drove the review's best 4-HBA result** — 36.6 g/L, the highest of the four 4-HBA
  titres in Table 2 (1.7, 9.9, 19 and 36.6 g/L; count over Table 2, ingest observation)**:** "4-HBA is toxic to microorganisms. Therefore, selection of a
  platform that is more tolerant to 4-HBA, optimization of biosynthetic pathways …, and an aerobic
  growth-arrested bioprocess, were performed to enhance the 4-HBA titer to 36.6 g/L and yield to 41%
  (mol/mol)" in [[corynebacterium-glutamicum]].
- The review proposes solvent-resistance mechanisms, heterologous efflux pumps and
  [[adaptive-laboratory-evolution]] as the next steps.

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Titer | 12 | g/L | [[escherichia-coli]] | not stated | CPL overexpressed; Phe, Tyr, Trp branches deleted | [[li-2024-phenolic-acids]] §4.1, p. 6 |
| Titer, strain S6 | 1.7 | g/L | [[pseudomonas-putida]] KT2440 S6 | not stated | fed-batch, glucose; ΔpheA ΔtrpE ΔhexR ΔpobA; ubiC and aroG^D146N overexpressed; yield 18.1 % (mol/mol) | [[li-2024-phenolic-acids]] §4.1, p. 6; Table 2, p. 3 |
| Titer, highest reported here | 36.6 | g/L | [[corynebacterium-glutamicum]] | not stated | growth-arrested production, glucose; yield 41 % (mol/mol) | [[li-2024-phenolic-acids]] §4.1, p. 6; Table 2, p. 3 |
| Titer | 19 | g/L | [[corynebacterium-glutamicum]] | not stated | fed-batch, glucose; yield 9.7 % (mol/mol) | [[li-2024-phenolic-acids]] Table 2, p. 3 |
| Titer | 9.9 | g/L | *P. taiwanensis* | not stated | fed-batch, glycerol; yield 19.2 % (mol/mol) | [[li-2024-phenolic-acids]] Table 2, p. 3 |

Conditions beyond those printed (temperature, pH, time, medium) are not stated for any row
(ingest observation).

## Relationships

- **produced-by** [[shikimate-pathway]] via chorismate and chorismate pyruvate lyase
- **produced-by** [[escherichia-coli]], [[pseudomonas-putida]], [[corynebacterium-glutamicum]]
- **substrate-of** [[4-hydroxybenzoate-hydroxylase]], which converts it to [[protocatechuic-acid]]
- **is-a** [[phenolic-acid]] of the hydroxybenzoic acid family

## Sources

- [[li-2024-phenolic-acids]] (`08 metabolic engineering phenolic acids.pdf`): §4.1, pp. 5–6; §4.2, p. 6;
  Table 1, p. 2; Table 2, p. 3; Fig. 1, p. 4
