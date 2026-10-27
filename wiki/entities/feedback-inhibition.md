---
title: "Feedback inhibition"
type: entity
category: concept
aliases: ["feedback-resistant", "feedback resistance"]
sources: [li-2024-phenolic-acids, chen-2020-terpenoid-flavor]
created: 2026-10-25
updated: 2026-10-27
---

# Feedback inhibition

**Definition:** Product inhibition of an upstream enzyme: "Feedback inhibition is the main mechanism
regulating the activities of key enzymes in the shikimate pathway", and relieving it is a standing
objective of [[metabolic-engineering]] ([[li-2024-phenolic-acids]] §3.3, p. 5).

## Key Details

### Where it acts in the shikimate pathway ([[li-2024-phenolic-acids]] §3.3, p. 5; Fig. 1, p. 4)

- The enzymes whose feedback mechanisms "have been elucidated" over "approximately 60 years of research":
  [[dahp-synthase]] (AroF/G/H), shikimate dehydrogenase (AroE), 3-dehydroquinate synthase (AroB),
  prephenate dehydrogenase (TyrA), chorismate mutase (PheA) and chorismate pyruvate lyase (CPL).
- AroF, AroG and AroH "are feedback inhibited by intermediate L-tyrosine, L-phenylalanine, and
  L-tryptophan, respectively" — so each isoenzyme is switched off by a different end product.
- Fig. 1 draws it as dark blue dotted lines running back from the aromatic amino acid pool and from
  shikimate to the steps they inhibit, each crossed in red where engineering removes it.

### How it is relieved

- **Feedback-resistant variants.** "To alleviate feedback inhibition, numerous feedback-resistant enzyme
  variants have been developed": AroG D146N, S180F and P150L are the named ones, and unspecified `fbr`
  alleles of aroG, aroF, tyrA and pheA recur through Table 2 (§3.3, p. 5; Table 2, p. 3).
- **Alongside transcriptional relief.** The same section pairs it with deletion of the TyrR and TrpR
  repressors, since relieving the protein-level control alone leaves the genes still repressed (§3.3,
  p. 5).
- **A separate case is product inhibition of CPL**, drawn on the chorismate → [[4-hydroxybenzoic-acid]]
  step (Fig. 1, p. 4).


### In [[chen-2020-terpenoid-flavor]]

- **Two post-translational controls on the [[mevalonate-pathway]]**, both reported as reasons that
  overexpression alone fails: MK from [[saccharomyces-cerevisiae]] "is subjected to feedback inhibition
  by DAMPP, GPP and FPP", and "intracellular PMK concentration is decreased significantly when
  *E. coli* responds to toxicity of IPP-accumulation" (§Pathway Design, p. 2). *(The source prints
  "DAMPP"; DMAPP is meant — [[extracted/chen-2020-terpenoid-flavor/gaps.md|gaps]] item 11.)*
- **The conclusion the review draws from them** is its organizing claim: "these post translational
  regulations reiterate the importance of balancing the pathway flux" (§Pathway Design, p. 2).
- **It can also be installed deliberately.** Ergosterol-repressed promoters in yeast "repress gene
  expression when ergosterol accumulates. It creates a feed-back control loop at transcriptional
  level" — the same mechanism used as a design tool rather than suffered as a constraint
  (§Transcriptional Control, p. 5). See [[dynamic-regulation]].
- Note that the inhibitors here are the pathway's own prenyl precursors
  ([[dimethylallyl-pyrophosphate]], [[geranyl-pyrophosphate]], [[farnesyl-pyrophosphate]]), so the
  constraint tightens exactly when precursor engineering succeeds (ingest inference).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Shikimate increase from feedback-resistant AroG^S180F | 85 | % | [[corynebacterium-glutamicum]] | not stated | multicopy plasmid pCRB237 | [[li-2024-phenolic-acids]] §3.3, p. 5 |
| Enzymes of the pathway with elucidated feedback mechanisms | 6 | count | [[escherichia-coli]] and relatives | not stated | AroF/G/H, AroE, AroB, TyrA, PheA, CPL | [[li-2024-phenolic-acids]] §3.3, p. 5 |

## Relationships

- **inhibits** [[dahp-synthase]] and the other rate-limiting enzymes of the [[shikimate-pathway]]
- **contrasts-with** transcriptional repression by TyrR and TrpR, the other control relieved in the same
  section
- **used-by** — its relief is a standard step of [[metabolic-engineering]] for [[phenolic-acid]]s

## Sources

- [[li-2024-phenolic-acids]] (`08 metabolic engineering phenolic acids.pdf`): §3.3, p. 5; Table 2, p. 3;
  Fig. 1, p. 4
- [[chen-2020-terpenoid-flavor]] (`12 terpenoid flavor and fragrance.pdf`): §Pathway Design, p. 2; §Transcriptional Control, p. 5
