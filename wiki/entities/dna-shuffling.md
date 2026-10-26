---
title: "DNA shuffling"
type: entity
category: engineering-method
aliases: []
sources: [ullah-2026-enzyme-engineering]
created: 2026-10-26
updated: 2026-10-26
---

# DNA shuffling

**Definition:** The recombination half of [[directed-evolution]]: "DNA shuffling generates a greater
variety of enzymes by combining multiple desirable mutations into a single nucleic acid sequence"
([[ullah-2026-enzyme-engineering]] §2.2, pp. 3–5).

## Key Details

### In [[ullah-2026-enzyme-engineering]] (§2.2, pp. 3–5; Table 1, p. 4)

- **Recombination, not mutation.** Where [[error-prone-pcr]] introduces new changes at random, shuffling
  recombines changes that already exist, so the two together supply "the randomization and/or
  recombination of the corresponding DNA" on which directed evolution "relies entirely" (§2.2,
  pp. 3–5).
- **It feeds the same iterative loop:** "After each mutagenesis cycle, automated testing systems are
  used to screen the activity, stability, and desired characteristics of the enzymes. The clones that
  are overexpressed and possess desirable characteristics are used as templates and are then subjected
  to cycles of mutagenesis, thereby accumulating desirable mutations" (§2.2, p. 5). See
  [[high-throughput-screening]].
- **Table 1 groups it with the other recombination methods** of directed evolution — "epPCR; DNA
  shuffling; StEP; SCHEMA recombination; FACS; droplet microfluidics" — under library sizes of
  10⁶−10⁹ and "Low (no structure required)" prior knowledge (Table 1, p. 4).
- Combining mutations is how a campaign accumulates gains despite a per-round hit rate of "0.1−1% of
  beneficial mutations" (§2.2, p. 5; ingest inference from the two statements).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Library size of directed evolution | Very large (10⁶−10⁹) | variants | n/a | in vitro | as tabulated against other strategies | [[ullah-2026-enzyme-engineering]] Table 1, p. 4 |

## Relationships

- **part-of** [[directed-evolution]]
- **contrasts-with** [[error-prone-pcr]] (recombining existing mutations versus creating new ones)
- **used-by** [[high-throughput-screening]], which selects the recombinants worth keeping

## Sources

- [[ullah-2026-enzyme-engineering]] (`10 AI driven biocatalyst design.pdf`): §2.2, pp. 3–5; Table 1,
  p. 4
