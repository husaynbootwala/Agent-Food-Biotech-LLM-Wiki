---
title: "HMG-CoA reductase"
type: entity
category: enzyme
aliases: ["HMGR", "3-hydroxy-3-methylglutaryl-CoA reductase"]
sources: [chen-2020-terpenoid-flavor]
engineering_approach: [Natural/unengineered]
created: 2026-10-27
updated: 2026-10-27
---

# HMG-CoA reductase

**Definition:** The reductase step of the [[mevalonate-pathway]], converting HMG-CoA to mevalonate,
and the first of the four steps the review names as rate-limiting in that pathway
([[chen-2020-terpenoid-flavor]] §Pathway Design, p. 2; Fig. 1, p. 2; abbreviations, p. 9).

## Profile

| Field | Value |
|---|---|
| EC number | not stated |
| Source organism | not stated; the review discusses the mevalonate pathway in bacteria and yeast without naming the HMGR source ([[chen-2020-terpenoid-flavor]] §Pathway Design, p. 2) |
| Mutations | none given. The review reports no HMGR variant |
| Screening or selection method | single-gene titration, the method by which it was identified as rate-limiting: "Single-gene titration results showed that HMGR, MK, PMK, and Idi are rate-limiting steps" (§Pathway Design, p. 2) |
| Library size | n/a (no library; titration of one gene at a time) |
| Rounds | not stated |
| Measured improvements | none reported for HMGR itself; the review names it as a limiting step rather than reporting a gain from engineering it (§Pathway Design, p. 2) |
| Approach combination | n/a (the enzyme is used as found; the engineering the review describes acts on expression level, not on the protein) |
| Source wording | "It diverts carbon flux from acetyl-coA to IPP via six enzymatic steps (Table 1). Single-gene titration results showed that HMGR, MK, PMK, and Idi are rate-limiting steps" (§Pathway Design, p. 2) |
| Classification rationale | `Natural/unengineered`: the review reports no mutation, no library and no designed variant of this enzyme — only its identification as a flux-controlling step (ingest inference) |

## Key Details

### In [[chen-2020-terpenoid-flavor]]

- **It is drawn in red in Figure 1**, the caption's mark for "the rate-limiting enzymes that have been
  reported in the literature so far" (Fig. 1, p. 2).
- **Its position explains why the mevalonate pathway is the yeast route.** The pathway "has been more
  successfully overexpressed in bacteria and yeast" than the
  [[methylerythritol-phosphate-pathway]], whose IspG step needs a [4Fe-4S] cluster system that
  *S. cerevisiae* lacks (§Pathway Design, p. 2).
- **It sits immediately upstream of two post-translationally regulated steps**, MK (inhibited by
  DMAPP, GPP and FPP) and PMK (lowered by IPP accumulation), which is the review's evidence that
  "these post translational regulations reiterate the importance of balancing the pathway flux"
  (§Pathway Design, p. 2). See [[feedback-inhibition]].

## Quantitative Data

No quantitative result is reported for this enzyme in [[chen-2020-terpenoid-flavor]]; the pathway-level
numbers are on [[mevalonate-pathway]].

## Relationships

- **part-of** [[mevalonate-pathway]]
- **catalyzes** the reduction of HMG-CoA to mevalonate
- **produces** [[isopentenyl-pyrophosphate]] (as a pathway step)
- **expressed-in** [[escherichia-coli]], [[saccharomyces-cerevisiae]]

## Sources

- [[chen-2020-terpenoid-flavor]] (`12 terpenoid flavor and fragrance.pdf`): §Pathway Design, p. 2;
  Fig. 1, p. 2; §ABBREVIATIONS USED, p. 9
