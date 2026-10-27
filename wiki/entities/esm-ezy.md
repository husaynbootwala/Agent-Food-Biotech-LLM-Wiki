---
title: "ESM-Ezy"
type: entity
category: computational-model
aliases: []
sources: [wu-2026-food-enzymes]
model_class: [Deep Learning]
validation: Not stated
code_or_weights_available: Not stated
created: 2026-10-16
updated: 2026-10-26
---

# ESM-Ezy

**Definition:** A discovery pipeline built on the protein language model ESM-1b, used to find novel
asparaginases with improved performance ([[wu-2026-food-enzymes]] §2.3.2, p. 6; Table 2, p. 5). The
review's own reference list titles the cited study for multicopper oxidases instead (References, p. 18;
see the callout below).

## Profile

| Field | Value |
|---|---|
| Architecture | ESM-1b, a protein language model (Table 2, p. 5) |
| Task | discover novel enzymes with improved properties, demonstrated on [[asparaginase]] (Table 2, p. 5) |
| Inputs | protein sequences (via ESM-1b embeddings) (§2.3.2, p. 6) |
| Outputs | candidate novel enzymes with improved performance (Table 2, p. 5) |
| Training data | not stated beyond the ESM-1b backbone (§2.3.2, p. 6) |
| Performance | not quantified: "improved performance" / "improved properties" (Table 2, p. 5; §2.3.2, p. 6) |
| Validation details | not stated in this review; no experimental or computational metrics are given (ingest observation) |
| Code or weights | not stated in this source |
| Source wording | "the ESM-Ezy model leverages the advanced protein language model ESM-1b to discover novel asparaginases with improved properties" (§2.3.2, p. 6) |
| Classification rationale | `Deep Learning`: a PLM used for representation and search, not for generating new sequences; the review presents it as discovery rather than design (ingest inference) |

## Key Details

### In [[wu-2026-food-enzymes]] (§2.3.2, p. 6; Table 2, p. 5)

- The review uses it as the example of PLMs moving beyond classification into enzyme discovery
  (§2.3.2, p. 6).
- It is one of only two Table 2 entries built on a language model; the rest use classical ML or CNNs
  (Table 2, p. 5).
- The review gives no accuracy, yield or experimental confirmation for this case, in contrast to the ACE
  model beside it (ingest observation).

> [!contradiction] Asparaginases in the text, multicopper oxidases in the reference
> [[wu-2026-food-enzymes]] says in its text and Table 2 that ESM-Ezy discovers "novel asparaginases"
> (§2.3.2, p. 6; Table 2, p. 5), while its own reference list titles the cited study "mining of novel
> multicopper oxidases with superior properties" (References, p. 18). The wiki follows the text and
> table, which is what the review asserts about the tool.
> See [[contradictions#esm-ezy-target-text-versus-reference-title]].

## Agreements & Contradictions

Register entries that involve this page:
- [[contradictions#esm-ezy-target-text-versus-reference-title]]: contradiction (within one source); status open


## Relationships

- **is-a** application of [[protein-language-model]] (ESM-1b)
- **produces** candidate [[asparaginase]] enzymes
- **contrasts-with** [[deepgh]] (CNN classification versus PLM discovery)

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §2.3.2, p. 6; Table 2, p. 5
