---
title: "Cytochrome P450"
type: entity
category: enzyme
aliases: ["CYP", "CYPs", "P450", "CYP450 BM3"]
sources: [chen-2020-terpenoid-flavor]
engineering_approach: [Rational design, Natural/unengineered]
created: 2026-10-27
updated: 2026-10-27
---

# Cytochrome P450

**Definition:** The oxidative enzyme class used to functionalize terpene hydrocarbons: "The terpene
hydrocarbon backbone can be functionalized with oxidative enzymes such as cytochrome P450 (CYPs). CYPs
activate the inert structure and provide a handle for further structural diversification"
([[chen-2020-terpenoid-flavor]] §Diversification of Terpenoid Structures, p. 4).

## Profile

| Field | Value |
|---|---|
| EC number | not stated |
| Source organism | *Bacillus* for the one named enzyme — "the bacillus CYP450 BM3" ([[chen-2020-terpenoid-flavor]] §Diversification…, p. 4) |
| Mutations | none given. BM3 "has been modified to hydroxylate α- and β-ionone" with no residue, substitution or method stated (§Diversification…, p. 4) |
| Screening or selection method | not stated |
| Library size | not stated |
| Rounds | not stated |
| Measured improvements | none quantified. The reported outcome is a new activity — hydroxy-ionones — not a fold-change (§Diversification…, p. 4) |
| Approach combination | n/a; a single modification is mentioned without a described workflow |
| Source wording | "CYPs are versatile enzymes" that "can be tailored to oxidize a variety of non-natural substrates" and, for example, "the bacillus CYP450 BM3 has been modified to hydroxylate α- and β-ionone" and so gives "an alternative synthetic route to produce hydroxy-ionones" (§Diversification…, pp. 4–5; the first sentence runs across the page break) |
| Classification rationale | `Rational design` is used because the review says the enzyme "has been modified" toward a named substrate, implying a designed change, but it names no mutation or method, so the value is weakly supported; `Natural/unengineered` covers the wider class as discussed. The review itself uses neither term (ingest inference) |

## Key Details

### In [[chen-2020-terpenoid-flavor]]

- **It is the step after the synthase**, turning an inert terpene skeleton into something that can be
  derivatized further — the review's bridge from hydrocarbon products to oxygenated flavour compounds
  (§Diversification…, p. 4).
- **Its host problem decides the host choice.** "Functional expression of CYPs in *E. coli* is
  difficult, because these enzymes are membrane-bound; significant engineering has been put forth to
  overcome the short-comings. Instead of *E. coli*, *S. cerevisiae* would be a preferred host to
  overexpress CYPs, although a great deal of optimization of the redox partners is still required"
  (§Diversification…, p. 5). *("short-comings" is as printed, within one line.)*
- **The review's one co-culture proposal is built around it.** "An interesting approach is to coculture
  *E. coli* and *S. cerevisiae* and to take advantage of unique properties and functions of both
  microorganisms. The division-of-labor method has led to successful production of dioxygenated taxol
  precursor and nootkatone" (§Diversification…, p. 5) — one of the two places the review steps outside a
  single-organism factory (scan of the thirteen-page article; ingest observation).

## Quantitative Data

No quantitative result is reported for this enzyme class in [[chen-2020-terpenoid-flavor]]: the
hydroxy-ionone work, the *E. coli* expression difficulty and the co-culture examples are all reported
without numbers (ingest observation).

## Relationships

- **catalyzes** the oxidation of terpene hydrocarbons to oxygenated derivatives
- **expressed-in** [[saccharomyces-cerevisiae]] (preferred), [[escherichia-coli]] (difficult)
- **part-of** [[terpenoid]] biosynthesis
- **uses** [[alpha-ionone]], [[beta-ionone]] as substrates (to hydroxy-ionones)

## Sources

- [[chen-2020-terpenoid-flavor]] (`12 terpenoid flavor and fragrance.pdf`): §Diversification of
  Terpenoid Structures, p. 4
