---
title: "Metage2Metabo"
type: entity
category: computational-model
aliases: []
sources: [khan-2026-water-kefir]
model_class: [Other]
validation: [Not stated]
code_or_weights_available: [Not stated]
created: 2026-10-27
updated: 2026-10-27
---

# Metage2Metabo

**Definition:** A graph-based tool for community metabolic analysis, named in [[khan-2026-water-kefir]] as the
network-expansion example — "Network expansion algorithms, as implemented in Metage2Metabo, for
example, use a graph-based approach to predict the set of metabolites producible based on the
composition of the user-defined growth medium, also known as seeds" (§Step 3, p. 9).

## Profile

| Field | Value |
|---|---|
| Architecture | network expansion over a metabolic graph, "where nodes are metabolites or reactions and edges are their relationships" (Table 4, p. 10) |
| Task | predict the set of metabolites a community can produce from a defined medium; AuReMe uses it as its community-modelling step (Table 3, p. 9; Table 4, p. 10) |
| Inputs | reconstructed metabolic networks plus a set of seed compounds (the medium) (§Step 3, p. 9) |
| Outputs | the producible metabolite set; used downstream to identify key species |
| Training data | n/a |
| Performance | not reported |
| Validation details | not stated |
| Code or weights | not stated |
| Source wording | as quoted in the Definition above (§Step 3, p. 9) |
| Classification rationale | `Other`: the review's own taxonomy puts it outside the constraint-based group, as a graph-based method that "deprioritises reaction stoichiometry" — so neither `Constraint-based/Systems Biology` nor any learned class applies (§Step 3, p. 9) (ingest inference) |

## Key Details

### In [[khan-2026-water-kefir]]

- **Why the graph-based route exists at all.** It is "a complementary alternative to quantitative
  constraint-based methods, which de-emphasise stoichiometry and use GSMNs to provide insights into
  microbial interactions and ranges of producible metabolites at the community-level. Consequently,
  it is suitable for analysing non-model organisms, GSMNs reconstructed from draft genomes or MAGs,
  and larger community-level metabolic models. However, this approach deprioritises reaction
  stoichiometry, thus producing less accurate predictions of metabolic fluxes" (§Step 3, p. 9).
- **That trade is exactly right for this subject.** Water-kefir species are poorly characterised and
  often represented by MAGs, so the method that tolerates draft genomes is the one that can be
  applied — at the cost of flux accuracy (ingest inference). See [[metagenome-assembled-genome]].
- **It is the community step of AuReMe** in Table 3 ("Yes, via Metage2Metabo126"), which is how a
  bottom-up reconstruction tool acquires community modelling it does not have itself (Table 3, p. 9).
- **Key-species identification is the step it feeds**, though the review names only CoMiDA and MiSCoTo there and does not tie Metage2Metabo to it (ingest inference). CoMiDA, which "can identify a minimum
  set of species that can collectively produce a set of desired target metabolites from a
  user-defined set of available substrates" (§Step 4, p. 9).

## Quantitative Data

No quantitative value is reported for this tool in [[khan-2026-water-kefir]].

## Relationships

- **uses** [[genome-scale-metabolic-model]]
- **measures** [[cross-feeding]]
- **part-of** [[synthetic-microbial-community]] design
- **contrasts-with** [[flux-balance-analysis]], [[cobra-toolbox]], [[smetana]] (constraint-based,
  more accurate on fluxes, limited to about ten members)

## Sources

- [[khan-2026-water-kefir]] (`13 water kefir multi omics.pdf`): §Step 3, p. 9; §Step 4, p. 9; Tables 3–4, pp. 9–10
