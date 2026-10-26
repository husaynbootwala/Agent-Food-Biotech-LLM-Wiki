---
title: "DAHP synthase"
type: entity
category: enzyme
aliases: ["AroF", "AroG", "AroH", "3-deoxy-D-arabino-heptulosonate 7-phosphate synthase"]
sources: [li-2024-phenolic-acids]
engineering_approach: [Rational design]
created: 2026-10-25
updated: 2026-10-25
---

# DAHP synthase

**Definition:** The entry enzyme of the [[shikimate-pathway]], "initiating the concentration reaction of
PEP and E4P" to give 3-deoxy-D-arabino-heptulosonate 7-phosphate (DAHP); encoded in
[[escherichia-coli]] by three isoenzymes AroF, AroG and AroH, each feedback-inhibited by a different
aromatic amino acid ([[li-2024-phenolic-acids]] §3.3, p. 5).

## Profile

| Field | Value |
|---|---|
| EC number | not stated |
| Source organism | [[escherichia-coli]] (AroF/G/H); the feedback-resistant AroG^S180F was expressed heterologously in [[corynebacterium-glutamicum]] ([[li-2024-phenolic-acids]] §3.3, p. 5) |
| Mutations | feedback-resistant AroG variants D146N, S180F and P150L, "widely used to improve the production of aromatic-derived chemicals"; aroG^D146N also used in the [[pseudomonas-putida]] 4-HBA strain S6, and unspecified aroG^fbr and aroF^fbr alleles recur through Table 2 (§3.3, p. 5; §4.1, p. 6; Table 2, p. 3) |
| Screening or selection method | not stated — the review says only that "numerous feedback-resistant enzyme variants have been developed" (§3.3, p. 5) |
| Library size | not stated |
| Rounds | not stated |
| Measured improvements | heterologous AroG^S180F on multicopy plasmid pCRB237 gave an 85 % increase in shikimate production in *C. glutamicum* (§3.3, p. 5). Other variants are used without a separately reported gain |
| Approach combination | the variants relieve [[feedback-inhibition]]; they are deployed together with deletion of the TyrR and TrpR repressors and with precursor-supply engineering, so no single contribution is isolated (§3.3, p. 5) |
| Source wording | "AroF/G/H, which are enzymes in the shikimate biosynthesis module initiating the concentration reaction of PEP and E4P, are feedback inhibited by intermediate L-tyrosine, L-phenylalanine, and L-tryptophan, respectively. Some feedback-resistant AroG, including D146N, S180F, and P150L, are widely used" (§3.3, p. 5) |
| Classification rationale | `Rational design` (ingest inference): the review names defined point substitutions aimed at a feedback mechanism whose structure-function basis it says has been "elucidated", but it never states how the variants were obtained, so the label follows the target-directed character of the mutations rather than a stated method |

## Key Details

### In [[li-2024-phenolic-acids]]

- **The controlled step.** Because AroF, AroG and AroH are inhibited by tyrosine, phenylalanine and
  tryptophan respectively, the pathway throttles itself as soon as its own end products accumulate; the
  review draws this as the dark blue dotted line from the aromatic amino acid box back to the AroF/G/H
  step (Fig. 1, p. 4).
- **Sixty years of mapping.** "Over approximately 60 years of research, the feedback mechanisms of some
  key rate-limiting enzymes, including [DAHP] synthase (AroF/G/H), shikimate dehydrogenase (AroE),
  3-dehydroquinate synthase (AroB), prephenate dehydrogenase (TyrA), chorismate mutase (PheA), and
  chorismate pyruvate lyase (CPL), have been elucidated" (§3.3, p. 5).
- **Also transcriptionally controlled:** TyrR "mediates the transcriptional expression of the aroF, aroG,
  and aroL genes", so relieving inhibition at the protein level is not enough on its own (§3.3, p. 5).
- The Fig. 1 caption glosses the enzyme as "DHAP synthase" while its product is written DAHP throughout
  the figure and text ([[extracted/li-2024-phenolic-acids/gaps.md|gaps]] item 7).

## Variants

| Variant | Mutations | Parent | Approach | Measured change | Conditions & scale | Source |
|---|---|---|---|---|---|---|
| AroG^S180F | S180F | AroG | Rational design | 85 % increase in shikimate production | multicopy plasmid pCRB237 in [[corynebacterium-glutamicum]]; scale not stated | [[li-2024-phenolic-acids]] §3.3, p. 5 |
| AroG^D146N | D146N | AroG | Rational design | used in strain S6, which made 1.7 g/L 4-HBA; the variant's own contribution is not isolated | fed-batch, [[pseudomonas-putida]] KT2440 | [[li-2024-phenolic-acids]] §4.1, p. 6 |
| AroG^P150L | P150L | AroG | Rational design | not stated; named among the widely used feedback-resistant variants | not stated | [[li-2024-phenolic-acids]] §3.3, p. 5 |

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Shikimate production increase with AroG^S180F | 85 | % | [[corynebacterium-glutamicum]] | not stated | heterologous overexpression, plasmid pCRB237 | [[li-2024-phenolic-acids]] §3.3, p. 5 |

## Relationships

- **catalyzes** the condensation of PEP and erythrose-4-phosphate to DAHP
- **part-of** the [[shikimate-pathway]]
- **inhibits** — is inhibited by L-tyrosine, L-phenylalanine and L-tryptophan ([[feedback-inhibition]])
- **expressed-in** [[escherichia-coli]], [[corynebacterium-glutamicum]], [[pseudomonas-putida]]
- **improves** titres of [[phenolic-acid]]s when its feedback-resistant variants are used

## Sources

- [[li-2024-phenolic-acids]] (`08 metabolic engineering phenolic acids.pdf`): §3.3, p. 5; §4.1, p. 6;
  Table 2, p. 3; Fig. 1, p. 4
