---
title: "Genome-scale metabolic model"
type: entity
category: computational-model
aliases: ["GEM", "GEMs", "GEMS"]
sources: [xiao-2025-ml-omics, lu-2026-microbial-proteins, ullah-2026-enzyme-engineering, chen-2020-terpenoid-flavor, khan-2026-water-kefir]
model_class: [Constraint-based/Systems Biology, Hybrid]
validation: Not stated
code_or_weights_available: Not stated
created: 2026-10-22
updated: 2026-10-27
---

# Genome-scale metabolic model

**Definition:** Not defined in the source; the review presents genome-scale metabolic models (written
"GEMS" and "GEMs") as a mechanistic model that can be combined with reinforcement learning or used as
constraints on a neural network ([[xiao-2025-ml-omics]] §2.2, p. 4; §7.2, p. 18).

## Profile

| Field | Value |
|---|---|
| Architecture | in [[khan-2026-water-kefir]], "a mathematical model that describes all the metabolic reactions that an organism can perform", analysed either by constraint-based (COBRA) algorithms that "use stoichiometric coefficients to describe the proportions of reactants and products" or by graph-based network expansion (§Introduction, pp. 1–2; §Step 3, p. 9). Not described in [[xiao-2025-ml-omics]]; combined with reinforcement learning algorithms, and as constraints inside the Metabolic-Informed Neural Network (MINN) ([[xiao-2025-ml-omics]] §2.2, p. 4; §7.2, p. 18) |
| Task | three different uses across the sources: in [[ullah-2026-enzyme-engineering]], whole-metabolism modelling combined with "constraint-based flux balance equations, and reinforcement learning algorithms" to catch what single-enzyme optimisation misses — "metabolic burden, resource competition, and interactions between pathways" — with AI-driven flux balance analysis selecting enzyme candidates for fatty-acid production in [[yarrowia-lipolytica]] (§4.3, pp. 10–12); in [[lu-2026-microbial-proteins]], risk assessment rather than strain design, where "ecological implications are modeled through genome-scale metabolic reconstructions facilitated by COBRA/memote" (§4.4, p. 20); and adaptive bioprocess optimisation (determining polysaccharide supplementation in kefir fermentation); biologically plausible predictions in systems biology and nutrigenomics ([[xiao-2025-ml-omics]] §2.2, p. 4; §7.2, p. 18). [[chen-2020-terpenoid-flavor]] gives a fourth use and the only account among the earlier sources that states the method's limitations (comparison across this page's sources; ingest observation): identifying gene targets for "push-and-pull" flux engineering in *E. coli* and *S. cerevisiae*, with the caveat that such models overlook "protein expression or unexpected metabolite efflux" (§Genomic…, p. 7). [[khan-2026-water-kefir]] gives a fifth and the most demanding: designing a microbial **community** — predicting each strain's metabolic capability, the community's collective capability and its cooperation potential, then identifying the minimal set of species that makes the target metabolites (§§Steps 3–4, p. 9; Fig. 2, p. 12) |
| Inputs | transcriptomic, proteomic, metabolomic and fluxomic data for the whole-metabolism models ([[ullah-2026-enzyme-engineering]] §4.3, p. 12; see [[multiomics-integration]]); not stated in [[xiao-2025-ml-omics]], [[lu-2026-microbial-proteins]] or [[chen-2020-terpenoid-flavor]] |
| Outputs | not stated beyond "optimal polysaccharide supplementation strategies" ([[xiao-2025-ml-omics]] §2.2, p. 4); gene targets for flux engineering in [[chen-2020-terpenoid-flavor]], none of which is named (§Genomic…, p. 7); in [[khan-2026-water-kefir]], predicted producible metabolites, interaction scores between species, and a minimal community with its essential and alternative symbionts (§§Steps 3–4, p. 9) |
| Training data | n/a (a mechanistic model; the data used by the hybrid systems are not stated). [[khan-2026-water-kefir]] names the inputs instead: an annotated genome, a reference database ([[kegg]], [[bigg]], [[uniprot]], MetaCyc or ModelSEED) and a defined medium (Table 3, p. 9) |
| Performance | "notable improvements in the antioxidant activity and stability of probiotic consortia" in kefir, with no numbers ([[xiao-2025-ml-omics]] §2.2, p. 4); no performance figure in [[chen-2020-terpenoid-flavor]] or [[khan-2026-water-kefir]]; both report the method's limitations instead of its results. The one quantitative limit either gives is a scope limit: COBRA methods are "only suitable for communities with up to ten members" ([[khan-2026-water-kefir]] §Step 3, p. 9) |
| Validation details | not stated. [[lu-2026-microbial-proteins]] names the toolchain for its biosafety use and reports no model, organism, prediction or validation for it (§4.4, p. 20; ingest observation). [[chen-2020-terpenoid-flavor]] reports no validation either, and says why the predictions may fail — unmodelled protein expression and metabolite efflux (§Genomic…, p. 7). [[khan-2026-water-kefir]] reports none either but is the one source of the five that builds validation into the method itself (comparison across this page's five sources; ingest observation): its workflow ends in "experimental validation and iterative refinement" by lab-scale fermentation and multi-omics, looping back to the design step (Fig. 2, p. 12) |
| Code or weights | not stated in [[xiao-2025-ml-omics]], [[ullah-2026-enzyme-engineering]] or [[chen-2020-terpenoid-flavor]]; [[lu-2026-microbial-proteins]] names COBRA and memote for its biosafety use (§4.4, p. 20), and [[khan-2026-water-kefir]] tabulates 20 named reconstruction and analysis tools — none with a version, repository or licence (Tables 3–4, pp. 9–10) |
| Source wording | "the integration of genome-scale metabolic models (GEMS) with reinforcement learning algorithms represents a shift from descriptive modeling to adaptive bioprocess optimization" ([[xiao-2025-ml-omics]] §2.2, p. 4); "In silico genome-scale modeling has been deployed to identify the gene targets … often the complex molecular network is not fully considered" ([[chen-2020-terpenoid-flavor]] §Genomic…, p. 7); "a mathematical model that describes all the metabolic reactions that an organism can perform and allows quantitative prediction of its metabolic genotype-phenotype relationships" ([[khan-2026-water-kefir]] §Introduction, pp. 1–2) |
| Classification rationale | `Constraint-based/Systems Biology` for the model itself; `Hybrid` because the uses in [[xiao-2025-ml-omics]] and [[ullah-2026-enzyme-engineering]] couple it to learning (reinforcement learning; the neural network in MINN) (ingest inference). [[chen-2020-terpenoid-flavor]] uses it unhybridized, as constraint-based modelling alone, so it supports `Constraint-based/Systems Biology` and not `Hybrid` (§Genomic…, p. 7). [[khan-2026-water-kefir]] likewise couples it to no learned component anywhere, and adds a second unhybridized family, graph-based network expansion, which it explicitly contrasts with the constraint-based one (§Step 3, p. 9) |
| Sources reviewed | [[xiao-2025-ml-omics]], [[lu-2026-microbial-proteins]], [[ullah-2026-enzyme-engineering]], [[chen-2020-terpenoid-flavor]], [[khan-2026-water-kefir]] |

## Key Details

### In [[xiao-2025-ml-omics]]

- **Kefir fermentation:** GEMs with reinforcement learning were "used to efficiently determine optimal
  polysaccharide supplementation strategies in kefir fermentation, leading to notable improvements in the
  antioxidant activity and stability of probiotic consortia" (§2.2, p. 4).

> [!uncertain] The kefir claim's citation
> The kefir sentence cites reference 47, whose title describes a different study (a synbiotic fermented
> whey beverage and hypobaric hypoxia), which the same paragraph also cites as reference 47. The primary
> source of the kefir claim cannot be identified from the review.
> See [[contradictions#reference-47-cited-for-two-studies]].

- **Interpretable hybrids:** "the Metabolic-Informed Neural Network (MINN), which combines data-driven
  learning with constraints from GEMs, also offers a path toward more interpretable and biologically
  plausible predictions in systems biology applications, including nutrigenomics" (§7.2, p. 18)
  ([[explainable-ai]]).


### In [[chen-2020-terpenoid-flavor]]

- **Named as the way to pick gene targets, and immediately qualified.** "In silico genome-scale
  modeling has been deployed to identify the gene targets and is detailed in a recent review. Despite
  the genome-scale model being a good approximate to the metabolic network in *E. coli* and
  *S. cerevisiae*, often the complex molecular network is not fully considered, phenomena such as
  protein expression or unexpected metabolite efflux are often overlooked" (§Genomic and Strain
  Optimization, p. 7).
- **The two blind spots it names are both demonstrated elsewhere in the same review**: unexpected
  metabolite efflux is exactly how the [[ispg]] bottleneck was found, by MEC appearing in the medium
  (§Pathway Design, p. 2); and protein-level effects are what the enzyme-solubility,
  membrane-localization and [[enzyme-fusion]] sections are about (§Translational…, pp. 6–7) (ingest
  inference).
- **Its stated alternative is not a better model but evolution.** "Random mutagenesis and adaptive
  laboratory evolution (ALE) are complementary means to quickly identify the desirable genotype
  modifications" follows directly from the limitation above (§Genomic…, p. 7). See
  [[adaptive-laboratory-evolution]].
- **No model, software, organism reconstruction or prediction is named**; the review cites a review
  rather than a model (§Genomic…, p. 7; ingest observation).


### In [[khan-2026-water-kefir]]

- **This is the wiki's first source that uses the model as the design instrument**, rather than as a
  tool pointed at from a citation. A GEM is "a mathematical model that describes all the metabolic
  reactions that an organism can perform and allows quantitative prediction of its metabolic
  genotype-phenotype relationships"; "more recently, individual GEMs have been combined to model the
  metabolism of microbial communities, allowing the study of mechanistic connections between
  genotypes and community-level phenotypes" (§Introduction, pp. 1–2).
- **Its history, as the review gives it**: since "the development of the first GEM of *Haemophilus
  influenza*", the technique has been applied to metabolic engineering, enzyme-function prediction,
  drug development, human disease, community interactions "and more recently, in the design of
  synthetic microbial communities (SynComs)" (§Introduction, p. 2).
- **The five-step workflow** (Fig. 2, p. 12; §§Steps 1–5, pp. 7–10): define target metabolites;
  isolate and sequence candidates; annotate and reconstruct; compute individual and collective
  capabilities and cooperation potential; identify the minimal community and its key species — then
  validate and iterate. See [[synthetic-microbial-community]].
- **Reconstruction is a tool choice with consequences.** Nine tools are compared on approach
  (top-down vs bottom-up), built-in annotation, gap-filling, community modelling and database
  ([[extracted/khan-2026-water-kefir/tables/table-3.md|Table 3]], p. 9); analysis splits into
  constraint-based and graph-based families
  ([[extracted/khan-2026-water-kefir/tables/table-4.md|Table 4]], p. 10). See [[carveme]],
  [[gapseq]], [[modelseed]], [[cobra-toolbox]], [[smetana]], [[metage2metabo]].
- **Its hard limit here is community size**: COBRA methods "require highly accurate GEMs and do not
  scale linearly, making them only suitable for communities with up to ten members" (§Step 3, p. 9).
- **And its soft limit is annotation.** For poorly characterised water-kefir microbes "genes can be
  misannotated and labelled as hypothetical proteins with unknown functions", biosynthetic gene
  clusters "evolve rapidly and often vary between species and strains", and non-conventional yeast
  genomes are harder again (§Challenges…, p. 13). See [[brettanomyces-bruxellensis]].
- **It is also offered for nutrition**: "GSMM also offers the potential to analyse GEMs from food
  microbes for potential impacts on the host … wherein microbial GEMs or simply the metabolites they
  are predicted to produce, are integrated with a metabolic model for the host" (§Step 3, p. 9).

## Agreements & Contradictions

Register entries that involve this page:
- [[contradictions#reference-47-cited-for-two-studies]]: tension (within one source, uncertain); status open

### In [[lu-2026-microbial-proteins]]: as a biosafety tool (§4.4, p. 20)

- This source puts genome-scale reconstructions to a use no other source in the wiki does — risk
  assessment rather than strain design: "ecological implications are modeled through genome-scale
  metabolic reconstructions facilitated by COBRA/memote" (§4.4, p. 20).
- They sit at the end of the [[whole-genome-sequencing]] pipeline for a
  [[genetically-modified-microorganism]], after the resistance, mobile-element and biosynthetic
  gene cluster screens, and before environmental monitoring by PCR and metagenomics (§4.4, p. 20).
  See [[production-strain-safety]].
- No model, organism, prediction or validation is reported for this use (ingest observation): the
  review names the toolchain and moves on.

### In [[ullah-2026-enzyme-engineering]] (§4.3, pp. 10–12)

- **Grouped with flux balance analysis and reinforcement learning** as the route to modelling a whole
  metabolism: "AI-based modeling of metabolic systems can be achieved through combining genome-scale
  modeling, constraint-based flux balance equations, and reinforcement learning algorithms" (§4.3,
  pp. 10–12).
- **A worked case:** "AI-driven flux balance analysis has aided in selecting enzyme candidates for
  enhanced production of fatty acids in Yarrowia lipolytica through choosing nonconventional enzyme
  candidates" (§4.3, p. 12). See [[yarrowia-lipolytica]].
- **Its purpose here is to catch what single-enzyme optimisation misses** — "metabolic burden, resource
  competition, and interactions between pathways" — for which the models are trained on transcriptomic,
  proteomic, metabolomic and fluxomic data (§4.3, p. 12). See [[multiomics-integration]].

## Relationships

- **used-in-process** kefir fermentation optimisation (with reinforcement learning)
- **used-by** Metabolic-Informed Neural Network (with an [[artificial-neural-network]])
- **contrasts-with** purely data-driven [[machine-learning]] models (mechanistic constraints vs. learned
  patterns)

## Sources

- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §2.2, p. 4; §7.2, p. 18
- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §4.4, p. 20
- [[ullah-2026-enzyme-engineering]] (`10 AI driven biocatalyst design.pdf`): §4.3, pp. 10–12
- [[chen-2020-terpenoid-flavor]] (`12 terpenoid flavor and fragrance.pdf`): §Pathway Design, p. 2;
  §Genomic and Strain Optimization, p. 7
- [[khan-2026-water-kefir]] (`13 water kefir multi omics.pdf`): §Introduction, pp. 1–2;
  §§Steps 1–5, pp. 7–10; §Challenges…, p. 13; Tables 3–4, pp. 9–10; Fig. 2, p. 12
