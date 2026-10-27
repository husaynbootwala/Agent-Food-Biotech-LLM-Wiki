---
title: "Metabolic Engineering Strategies for Sustainable Terpenoid Flavor and Fragrance Synthesis"
type: source
source_type: paper
aliases: ["Chen et al. 2020", "terpenoid flavor and fragrance review"]
sources: [chen-2020-terpenoid-flavor]
raw_file: "12 terpenoid flavor and fragrance.pdf"
authors: [Xixian Chen, Congqiang Zhang, Nicholas D. Lindley]
year: 2020
venue: "Journal of Agricultural and Food Chemistry 68, 10252−10264"
doi: "10.1021/acs.jafc.9b06203"
article_type: "Review"
created: 2026-10-27
updated: 2026-10-27
---

# Metabolic Engineering Strategies for Sustainable Terpenoid Flavor and Fragrance Synthesis

**One-line summary:** A review of how [[escherichia-coli]] and [[saccharomyces-cerevisiae]] are
engineered to make flavor and fragrance [[terpenoid]]s at industrial titers — by choosing or inventing
the route to [[isopentenyl-pyrophosphate]] and [[dimethylallyl-pyrophosphate]], then balancing the
pathway with transcriptional, translational and post-translational tools, then rebuilding the host
genome around it (Abstract, p. 1).

**Extraction:** [[extracted/chen-2020-terpenoid-flavor/fulltext.md|full text]] ·
[[extracted/chen-2020-terpenoid-flavor/audit.md|audit]] ·
[[extracted/chen-2020-terpenoid-flavor/gaps.md|gaps]]

## Overview

Terpenoids are "the most structurally diverse natural products found in nature", more than 50 000 of
them identified, and many are flavor and fragrance molecules (§INTRODUCTION, p. 1). The review's case
for making them microbially is an economic one before it is a technical one: natural α-ionone needs
"50−100 tons of raspberries which is equivalent to 20 ha of land to produce a single gram", because
raspberries contain 9–18 μg/kg of it (p. 1). Chemical synthesis is the incumbent alternative, and
[[metabolic-engineering]] is offered as the route to "nature-identical molecules without some of the
stereochemistry problems associated with chemical synthesis" (p. 1).

The body then follows the carbon: the four routes to the C5 building blocks (§Pathway Design, p. 2),
their condensation and diversification into products (§Diversification of Terpenoid Structures, p. 3),
and three tiers of optimization — transcriptional (§Transcriptional Control, p. 5), translational and
post-translational (§, p. 6), and genomic and strain-level (§Genomic and Strain Optimization, p. 7).
Table 2 (p. 3) collects 34 published titers for 17 distinct products in the two hosts and cell-free (count of distinct product names in `table-2.csv`; ingest observation). The review is explicit
that it leaves out media and bioprocess optimization, "which are complementary to the genetic
engineering effort" (p. 2).

The whole 13-page article was read: text, both tables and all three figures, each figure panel read
from the image rather than from its caption. The article has no supporting information, no appendix
and no data-availability statement, so nothing it refers to lies outside `raw/`
([[extracted/chen-2020-terpenoid-flavor/gaps.md|gaps]]).

## Key Contributions

- **A four-way comparison of the routes to the C5 precursors** on energetics rather than on history:
  the [[methylerythritol-phosphate-pathway]] and the [[mevalonate-pathway]] against two artificial
  [[isoprenoid-alcohol-pathway]] designs, scored by enzymatic steps, carbon efficiency, ATP balance,
  redox balance and cofactor requirement ([[extracted/chen-2020-terpenoid-flavor/tables/table-1.md|Table 1]], p. 2;
  [[extracted/chen-2020-terpenoid-flavor/figures/fig-1.md|Fig. 1]], p. 2).
- **A results table organized by carbon number** — C10 monoterpenoids, C13 apocarotenoids, C15
  sesquiterpenoids, C40 carotenoids — with product, carbon source, host, titer and the engineering
  strategy behind it ([[extracted/chen-2020-terpenoid-flavor/tables/table-2.md|Table 2]], p. 3).
- **A tool taxonomy** that sorts the molecular biology toolbox into transcriptional, translational and
  post-translational, and genomic layers, the first two for balancing a pathway and the third for
  improving the chassis ([[extracted/chen-2020-terpenoid-flavor/figures/fig-3.md|Fig. 3]], p. 4).
- **The argument that storage capacity, not pathway flux, limits the carotenoids**: because carotenoids
  are "sequestered in the cell membrane", the answer is [[membrane-engineering]] and
  [[lipid-engineering]] rather than more precursor (p. 8).
- **A diagnosis of why monoterpenoids and carotenoids lag**: "GPP (C10) and GGPP (C20), are not as
  readily available as FPP (C15), imposing a major constraint on pathway flux" (§OUTLOOK, p. 8).

## Experimental System

A review: it reports others' results and runs no experiments of its own. What it covers substantively:

- **Organisms and strains:** [[escherichia-coli]] and [[saccharomyces-cerevisiae]], named in the
  abstract as "the two industrial platform microorganisms". They are the only two hosts in Table 2:
  20 rows name *E. coli*, 12 name *S. cerevisiae* and 2 are cell-free (count over all 34 rows of
  Table 2; ingest observation). Named as sources of genes or as alternatives without further treatment:
  *Coniophora puteana*, *Agrocybe aegerita*, *Catharanthus roseus*, *Salvia fruticosa*,
  *Citrus limon*, *Sideritis pomifera*, *Pantoea ananatis*, *P. agglomerans*, *Blakeslea trispora*,
  Archaea and Chloroflexi bacteria, and oleaginous yeast as a future host.
- **Enzymes and proteins:** [[terpene-synthase]] (the review's central bottleneck class),
  [[prenyltransferase]]s (GPPS, NPPS, FPPS, GGPPS and the cis-prenyltransferases),
  [[carotenoid-cleavage-dioxygenase]] (CCD), [[cytochrome-p450]] (CYP450 BM3),
  [[hmg-coa-reductase]] (HMGR) and [[ispg]] as the two named rate-limiting steps of the two natural
  pathways, and the carotenogenic enzymes CrtE, CrtB, CrtI, CrtZ and CrtW.
- **Computational models:** none is named or benchmarked. The review refers to "In silico genome-scale
  modeling" for target identification, pointing at a [[genome-scale-metabolic-model]] review rather
  than at a model (p. 7), to "a computer-aided predictive framework … to predict the activity of
  terpene synthases, although the scope is limited to several successful cases" (p. 4), and to a
  principal component analysis of proteomics data that identified a bottleneck
  ([[principal-component-analysis]], p. 4). Nothing is given a name, an architecture or a performance
  figure (ingest observation).
- **Substrates and products:** glucose, glycerol and LB medium as carbon sources, with isopentenol and
  dimethylallyl alcohol as fed precursors for the artificial routes; the products are the 17 terpenoids
  of Table 2 (§Table 2, p. 3).

## Conditions & Scale

The review reports titers without the conditions that produced them. **Table 2 gives no temperature,
pH, medium, process mode or duration for any of its 34 rows** — only the carbon source, and three rows
leave even that blank ([[extracted/chen-2020-terpenoid-flavor/gaps.md|gaps]] item 10). Conditions in
this wiki therefore read `not stated` for most rows, with what the body text adds:

- **Scale:** `industrial` for the one result given a vessel size — ">130 g/L β-farnesene production in
  200 000 L industrial bioreactors" (p. 7). `in vitro` for the two cell-free rows and for the
  27-enzyme system (p. 8). `bench` is never stated with a volume anywhere in the article. Elsewhere
  `not stated`.
- **Process mode** appears only in the text, for four results: fed-batch for 722 mg/L zeaxanthin
  (p. 5), fed-batch for 2.0 g/L β-carotene against 212 mg/L in batch (p. 7), a "5-day fed-batch
  process" for ~2.4 g/L lycopene (p. 8), and "in 5 days" for the >15 g/L cell-free monoterpenes
  (p. 8). "Batch process" is stated for the 635 mg/L 1,8-cineole and 505 mg/L linalool result (p. 6).
- **Temperature** is named once as a strategy rather than a value: "temperature control to decouple
  growth and production" for 235 mg/L astaxanthin (Table 2, p. 3). No number is printed.
- **Toxicity thresholds** are the one condition reported consistently: limonene "inhibits
  *S. cerevisiae* growth at 60 mg/L" (p. 7). See [[product-toxicity]].

## Scope & Structure

1. **Pathway design — the building blocks (p. 2).** Four routes to IPP and DMAPP. The
   [[methylerythritol-phosphate-pathway]] is "unique to eubacteria and plant plastids", seven steps
   from G3P and pyruvate, with Dxs, IspD, IspF and Idi (SIDF) the initially identified rate-limiting
   enzymes and [[ispg]] the deeper bottleneck. The [[mevalonate-pathway]] is six steps from acetyl-coA
   with HMGR, MK, PMK and Idi rate-limiting. Two artificial routes phosphorylate fed isoprenoid
   alcohols in two steps (ISO → IPP; DMAA → DMAPP).
2. **Diversification (p. 3).** Prenyltransferases condense IPP and DMAPP to GPP, FPP and GGPP, and the
   cis-prenyltransferases to NPP, Z,E-FPP and Z,Z-FPP; terpene synthases then cyclize these to
   products, and CCDs cleave carotenoids to apocarotenoids.
3. **Balancing the pathway (p. 5).** Promoter libraries, transcription factors and dynamic promoters
   ([[dynamic-regulation]]); then RBS and 5′ UTR libraries, enzyme engineering and
   [[enzyme-fusion]] (pp. 5–7).
4. **Genomic and strain optimization (pp. 7–8).** "Push-and-pull" flux engineering,
   [[crispr-cas9]] multiplex editing, [[genome-scale-metabolic-model]]-guided target selection,
   [[adaptive-laboratory-evolution]], cell-free biosynthesis, [[in-situ-product-recovery]], and
   [[membrane-engineering]] and [[lipid-engineering]] for storage.
5. **Outlook (p. 8).** Screening throughput, the gap between achieved and theoretical yields, and
   scale-up stability.

## Main Claims

- **Balancing beats overexpression.** "Metabolic engineering has come to understand that achieving high
  TRYs for commercial production is more than simply overexpressing the pathway enzymes. The desirable
  metabolic flux needs to be harmonized with cell growth" (p. 1). This is the organizing claim; the
  three tiers of tools all serve it.
- **The artificial routes buy energetics at the cost of sustainability.** Alternative pathway 2 reaches
  carbon efficiency 1 against 0.83 for both natural pathways, in two steps against six or seven, and
  with no redox cost (Table 1, p. 2) — but "the pathway uses isopentenol as a pathway substrate and is
  therefore dependent on a petrochemical feedstock … not really a sustainable situation" (p. 3). The
  review raises this against its own sustainability framing.
- **Terpene synthases are the bottleneck, and they are hard to predict.** They "have low catalytic
  efficiency, and hence, they are often the bottleneck enzyme" (p. 4); a minor mutation near the active
  site "can result in a totally different product being formed", which "renders functional assignment
  of terpene synthases, a daunting task and limiting the possibility of in silico screening" until
  structure−function relationships are established (§Diversification…, p. 4).
- **Precursor availability, not synthase activity, explains which products lag.** Monoterpenoids (from
  GPP) and carotenoids (from GGPP) have no results near theoretical yield, while the C15 route through
  FPP does; "GPP (C10) and GGPP (C20), are not as readily available as FPP (C15)" (p. 8; the comma is as printed).
- **Carotenoid production is limited by where the product goes, not by how fast it is made.** Carotenes
  rupture *E. coli* membranes at high content, so "the main challenge … is to increase cellular storage
  capacity to capture carotenoids" (p. 8).
- **Screening is the rate-limiting step of strain engineering.** "Very few flavor and fragrance
  terpenoids can be detected in a high-throughput manner", so proof-of-concept
  [[high-throughput-screening]] work is "limited to products such as colored carotenoids" (p. 8).

> [!contradiction] The 1,8-cineole titer differs between the text and Table 2
> The body text gives "a total of 635 mg/L 1,8-cineole and 505 mg/L linalool … in a batch process"
> (p. 6); [[extracted/chen-2020-terpenoid-flavor/tables/table-2.md|Table 2]] (p. 3) gives **653 mg/L**
> for 1,8-cineole. Both cite the same study (ref 87) and the linalool value agrees in both places, so
> only this one number is in doubt and the review gives no way to decide it.
> See [[contradictions#cineole-titer-text-vs-table-chen-2020]].

## Quantitative Results

All 34 rows of Table 2, then the values that appear only in the body text. Table 2 prints no
conditions, so those rows carry the carbon source and `not stated` for everything else (§7.7).

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Terpenoids identified to date | more than 50 000 | count | n/a (background figure) | not stated | n/a (not an experimental result) | §INTRODUCTION, p. 1 |
| α-Ionone content of raspberries | between 9 and 18 | μg/kg | n/a (plant material) | not stated | n/a (not an experimental result) | §INTRODUCTION, p. 1 |
| Raspberries needed per gram of natural α-ionone | 50−100 | tons | n/a (extraction figure) | not stated | equivalent to 20 ha of land | §INTRODUCTION, p. 1 |
| Titer of linalool | 505 | mg/L | [[escherichia-coli]] | not stated | glucose; push and pull, increase GPP | Table 2, p. 3 |
| Titer of 1,8-cineole (Table 2) | 653 | mg/L | [[escherichia-coli]] | not stated | glucose; increase GPP and cineole synthase copy number | Table 2, p. 3 |
| Titer of 1,8-cineole and linalool (text) | 635; 505 | mg/L | [[escherichia-coli]] | not stated | batch process; ispA S81F; both synthases optimized | §Translational…, p. 6 |
| Titer of limonene | 2.7 | g/L in organic layer | [[escherichia-coli]] | not stated | glycerol; organic overlay | Table 2, p. 3 |
| Titer of limonene | 600 | mg/L | [[escherichia-coli]] | not stated | glucose; bottleneck enzyme found by PCA of proteomics | Table 2, p. 3 |
| Titer of limonene | 0.9 | g/L | [[saccharomyces-cerevisiae]] | not stated | glucose; orthogonal NPP pathway | Table 2, p. 3 |
| Titer of limonene | 166 | mg/L | [[saccharomyces-cerevisiae]] | not stated | glucose; orthogonal NPP pathway, synthase engineering, dynamic promoter | Table 2, p. 3 |
| Titer of limonene | 12.5 | g/L | n/a (cell-free) | in vitro | glucose; balanced cofactor regeneration | Table 2, p. 3 |
| Limonene titer improvement from the orthogonal NPP pathway | 6 | -fold, to nearly 1 g/L | [[saccharomyces-cerevisiae]] | not stated | FPP synthase cannot metabolize NPP, removing competition | §Diversification…, p. 3 |
| Monoterpenoid titer increase when both NPP and GPP are available | 2 to 3 | -fold | [[saccharomyces-cerevisiae]] | not stated | vs. GPP only | §Diversification…, p. 3 |
| Limonene production increase from an additional limonene synthase gene | ∼40 | % | not stated | not stated | target identified by PCA of targeted proteomics | §Diversification…, p. 4 |
| Titer of geraniol | 1.68 | g/L | [[saccharomyces-cerevisiae]] | not stated | glucose; geraniol synthase and erg20 engineered | Table 2, p. 3 |
| Titer of geraniol | 1.12 | g/L | [[escherichia-coli]] | not stated | carbon source not printed; RBS tuning of GPPS | Table 2, p. 3 |
| Titer of geraniol | 0.6 | g/L | [[escherichia-coli]] | not stated | glycerol; alternative isoprenoid alcohol pathway; from 40 g/L glycerol | Table 2, p. 3; §Pathway Design, p. 2 |
| Spread of geraniol titer across 9 geraniol synthases | more than 10 | -fold | not stated | not stated | GESs from various hosts; best from *Catharanthus roseus* | §Translational…, p. 6 |
| Titer of sabinene | 15.9 | g/L | n/a (cell-free) | in vitro | glucose; balanced cofactor regeneration | Table 2, p. 3 |
| Titer of sabinene | 113 | mg/L | [[saccharomyces-cerevisiae]] | not stated | glucose; orthogonal NPP pathway, synthase engineering, dynamic promoter | Table 2, p. 3 |
| Titer of α-ionone | 480 | mg/L | [[escherichia-coli]] | not stated | glucose; multidimensional heuristic process | Table 2, p. 3 |
| Titer of α-ionone | 400 | mg/L | [[escherichia-coli]] | not stated | carbon source not printed; downstream development | Table 2, p. 3 |
| Titer of β-ionone | 500 | mg/L | [[escherichia-coli]] | not stated | glucose; modular metabolic engineering | Table 2, p. 3 |
| Titer of β-ionone | 183 | mg/L | [[saccharomyces-cerevisiae]] | not stated | glucose; CCD activity engineered | Table 2, p. 3 |
| α-Ionone and β-ionone increase from mutating a membrane-interacting α-helical sequence of CCD | 2- and 4- fold (as printed) | -fold | [[escherichia-coli]]; [[saccharomyces-cerevisiae]] | not stated | respectively for α- and β-ionone | §Translational…, p. 6 |
| Titer of β-copaene | 215 | mg/L | [[escherichia-coli]] | not stated | glycerol; enzyme discovery from *Coniophora puteana* | Table 2, p. 3 |
| Titer of cubebol | 497 | mg/L | [[escherichia-coli]] | not stated | glycerol; enzyme discovery from *Coniophora puteana* | Table 2, p. 3 |
| Titer of β-farnesene | 130 | g/L | [[saccharomyces-cerevisiae]] | industrial | glucose; central metabolism rewired; >30 strain improvement steps; 200 000 L bioreactors | Table 2, p. 3; §Genomic…, p. 7 |
| Titer of bisabolol | 9.1 | g/L | [[escherichia-coli]] | not stated | glycerol; in situ recovery into vegetable oil | Table 2, p. 3 |
| (−)-α-Bisabolol extracted from broth by vegetable oil | more than 98 | % | [[escherichia-coli]] | not stated | green and cheap vegetable oils | §Genomic…, p. 8 |
| Titer of bisabolene | 5.2 | g/L | [[saccharomyces-cerevisiae]] | not stated | glucose; Prb1, rox1, yjl064w, ypl062w deleted | Table 2, p. 3 |
| Titer of viridiflorol | 25.7 | g/L | [[escherichia-coli]] | not stated | carbon source not printed; transcription and translation control | Table 2, p. 3 |
| Viridiflorol carbon yield and titer range | 0.22; 25.7−30 | g-viridiflorol/g-glucose; g/L | [[escherichia-coli]] | not stated | near theoretical carbon yield; with amorphadiene | §OUTLOOK, p. 8 |
| Titer of lycopene | 200 | mg/L | [[escherichia-coli]] | not stated | LB media; artificial pathway, 5 mM prenyl alcohol fed; ∼60% conversion | Table 2, p. 3; §Pathway Design, p. 2 |
| Titer of lycopene | 1500 | mg/L | [[escherichia-coli]] | not stated | glucose; multidimensional heuristic process | Table 2, p. 3 |
| Titer of lycopene | 2.37 | g/L | [[saccharomyces-cerevisiae]] | not stated | glucose; lipid body engineering; text gives ∼2.4 g/L in a 5-day fed-batch | Table 2, p. 3; §Genomic…, p. 8 |
| Titer of lycopene | 2.3 | g/L | [[saccharomyces-cerevisiae]] | not stated | glucose; Idi and CrtE fused with peptide tags | Table 2, p. 3 |
| Titer of lycopene | 3.28 | g/L | [[saccharomyces-cerevisiae]] | not stated | glucose; transcriptional control plus CrtE/CrtB/CrtI screening | Table 2, p. 3 |
| Lycopene specific yield, before and after lipid body engineering | 56.2 → 73.5 | mg/g dcw | [[saccharomyces-cerevisiae]] | not stated | lipid droplets created for storage | §Genomic…, p. 8 |
| Lycopene titer improvement from CrtE/CrtB/CrtI screening across three hosts | 22 | -fold | [[saccharomyces-cerevisiae]] | not stated | more active enzyme variants identified | §Translational…, p. 6 |
| Lycopene titer increase from Idi–CrtE peptide-tag fusion (1:2 stoichiometry) | 58 | % | [[saccharomyces-cerevisiae]] | not stated | substrate transfer to CrtE | §Translational…, p. 7 |
| Titer of lycopene from a three-host enzyme combination | 118 | mg/L | not stated; the next sentence contrasts it with "another similar example in *E. coli*", and Table 2's reference-70 row is *S. cerevisiae* | not stated | batch; CrtE *P. ananatis*, CrtB *P. agglomerans*, CrtI *B. trispora* | §Translational…, p. 6 |
| Titer of β-carotene | 44.8 | mg/g DCW | [[escherichia-coli]] | not stated | glycerol; extracellular membrane engineering | Table 2, p. 3 |
| Titer of β-carotene | 2 | g/L | [[escherichia-coli]] | not stated | glucose; CRISPR-Cas9 genome editing; text says fed-batch | Table 2, p. 3; §Genomic…, p. 7 |
| Titer of β-carotene | 1.156 | g/L | [[saccharomyces-cerevisiae]] | not stated | glucose; sequential control of upstream, downstream and competing pathways | Table 2, p. 3 |
| β-Carotene titer improvement by iterative CRISPR-Cas9 strain engineering | 7.5 → 212 | mg/L | [[escherichia-coli]] | not stated | batch processes; 33 genomic targets and >100 modification combinations tested | §Genomic…, p. 7 |
| β-Carotene content increase from Almgs plus membrane lipid pathway overexpression | 2.7 | -fold | [[escherichia-coli]] | not stated | intracellular membrane vesicles induced | §Genomic…, p. 8 |
| Titer of zeaxanthin | 722.46 | mg/L | [[escherichia-coli]] | not stated | glucose; dynamic promoter control; text gives 722 mg/L in fed-batch | Table 2, p. 3; §Transcriptional Control, p. 5 |
| Zeaxanthin increase from FPP-responsive dynamic promoters | 2 | -fold | [[escherichia-coli]] | not stated | PrstA and PgadE control up- and downstream modules | §Transcriptional Control, p. 5 |
| Titer of astaxanthin | 320 | mg/L | [[escherichia-coli]] | not stated | glucose; multidimensional heuristic process | Table 2, p. 3 |
| Titer of astaxanthin | 432.82 | mg/L | [[escherichia-coli]] | not stated | glycerol; genome modification, enzyme engineering, plasmid stability | Table 2, p. 3 |
| Titer of astaxanthin | 235 | mg/L | [[saccharomyces-cerevisiae]] | not stated | glucose; temperature control to decouple growth and production | Table 2, p. 3 |
| Astaxanthin yield improvement from the GlpF–CrtW–CrtZ fusion | more than 2 | -fold | not stated | not stated | glycerol transporter fused to the N-terminus of CrtW and CrtZ | §Translational…, p. 7 |
| Productivity improvement from longer linkers in a CCD–LcyE fusion | 2.5 | -fold | not stated | not stated | linker length regulates fusion protein activity | §Translational…, p. 7 |
| Activity gain of ClLimS H570Y and SpSabS H561F with NPP | 2; 2.5 | -fold | n/a (purified synthases) | not stated | residue analogous to SfCinS1 F571 | §Translational…, p. 6 |
| Amorphadiene titer increase from efflux transporter expression | more than 3 | -fold | [[escherichia-coli]] | not stated | tolC with macAB, emrAB or emrKY | §Genomic…, p. 8 |
| Limonene concentration that inhibits yeast growth | 60 | mg/L | [[saccharomyces-cerevisiae]] | not stated | growth inhibition threshold | §Genomic…, p. 7 |
| Fitness improvement after adaptive laboratory evolution to limonene | 9 | -fold | [[saccharomyces-cerevisiae]] | not stated | 200 generations; Tcb3p truncation identified by reverse engineering | §Genomic…, p. 7 |
| Monoterpenes from a cell-free system of 27 purified enzymes | more than 15 | g/L | n/a (cell-free) | in vitro | glucose; NAD(P)H and ATP regeneration balanced; 5 days; limonene, pinene, sabinene | §Genomic…, p. 8 |
| CRISPR-Cas9 multiplex capacity reported | 12 kb knockout; 8 kb integration; up to 3 genes | kb; genes | [[escherichia-coli]] | not stated | optimized system; simultaneous mutations | §Genomic…, p. 7 |
| Native-pathway carbon efficiency vs. alternative pathway 2 | 0.83; 1 | dimensionless | n/a (pathway accounting) | not stated | both natural pathways 0.83; alternative pathway 2 reaches 1 | Table 1, p. 2 |
| Enzymatic steps, four routes to the C5 precursors | 7; 6; 8; 2 | steps | n/a (pathway accounting) | not stated | nonmevalonate; mevalonate; alternative 1; alternative 2 | Table 1, p. 2 |

Values are copied as printed, including the review's mixture of mg/L and g/L and the one specific
yield in mg/g DCW. Titers from Table 2 are not comparable with one another: the table states no
conditions, and the two cell-free rows are not whole-cell results at all (§7.7).

## Figures & Tables

- **Table 1** (p. 2): the four routes to IPP and DMAPP compared on steps, carbon efficiency, ATP and
  redox balance and cofactor need. Read via: layout-tool, visual.
  → [[extracted/chen-2020-terpenoid-flavor/tables/table-1.md|Table 1]]
- **Table 2** (p. 3): 34 published titers for 17 terpenoids in *E. coli*, *S. cerevisiae* or cell-free
  systems, with carbon source and strategy. Read via: layout-tool, visual.
  → [[extracted/chen-2020-terpenoid-flavor/tables/table-2.md|Table 2]]
- **Fig. 1** (p. 2): the two natural and two artificial routes to IPP and DMAPP, with rate-limiting
  enzymes in red. Read via: visual, text-layer.
  → [[extracted/chen-2020-terpenoid-flavor/figures/fig-1.md|description]]
- **Fig. 2** (p. 4): the downstream map from IPP and DMAPP through the prenyltransferases to
  monoterpenoids, sesquiterpenoids, carotenoids and apocarotenoids, with structures drawn. Read via:
  visual, text-layer. → [[extracted/chen-2020-terpenoid-flavor/figures/fig-2.md|description]]
- **Fig. 3** (p. 4): nine molecular biology tools in three tiers — transcriptional, translational and
  post-translational, and genomic. Read via: visual, text-layer.
  → [[extracted/chen-2020-terpenoid-flavor/figures/fig-3.md|description]]
- No equations ([[extracted/chen-2020-terpenoid-flavor/equations.md|equations]]).

![[extracted/chen-2020-terpenoid-flavor/figures/fig-1.png]]

## Limitations & Open Questions

- **Stated by the authors** (§OUTLOOK, p. 8): few flavor and fragrance terpenoids can be screened at
  high throughput, so strain engineering is limited to what can be detected; only "a handful of
  reports demonstrated production yields anywhere near the theoretical yields"; and "during scale-up,
  strain stability and heterogeneity often leads to significantly reduced productivity".
- **The scope is declared and narrow**: media and bioprocess optimization are excluded (p. 2), so the
  titers are reported without the process that produced them. This is the direct cause of the missing
  conditions above.
- **No conditions with the numbers** (ingest observation). Table 2's 34 rows carry no temperature, pH,
  medium, mode or time, and three carry no carbon source
  ([[extracted/chen-2020-terpenoid-flavor/gaps.md|gaps]] item 10). Titers in this wiki from Table 2
  therefore read `not stated` for those fields and must not be compared across rows.
- **Within-source problems** (ingest observation), all numbered in
  [[extracted/chen-2020-terpenoid-flavor/gaps.md|gaps]]: the 1,8-cineole titer differs between the
  text and Table 2 (item 1, the callout above and a register entry); Fig. 1 colours PMK as not
  rate-limiting although the text names it so and the caption says red marks the rate-limiting enzymes
  (item 2); Fig. 2 labels two different structures "β-copaene" and draws no cubebol, although the text
  and Table 2 name both (item 3); Fig. 2 prints "astaxathin" twice (item 4);
  "glyceraldehype-3-phosphate" is printed for glyceraldehyde-3-phosphate in the body and again in the
  abbreviations (item 5); "2- and 4- fold" is printed with a space (item 6, verified on a 400 dpi
  crop and kept verbatim); the abbreviations list prints "GGGPP, geranylgeraynyl pyrophosphate",
  "farnesyl pyrophospahte" and "CrtZ, β-carotene hydrolylase" (item 7); MEC is named differently in
  the body and in the abbreviations (item 8); and Table 1's bottom-right cell is printed empty with no
  explanation (item 9). Only item 1 changes a number the wiki reports, so only it is in the register
  (§7.4).
- **The sustainability argument is not carried through to the artificial pathways** (ingest
  observation). The review opens on land use and sustainability, and its most carbon-efficient route
  depends on a petrochemical feedstock, which it notes (p. 3) without revisiting in the outlook.
- **No food evidence.** Despite the title and the journal, no sensory, stability or food-matrix result
  appears anywhere; the evidence throughout is titers in fermenters (ingest observation).

## Entities

- [[terpenoid]]: concept, the compound class the review is about
- [[isopentenyl-pyrophosphate]], [[dimethylallyl-pyrophosphate]], [[geranyl-pyrophosphate]],
  [[neryl-pyrophosphate]], [[farnesyl-pyrophosphate]], [[geranylgeranyl-pyrophosphate]]:
  compound-metabolite, the C5 building blocks and the prenyl precursors
- [[limonene]], [[linalool]], [[geraniol]], [[1-8-cineole]]: compound-metabolite, the C10
  monoterpenoids with titers here
- [[alpha-ionone]], [[beta-ionone]]: compound-metabolite, the C13 apocarotenoids
- [[beta-farnesene]], [[bisabolol]], [[viridiflorol]], [[beta-copaene]], [[cubebol]]:
  compound-metabolite, the C15 sesquiterpenoids
- [[lycopene]], [[beta-carotene]], [[astaxanthin]], [[zeaxanthin]]: compound-metabolite, the C40
  carotenoids
- [[mevalonate-pathway]], [[methylerythritol-phosphate-pathway]], [[isoprenoid-alcohol-pathway]]:
  pathway, the four routes compared in Table 1
- [[terpene-synthase]], [[prenyltransferase]], [[carotenoid-cleavage-dioxygenase]],
  [[hmg-coa-reductase]], [[ispg]], [[cytochrome-p450]]: enzyme, the catalytic steps the review
  engineers
- [[escherichia-coli]], [[saccharomyces-cerevisiae]]: organism-strain, the two platform hosts
- [[metabolic-engineering]], [[enzyme-fusion]], [[membrane-engineering]], [[lipid-engineering]],
  [[multidimensional-heuristic-process]], [[in-situ-product-recovery]],
  [[adaptive-laboratory-evolution]], [[crispr-cas9]], [[directed-evolution]],
  [[high-throughput-screening]], [[site-directed-mutagenesis]]: engineering-method and process, the
  toolbox of Fig. 3
- [[dynamic-regulation]], [[promoter]], [[ribosome-binding-site]], [[untranslated-region]]: the
  transcriptional and translational control points
- [[product-toxicity]], [[feedback-inhibition]], [[titer]]: concept and metric, the constraints and
  the measure
- [[genome-scale-metabolic-model]], [[principal-component-analysis]]: the two computational methods
  named, neither with a model identified
- [[fed-batch-fermentation]], [[fermentation-scale-up]], [[downstream-processing]],
  [[design-build-test-learn-cycle]], [[biofoundry]], [[bioreactor]]: the process context of the
  outlook

Mentioned without a page: *Coniophora puteana*, *Agrocybe aegerita*, *Catharanthus roseus*,
*Salvia fruticosa*, *Citrus limon*, *Sideritis pomifera*, *Pantoea ananatis*, *P. agglomerans*,
*Blakeslea trispora*, Archaea, Chloroflexi, oleaginous yeast, sabinene, pinene, bisabolene,
amorphadiene, ε-carotene, strigolactones, cholesterol, vitamin A, natural rubber, taxol precursor,
nootkatone, hydroxy-ionones, Z,E-FPP, Z,Z-FPP, MVA, MVAP, isopentenol (ISO), dimethylallyl alcohol
(DMAA), IP, DMAP, DXP, MEP, MEC, HMBPP, Dxs, Dxr, IspD, IspE, IspF, IspH, Idi, AAT, HMGS, MK, PMK,
MVD, MPD, PhoN, IPK, ThiM, ispA (S81F), erg20, GPPS, NPPS, FPPS, GGPPS, CrtE, CrtB, CrtI, CrtZ,
CrtW, LcyE, GlpF, Almgs, tolC, macAB, emrAB, emrKY, tolR, nlpI, Tcb3p, ahpC, Prb1, rox1, yjl064w,
ypl062w, SfCinS1, ClLimS, SpSabS, EL222, PrstA, PgadE, MAGE, CRMAGE, CRISPR-AID, [4Fe-4S] cluster,
lignocellulose revalorization, compound-specific biosensors, outer membrane vesicles, lipid droplets.

## Relation to Other Sources

- **The wiki's second source on microbial production of small molecules**, after
  [[li-2024-phenolic-acids]], and the two are close kin: both are *J. Agric. Food Chem.* reviews of
  pathway engineering in bacterial and yeast hosts for flavour-relevant metabolites, both organize
  themselves as precursor supply → branch construction → dynamic control, and both end by recommending
  non-rational methods. Where they differ is the binding constraint. For
  [[li-2024-phenolic-acids]] it is [[product-toxicity]] and cofactor supply; here it is precursor
  availability for C10 and C40 products and **storage capacity** for carotenoids, a constraint the
  phenolic acid review never faces because its products are secreted. Both constraints are real and
  the products differ, so this is a difference of subject, not a disagreement.
- **The two do disagree about how tolerant yeast is of its own products.**
  [[li-2024-phenolic-acids]] chooses [[saccharomyces-cerevisiae]] because it "is highly robust against
  the toxicity of secondary metabolites" (§5.2, p. 8); this review reports its growth inhibited by
  [[limonene]] at 60 mg/L and tolerance having to be evolved over 200 generations (§Genomic…, p. 7).
  Different compound classes, so a tension rather than a contradiction:
  [[contradictions#yeast-robustness-to-product-toxicity]]. On the other half of that sentence the two
  **agree**: both name this yeast as the better host for membrane-bound [[cytochrome-p450]] enzymes
  (§Diversification of Terpenoid Structures, p. 4; [[li-2024-phenolic-acids]] §5.2, p. 8).
- **It corrects a uniqueness claim made on [[li-2024-phenolic-acids]]'s page.** That page stated
  (before this ingest) that it was "the only ingested source that engineers organisms without a
  computational model". That is no longer true: this review also names no model, and
  [[yin-2024-dcpf1-glutamicum]], ingested in the same batch, names none either, so the wiki now has
  three classical [[metabolic-engineering]] sources. The claim has been rewritten there to name all
  three (scan of the sixteen source pages; ingest observation).
- **Shared hosts with every protein source.** [[escherichia-coli]] and [[saccharomyces-cerevisiae]]
  arrive here as metabolite factories rather than protein factories, so the engineering targets differ
  — flux balance and precursor supply rather than secretion, folding and glycosylation
  ([[guo-2026-milk-proteins]], [[lu-2026-microbial-proteins]], [[wu-2026-food-enzymes]]). The titers
  are not comparable across that divide: a g/L of a C15 hydrocarbon and a g/L of a secreted protein
  are different quantities under different conditions (§7.7).
- **[[adaptive-laboratory-evolution]] and [[directed-evolution]] agree with the enzyme sources.** This
  review reaches for ALE where a toxicity problem has no rational target (the 9-fold limonene fitness
  gain, p. 7), which is the same division of labour [[ullah-2026-enzyme-engineering]] and
  [[shi-2026-ai-enzyme-engineering]] describe between rational and evolutionary methods — here applied
  to a whole strain rather than to one enzyme.
- **It sets a pre-AI baseline against the AI-driven sources.** [[wu-2026-food-enzymes]],
  [[shi-2026-ai-enzyme-engineering]] and [[ren-2026-protein-generation]] design enzymes with models;
  this review's only computational gestures are an unnamed "computer-aided predictive framework" for
  terpene synthases whose "scope is limited to several successful cases" (p. 4) and genome-scale
  modelling pointed at by citation (p. 7). Its judgment that terpene synthase function is
  unpredictable from sequence is the same [[sequence-function-gap]] those sources set out to close,
  stated from the other side.
- **Register entries involving this source:**
  [[contradictions#cineole-titer-text-vs-table-chen-2020]],
  [[contradictions#yeast-robustness-to-product-toxicity]].
