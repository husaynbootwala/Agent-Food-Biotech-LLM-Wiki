---
title: "PET hydrolase"
type: entity
category: enzyme
aliases: ["PET hydrolases"]
sources: [shi-2026-ai-enzyme-engineering]
engineering_approach: [Natural/unengineered]
created: 2026-10-25
updated: 2026-10-25
---

# PET hydrolase

**Definition:** The enzyme class the review uses to show machine-learning discovery rather than design:
"Norton-Baker et al. demonstrated this by discovering over 400 novel PET hydrolases from metagenomic
diversity" ([[shi-2026-ai-enzyme-engineering]] §3.5.2, p. 9).

## Profile

| Field | Value |
|---|---|
| EC number | not stated |
| Source organism | not identified individually; the enzymes come from "metagenomic diversity" (§3.5.2, p. 9) |
| Mutations | n/a (none — these are natural enzymes found by search, not variants made by engineering) (§3.5.2, p. 9) |
| Screening or selection method | an ML pipeline that "learned the “functional signatures” of plastic degradation", set against "traditional HMM/BLAST searches limited to known folds"; over 200 of the candidates were then validated as active (§3.5.2, p. 9; Table 2, p. 7) |
| Library size | 400+ candidates identified from metagenomes (§3.5.2, p. 9; Table 2, p. 7) |
| Rounds | "iterative ML-guided discovery", number of iterations not stated (Table 2, p. 7) |
| Measured improvements | n/a (no variant is improved); the reported outcome is discovery — "identified 400+ candidates; >200 validated active candidates" (Table 2, p. 7) |
| Approach combination | one pipeline: learn functional signatures from known sequences, search metagenomes with them, then validate experimentally (§3.5.2, p. 9) |
| Source wording | "Unlike traditional HMM/BLAST searches limited to known folds, their ML pipeline learned the “functional signatures” of plastic degradation, enabling the identification of enzymes with entirely different architectures that perform the same chemistry." (§3.5.2, p. 9) |
| Classification rationale | `Natural/unengineered`: the enzymes are wild-type sequences discovered in metagenomes; no mutation, variant or design is reported, and the AI acts as a search method rather than a design method (ingest inference) |

## Key Details

### In [[shi-2026-ai-enzyme-engineering]] (§3.5.2, p. 9; Table 2, p. 7)

- **The point of the case is architecture-independence:** the pipeline found "enzymes with entirely
  different architectures that perform the same chemistry", which homology search could not reach
  (§3.5.2, p. 9).
- **It is the review's example of "Data-Informed Discovery vs Template-Based Design"**, one of the three
  transitions it reads from its case table (§3.5.2, p. 9).
- **The hit rate is unusually well reported:** 400+ candidates, of which more than 200 were validated
  active (Table 2, p. 7) — in contrast to the de novo design hit rates the review calls "often <5%"
  (§4.6, pp. 9–10; ingest observation).
- **The application is outside food:** "plastic waste depolymerization" (Table 2, p. 7). Table 3 records
  the method's general limitation as "needs HTP validation data", with HTP not expanded in the source
  (Table 3, p. 8).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Novel PET hydrolases identified from metagenomes | over 400 | count | not stated (metagenomic diversity) | in silico | ML pipeline trained on functional signatures of plastic degradation | [[shi-2026-ai-enzyme-engineering]] §3.5.2, p. 9; Table 2, p. 7 |
| Candidates validated as active | >200 | count | not stated (metagenomic diversity) | in vitro | validation assay not described | [[shi-2026-ai-enzyme-engineering]] Table 2, p. 7 |

## Relationships

- **is-a** enzyme class discovered by ML-guided metagenome mining rather than engineered
- **uses** [[machine-learning]] for functional-signature search
- **contrasts-with** [[de-novo-protein-design]] (creation rather than discovery), whose reported hit
  rates are far lower in this review

## Sources

- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §3.5.2, p. 9; §4.6, pp. 9–10;
  Table 2, p. 7; Table 3, p. 8
