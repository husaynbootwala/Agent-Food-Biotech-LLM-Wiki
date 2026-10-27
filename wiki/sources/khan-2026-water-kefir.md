---
title: "Water kefir as a paradigm for multi-omics and genome-scale metabolic modelling in fermented food"
type: source
source_type: paper
aliases: ["Khan et al. 2026", "water kefir multi-omics review"]
sources: [khan-2026-water-kefir]
raw_file: "13 water kefir multi omics.pdf"
authors: [Anik Khan, Samuel Breselge, A. Kate O'Mahony, Orla O'Sullivan, Paul D. Cotter, Sinéad N McCarthy, Jennifer Mahony, John G. Kenny]
year: 2026
venue: "npj Biofilms and Microbiomes 12, 116"
doi: "10.1038/s41522-026-00985-x"
article_type: "Review"
created: 2026-10-27
updated: 2026-10-27
---

# Water kefir as a paradigm for multi-omics and genome-scale metabolic modelling in fermented food

**One-line summary:** A review arguing that [[water-kefir]] — a community simple enough to model and
rich enough to be interesting — is the right test bed for combining meta-omics with
[[genome-scale-metabolic-model]]ling to design a [[synthetic-microbial-community]] that could replace
the undefined grain inoculum with a defined [[starter-culture]] (Abstract, p. 1).

**Extraction:** [[extracted/khan-2026-water-kefir/fulltext.md|full text]] ·
[[extracted/khan-2026-water-kefir/audit.md|audit]] ·
[[extracted/khan-2026-water-kefir/gaps.md|gaps]]

## Overview

The review's problem is industrial reproducibility: "reproducible industrial scale production of
these traditional fermented foods remains a challenge. The lack of defined starter cultures and
optimised fermentation parameters often leads to inconsistent production across fermentation cycles
in the industrial setting" (§opening section, p. 2). Its proposed answer is to replace the traditional
inoculum with a designed community, and its claim is that water kefir is the place to try it first, in the review's own words:
"due to its relatively simple community and substrates which nevertheless offer rich ecological
interactions and recently established extensive multi-omics insights" (p. 2).

The article then does four things: summarizes what omics studies have found about water kefir
(Table 1), gives a roadmap and a tool survey for an integrated multi-omics study (Fig. 1, Table 2),
sets out a six-step [[genome-scale-metabolic-model]] workflow for designing a minimal community
(Fig. 2, Tables 3–4), and closes on regulation and consumer acceptance.

It is a review and **reports no experiment and no result of its own**; every number in it belongs to
a cited study ([[extracted/khan-2026-water-kefir/gaps.md|gaps]] item 5). The whole 21-page article was
read: text, all four tables and all three figures, each figure read from its render rather than from
its caption. There is no supplementary material, and the data-availability statement reads "No
datasets were generated or analysed during the current study" (p. 15).

## Key Contributions

- **A single worked claim**: that water kefir is a tractable paradigm, because its grains are a
  "relatively simple" community of bacteria and yeasts on a defined sugar substrate, with a short
  fermentation and well-characterised outputs (§Water kefir as a model system…, p. 2).
- **A census of what omics has actually shown for this food**, with nine studies and their findings
  ([[extracted/khan-2026-water-kefir/tables/table-1.md|Table 1]], p. 3) — including the pan-study of
  69 communities that proposed a [[core-microbiome]].
- **A roadmap for an integrated multi-omics study** of a fermented food, from sampling and
  co-extraction through preprocessing to integration, with the three integration strategies named and
  a survey of 12 integration tools (Fig. 1, p. 5;
  [[extracted/khan-2026-water-kefir/tables/table-2.md|Table 2]], p. 6).
- **A six-step GSMM workflow** for designing a minimal community, with 9 reconstruction tools and 11
  analysis tools tabulated ([[extracted/khan-2026-water-kefir/tables/table-3.md|Table 3]], p. 9;
  [[extracted/khan-2026-water-kefir/tables/table-4.md|Table 4]], p. 10; Fig. 2, p. 12).
- **A regulatory section**, which is rare in this wiki's sources: EU and US routes, antimicrobial
  resistance screening, ethanol limits, and the problem that "the term 'synthetic microbial
  community' may imply something unnatural" (§Regulatory and safety considerations…, pp. 14–15).

## Experimental System

A review; it runs no experiments. What it covers substantively:

- **Organisms and strains:** the water-kefir consortium — lactic acid bacteria, acetic acid bacteria,
  yeasts, *Bifidobacterium* species and [[zymomonas-mobilis]] (§Introduction to water kefir, p. 2).
  Named with a role: [[liquorilactobacillus-hordei]], *Liquorilactobacillus nagelii*,
  [[liquorilactobacillus-hilgardii]], *Oenococcus aquikefiri*, [[bifidobacterium-aquikefiri]],
  [[saccharomyces-cerevisiae]], *Saccharomyces bayanus*, [[brettanomyces-bruxellensis]],
  [[zygotorulaspora-florentina]], [[lacticaseibacillus-paracasei]].
- **Enzymes and proteins:** none is named or engineered. The review works at community and pathway
  level throughout (ingest observation).
- **Computational models:** the subject of two of its four tables.
  [[flux-balance-analysis]] and its variants are "the most commonly used COBRA method";
  reconstruction tools [[carveme]], [[gapseq]], [[modelseed]], Pathway Tools, RAVEN Toolbox 2.0,
  Merlin 4.0, Reconstructor and AuReMe; analysis tools [[cobra-toolbox]], [[smetana]],
  [[metage2metabo]], SteadyCom, OptCom, d-OptCom, DyMMM, DFBAlab, MeneTools, NetSeed, NetCooperate,
  CoMiDA, MiSCoTo; integration tools [[mofa]], [[mixomics]], IMP, gNOMO, gNOMO2, mmvec, NMFGOT, mCIA,
  MiBiOmics, PALM, OmicsAnalyst, ViMO.
- **Substrates and products:** sucrose solution with dried or fresh fruit as the substrate;
  [[water-kefir-grains]] as the inoculum, a [[dextran]] matrix; the products are
  [[lactic-acid]], [[acetic-acid]], ethanol, carbon dioxide, [[mannitol]], glycerol, acetoin,
  vitamins, exopolysaccharides and volatile aroma compounds.

## Conditions & Scale

The review states conditions only where it describes traditional practice; every cited result is
reported without them (ingest observation).

- **Traditional fermentation, as described:** "WK fermentation is initiated by inoculating 5–10%
  (w/v) sugar water with 5–10% (w/v) WKGs and adding dried or fresh fruits. Over the course of one to
  several days, WK fermentation yields a mildly acidic, effervescent, and slightly alcoholic
  beverage" (§Introduction to water kefir, p. 2). No temperature is given anywhere in the article.
- **Scale:** `not stated` for every cited study. The sampling the roadmap recommends is at laboratory
  scale (Fig. 2's "Lab-scale fermentation"), and the goal named throughout is industrial, but no
  vessel, volume or batch size appears (ingest observation).
- **Sampling design** is the one methodological condition the review is specific about: multiple
  grains across multiple fermentation timepoints, with sample size set by a power analysis using
  MultiPower (§A roadmap…, p. 4).

## Scope & Structure

1. **Water kefir and what omics has shown** (pp. 2–3). The grains are "microbially produced
   polysaccharide matrices, primarily composed of the exopolysaccharide dextran"; nine omics studies
   are tabulated (Table 1).
2. **Water kefir as a model system** (p. 2–3). Short cycle, measurable outputs, and the existing
   SynCom attempts, which "have had variable success".
3. **Single-omics limits and the case for integration** (pp. 3–4), then **the roadmap** (pp. 4–7):
   sampling, co-extraction, preprocessing, the three integration strategies, and the tool survey.
4. **GSMM for community design** (pp. 7–13), as five steps: define target metabolites; select and
   sequence candidate strains; annotate and reconstruct; compute individual and collective
   capabilities and cooperation potential; identify the minimal community and its key species.
5. **Challenges** (pp. 13–14): poorly characterised species, unknown gene function, secondary
   metabolism, yeast genomes, and the gap between prediction and fermentation.
6. **Regulation and acceptance** (pp. 14–15), then **Outlook** (p. 15).

## Main Claims

- **Water kefir is the right model.** It is "an ideal paradigm for GSMM-guided SynCom development and
  analysis, due to its relatively simple community and substrates which nevertheless offer rich
  ecological interactions and recently established extensive multi-omics insights" (§Introduction,
  p. 2).
- **No single omics layer can answer the question.** Metabolomics "alone cannot reveal which microbes
  produce specific compounds or how their production varies as the community shifts during
  fermentation"; metagenomics overestimates taxa from dead cells; metatranscriptomics misses
  low-abundance transcripts (§Limitations of single-omics approaches…, pp. 3–4).
- **The integrated study the review argues for has not been done.** "To our knowledge, a multi-omics
  analysis combining all meta-omics approaches has not yet been applied to WK" (p. 4).
- **Cross-feeding is the mechanism to exploit.** Metagenomic analysis "suggested that most
  WK-associated species are auxotrophic for at least one essential amino acid, indicating a high
  potential for metabolic cross-feeding and symbiotic interactions" (§Insights from omics studies,
  p. 2). See [[cross-feeding]].
- **The modelling has a scale ceiling.** COBRA methods "require highly accurate GEMs and do not scale
  linearly, making them only suitable for communities with up to ten members, as larger communities
  significantly increase the computational demand" (§, p. 9) — which is exactly why a *minimal*
  community is the target.
- **Existing SynComs underperform the grains.** Of six two-species combinations, "all of them showed
  slower acidification and higher residual sugar levels compared to the fermentations using WKGs"
  (§Water kefir as a model system…, pp. 2–3).
- **Regulation, not biology, may be the binding constraint**, together with the word itself: "the term
  'synthetic microbial community' may imply something unnatural" (§Regulatory and safety
  considerations…, p. 15).

## Quantitative Results

Every value below is reported by this review from a study that is not in `raw/`; the review itself
measured nothing ([[extracted/khan-2026-water-kefir/gaps.md|gaps]] item 5).

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Sugar-water concentration in traditional fermentation | 5–10 | % (w/v) | n/a (substrate) | not stated | dried or fresh fruit added; no temperature stated | §Introduction to water kefir, p. 2 |
| Water kefir grain inoculum in traditional fermentation | 5–10 | % (w/v) | [[water-kefir-grains]] | not stated | as above | §Introduction to water kefir, p. 2 |
| Fermentation duration, traditional | one to several | days | n/a (whole community) | not stated | yields a "mildly acidic, effervescent, and slightly alcoholic beverage" | §Introduction to water kefir, p. 2 |
| Water kefir communities in the pan multi-omics study | 69 | communities | n/a (survey) | not stated | shotgun metagenomics, metabolomics and volatilomics | Table 1, p. 3 |
| Putatively novel species found in that study | 18 | species | n/a (survey) | not stated | including two new *Bifidobacterium* spp. | Table 1, p. 3 |
| Species detected across its samples | 96 | species | n/a (survey) | not stated | supported by MAGs or at least 35% genome breadth | Table 1, p. 3 |
| Genome breadth threshold used there | at least 35 | % | n/a (survey) | not stated | the alternative support to a MAG | Table 1, p. 3 |
| Genera in the proposed core microbiome | 13 | genera | n/a (survey) | not stated | yeasts, LAB, AAB, *Bifidobacterium*, *Zymomonas* | Table 1, p. 3 |
| Volatile compounds identified across eight fermentations | 41 | compounds | n/a (survey) | not stated | volatilomics plus amplicon sequencing | Table 1, p. 3 |
| KEGG Orthology entries shared between water and milk kefir | 70 (yeast genes); 36 (bacterial genes) | % | n/a (two fermentations) | not stated | metatranscriptomics; community composition differed | Table 1, p. 3 |
| Two-species SynCom combinations tested | six | combinations | one LAB plus one yeast | not stated | all slower-acidifying and higher in residual sugar than grain fermentations | §Water kefir as a model system…, pp. 2–3 |
| SynComs described in a second study | nine | SynComs | three to four species each | not stated | built on *Zymomonas mobilis* with L. hordei, S. bayanus, B. aquikefiri and/or B. bruxellensis | §Water kefir as a model system…, pp. 2–3 |
| Community size above which COBRA methods stop being suitable | ten | members | n/a (computational limit) | in silico | "do not scale linearly" | §Step 3…, p. 9 |
| Multi-omics integration tools surveyed | 12 | tools | n/a (tool survey) | in silico | with their omics types, advantages and limitations | Table 2, p. 6 |
| GEM reconstruction tools surveyed | 9 | tools | n/a (tool survey) | in silico | with approach, annotation, gap-filling, community modelling and database | Table 3, p. 9 |
| GEM analysis tools surveyed | 11 | tools | n/a (tool survey) | in silico | in two approach groups, constraint-based and graph-based | Table 4, p. 10 |
| References cited | 236 | references | n/a (bibliography) | not stated | numbered 1–236 | pp. 15–21 |

The three tool counts are counts of the rows of the named tables (ingest observation).

## Figures & Tables

- **Table 1** (p. 3): nine omics studies of water kefir and what each found. Read via: layout-tool,
  visual. → [[extracted/khan-2026-water-kefir/tables/table-1.md|Table 1]]
- **Table 2** (p. 6): 12 multi-omics integration tools, with omics types, advantages and limitations.
  Printed sideways. Read via: visual, text-layer.
  → [[extracted/khan-2026-water-kefir/tables/table-2.md|Table 2]]
- **Table 3** (p. 9): 9 GEM reconstruction tools, by approach, annotation, gap-filling, community
  modelling and database. Printed sideways; transcribed by hand. Read via: visual, text-layer.
  → [[extracted/khan-2026-water-kefir/tables/table-3.md|Table 3]]
- **Table 4** (p. 10): 11 GEM analysis tools in two groups, constraint-based and graph-based. Printed
  sideways. Read via: visual, text-layer.
  → [[extracted/khan-2026-water-kefir/tables/table-4.md|Table 4]]
- **Fig. 1** (p. 5): the conceptual framework — four omics branches from one sample, converging on
  preprocessing, integration and interpretation. Read via: visual, text-layer.
  → [[extracted/khan-2026-water-kefir/figures/fig-1.md|description]]
- **Fig. 2** (p. 12): the six-panel GSMM workflow for designing and validating a minimal SynCom, with
  an iteration loop. Read via: visual, text-layer.
  → [[extracted/khan-2026-water-kefir/figures/fig-2.md|description]]
- **Fig. 3** (p. 13): a ring of ten claimed advantages of GEM-guided SynComs. Read via: visual,
  text-layer. → [[extracted/khan-2026-water-kefir/figures/fig-3.md|description]]
- No equations ([[extracted/khan-2026-water-kefir/equations.md|equations]]).

![[extracted/khan-2026-water-kefir/figures/fig-2.png]]

## Limitations & Open Questions

- **Stated by the authors** (§Challenges…, pp. 13–14; §Outlook, p. 15): many water-kefir microbes are
  poorly characterised, so genes "can be misannotated and labelled as hypothetical proteins with
  unknown functions"; secondary-metabolite gene clusters "evolve rapidly and often vary between
  species and strains"; yeast genomes are harder to reconstruct than bacterial ones; and "the
  application of comprehensive multi-omics on fermented foods remains limited".
- **The central integrated study does not exist yet**, by the review's own admission (p. 4). The
  roadmap and the GSMM workflow are both proposals.
- **No result of its own, and no conditions with the results it reports** (ingest observation). No
  temperature appears anywhere in the article; `not stated` therefore fills most of the Conditions
  column above.
- **Figure 3 claims ten advantages and quantifies none of them**
  ([[extracted/khan-2026-water-kefir/gaps.md|gaps]] item 2), in a review that elsewhere reports
  existing SynComs performing *worse* than the traditional grains.
- **Within-source problems** (ingest observation), numbered in
  [[extracted/khan-2026-water-kefir/gaps.md|gaps]]: Figure 1 leaves volatilomics out of its own
  framework although the text and Table 1 treat it as a layer (item 1); Table 1 identifies its studies
  only by reference number (item 3); the 32 tools of Tables 2–4 are listed without version numbers or
  access dates, though four carry a version in their name (item 4); and two reference numbers are
  printed where the reading order reverses them (item 6).
- **An extraction caveat, not a source one:** `tools/extract.py` could not assemble this article and
  the text was rebuilt by hand-written passes; what that involved, and what was checked, is in
  [[extracted/khan-2026-water-kefir/audit.md|audit]].

## Entities

- [[water-kefir]]: food-product, the fermented beverage the review is about
- [[water-kefir-grains]]: substrate-ingredient, the dextran matrix used as inoculum
- [[dextran]], [[mannitol]], [[lactic-acid]], [[acetic-acid]], [[biogenic-amine]]:
  compound-metabolite, the grain matrix and the metabolites the review wants to control
- [[synthetic-microbial-community]], [[cross-feeding]], [[core-microbiome]], [[starter-culture]],
  [[metagenome-assembled-genome]]: concept, the ideas the argument runs on
- [[genome-scale-metabolic-model]], [[flux-balance-analysis]], [[cobra-toolbox]], [[carveme]],
  [[gapseq]], [[modelseed]], [[smetana]], [[metage2metabo]], [[mofa]], [[mixomics]]:
  computational-model, the modelling and integration tools
- [[kegg]], [[bigg]]: dataset, the reference databases the reconstruction tools are built on
- [[liquorilactobacillus-hordei]], [[liquorilactobacillus-hilgardii]], [[zymomonas-mobilis]],
  [[bifidobacterium-aquikefiri]], [[brettanomyces-bruxellensis]], [[zygotorulaspora-florentina]],
  [[saccharomyces-cerevisiae]], [[lacticaseibacillus-paracasei]]: organism-strain, the water-kefir
  community members named with a role
- [[metagenomics]], [[transcriptomics]], [[proteomics]], [[metabolomics]], [[volatilomics]],
  [[multiomics-integration]], [[16s-rrna-gene-sequencing]], [[gc-ms]], [[lc-ms]],
  [[nmr-spectroscopy]]: analytical-method and process, the measurement layers
- [[efsa]], [[fda]], [[gras]], [[novel-food-authorization]]: regulatory-safety and organization, the
  approval routes discussed
- [[fermentation-scale-up]], [[foodomics]], [[off-flavor]]: the industrial context

Mentioned without a page: *Liquorilactobacillus nagelii*, *Oenococcus aquikefiri*,
*Saccharomyces bayanus*, *Haemophilus influenzae*, *Lactobacillus curvatus*, acetic acid bacteria,
lactic acid bacteria, glycerol, acetoin, gluconic acid, ethanol, carbon dioxide, short-chain fatty
acids, GABA, ethyl acetate, sulphur compounds, exopolysaccharide (EPS), amplicon sequencing,
shotgun metagenomics, MultiPower, coda4microbiome, MetaPhlAn 4, Kraken 2, Bakta, RAST, GeneMark-ETP,
antiSMASH, DeepBGC, SwissProt, UniProt, MetaCyc, TCDB, Snakemake, IMP, gNOMO, gNOMO2, mmvec, NMFGOT,
mCIA, MiBiOmics, PALM, OmicsAnalyst, ViMO, Pathway Tools, RAVEN Toolbox 2.0, Merlin 4.0,
Reconstructor, AuReMe, SteadyCom, Microbiome Modeling Toolbox 2.0, OptCom, d-OptCom, DyMMM, DFBAlab,
MeneTools, NetSeed, NetCooperate, CoMiDA, MiSCoTo, Meneco, dFBA, FVA, pFBA, QPS, AMR, BGCs, MAGs,
milk kefir, kombucha, Kabura-zushi, soy whey, dried figs.

## Relation to Other Sources

- **The wiki's second traditional-fermentation source**, after [[li-2026-baijiu-yeasts]], and the two
  take opposite routes to the same goal. Both want a defined, reproducible version of a traditional
  fermentation; [[li-2026-baijiu-yeasts]] gets there by isolating and screening strains from the
  existing [[daqu]] community and ranking them with a trained model, while this review proposes
  reconstructing each candidate's metabolism and computing the minimal community that makes the
  target metabolites. One is empirical and finished; the other is computational and, by its own
  statement, not yet done.
- **It adds a community-scale use of [[genome-scale-metabolic-model]]s** that the wiki's other
  sources only gesture at. [[xiao-2025-ml-omics]] couples GEMs to reinforcement learning for
  bioprocess optimisation, [[ullah-2026-enzyme-engineering]] uses flux balance analysis to pick
  enzyme candidates, [[lu-2026-microbial-proteins]] names COBRA/memote for biosafety, and
  [[chen-2020-terpenoid-flavor]] calls genome-scale modelling useful but blind to protein expression
  and metabolite efflux. This review is the first of the five to treat the model as the design instrument itself, and the
  only one to state its limit in members (comparison over the five source pages citing this entity;
  ingest observation): COBRA methods are "only suitable for communities with
  up to ten members" (p. 9).
- **On multi-omics it agrees with [[xiao-2025-ml-omics]] and goes further.** Both argue that single
  layers mislead and that integration is the point; this one adds the concrete obstacles — reference
  databases that underrepresent fermented-food taxa, compositional data, missing values, and
  inconsistent compound naming across platforms — and tabulates the tools (Table 2).
- **Its regulatory section is the wiki's second**, after [[lu-2026-microbial-proteins]], and the
  first of the two to treat a *community* rather than a single production strain as the regulated
  object (comparison of the two source pages with a regulatory section; ingest observation). The
  problem it raises — that every member needs an AMR and safety assessment, and that the product is
  not one organism — has no counterpart in the single-strain sources.
- **Where it is weakest is where the enzyme sources are strongest.** It names no enzyme and no
  protein engineering anywhere, so the mechanism by which a community makes a flavour compound stays
  at the level of pathways and species (ingest observation).
