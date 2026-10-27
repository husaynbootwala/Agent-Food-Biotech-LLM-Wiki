---
title: "AllerStat"
type: entity
category: computational-model
aliases: []
sources: [du-2024-plm4alg]
model_class: [Statistical]
validation: [computational only]
code_or_weights_available: [none]
created: 2026-10-27
updated: 2026-10-27
---

# AllerStat

**Definition:** A 2023 allergenicity predictor trained on a markedly imbalanced data set, and the third model
[[du-2024-plm4alg]] re-fitted against; it is the clearest case in Table 2 of a respectable AUC sitting beside a
poor MCC (Table 2, p. 5).

## Profile

| Field | Value |
|---|---|
| Architecture | not described in [[du-2024-plm4alg]]; it appears only as a Table 2 row and in the re-fit comparison |
| Task | binary allergenicity prediction |
| Inputs | protein sequences |
| Outputs | an allergenic / non-allergenic call |
| Performance | AUC 0.878 and MCC 0.4495; ACC, Sn and Sp reported as `N/A` (Table 2, p. 5) |
| Code or weights | Table 2 records "web server working: no" (p. 5); nothing further is stated |
| Training data | its own data set, whose size [[du-2024-plm4alg]] gives in Table 2 (p. 5); the sequences themselves are not described here |
| Validation details | computational only. [[du-2024-plm4alg]] reports its published metrics as given and re-fits its own models on this data set where it was available online (§Comparison…, p. 6) |
| Source wording | the Table 2 row and, where the body text discusses it, §Comparison with Existing Methods (pp. 6–7) |
| Classification rationale | `Statistical` on the description [[du-2024-plm4alg]] gives; this wiki has only that one source for the model, so the value rests on a comparator row rather than on the model's own paper (ingest inference) |

## Key Details

### In [[du-2024-plm4alg]]

- **Its data set is imbalanced about eight to one** (18 906 ÷ 2248 = 8.4; ingest observation): "2248 allergenic sequences and 18 906
  nonallergenic sequences for AllerStat" (Table 2 footnote c, p. 5).
- **Which is visible in its metrics.** It reports an AUC of 0.878 and an MCC of 0.4495, with ACC, Sn
  and Sp all `N/A` (Table 2, p. 5) — the pairing [[matthews-correlation-coefficient]] exists to
  expose (ingest inference).
- **pLM4Alg re-fitted on its data set reached an AUC of 96.8–97.7%** against AllerStat's 87.8%
  (§Comparison…, p. 6).
- Table 2 records "web server working: no" for it, as for five of the nine comparators (count of the
  web-server column of Table 2; ingest observation) (p. 5).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| AUC | 0.878 | dimensionless | n/a (sequence classifier) | in silico | 21 154-sequence imbalanced set | [[du-2024-plm4alg]] Table 2, p. 5 |
| MCC | 0.4495 | dimensionless | n/a | in silico | as above | [[du-2024-plm4alg]] Table 2, p. 5 |
| Data set composition | 2248 allergenic; 18 906 non-allergenic | sequences | n/a | in silico | imbalance stated in Table 2 footnote c | [[du-2024-plm4alg]] Table 2, p. 5 |
| pLM4Alg AUC on this model's data set | 96.8–97.7 | % | n/a | in silico | re-fitted | [[du-2024-plm4alg]] §Comparison…, p. 6 |

## Relationships

- **contrasts-with** [[plm4alg]]
- **used-in-process** [[allergenicity-assessment]]
- **measured-by** [[matthews-correlation-coefficient]], [[area-under-the-curve]]
- **trained-on** [[allergen-database]]

## Sources

- [[du-2024-plm4alg]] (`14 pLM4alg allergenic proteins.pdf`): Table 2, p. 5; §Comparison with Existing Methods, pp. 6–7
