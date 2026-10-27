---
title: "Flux balance analysis"
type: entity
category: computational-model
aliases: ["FBA", "dFBA", "dynamic flux balance analysis", "FVA", "flux variability analysis", "pFBA"]
sources: [khan-2026-water-kefir]
model_class: [Constraint-based/Systems Biology]
validation: [Not stated]
code_or_weights_available: [Not stated]
created: 2026-10-27
updated: 2026-10-27
---

# Flux balance analysis

**Definition:** "The most commonly used COBRA method", which "assumes steady-state conditions with
constant uptake (such as found in continuous flow production systems) and progression of each
pathway at equal rate" ([[khan-2026-water-kefir]] §Step 3, p. 9).

## Profile

| Field | Value |
|---|---|
| Architecture | a constraint-based optimisation over a stoichiometric matrix: COBRA algorithms "use stoichiometric coefficients to describe the proportions of reactants and products in the GSMN" ([[khan-2026-water-kefir]] §Step 3, p. 9). No objective function, solver or formulation is written out |
| Task | "quantitative prediction of metabolic genotype-phenotype relationships" (§Step 3, p. 9); within the review's workflow, predicting what each strain and the assembled community can make |
| Inputs | a [[genome-scale-metabolic-model]] reconstructed from an annotated genome, plus a defined medium; for dFBA also uptake kinetics (§Step 3, p. 9) |
| Outputs | predicted metabolic fluxes; the variants differ in what else they give — dFBA adds temporal change, FVA a range per reaction, pFBA a parsimonious solution (§Step 3, p. 9; Table 3, p. 9) |
| Training data | n/a (a mechanistic method; nothing is fitted to data) |
| Performance | not reported. The review gives no accuracy, no benchmark and no comparison against measurement for FBA or any variant (ingest observation) |
| Validation details | not stated for the method itself. The review's workflow puts validation downstream, at "Experimental validation and iterative refinement" by lab-scale fermentation and multi-omics (Fig. 2, p. 12) |
| Code or weights | not stated. The implementations are the tools of Table 4 — [[cobra-toolbox]] ("multiple algorithms available, including FBA, dFBA, FVA etc."), SteadyCom, OptCom, d-OptCom, DyMMM, DFBAlab — none given a version or a repository (Table 4, p. 10) |
| Source wording | "The most commonly used COBRA method is Flux Balance Analysis (FBA)", which "assumes steady-state conditions"; dFBA "extends FBA by incorporating uptake kinetics, accounting for temporal changes in metabolite concentration as occur in batch systems" (§Step 3, p. 9) |
| Classification rationale | `Constraint-based/Systems Biology`: the review itself calls it a constraint-based approach using stoichiometric coefficients, with no learned component anywhere (unambiguous). `validation` and `code_or_weights_available` are `Not stated` because the review supplies neither for the method (ingest inference) |

## Key Details

### In [[khan-2026-water-kefir]]

- **Its steady-state assumption is the limitation dFBA exists to relax.** FBA suits "continuous flow
  production systems"; batch fermentation — which is what water kefir is — needs dFBA, which "allow
  understanding of microbial interactions such as cross-feeding, competition, and succession within
  the community under dynamic conditions" (§Step 3, p. 9). See [[cross-feeding]].
- **It has a hard ceiling on community size.** "COBRA-based methods require highly accurate GEMs and
  do not scale linearly, making them only suitable for communities with up to ten members, as larger
  communities significantly increase the computational demand" (§Step 3, p. 9). This is why the review
  designs *minimal* communities rather than modelling the whole grain consortium.
- **It demands genome quality the field often lacks.** The requirement for "highly accurate GEMs" sits
  directly against the review's own account of water-kefir species whose genes "can be misannotated
  and labelled as hypothetical proteins" (§Challenges…, p. 13; ingest inference).
- **The graph-based alternative trades accuracy for reach.** Network-topology methods are "a
  complementary alternative to quantitative constraint-based methods, which de-emphasise stoichiometry
  … Consequently, it is suitable for analysing non-model organisms, GSMNs reconstructed from draft
  genomes or MAGs, and larger community-level metabolic models. However, this approach deprioritises
  reaction stoichiometry, thus producing less accurate predictions of metabolic fluxes" (§Step 3,
  p. 9). See [[metage2metabo]].

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Community size above which COBRA methods stop being suitable | ten | members | n/a (computational limit) | in silico | "do not scale linearly" | [[khan-2026-water-kefir]] §Step 3, p. 9 |

## Relationships

- **uses** [[genome-scale-metabolic-model]]
- **part-of** [[synthetic-microbial-community]] design
- **used-by** [[cobra-toolbox]], [[smetana]]
- **measured-by** n/a; the review reports no accuracy figure
- **contrasts-with** graph-based network expansion ([[metage2metabo]]), which scales further and
  predicts fluxes less accurately

## Sources

- [[khan-2026-water-kefir]] (`13 water kefir multi omics.pdf`): §Step 3, p. 9; §Challenges…, p. 13;
  Table 4, p. 10; Fig. 2, p. 12
