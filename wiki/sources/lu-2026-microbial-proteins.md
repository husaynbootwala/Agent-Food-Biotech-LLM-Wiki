---
title: "Microbial Production of Alternative Proteins for Food Applications: Advances, Industrial Challenges, and Regulatory Status"
type: source
source_type: paper
aliases: ["Lu et al. 2026", "microbial alternative proteins review"]
sources: [lu-2026-microbial-proteins]
raw_file: "alternative proteins for food.pdf"
authors: [Zewei Lu, Zhuoer Chen, Dianqi Yang, Akhmad Awaludin Agustiar, Kailin Li, Hua Cai, Zhenni Zhu, Xiaoqiang Ma]
year: 2026
venue: "Comprehensive Reviews in Food Science and Food Safety 25:e70584"
doi: "10.1111/1541-4337.70584"
article_type: "Comprehensive review"
created: 2026-10-23
updated: 2026-10-26
---

# Microbial Production of Alternative Proteins for Food Applications: Advances, Industrial Challenges, and Regulatory Status

**One-line summary:** A review of [[precision-fermentation]] as a route to [[alternative-protein]]s for
food, organised as six protein classes — from [[soy-leghemoglobin]] and [[thaumatin]] to [[collagen]],
[[lysozyme]] and [[silk-protein]] — followed by the enabling technologies (feedstock, host,
[[heme-biosynthesis-pathway]] and other metabolic engineering, fermentation, purification), the
technological, nutritional and safety challenges, and the [[novel-food-authorization]] landscape across
jurisdictions.

**Extraction:** [[extracted/lu-2026-microbial-proteins/fulltext.md|full text]] ·
[[extracted/lu-2026-microbial-proteins/audit.md|audit]] ·
[[extracted/lu-2026-microbial-proteins/gaps.md|gaps]]

## Overview

The review argues that livestock-based protein is environmentally untenable at the scale the world
population will demand, and that microbial [[precision-fermentation]] — genetically modified
microorganisms used as "precise cellular factories for the targeted synthesis of high-value functional
ingredients" (§1.2, p. 2) — is the pivotal alternative. It is explicitly an integration paper: "a
critical gap remains: the lack of an integrated perspective that connects technological advances with
industrial scalability and regulatory preparedness. Addressing this gap is the central challenge of this
review" (§1.2, p. 2). The body surveys six protein classes with their reported titers and hosts (§2,
Table 1, pp. 4–13), then the five enabling technologies (§3, pp. 13–18), the challenges (§4, pp. 18–20)
and the regulatory landscape (§4.5, Table 2, pp. 20–23).

Everything quantitative in it is second-hand from the cited primary studies; the review reports no
experiment of its own and states no data availability
([[extracted/lu-2026-microbial-proteins/gaps.md|gaps]] items 9–10). The whole article was read, including all
five figures, both tables and the back matter. The file holds 29 pages while its own footers number them
"*N* of 30"; nothing readable is missing, but a 30th page of the published article is not in `raw/`
(gaps 1).

## Key Contributions

- A six-class taxonomy of precision-fermentation alternative proteins — coloring, flavoring and taste,
  structuring and texturizing, nutritional and functional, processing and enabling, and special
  functional proteins — with the applications mapped onto each class (§2, p. 3; Fig. 2, p. 3).
- A collected comparison of reported titers, hosts, secretion mode and production strategy over 29
  Table 1 rows (pp. 5–8), each naming one to three hosts, which carries the densest quantitative content
  in the review (ingest observation).
- A per-class host verdict: *P. pastoris* for sweet-tasting and nutritional proteins and for
  PTM-dependent targets, *E. coli* for non-glycosylated structural proteins, *B. subtilis* for umami
  peptides and amylases, with the trade-offs named each time (§2.1–§2.6, pp. 4–13).
- A statement of the interdependence of feedstock, host, metabolic engineering, fermentation and
  downstream processing, arguing for "an integrated, systems-level perspective rather than isolated
  optimization of individual steps" (§3.6, p. 18).
- A comparative regulatory survey across the EU, United States, China, the United Kingdom, Singapore,
  Canada, Australia and New Zealand, South Korea, Brazil, Thailand and India, with a per-jurisdiction
  table of approvals and labeling rules (§4.5, pp. 20–23; Table 2, p. 21; Fig. 5, p. 22).
- A safety-assessment pipeline for genetically modified production organisms built on whole-genome
  sequencing and named bioinformatic databases (§4.4, p. 20).

## Experimental System

This is a review; it reports others' results and runs no experiment of its own. What it covers
substantively:

- **Organisms and strains:** [[komagataella-phaffii]] (the dominant host, named for 16 of the 29
  Table 1 rows — a count of the rows naming it, alone or with other hosts; ingest observation),
  [[escherichia-coli]], [[bacillus-subtilis]], [[saccharomyces-cerevisiae]],
  [[corynebacterium-glutamicum]], [[kluyveromyces-marxianus]], [[kluyveromyces-lactis]],
  [[aspergillus-oryzae]], [[aspergillus-niger]], [[bacillus-megaterium]],
  [[brevibacillus-choshinensis]], [[yarrowia-lipolytica]] (as the source of the Lip2 lipase),
  [[listeria-monocytogenes]] (as a contamination hazard).
- **Enzymes and proteins:** [[soy-leghemoglobin]], [[hemoglobin]], [[myoglobin]], [[phycocyanin]],
  [[thaumatin]], [[monellin]], [[brazzein]], [[miraculin]], [[curculin]], [[beefy-meaty-peptide]],
  [[beta-casein]], [[alpha-s1-casein]], [[collagen]], [[elastin-like-polypeptide]], [[lactoferrin]],
  [[lysozyme]], [[chymosin]], [[protease]], [[alpha-amylase]], [[lipase]], [[silk-protein]],
  [[resilin-like-protein]], [[whey-protein]].
- **Computational models:** [[response-surface-methodology]] and [[artificial-neural-network]] for
  fermentation and medium optimization (§3.4, p. 16); [[machine-learning]] for promoter and
  ribosome-binding-site design and for enzyme engineering (§3.3.1, p. 15);
  [[genome-scale-metabolic-model]] reconstructions for ecological risk (§4.4, p. 20).
- **Substrates and products:** glucose, sucrose, molasses, straw and other agricultural residues, whey,
  glycerol, lignocellulosic biomass, chitin-containing waste, CO2 and methane as feedstocks (§3.1,
  p. 13); [[plant-based-meat]], [[cultivated-meat]], cheese, infant formula and beverages as products
  (§2, pp. 4–13).

## Conditions & Scale

The review gives a host and a titer for almost every result and little else; temperature, pH, medium and
duration are absent except where noted below
([[extracted/lu-2026-microbial-proteins/gaps.md|gaps]] item 9).

- **`bench`** — the scale of most headline titers, where a vessel size is given: 5-L bioreactor for
  brazzein in *P. pastoris* (§2.2.1, p. 9), for porcine lactoferrin (§2.4.1, p. 11), for human lysozyme
  (§2.4.2, p. 11) and for the spidroin scale-up (§2.6.1, p. 12); 3-L bioreactor for the acid-resistant
  α-amylase (§2.5.2, p. 11); 10-L bioreactor for the KU70-deletion Hb strain (§3.3.2, p. 15); jar
  fermenter under pH control for resilin-like protein (§2.6.2, p. 13); a lipase fermentation run for 96 h
  under methanol induction (§2.5.3, p. 12).
- **`flask`** — recombinant spider silk in *B. megaterium* in minimal medium (§2.6.1, p. 12); the
  *C. glutamicum* HEME3-ΔhrtBA hemoproteins (§3.3.2, p. 15); the 990 mg/L shake-flask ELP titer and the
  220 mg/L and 340 mg/L lysozyme constructs before scale-up (§2.3.3, p. 10; §2.4.2, p. 11).
- **`pilot`/`industrial`** — only as an aspiration: the ELP work scaled to 200-L and 500-L automated
  bioreactors (§2.3.3, p. 10), and the review repeatedly notes that "shake-flask data are often poorly
  predictive of fermenter performance" (§3.4, p. 16).
- **Named conditions**, in full: a methanol/glycerol 4:1 feeding strategy for human lactoferrin (§2.4.1,
  p. 10); growth rate 0.15 h⁻¹ for the collagen fed-batch, against 0.1 and 0.25 h⁻¹ (§2.3.2, p. 9); heat
  treatment at 90 °C for 15 min for the *B. subtilis* amylase (§2.5.2, p. 11); two-stage phycocyanin
  cultivation at 35 °C then green light (§2.1.3, p. 4); storage at 8 °C and 20 °C in the pathogen-growth
  comparison (§4.3, p. 19).
- Every other result: `not stated`.

## Scope & Structure

§1 sets the environmental case. §2 is the catalogue, one subsection per protein class, each ending in a
host comparison. §3 is the technology chain: feedstock (§3.1), host (§3.2), metabolic engineering and
gene editing (§3.3), fermentation and medium optimization (§3.4), separation and purification (§3.5),
and their interdependence (§3.6). §4 is the obstacle course: technological (§4.1), nutritional (§4.2),
safety and toxicity (§4.3), biosafety and societal acceptance (§4.4) and regulation (§4.5). §5 concludes
that translation "remains fundamentally constrained by biological and process-level complexity rather
than by protein yield alone", naming intracellular resource allocation, folding and secretion capacity
and product heterogeneity as the limits on "multiprotein coproduction" (§5, p. 23).

## Main Claims

- **Titer is no longer the limiting factor; integration is.** "Its translation into real food systems
  remains fundamentally constrained by biological and process-level complexity rather than by protein
  yield alone… current approaches largely operate in isolation and fail to recapitulate the
  compositional and structural interdependence characteristic of animal-derived foods" (§5, p. 23).
- **Host choice is a four-way trade-off** between yield, downstream processing complexity, PTM
  requirements and regulatory acceptance, and "no single host is universally optimal" (§2.1.3, p. 4;
  §3.2, pp. 13–15).
- **Secretion, not titer, often decides cost.** Intracellular expression reaches higher titers but
  requires cell disruption; the secreted *P. pastoris* hemoglobin process "eliminates the need for cell
  disruption, substantially reduces purification complexity, and consequently lowers the overall cost of
  industrial-scale manufacturing" (§3.2, p. 14). [[kluyveromyces-marxianus]] holds the largest of the
  review's Hb titres, 7270 mg/L, but "requires cell disruption" (count over Table 1; ingest
  observation) (§2.1.3, p. 8).
- **Flavor is the unsolved sensory problem.** Microbial proteins "frequently develop distinct musty
  off-flavors that require masking or removal", and current mitigation "predominantly rel[ies] on flavor
  additives" (§4.1, p. 18). See [[off-flavor]].
- **Micronutrients are the unsolved nutritional problem.** Precision-fermentation products "generally
  lack vitamin B12 and heme iron, nutrients typically provided by animal foods" (§4.2, p. 18).
- **Allergenicity assessment is not yet fit for these products:** hosts "may introduce novel allergenic
  compounds or alter immunoreactivity through modified protein structures", and "existing allergen
  databases are inadequate for comprehensive safety assessments of these novel proteins" (§4.3, p. 19).
  See [[allergenicity-assessment]].
- **Regulatory fragmentation is itself a commercialization risk**, "permissive in the US and Argentina,
  restrictive in the EU", especially for SDN3-derived products (§3.3.3, p. 16), and the review
  recommends mutual recognition agreements and aligned safety frameworks (§4.5.3, p. 23).
- **Whole-genome sequencing is the cornerstone of production-strain safety**, with short-read sequencing
  sufficient for prokaryotes and telomere-to-telomere long-read assemblies needed for complex fungal
  hosts (§4.4, p. 20). See [[whole-genome-sequencing]], [[production-strain-safety]].

## Quantitative Results

Every value is second-hand from a cited primary study. Conditions are given only where the review states
them; `not stated` elsewhere. Table 1 gives a host and a titer and nothing else, so its rows carry the
vessel or condition only where the body text supplies one. Titers in mg/L and activities in U/mL or U/mg
are not interconvertible, and the article defines no activity unit
([[extracted/lu-2026-microbial-proteins/gaps.md|gaps]] 8).

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Titer of soybean leghemoglobin, intracellular | 7270 | mg/L | [[kluyveromyces-marxianus]] | not stated | heme modules integrated via yeast artificial chromosomes; lsc1 and ssn3 deleted; requires cell disruption | [[lu-2026-microbial-proteins]] §2.1.1, p. 4; Table 1, p. 5 |
| Heme content alongside that titer | 66.32 | mg/L | [[kluyveromyces-marxianus]] | not stated | same strain and run | [[lu-2026-microbial-proteins]] §2.1.1, p. 4 |
| Titer of soybean leghemoglobin, secretory | 6000 | mg/L | [[komagataella-phaffii]] | not stated | mutated α-Mat signal peptide (V50A), optimized methanol feeding, μ-STAT strategy, double-copy integration | [[lu-2026-microbial-proteins]] §2.1.1, p. 4; Table 1, p. 5 |
| Titer of soybean leghemoglobin, secretory, before μ-STAT | 1100 | mg/L | [[komagataella-phaffii]] | not stated | mutated α-Mat signal peptide (V50A), optimized methanol feeding | [[lu-2026-microbial-proteins]] §2.1.1, p. 4 |
| Titer of soybean leghemoglobin | 1100 | mg/L | [[corynebacterium-glutamicum]] HEME3-ΔhrtBA | flask | shake flasks; coproporphyrin-dependent pathway; multimodule heme optimization | [[lu-2026-microbial-proteins]] §3.3.2, p. 15 |
| Titer of hemoglobin | 3500 | mg/L | [[komagataella-phaffii]] | bench | 10-L bioreactor; KU70 deletion; eight heme biosynthesis genes integrated | [[lu-2026-microbial-proteins]] §3.3.2, p. 15 |
| Heme titer increase, iterative multimodule optimization | 90.75 | -fold | [[corynebacterium-glutamicum]] | flask | precursor supply, flux redirection, coproporphyrin-dependent pathway | [[lu-2026-microbial-proteins]] §3.3.2, p. 15 |
| Titer of human hemoglobin | 174.2 | mg/L | [[saccharomyces-cerevisiae]] | not stated | not stated | [[lu-2026-microbial-proteins]] §2.1.1, p. 4; Table 1, p. 5 |
| Titer of porcine hemoglobin | 258.2 | mg/L | [[saccharomyces-cerevisiae]] | not stated | not stated | [[lu-2026-microbial-proteins]] §2.1.1, p. 4; Table 1, p. 5 |
| Titer of bovine hemoglobin | 203.9 | mg/L | [[saccharomyces-cerevisiae]] | not stated | not stated | [[lu-2026-microbial-proteins]] §2.1.1, p. 4; Table 1, p. 5 |
| Titer of clover hemoglobin | 1120 | mg/L | [[corynebacterium-glutamicum]] | flask | shake flasks (§3.3.2); Table 1 states no conditions | [[lu-2026-microbial-proteins]] §2.1.1, p. 4; §3.3.2, p. 15; Table 1, p. 5 |
| Titer of *Vigna angularis* hemoglobin | 117.7 | mg/L | [[komagataella-phaffii]] | not stated | globin overexpression and heme pathway reconstruction | [[lu-2026-microbial-proteins]] §2.1.1, p. 4; Table 1, p. 5 |
| Titer of *Vigna angularis* hemoglobin | 48.4 | mg/L | [[kluyveromyces-marxianus]] | not stated | globin overexpression and heme pathway reconstruction | [[lu-2026-microbial-proteins]] §2.1.1, p. 4; Table 1, p. 5 |
| Titer of *Vitreoscilla* hemoglobin | 17.8 | nmol/g DCW | [[komagataella-phaffii]] | not stated | heterologous VHb expression at lower cultivation temperature | [[lu-2026-microbial-proteins]] §2.1.1, p. 4; Table 1, p. 5 |
| Soy leghemoglobin purity after ultrafiltration | > 65 | % | [[komagataella-phaffii]] | industrial | PAOX1 promoter; cell lysis then ultrafiltration (Impossible Foods process) | [[lu-2026-microbial-proteins]] §2.1.1, p. 4 |
| Soy leghemoglobin content of the Impossible Burger | 0.8 | % | n/a (formulated product) | industrial | as incorporated into the product | [[lu-2026-microbial-proteins]] §2.1.1, p. 4 |
| Titer of porcine myoglobin | 85.9 | mg/L | [[saccharomyces-cerevisiae]] | not stated | GAL1 promoter; codon-optimized gene; δ-aminolevulinic acid supplementation; HEM1 overexpression | [[lu-2026-microbial-proteins]] §2.1.2, p. 4; Table 1, p. 5 |
| Titer of bovine myoglobin | 68.9 | mg/L | [[saccharomyces-cerevisiae]] | not stated | as above | [[lu-2026-microbial-proteins]] §2.1.2, p. 4; Table 1, p. 5 |
| Titer of porcine myoglobin | 1140 | mg/L | [[corynebacterium-glutamicum]] | flask | shake flasks (§3.3.2); optimized heme biosynthesis | [[lu-2026-microbial-proteins]] §2.1.2, p. 4; §3.3.2, p. 15; Table 1, p. 5 |
| Titer of bovine myoglobin | 560 | mg/L | [[corynebacterium-glutamicum]] | not stated | optimized heme biosynthesis pathways | [[lu-2026-microbial-proteins]] §2.1.2, p. 4; Table 1, p. 5 |
| Color intensity of plant-based beef patties with recombinant myoglobin | 3.5 | -fold increase | n/a (formulated product) | not stated | *P. pastoris*-derived bovine myoglobin; baseline not stated | [[lu-2026-microbial-proteins]] §2.1.2, p. 4 |
| Titer of recombinant allophycocyanin | 3520 | mg/L | [[escherichia-coli]] | not stated | glucose-fed fermentation | [[lu-2026-microbial-proteins]] §2.1.3, p. 4; Table 1, p. 5 |
| Productivity of phycocyanin | 70 | mg/L per day | *Spirulina subsalsa* | not stated | two-stage: biomass at 35 °C, then induction under green light | [[lu-2026-microbial-proteins]] §2.1.3, p. 4; Table 1, p. 5 |
| Titer of thaumatin | 300 | mg/L | [[komagataella-phaffii]] | not stated | multicopy vectors | [[lu-2026-microbial-proteins]] §2.2.1, p. 8; Table 1, p. 5 |
| Increase in thaumatin secretion efficiency | 2- to 2.5 | -fold | *Aspergillus awamori* per §2.2.1; [[aspergillus-oryzae]] per Table 1 | not stated | BiPA chaperone overexpression; hosts disagree, see [[contradictions#thaumatin-host-awamori-vs-oryzae]] | [[lu-2026-microbial-proteins]] §2.2.1, p. 8; Table 1, p. 5 |
| Sweetness potency of thaumatin | 2000–3000 | × sucrose | n/a (sensory property) | not stated | not stated | [[lu-2026-microbial-proteins]] §2.2.1, p. 8 |
| Titer of monellin, single-chain variant | 675 | mg/L | [[saccharomyces-cerevisiae]] | not stated | monellin gene overexpression | [[lu-2026-microbial-proteins]] §2.2.1, p. 8; Table 1, p. 5 |
| Titer of monellin, single-chain variant | 2620–2710 | mg/L | [[komagataella-phaffii]] | not stated | low-cell-density induction; refined induction improved carbon partitioning | [[lu-2026-microbial-proteins]] §2.2.1, p. 8; Table 1, p. 5 |
| Sweetness potency of monellin | ∼3000 | × sucrose | n/a (sensory property) | not stated | not stated | [[lu-2026-microbial-proteins]] §2.2.1, p. 8 |
| Titer of brazzein | 107 | mg/L | [[kluyveromyces-lactis]] | not stated | optimized growth media | [[lu-2026-microbial-proteins]] §2.2.1, p. 8; Table 1, p. 5 |
| Titer of brazzein | 639.11 | mg/L | [[komagataella-phaffii]] | bench | 5-L bioreactors; specialized expression cassettes; translation-folding regulation | [[lu-2026-microbial-proteins]] §2.2.1, pp. 8–9; Table 1, p. 5 |
| Sweetness potency of brazzein | 500–2000 | × sucrose | n/a (sensory property) | not stated | not stated | [[lu-2026-microbial-proteins]] §2.2.1, p. 8 |
| Titer of miraculin | 2 | mg/L | [[aspergillus-oryzae]] | not stated | miraculin gene overexpression; pH-dependent activity retained | [[lu-2026-microbial-proteins]] §2.2.1, p. 9; Table 1, p. 5 |
| Titer of curculin | 2.0 | mg/L | [[aspergillus-oryzae]] | not stated | coexpression of glycosylated subunits with UPR modulation | [[lu-2026-microbial-proteins]] §2.2.1, p. 9; Table 1, p. 6 |
| Titer of beefy–meaty peptide | 3160 | mg/L | [[bacillus-subtilis]] | not stated | self-inducible PsrfA promoter; multicopy expression; fed-batch fermentation | [[lu-2026-microbial-proteins]] §2.2.2, p. 9; Table 1, p. 6 |
| Titer of beefy–meaty peptide | 160 | mg/L | [[komagataella-phaffii]] GS115 | not stated | cassette integration at the alcohol oxidase 1 locus | [[lu-2026-microbial-proteins]] §2.2.2, p. 9; Table 1, p. 6 |
| Titer of bovine β-casein | 700–1000 | mg/L | [[komagataella-phaffii]] | not stated | alcohol oxidase 1 promoter; largely intracellular | [[lu-2026-microbial-proteins]] §2.3.1, p. 9; Table 1, p. 6 |
| Titer of bovine β-casein | 10 | mg/L | [[saccharomyces-cerevisiae]] | not stated | wild-type β-casein; ~7 kDa O-glycosylation observed | [[lu-2026-microbial-proteins]] §2.3.1, p. 9; Table 1, p. 6 |
| Glycan added by an introduced N-glycosylation site on β-casein | ~3.6 | kDa | [[komagataella-phaffii]] | not stated | phosphorylation unaffected | [[lu-2026-microbial-proteins]] §2.3.1, p. 9 |
| Titer of bovine αS1-casein | 1130 | mg/L | [[escherichia-coli]] BL21 | not stated | artificial wheat-straw hydrolysate medium | [[lu-2026-microbial-proteins]] §2.3.1, p. 9; Table 1, p. 6 |
| Titer of bovine αS1-casein | 56.9 | mg/L | [[bacillus-subtilis]], genome-reduced | not stated | high-cell-density fed-batch | [[lu-2026-microbial-proteins]] §2.3.1, p. 9; Table 1, p. 6 |
| Titer of human-like collagen | 13,600 | mg/L | [[escherichia-coli]] BL21 | not stated | optimized fed-batch at specific growth rate 0.15 h⁻¹; lower (0.1) and higher (0.25 h⁻¹) rates gave less and more acetate | [[lu-2026-microbial-proteins]] §2.3.2, p. 9; Table 1, p. 6 |
| Productivity at that collagen titer | 570 | mg/L/h | [[escherichia-coli]] BL21 | not stated | growth rate 0.15 h⁻¹ | [[lu-2026-microbial-proteins]] §2.3.2, p. 9 |
| Titer of human collagen α1(III) chain (COL3A1) | 4680 | mg/L | [[komagataella-phaffii]] GS115 | not stated | COL3A1 cDNA in pPIC9K; secreted, unhydroxylated; ~130 kDa; > 90% purity after four-step purification | [[lu-2026-microbial-proteins]] §2.3.2, p. 9; Table 1, p. 6 |
| Titer of recombinant human elastin-like polypeptide | > 5000 | mg/L | [[escherichia-coli]] | bench | automated bioreactors (5, 200 and 500 L); high-cell-density fermentation | [[lu-2026-microbial-proteins]] §2.3.3, p. 10; Table 1, p. 6 |
| Titer of the same ELP before scale-up | 990 | mg/L | [[escherichia-coli]] | flask | shake flask; induction temperature, OD600 and inducer concentration optimized by RSM | [[lu-2026-microbial-proteins]] §2.3.3, p. 10 |
| Titer of recombinant lactoferricin (tetrameric fusion) | 60 | mg/L | [[escherichia-coli]] BL21 (DE3) | not stated | lactoferricin–magainin spacer fusion, multimerized, IPTG induction; purified after enzymatic cleavage | [[lu-2026-microbial-proteins]] §2.4.1, p. 10; Table 1, p. 6 |
| Titer of human lactoferrin | 1200 | mg/L | [[komagataella-phaffii]] | not stated | pPIC9K vector; methanol/glycerol 4:1 feeding; high-cell-density fermentation | [[lu-2026-microbial-proteins]] §2.4.1, p. 10; Table 1, p. 7 |
| Titer of porcine lactoferrin | 2800 | mg/L | [[komagataella-phaffii]] | bench | 5-L fermenter; glucose-inducible G1 promoter | [[lu-2026-microbial-proteins]] §2.4.1, p. 10; Table 1, p. 6 |
| Titer of human lysozyme | 520 | mg/L | [[komagataella-phaffii]] KM71H | not stated | copy-number amplification and Hac1p coexpression; from 437 mg/L | [[lu-2026-microbial-proteins]] §2.4.2, p. 11; Table 1, p. 7 |
| Activity of human lysozyme at that titer | 78,600 | U/mL | [[komagataella-phaffii]] KM71H | not stated | from 61,900 U/mL before the modification | [[lu-2026-microbial-proteins]] §2.4.2, p. 11 |
| Titer of human lysozyme, six-copy construct | 220 | mg/L | [[komagataella-phaffii]] | flask | shake flask; opt-hLYZ-6C; 14,680 U/mL | [[lu-2026-microbial-proteins]] §2.4.2, p. 11 |
| Titer of human lysozyme, with Pdi1 and Ero1 coexpression | 340 | mg/L | [[komagataella-phaffii]] | flask | shake flask; 21,200 U/mL | [[lu-2026-microbial-proteins]] §2.4.2, p. 11 |
| Titer of human lysozyme, high-density fermentation | 2340 | mg/L | [[komagataella-phaffii]] | bench | 5-L bioreactor; 1.76 × 10⁵ U/mL; ∼2.3-fold over the single-copy strain | [[lu-2026-microbial-proteins]] §2.4.2, p. 11; Table 1, p. 7 |
| Titer of bovine chymosin | N.D. | as printed; no key given | [[komagataella-phaffii]] | not stated | constitutive glycolytic promoters PTEF, PGAP, PPGK as methanol-free alternatives to PAOX1 | [[lu-2026-microbial-proteins]] Table 1, p. 7 |
| Extracellular protease activity after signal-peptide engineering | 5200 ± 230 | U/mL | [[escherichia-coli]] | not stated | from 61.6 ± 9.6 U/mL; extracellular fraction raised from 10% to 91.5% | [[lu-2026-microbial-proteins]] §2.5.1, p. 11; Table 1, p. 7 |
| Yield of protease | 12,870 | mg/L | [[komagataella-phaffii]] | not stated | activity ∼49,370 U/mL; Table 1's reference cell omits the study the text cites | [[lu-2026-microbial-proteins]] §2.5.1, p. 11; Table 1, p. 7 |
| Soluble activity of *Pyrococcus furiosus* α-amylase | 3806.7 | U/mL | [[bacillus-subtilis]] | not stated | PPIase chaperone coexpressed via CRISPR/Cas9 integration; heat treatment 90 °C, 15 min; fermentation optimization | [[lu-2026-microbial-proteins]] §2.5.2, p. 11; Table 1, p. 7 |
| Activity of a deep-sea acid-resistant α-amylase | 25,000 | U/mL | [[komagataella-phaffii]] | bench | 3-L bioreactor; signal-peptide screening, multicopy integration, 31 chaperones and 11 vesicle transport factors engineered; 3.4-fold increase | [[lu-2026-microbial-proteins]] §2.5.2, p. 11; Table 1, p. 7 |
| Specific activity of *Candida antarctica* lipase B | 61 | U/mg | [[escherichia-coli]] Origami B | microplate | cytoplasmic expression under a cspA promoter; validated in shake flask and microtiter plate | [[lu-2026-microbial-proteins]] §2.5.3, p. 12; Table 1, p. 7 |
| Activity of *Yarrowia lipolytica* Lip2 lipase | 38,500 | U/mL | [[komagataella-phaffii]] | bench | bench-scale fermentation; codon-optimized syn-lip; PAOX1; 96-h methanol induction; wet cell weight 262 g/L; protein 2820 mg/L | [[lu-2026-microbial-proteins]] §2.5.3, p. 12; Table 1, p. 7 |
| Activity of lipase from a filamentous fungal host | 550 | U/mL | *Aspergillus* (species not stated) | not stated | large-scale production; not stated | [[lu-2026-microbial-proteins]] §2.5.3, p. 12; Table 1, p. 7 |
| Titer of recombinant spider silk | 100 | mg/L | [[bacillus-megaterium]] | flask | minimal medium with targeted amino-acid supplementation (+135%); Sec secretion pathway | [[lu-2026-microbial-proteins]] §2.6.1, p. 12; Table 1, p. 8 |
| Titer of recombinant silk | 201 | mg/L | [[escherichia-coli]] | not stated | extended culturing and attenuated induction; value printed only in Table 1 | [[lu-2026-microbial-proteins]] Table 1, p. 8 |
| Titer of spidroin rMaSp1s | 1112.2 | mg/L | [[escherichia-coli]] | bench | 5-L fermenter; SUMO fusion and self-shearing intein; metal ion supplementation and feeding optimization; from 218.9 mg/L in shake flask | [[lu-2026-microbial-proteins]] §2.6.1, p. 12; Table 1, p. 8 |
| Titer of the rMaSp1s-2Core dimer | 297.8 | mg/L | [[escherichia-coli]] | bench | 5-L fermenter; from 95.76 mg/L in shake flask | [[lu-2026-microbial-proteins]] §2.6.1, p. 12 |
| Titer of Rec1 resilin | 530 | mg/L | [[brevibacillus-choshinensis]] | bench | jar fermenter under pH control; extracellular secretion regardless of signal peptide | [[lu-2026-microbial-proteins]] §2.6.2, p. 13; Table 1, p. 8 |
| Secretion capacity of a filamentous fungus for glycosylated proteins | up to 2500 | mg/L | [[aspergillus-niger]] | industrial | "reported activity", protein not named | [[lu-2026-microbial-proteins]] §3.2, p. 14 |
| Increase in tryptophan pathway production, ML-designed promoters | 106 | % | not stated | not stated | five-gene tryptophan biosynthesis pathway; ML promoter design tool | [[lu-2026-microbial-proteins]] §3.3.1, p. 15 |
| Gene expression gain from a deep-learning-designed ribosome binding site | 35 | % | not stated | not stated | against a conventional strong RBS | [[lu-2026-microbial-proteins]] §3.3.1, p. 15 |
| Imine reductase conversion after structure-guided ML engineering | 10 → 71 | % | n/a (purified enzyme) | not stated | enantioselectivity raised to 92% ee | [[lu-2026-microbial-proteins]] §3.3.1, p. 15 |
| Chitinase production after RSM optimization of nutrients | 1.4 | -fold | *Alcaligenes xylosoxydans* | not stated | nutrient conditions optimized by response surface methodology | [[lu-2026-microbial-proteins]] §3.4, p. 16 |
| Soybean protein recovery with Viscozyme pretreatment | 42 → 83 | % | n/a (plant material) | not stated | enzymatic pretreatment | [[lu-2026-microbial-proteins]] §3.5, p. 17 |
| Purity of fermentation-derived protein isolates | 70–95 | % | not stated | not stated | typical concentrate purity, given as an allergen-exposure concern | [[lu-2026-microbial-proteins]] §4.3, p. 19 |
| Shelf life of untreated plant-based meat | 14 | days | n/a (formulated product) | not stated | exceeded microbial limits; sensory score fell from 90 to 52 | [[lu-2026-microbial-proteins]] §4.3, p. 19 |
| Shelf life with 1% chitosan, 2.5% tea polyphenols, 0.04% nisin | 56 | days | n/a (formulated product) | not stated | same storage study | [[lu-2026-microbial-proteins]] §4.3, p. 19 |
| Soy leghemoglobin permitted in plant-based analogues, Singapore | up to 0.45 | % | n/a (regulatory limit) | not stated | Singapore Food Agency authorization | [[lu-2026-microbial-proteins]] §4.5.2.4, pp. 22–23 |
| Soy leghemoglobin permitted in meat analogues, Canada | up to 0.8 | % | n/a (regulatory limit) | not stated | Health Canada novel food approval | [[lu-2026-microbial-proteins]] §4.5.2.4, p. 23 |
| Bovine lactoferrin permitted in sports and functional beverages, United States | up to 100 | mg per serving | n/a (regulatory limit) | not stated | GRAS Notice (GRN) No. 77, 2001, for milk-isolated bLF | [[lu-2026-microbial-proteins]] §2.4.1, p. 11 |

Background figures quoted in §1.1 (p. 1) and not tabulated here: a world population "projected to exceed
9.7 billion by 2050"; livestock occupying 83% of agricultural land while supplying 37% of dietary protein
and 18% of calories; ∼80% of global deforestation linked to agriculture, including ∼1.11 million hectares
lost annually in the Brazilian Amazon between 2019 and 2020; and ∼70% of global freshwater withdrawals
going to agricultural irrigation.

## Figures & Tables

- **Fig. 1** (p. 2): the case for precision fermentation — population pictogram chart, the 83/37/18
  land-and-protein split, the environmental impacts, and the four-step microbial synthesis chain. Read
  via: visual, text-layer. → [[extracted/lu-2026-microbial-proteins/figures/fig-1.md|description]]
- **Fig. 2** (p. 3): the six-class taxonomy as a wheel, each sector naming its proteins and its food
  applications. Read via: visual, text-layer. →
  [[extracted/lu-2026-microbial-proteins/figures/fig-2.md|description]]
- **Fig. 3** (p. 14): the five-stage production pipeline — feedstock, hosts, metabolic engineering,
  fermentation, separation and purification. Read via: visual, text-layer. →
  [[extracted/lu-2026-microbial-proteins/figures/fig-3.md|description]]
- **Fig. 4** (p. 19): challenges in four domains with the proposed solutions beneath, linked by dashed
  arrows. Read via: visual, text-layer. →
  [[extracted/lu-2026-microbial-proteins/figures/fig-4.md|description]]
- **Fig. 5** (p. 22): world map of approvals by jurisdiction. Read via: visual, text-layer. →
  [[extracted/lu-2026-microbial-proteins/figures/fig-5.md|description]]
- **Table 1** (pp. 5–8, printed rotated over four pages): 29 rows of protein, host, strategy, titer,
  secretion and reference — the review's quantitative core. Read via: text-layer, visual. →
  [[extracted/lu-2026-microbial-proteins/tables/table-1.md|table]]
- **Table 2** (p. 21): approvals and labeling rules for six jurisdictions. Read via: layout-tool,
  visual. → [[extracted/lu-2026-microbial-proteins/tables/table-2.md|table]]
- No equations: → [[extracted/lu-2026-microbial-proteins/equations.md|equations]]

![[extracted/lu-2026-microbial-proteins/figures/fig-3.png]]

Figure 3 is the one the rest of the review hangs on (ingest observation): §3's five subsections are its five sectors, in
order.

## Limitations & Open Questions

Stated by the review:

- Multiprotein coproduction is the open problem: "intracellular resource allocation, protein folding and
  secretion capacity, and product heterogeneity impose practical limits on multiprotein coproduction,
  which are often underappreciated in laboratory-scale studies" (§5, p. 23).
- "A major limitation is the lack of standardized chassis strains, with most engineering remaining
  protein-specific" (§3.3.3, p. 16), and, downstream, "a key limitation is the lack of platform
  purification strategies. Each protein–host combination requires bespoke development" (§3.5, p. 17).
- Shake-flask data are "often poorly predictive of fermenter performance", and "systematic multiscale
  validation studies are still limited" (§3.4, p. 16).
- High-fidelity CRISPR systems "reduce off-target effects but often lower editing efficiency", and
  engineering for maximum titer "can impose metabolic burdens, reducing host fitness and fermentation
  robustness" (§3.3.3, p. 16).
- The health effects of long-term consumption, nutrient bioavailability and the effect of processing on
  protein functionality across population groups are named as significant knowledge gaps (§4.2, p. 18),
  as is the fate of contaminants during downstream processing (§4.3, p. 19).
- How fermentation affects protein immunogenicity "remains incomplete", and allergen databases are
  "inadequate" for these proteins (§4.3, p. 19).

Found during ingest, and recorded in [[extracted/lu-2026-microbial-proteins/gaps.md|gaps.md]]:

- **No conditions accompany almost any number** (ingest observation). Table 1 gives a host and a titer;
  temperature, pH, medium, feeding and duration appear only where the body text happens to supply a
  vessel size. Titers here are therefore not comparable with one another except as orders of magnitude
  (gaps 9).
- **Units are mixed and undefined** (ingest observation). mg/L, U/mL, U/mg and nmol/g DCW all appear in
  the Titers column, sometimes within one row, and no activity unit is defined anywhere (gaps 8).
- **Table 1's protease row omits the study the text cites for its own number** (ingest observation): the
  12,870 mg/L value is attributed in §2.5.1 (p. 11) to Ma et al. 2016, while the table's reference cell
  names only Zhu et al. 2016, whose result is the *E. coli* value in the same row (gaps 4).
- **Four Table 1 rows have an empty strategy cell, and several give one secretion value for two hosts**
  (ingest observation), so it cannot be read off the table which host a value belongs to (gaps 5–6).
- **`N.D.` is used for the chymosin titer with no key** (ingest observation); §2.5.1 gives no titer for
  that study either (gaps 7).
- **Three proteins and four hosts appear only in figures** (ingest observation): superoxide dismutase,
  hydrophobins and oleosins in Fig. 2; *H. polymorpha*, *L. lactis*, *Streptomyces* and *K. lactis* in
  the Fig. 3 host panel, with no property or titer attached anywhere (gaps 11).
- **201 mg/L for silk in *E. coli* exists only in Table 1** (ingest observation); §2.6.1 gives that study
  only as relative improvements (gaps 12).
- **The file is 29 pages but its footers number 30** (ingest observation). Nothing readable is missing
  (gaps 1).
- Typographical slips that change nothing the wiki states are listed in gaps 13.

Two further findings are in the register rather than here, because each leaves a wiki statement
undecidable: the thaumatin host and the EU approval status (see below).

- **Further within-source problems** (ingest observation), all in
  [[extracted/lu-2026-microbial-proteins/gaps.md|gaps]]: the file holds 29 pages while its own footers
  number them "*N* of 30", with the reference list ending cleanly and no section missing (item 1); four
  Table 1 rows — human, porcine and bovine hemoglobin and bovine myoglobin — have an empty strategy cell
  in print (item 5); the article carries no data-availability statement at all, its back matter holding
  only Author Contributions, Acknowledgments and Conflicts of Interest (item 10); and it contains
  typographical slips recorded so a reader does not take them for extraction errors, among them
  "a indusial high-level production" for "industrial" in §2.5.1 (item 13).

## Entities

- [[alternative-protein]]: concept, the review's subject and its organising taxonomy
- [[precision-fermentation]]: process, the production route the review is about
- [[soy-leghemoglobin]]: gene-protein, the most-approved product and the review's recurring example
- [[hemoglobin]]: gene-protein, the coloring-protein class with seven source variants
- [[myoglobin]]: gene-protein, produced in four hosts
- [[phycocyanin]]: gene-protein, the blue coloring protein
- [[thaumatin]]: gene-protein, sweet protein, GRAS 2018
- [[monellin]]: gene-protein, sweet protein, GRAS 2024
- [[brazzein]]: gene-protein, sweet protein, GRAS 2024
- [[miraculin]]: gene-protein, taste-modifying protein
- [[curculin]]: gene-protein, sweet and sourness-modulating protein
- [[beefy-meaty-peptide]]: gene-protein, the umami example
- [[beta-casein]], [[alpha-s1-casein]], [[casein]]: gene-protein, structuring proteins
- [[collagen]]: gene-protein, the largest bacterial titre in Table 1 at 13,600 mg/L (count over
  Table 1; ingest observation)
- [[elastin-like-polypeptide]]: gene-protein, engineered biopolymer
- [[lactoferrin]]: gene-protein, nutritional protein with three GRAS notices
- [[lysozyme]]: enzyme, antimicrobial, GRAS for cheese
- [[chymosin]]: enzyme, methanol-free expression case
- [[protease]], [[alpha-amylase]], [[lipase]]: enzyme, the processing and enabling class
- [[silk-protein]], [[resilin-like-protein]]: gene-protein, special functional proteins
- [[whey-protein]]: food-product, the subject of four companies' approvals
- [[komagataella-phaffii]], [[escherichia-coli]], [[bacillus-subtilis]],
  [[saccharomyces-cerevisiae]], [[corynebacterium-glutamicum]], [[kluyveromyces-marxianus]],
  [[kluyveromyces-lactis]], [[aspergillus-oryzae]], [[aspergillus-niger]], [[bacillus-megaterium]],
  [[brevibacillus-choshinensis]], [[yarrowia-lipolytica]]: organism-strain, production hosts
- [[listeria-monocytogenes]]: organism-strain, contamination hazard in plant-based beverages
- [[heme-biosynthesis-pathway]]: pathway, the engineering target behind every globin titer
- [[unfolded-protein-response]]: pathway, modulated for lysozyme and curculin
- [[chaperone-coexpression]], [[multicopy-integration]], [[codon-optimization]], [[crispr-cas9]],
  [[directed-evolution]]: engineering-method
- [[response-surface-methodology]], [[artificial-neural-network]], [[machine-learning]],
  [[genome-scale-metabolic-model]]: computational-model, process and design optimization
- [[downstream-processing]], [[tangential-flow-filtration]], [[ultrafiltration]],
  [[ion-exchange-chromatography]], [[isoelectric-precipitation]], [[fed-batch-fermentation]],
  [[fermentation-scale-up]]: process
- [[whole-genome-sequencing]]: analytical-method, the cornerstone of strain safety assessment
- [[titer]]: metric, the review's main measure
- [[plant-based-meat]], [[cultivated-meat]]: food-product
- [[off-flavor]], [[horizontal-gene-transfer]], [[biocontainment]]: concept
- [[novel-food-authorization]], [[genetically-modified-microorganism]], [[gras]],
  [[eu-novel-food-regulation]], [[allergenicity-assessment]], [[production-strain-safety]]:
  regulatory-safety
- [[efsa]], [[fda]], [[impossible-foods]]: organization
- [[signal-peptide]], [[promoter]], [[ribosome-binding-site]], [[untranslated-region]],
  [[post-translational-modification]], [[glycosylation]], [[phosphorylation]]: genetic parts and
  modifications the review engineers

Mentioned without a page: *Hansenula polymorpha*, *Lactococcus lactis*, *Streptomyces*, *Ralstonia
eutropha*, *Methylomicrobium alcaliphilum*, *Spirulina subsalsa*, *Galdieria sulphuraria*, *Arthrospira
platensis*, *Pyrococcus furiosus*, *Candida antarctica*, *Aspergillus awamori*, *Salmonella enterica*,
*Paenibacillus*, *Alcaligenes xylosoxydans*, *Thaumatococcus daniellii*, *Dioscoreophyllum cumminsii*,
*Pentadiplandra brazzeana*, *Synsepalum dulcificum*, *Curculigo latifolia*, gelatin, sericin, silk
fibroin, superoxide dismutase, hydrophobins, oleosins, mycoprotein, Impossible Burger, Motif FoodWorks,
Perfect Day, New Culture, Remilk, Imagindairy, TurtleTree, Oobli, vitamin B12, heme iron, chitosan, tea
polyphenols, nisin, Viscozyme, SUMO fusion tag, intein, magainin, Hac1p, Pdi1, Ero1, BiPA, PPIase, KU70,
lsc1, ssn3, HEM1, GAL1 promoter, PAOX1, PTEF, PGAP, PPGK, PsrfA, cspA promoter, G1 promoter, SDN1/SDN2/SDN3,
ZFN, TALEN, CARD, AMRFinderPlus, MOB-suite, geNomad, antiSMASH, COBRA/memote, dPCR, qPCR, SDS-PAGE,
affinity chromatography, gel filtration chromatography, hydrophobic interaction chromatography,
salting-out, ultraprocessed food, USDA-FSIS, Health Canada, Singapore Food Agency, FSANZ, NHC, CFSA,
ANVISA, UK FSA, FSSAI, Codex Alimentarius Commission, FAO, WHO.

## Relation to Other Sources

This is the sixth source and the one that sits closest to the wiki's centre of gravity: it shares
subject matter with four of the five earlier sources without repeating any of them — the exception is
[[steuer-2026-bitter-peptides]], which this review does not touch (count over the ingest order in
[[log]]; ingest observation).

- **[[guo-2026-milk-proteins]]** is the nearest neighbour. Both are 2026 reviews in *Comprehensive
  Reviews in Food Science and Food Safety* on precision-fermented proteins, and both treat
  [[komagataella-phaffii]] as the default chassis. They partition the field rather than overlap: Guo et
  al. go deep on milk proteins (caseins, [[beta-lactoglobulin]], [[alpha-lactalbumin]],
  [[lactoferrin]]) and on rational design of the protein itself, while Lu et al. go wide across six
  protein classes and stop at the host and the titer. Where they meet, they agree: porcine lactoferrin
  at 2.8 g/L in *K. phaffii* with the glucose-inducible promoter is the same Yen et al. 2024 result in
  both ([[guo-2026-milk-proteins]] Table 1, p. 11; [[lu-2026-microbial-proteins]] Table 1, p. 6), and
  αS1-casein at 56.9 mg/L in genome-reduced *B. subtilis* is the same Biermann et al. 2025 result
  ([[guo-2026-milk-proteins]] Table 1, p. 11; [[lu-2026-microbial-proteins]] Table 1, p. 6). The
  conditions each source records differ in detail rather than in substance: both give a 5-L bioreactor
  for the lactoferrin run, while Guo et al. name a 12-L fed-batch for the casein result and Lu et al.
  say only "high-cell-density fed-batch". The agreement is between reported numbers, not between
  measurements either review made.
- **[[wu-2026-food-enzymes]]** covers the enzyme-engineering half that this review treats only as a
  product class. Lu et al. report that [[protease]], [[alpha-amylase]] and [[lipase]] are produced at
  industrial titers and approved under GRAS; Wu et al. explain how such enzymes are designed and
  improved. The two are complementary, and [[komagataella-phaffii]], [[bacillus-subtilis]] and
  [[escherichia-coli]] appear in both as the standard hosts.
- **[[kim-2026-genai-synbio]]** and **[[xiao-2025-ml-omics]]** supply the computational layer this review
  only gestures at. Lu et al. cite ML-designed promoters (+106%) and ribosome binding sites (+35%) and a
  structure-guided ML enzyme-engineering case (§3.3.1, p. 15) in a single paragraph, and otherwise treat
  optimization as [[response-surface-methodology]] and [[artificial-neural-network]] work on
  fermentation parameters (§3.4, p. 16). The two sit at different layers rather than disagreeing: Kim et
  al. state that metabolic engineering, pathway design and retrobiosynthesis "are not the focus of this
perspective" (p. 1), and Lu et al. are almost
  entirely about those. They converge on one point without citing each other — that laboratory
  performance does not carry over. Kim et al. locate the failure in validation ("high model scores often
  correlate poorly with in vitro or in vivo performance", p. 10); Lu et al. locate it in scale and
  integration ("shake-flask data are often poorly predictive of fermenter performance", §3.4, p. 16;
  "often underappreciated in laboratory-scale studies", §5, p. 23).
- On regulation, this source is the most detailed in the wiki (compared against the regulatory
  content of the other ten source pages; ingest observation): [[eu-novel-food-regulation]], [[gras]],
  [[efsa]] and [[fda]] all gain jurisdiction-by-jurisdiction content here that no earlier source
  supplies.

- **Register entries involving this source:**
  [[contradictions#thaumatin-eu-authorization-versus-no-pf-protein-authorized]],
  [[contradictions#allergenicity-prediction-for-de-novo-enzymes]],
  [[contradictions#thaumatin-host-awamori-vs-oryzae]],
  [[contradictions#eu-approval-status-figure-vs-table]],
  [[contradictions#c-glutamicum-maturity-milk-versus-globins]],
  [[contradictions#us-casein-approval-pending-versus-granted]]   (auto-maintained, §8.1 step 8)
