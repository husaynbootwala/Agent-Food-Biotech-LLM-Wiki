---
title: "Phenylalanine ammonia lyase"
type: entity
category: enzyme
aliases: ["PAL"]
sources: [li-2024-phenolic-acids]
engineering_approach: [Natural/unengineered]
created: 2026-10-25
updated: 2026-10-25
---

# Phenylalanine ammonia lyase

**Definition:** The enzyme that makes [[cinnamic-acid]] from L-phenylalanine: "Natural CNA is
biosynthesized from L-phenylalanine, a primary aromatic amino acid in the shikimate pathway, under
catalysis of phenylalanine ammonia lyase (PAL)" ([[li-2024-phenolic-acids]] §5.1, p. 7).

## Profile

| Field | Value |
|---|---|
| EC number | not stated |
| Source organism | *Streptomyces maritimus* for the 6.9 g/L *E. coli* strain; *Arabidopsis thaliana* for the *P. taiwanensis* VLB120 strain ([[li-2024-phenolic-acids]] §5.1, p. 7) |
| Mutations | none reported; the enzyme is used as found |
| Screening or selection method | n/a (no variant library) |
| Library size | n/a |
| Rounds | n/a |
| Measured improvements | 6.9 g/L cinnamic acid in [[escherichia-coli]] YHP05 and 33.5 mM in *P. taiwanensis* VLB120 on glycerol; in both cases the gain is attributed to the host and process, not to the enzyme (§5.1, p. 7) |
| Approach combination | the *S. maritimus* PAL was put on an expression plasmid under the P_trc [[promoter]] and electroporated into a phenylalanine-overproducing host, then fed-batch with casamino acid; the *A. thaliana* PAL came last in a programme of rate-limiting-enzyme overexpression, competing-pathway disruption, feedback relief and efflux-pump integration (§5.1, p. 7) |
| Source wording | "Bang et al. constructed an efficient expression plasmid containing heterologous PAL from *Streptomyces maritimus*, which featured catalytic activity under the control of promoter P_trc" (§5.1, p. 7) |
| Classification rationale | `Natural/unengineered`: both uses are wild-type enzymes expressed heterologously; no mutation or design is reported (unambiguous) |

## Key Details

### In [[li-2024-phenolic-acids]] (§5.1, p. 7)

- PAL is the committed step out of the phenylalanine pool, the counterpart of
  [[tyrosine-ammonia-lyase]] on the tyrosine side (Fig. 2, p. 5).
- **Host tolerance mattered more than the enzyme.** In *P. taiwanensis* VLB120 the engineering that
  accompanied PAL included "host tolerance engineering through genome integration of the efflux pump
  encoding the ttg operon" — an answer to the product toxicity the review treats as the field's binding
  constraint (§5.1, p. 7; §7, p. 10).
- **An alternative route exists without PAL:** phenyllactate dehydratase from *Clostridium sporogenes*
  converts phenyllactate to cinnamic acid, giving 1.7 g/L (§5.1, p. 7).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Cinnamic acid titer, PAL from *S. maritimus* | 6.9 | g/L | [[escherichia-coli]] YHP05 | bench | 2 L fermenter, fed-batch with casamino acid; P_trc promoter | [[li-2024-phenolic-acids]] §5.1, p. 7 |
| Cinnamic acid titer, PAL from *A. thaliana* | 33.5 | mM | *P. taiwanensis* VLB120 | not stated | fed-batch, glycerol as sole carbon source; ttg efflux pump integrated | [[li-2024-phenolic-acids]] §5.1, p. 7 |

## Relationships

- **catalyzes** L-phenylalanine → [[cinnamic-acid]]
- **part-of** the [[shikimate-pathway]]'s phenylalanine branch
- **expressed-in** [[escherichia-coli]]
- **contrasts-with** [[tyrosine-ammonia-lyase]] (the tyrosine-branch counterpart)

## Sources

- [[li-2024-phenolic-acids]] (`08 metabolic engineering phenolic acids.pdf`): §5.1, p. 7; Table 2, p. 3;
  Fig. 2, p. 5
