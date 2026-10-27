---
title: "Multidimensional heuristic process"
type: entity
category: engineering-method
aliases: ["MHP"]
sources: [chen-2020-terpenoid-flavor]
created: 2026-10-27
updated: 2026-10-27
---

# Multidimensional heuristic process

**Definition:** A stepwise strategy for tuning many pathway genes at once when exhaustive combination
is impossible: "It is nearly impossible to fine-tune all the genes simultaneously with high
resolution. The multidimensional heuristic process (MHP)" is the review's named answer
([[chen-2020-terpenoid-flavor]] §Transcriptional Control, p. 6).

## Key Details

### In [[chen-2020-terpenoid-flavor]]

- **The problem it addresses is combinatorial.** Tuning "expression levels and balance the lengthy
  biosynthetic pathway requires simultaneous probing of all the synthetic genes at various continuous
  levels of genetic expressions", across pathways that "usually comprise[] more than 10 enzymatic
  steps" (§Transcriptional Control, pp. 5–6).
- **It is named in three Table 2 rows**: α-ionone at 480 mg/L, lycopene at 1500 mg/L and astaxanthin
  at 320 mg/L, all in *E. coli*, two of them qualified as "with transcription and translation control"
  (count of Table 2 rows naming the method, p. 3; ingest observation). Two further rows — β-ionone at
  500 mg/L and viridiflorol at 25.7 g/L — read "modular metabolic engineering with transcription and
  translation control" instead; the review never equates the two names, so they are not counted here
  (ingest observation).
- **It pairs transcriptional with translational control** rather than choosing between them, which is
  how the review's two middle tiers (Fig. 3, p. 4) are meant to be used together.
- **The review gives it no procedure.** No number of rounds, no library size, no selection criterion
  and no decision rule appear; it is named and credited with results, not described
  (§Transcriptional Control, pp. 5–6; Table 2, p. 3; ingest observation).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| α-Ionone titer | 480 | mg/L | [[escherichia-coli]] | not stated | glucose; with transcription and translation control | [[chen-2020-terpenoid-flavor]] Table 2, p. 3 |
| β-Ionone titer (as "modular metabolic engineering") | 500 | mg/L | [[escherichia-coli]] | not stated | glucose; with transcription and translation control | [[chen-2020-terpenoid-flavor]] Table 2, p. 3 |
| Lycopene titer | 1500 | mg/L | [[escherichia-coli]] | not stated | glucose | [[chen-2020-terpenoid-flavor]] Table 2, p. 3 |
| Astaxanthin titer | 320 | mg/L | [[escherichia-coli]] | not stated | glucose; with transcription and translation control | [[chen-2020-terpenoid-flavor]] Table 2, p. 3 |

## Relationships

- **part-of** [[metabolic-engineering]]
- **improves** [[titer]]
- **uses** [[promoter]], [[ribosome-binding-site]]
- **used-by** [[alpha-ionone]], [[beta-ionone]], [[lycopene]], [[astaxanthin]]
- **contrasts-with** [[design-build-test-learn-cycle]] (the automated iteration the review's outlook
  calls for, against this hand-guided search)

## Sources

- [[chen-2020-terpenoid-flavor]] (`12 terpenoid flavor and fragrance.pdf`): §Transcriptional Control,
  p. 5; Table 2, p. 3
