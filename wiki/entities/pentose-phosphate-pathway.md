---
title: "Pentose phosphate pathway"
type: entity
category: pathway
aliases: ["PPP"]
sources: [li-2024-phenolic-acids, yin-2024-dcpf1-glutamicum]
created: 2026-10-25
updated: 2026-10-27
---

# Pentose phosphate pathway

**Definition:** The branch of central carbon metabolism that supplies erythrose-4-phosphate (E4P), one of
the two precursors of the [[shikimate-pathway]]: "Enhanced metabolic flux of the pentose phosphate
pathway is generally recognized as a general strategy for the availability of E4P"
([[li-2024-phenolic-acids]] §3.2, p. 4).

## Key Details

### As an engineering target ([[li-2024-phenolic-acids]] §3.2, p. 4; Fig. 1, p. 4)

- **Native route:** glucose-6-phosphate →(Zwf) 6-phosphoglucolactone →(PgL) 6-phosphogluconate →
  ribulose-5-phosphate, then transketolase (TKT) and transaldolase (TAL) cycles among F6P, X5P, S7P, GAP
  and E4P, with Rpe and RpiAB on the ribulose side (Fig. 1, p. 4).
- **Extra copies.** "Kogure et al. knocked in an extra copy of the tkt and tal genes … to increase
  shikimate production in *C. glutamicum*" (§3.2, p. 4).
- **The phosphoketolase bypass.** A heterologous phosphoketolase "can divert more glycolytic flux toward
  E4P formation by splitting fructose-6-phosphate into E4P and acetyl phosphate", used in
  [[saccharomyces-cerevisiae]], [[yarrowia-lipolytica]], [[escherichia-coli]] and
  [[pseudomonas-putida]]. With phosphotransacetylase in *S. cerevisiae* it gave "> 40% improvement" in
  [[p-coumaric-acid]], and the same route underlies the review's 12.5 g/L p-CA strain (§3.2, p. 4;
  §5.2, p. 8).
- The abbreviation is printed `PHK` in §3.2 and `PhK` in the Fig. 1 caption
  ([[extracted/li-2024-phenolic-acids/gaps.md|gaps]] item 10); Fig. 1 also draws a node `R4P` that the
  caption never defines (item 6).

### In [[yin-2024-dcpf1-glutamicum]] (§3.3, p. 7; §3.4, p. 9; Figs 3a and 4a)

This source pulls the pathway in **opposite directions for its two products**, which is the clearest
illustration on this page of why it is a branch point rather than a route.

- **For [[shikimic-acid]], it is fed.** *tkt* (transketolase) was transcriptionally activated to raise
  erythrose 4-phosphate, one of the two condensation partners of [[dahp-synthase]]: activation
  "lead[s] to an improved supply of glucose and an enhanced accumulation of precursor erythrose
  4-phosphate (E4P)" (§3.3, p. 7). Figure 3a draws G6P → R5P → (⊕ *tkt*) → E4P.
- **For [[l-serine]], it is closed.** *gnd* (6-phosphogluconate dehydrogenase) was repressed to keep
  carbon out of the pathway and in glycolysis, where 3-phosphoglycerate is drawn off to serine (§3.4,
  p. 9; Fig. 4a).
- **And the closing did nothing.** SER-03, repressing *gnd* alone, "did not manifest any discernible
  impact on the increase of L-ser production, which could be attributed to the positioning of the *gnd*
  gene upstream of the precursor supply pathway" (§3.4, p. 9). It is the only single-gene intervention
  in the paper with no effect, and the explanation offered is topological: *gnd* sits before the branch
  that matters (ingest observation).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| p-Coumaric acid improvement from phosphoketolase and phosphotransacetylase | >40 | % | [[saccharomyces-cerevisiae]] | not stated | heterologous PHK and PTA introduced | [[li-2024-phenolic-acids]] §3.2, p. 4 |

## Relationships

- **produces** erythrose-4-phosphate for the [[shikimate-pathway]]
- **part-of** central carbon metabolism of [[escherichia-coli]], [[corynebacterium-glutamicum]],
  [[saccharomyces-cerevisiae]], [[yarrowia-lipolytica]], [[pseudomonas-putida]]
- **used-in-process** [[metabolic-engineering]] for [[phenolic-acid]] production

## Sources

- [[li-2024-phenolic-acids]] (`08 metabolic engineering phenolic acids.pdf`): §3.2, p. 4; §5.2, p. 8;
  Fig. 1, p. 4
- [[yin-2024-dcpf1-glutamicum]] (`16 rewiring metabolic flux crispr.pdf`): §3.3, p. 7; §3.4, p. 9; Figs 3a and 4a, pp. 6, 8
