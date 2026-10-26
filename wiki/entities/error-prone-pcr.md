---
title: "Error-prone PCR"
type: entity
category: engineering-method
aliases: ["epPCR", "random mutagenesis"]
sources: [ullah-2026-enzyme-engineering]
created: 2026-10-26
updated: 2026-10-26
---

# Error-prone PCR

**Definition:** The standard way of generating random mutations for [[directed-evolution]]: "techniques
such as random mutagenesis use error-prone PCR to introduce mutations throughout the enzyme's structure"
([[ullah-2026-enzyme-engineering]] §2.2, pp. 3–5).

## Key Details

### In [[ullah-2026-enzyme-engineering]] (§2.2, pp. 3–5; Table 1, p. 4)

- **Its place in the cycle.** Directed evolution "relies entirely on the generation of enzyme libraries
  through the randomization and/or recombination of the corresponding DNA, followed by iterative rounds
  of screening or selection"; error-prone PCR supplies the randomization and [[dna-shuffling]] the
  recombination (§2.2, pp. 3–5).
- **It mutates without a target,** "throughout the enzyme's structure", which is what lets directed
  evolution work "guided by very limited structural information" and find "unexpected mutations"
  acting through folding kinetics, conformational flexibility or protein dynamics (§2.2, p. 5).
- **Table 1 lists it first** among directed evolution's key methods, as "epPCR", alongside DNA
  shuffling, StEP, SCHEMA recombination, FACS and droplet microfluidics (Table 1, p. 4).
- **The cost of randomness** is the low hit rate it produces: "The efficiency per round of evolution is
  often low (typically 0.1−1% of beneficial mutations per round), requiring multiple iterations" (§2.2,
  p. 5), which is why libraries of 10⁶−10⁹ variants and [[high-throughput-screening]] are needed
  (Table 1, p. 4).
- The review cites two protocol chapters for the technique itself, "Random mutagenesis by error-prone
  PCR" and "Generating mutant libraries using error-prone PCR" (references 91 and 92, p. 15).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Beneficial mutations per round of directed evolution | 0.1−1 | % | n/a | in vitro | stated as typical; the hit rate this mutagenesis produces | [[ullah-2026-enzyme-engineering]] §2.2, p. 5 |
| Library size of directed evolution | Very large (10⁶−10⁹) | variants | n/a | in vitro | as tabulated against other strategies | [[ullah-2026-enzyme-engineering]] Table 1, p. 4 |

## Relationships

- **part-of** [[directed-evolution]]
- **used-by** [[high-throughput-screening]], which must sort the libraries it produces
- **contrasts-with** [[site-directed-mutagenesis]] (targeted single changes) and
  [[saturation-mutagenesis]] (randomization confined to chosen positions)
- **contrasts-with** [[dna-shuffling]], the recombination half of the same strategy

## Sources

- [[ullah-2026-enzyme-engineering]] (`10 AI driven biocatalyst design.pdf`): §2.2, pp. 3–5; Table 1,
  p. 4; references 91–92, p. 14
