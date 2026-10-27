---
title: "Toward Rational Design of Precision-Fermented Milk Proteins: Integrating Cross-Species Selection, Post-Translational Modification, and AI Optimization"
type: source
source_type: paper
aliases: ["Guo et al. 2026", "Rational design of milk proteins"]
sources: [guo-2026-milk-proteins]
raw_file: "rational design milk proteins.pdf"
authors: [Zhengtao Guo, Kun Ye, Zhenye Shi, Jiayue Li, Shuyu Zhang, Bailiang Li, Fei Liu]
year: 2026
venue: "Comprehensive Reviews in Food Science and Food Safety 25: e70618"
doi: "10.1111/1541-4337.70618"
article_type: "Comprehensive review"
created: 2026-10-22
updated: 2026-10-26
---

# Toward Rational Design of Precision-Fermented Milk Proteins: Integrating Cross-Species Selection, Post-Translational Modification, and AI Optimization

**One-line summary:** A review of [[precision-fermentation]] for [[casein]]s, [[alpha-lactalbumin]],
[[beta-lactoglobulin]] and [[lactoferrin]] that argues the field's real constraints are no longer
expression but [[post-translational-modification]] fidelity, [[downstream-processing]] and scale-up —
ranking targets by how much PTM machinery they need, comparing recombinant and native protein
structure, and assessing where AI genuinely helps (§Abstract, p. 1; §7, p. 19).

**Extraction:** [[extracted/guo-2026-milk-proteins/fulltext.md|full text]] ·
[[extracted/guo-2026-milk-proteins/audit.md|audit]] ·
[[extracted/guo-2026-milk-proteins/gaps.md|gaps]]

## Overview

The review's premise is that milk proteins have functional and bioactive properties "that alternative
protein sources cannot adequately replicate", while livestock production faces "compounding constraints
of scalability, resource intensity, and sustainability" (§Abstract, p. 1). Precision fermentation answers
this by expressing the milk protein itself in a microbial or fungal host, giving "a product molecularly
identical to its animal-derived counterpart" (§1, p. 2).

It then argues that two gaps in the existing literature matter most: no systematic framework for
**cross-species target selection**, and no mechanistic treatment of **PTM gap-bridging**, "even though
sequence fidelity is necessary but not sufficient for functional equivalence" (§1, p. 2). The body
addresses both, in four analyses: a cross-species comparison of human, bovine, goat and camel milk
proteins (§2, pp. 2–5); host chassis, metabolic and secretory engineering, scale-up and purification
(§3, pp. 5–10); a structural–functional comparison of precision-fermented and native proteins across
phosphorylation, disulfide pairing and glycosylation (§5, pp. 13–15); and AI-driven optimization of
heterologous expression (§6, pp. 15–19).

The whole 24-page article was read: body text, all five figures, both tables cell by cell, and the
reference entries needed to identify the models the text names. There is no supplementary material, and
the Data Availability Statement reads in full: "No data were used for the research described in the
article." Every quantitative value is therefore second-hand from a cited primary study
([[extracted/guo-2026-milk-proteins/gaps.md|gaps]] item 4).

## Key Contributions

- A **target-selection framework** that ranks the four protein classes by how much of the native
  maturation machinery a microbial host must reproduce: α-lactalbumin and β-lactoglobulin "are the most
  tractable targets given minimal PTM dependency; caseins and lactoferrin require intracellular
  phosphorylation and glycosylation unavailable in microbial hosts" (§Abstract, p. 1).
- A **cross-species rule of thumb**: "Cross-species analysis favors human-derived sequences for infant
  nutrition and immunity, while ruminant proteins excel in expression compatibility and scalability"
  (§Abstract, p. 1), worked through sequence, structure and modification differences for each protein
  (§2, pp. 4–5; Fig. 1, p. 3).
- The claim that **titer and fidelity are decoupled**: "high expression levels do not guarantee
  native-like modifications or function", which favours the whey proteins and penalizes caseins and
  lactoferrin, so that "Titer alone is thus an unreliable proxy for a market-ready product"
  (§4.1, pp. 10, 12). See [[titer]].
- A consolidation of **PTM gap-bridging strategies**: heterologous kinase coexpression for casein
  [[phosphorylation]], folding and disulfide-isomerase coexpression for the whey proteins, and host
  [[glycoengineering]] for lactoferrin (§5, pp. 13–15; Fig. 4, p. 14).
- A sober assessment of **AI's current role**: "AI accelerates process optimization but cannot yet
  co-optimize yield, folding fidelity, and PTM accuracy, a key frontier for next-generation engineering"
  (§Abstract, p. 1), with Table 2 mapping each bottleneck to a computational entry point and noting that
  most of those tools were built for other recombinant proteins (§6, pp. 15–16).
- An explicit list of what the field underplays: "Scale-up robustness, glycoengineering consistency, and
  regulatory definition remain underexplored" (§Abstract, p. 1).

## Experimental System

A review: it reports others' results and performs no experiments. What it discusses substantively:

- **Host organisms:** [[komagataella-phaffii]], [[trichoderma-reesei]], [[saccharomyces-cerevisiae]],
  [[escherichia-coli]], [[bacillus-subtilis]] as the five classical chassis (§3.1, pp. 5–8; Fig. 3,
  p. 7); [[aspergillus-niger]] as a lactoferrin platform (Table 1);
  [[corynebacterium-glutamicum]], bovine mammary epithelial cell culture, autotrophic
  hydrogen-oxidizing bacteria (*Cupriavidus necator*, *Xanthobacter* spp.),
  [[cell-free-protein-synthesis]], [[nicotiana-benthamiana]], [[nicotiana-tabacum]] and
  *Chlamydomonas reinhardtii* as emerging platforms (§3.1.1, p. 8);
  [[yarrowia-lipolytica]] as the host of the machine-learning signal-peptide study in §6.2 (p. 18).
- **Target proteins:** [[alpha-s1-casein]], [[beta-casein]], [[alpha-lactalbumin]],
  [[beta-lactoglobulin]], [[lactoferrin]], compared across human, bovine, goat and camel milk
  (§2, pp. 4–5).
- **Computational models:** [[deepcodon]], [[codontransformer]], [[codonbert]], [[spgo]],
  [[bayesian-optimization]], plus [[proteinmpnn]] and [[evolvepro]] carried over from the protein-design
  literature (§6, pp. 18–19; Table 2).
- **Scales:** 1-L to 12-L bioreactors and fermenters in Table 1 (the 12-L row is fed-batch); 2 L in the
  Bayesian-optimization transfer;
  a 156 m³ tank in the CFD–metabolic modelling example (§6.4, p. 19). No milk-protein process is
  reported above pilot scale.

## Conditions & Scale

The article gives no experimental conditions of its own. What the tables and text state:

| Claim | Scale | Conditions as stated |
|---|---|---|
| Recombinant milk protein titers (Table 1) | `bench` | bioreactor or fermenter size as printed only ("1-L bioreactor", "2-L bioreactor", "3-L bioreactor", "5-L bioreactor", "5-L fermenter", "12-L fed-batch fermentation"); one row adds pH 6.9 and 36 °C with a C-factor of 1.23× |
| Plant and chloroplast expression (Table 1) | `not stated` | yields printed as 2.34 mg/g and 66.5 mg/g (α-LA, *Nicotiana tabacum* chloroplast) and 40 µg/g (lactoferrin, *Nicotiana benthamiana*); the basis of the per-gram figures is not stated, and no cultivation conditions are given |
| Casein phosphorylation reconstitution | `not stated` | kinase coexpression in [[escherichia-coli]]; "small scale" is the only qualifier the text gives (§4.1, p. 12) |
| Lactoferrin purification by ion exchange | `pilot` | "pilot-scale monolithic process"; no buffer, load or flow conditions (§3.4, p. 10) |
| Bayesian optimization of carbon source and feeding (Narayanan et al.) | `not stated` | 90 experiments in [[komagataella-phaffii]]; no vessel or volume stated (§6.3, p. 19) |
| Batch Bayesian optimization in parallel microbioreactors (Lapierre et al.) | `not stated` | parallel microbioreactors, organism not stated; "the advantage preserved on transfer to 2 L" (§6.3, p. 19) |
| CFD–metabolic modelling of impeller design | `industrial` | a 156 m³ tank (§6.4, p. 19) |
| Everything in §2 (native milk composition) | `n/a (native milk)` | concentrations per species, no sampling or assay detail (§2, pp. 4–5) |

## Scope & Structure

- **§2 Species-specific properties (pp. 2–5).** Three questions frame target selection: does the protein
  carry species-specific functional value; can its sequence and PTMs be reproduced heterologously; and
  does the application need biological activity or only physicochemical performance (§2, p. 2).
  Then protein by protein: [[alpha-s1-casein]] and [[beta-casein]] (§2.1), [[alpha-lactalbumin]]
  (§2.2), [[beta-lactoglobulin]] (§2.3), [[lactoferrin]] (§2.4).
- **§3 Precision fermentation technology (pp. 5–10).** Host chassis (§3.1), emerging platforms (§3.1.1),
  metabolic and secretory engineering including the [[unfolded-protein-response]] (§3.2),
  [[fermentation-scale-up]] (§3.3), and [[downstream-processing]] (§3.4).
- **§4 Current status (pp. 10–13).** Table 1 synthesized (§4.1), then commercialization barriers,
  costs and the regulatory routes (§4.2), including [[gras]] and the
  [[eu-novel-food-regulation]].
- **§5 Divergence and convergence (pp. 13–15).** [[phosphorylation]] and calcium-mediated assembly
  (§5.1), disulfide-dependent folding (§5.2), [[glycosylation]] (§5.3).
- **§6 AI-driven optimization (pp. 15–19).** [[codon-optimization]] (§6.1), [[signal-peptide]] and
  secretion-pathway engineering (§6.2), medium and feeding optimization (§6.3), protein engineering,
  process control and scale-up (§6.4).
- **§7 Conclusions (pp. 19–20).** The target ranking, two underemphasized limitations, and four
  priorities.

## Main Claims

- Precision fermentation's distinctive value is molecular identity, not mere substitution: it
  "yields a product molecularly identical to its animal-derived counterpart" and "decouples milk protein
  supply from lactation", while being "inherently lactose-free" and programmable at the genetic level
  (§1, p. 2). The article positions it "not as a replacement for dairy farming but as a complementary
  platform for high-value, functionally defined milk protein ingredients" (§1, p. 2).
- **Expression is no longer the main obstacle.** Yeast and filamentous fungi reach gram-per-litre titers
  for several targets (§4.1, p. 10; Table 1).
- **Fidelity is.** The gram-per-litre casein made in *E. coli* is unphosphorylated, and the
  highest-titer lactoferrin — the 3.1 g/L case in Table 1 (count over Table 1; ingest observation)
  — "carries predominantly non-native high-mannose glycans" (§4.1, p. 12).
- **The binding constraints are downstream and at scale:** "the determinants of commercial
  viability — performance in industrial-scale, gradient-rich bioreactors, downstream removal of host
  impurities such as yeast mannans, and process economics remain comparatively neglected. These, not
  expression titer, are now the binding constraints on commercialization" (§4.1, p. 12).
- **Host choice follows the maturation requirement**, not titer: whey proteins are "gated largely by
  folding and disulfide formation", caseins impose little folding burden but need multisite
  phosphorylation, and lactoferrin "appears the most constraining, as it requires tertiary folding,
  disulfide bonds, and near-native N-glycosylation in combination" (§3.1.1, pp. 8–9).
- **Allergenicity is not solved by animal-free production:** "Because precision fermentation preserves
  the primary amino-acid sequence of native milk proteins, the associated allergenic epitopes are
  likewise retained; as a result, animal-free production does not intrinsically confer
  hypoallergenicity" (§7, p. 20). See [[allergenicity-assessment]].
- **AI is a process-efficiency tool today:** "current AI applications are primarily process efficiency
  tools; the capacity to simultaneously co-optimize yield, folding fidelity, PTM accuracy, and end-use
  functionality remains unrealized" (§7, p. 19), and most tools in Table 2 "were developed in broader
  recombinant-protein or biomanufacturing systems rather than in milk-protein-specific workflows"
  (§6, p. 16).

## Quantitative Results

Every value is second-hand from a cited primary study. Conditions are given only where a table cell
states them.

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Titer of human α-lactalbumin | 0.6 | g/L | [[komagataella-phaffii]] | bench | 3-L bioreactor; methanol-free expression | [[guo-2026-milk-proteins]] Table 1, p. 11 |
| Titer of human α-lactalbumin (PDI coexpression) | 0.056 | g/L | [[komagataella-phaffii]] | bench | 3-L bioreactor; disulfide isomerase coexpressed; +27% titer | [[guo-2026-milk-proteins]] Table 1, p. 11 |
| Titer of human α-lactalbumin | 122.04 | µg/mL | [[bacillus-subtilis]] | not stated | promoter and signal-peptide screening | [[guo-2026-milk-proteins]] Table 1, p. 11 |
| Yield of human α-lactalbumin in tobacco chloroplast | 2.34 | mg/g | [[nicotiana-tabacum]] cv. Perega | not stated | first expression of α-LA in tobacco | [[guo-2026-milk-proteins]] Table 1, p. 11 |
| Yield of human α-lactalbumin, freeze-dried chloroplast | 66.5 | mg/g | [[nicotiana-tabacum]] cv. Perega | not stated | freeze-dried chloroplast expression system | [[guo-2026-milk-proteins]] Table 1, p. 11 |
| Titer of bovine β-lactoglobulin | 1 | g/L | [[trichoderma-reesei]] | bench | 1-L bioreactor | [[guo-2026-milk-proteins]] Table 1, p. 11 |
| Carbon-conversion efficiency, β-lactoglobulin process | > 70 | % | [[trichoderma-reesei]] | not stated | fermentation-condition optimization: pH 6.9, 36 °C, C-factor 1.23× | [[guo-2026-milk-proteins]] Table 1, p. 11 |
| Titer of bovine αs1-casein | 56.9 | mg/L | [[bacillus-subtilis]] | bench | 12-L fed-batch fermentation; genome-reduced strain | [[guo-2026-milk-proteins]] Table 1, p. 11 |
| Titer of human αs1-casein | 1.45 | g/L | [[escherichia-coli]] | bench | 2-L bioreactor; lignocellulosic hydrolysates as carbon source | [[guo-2026-milk-proteins]] Table 1, p. 11 |
| Titer of porcine lactoferrin | 2.8 | g/L | [[komagataella-phaffii]] | bench | 5-L bioreactor; glucose-inducible system; >30-fold over methanol induction (87 mg/L) | [[guo-2026-milk-proteins]] Table 1, p. 11 |
| Titer of human lactoferrin | 3.1 | g/L | [[komagataella-phaffii]] | bench | 3-L bioreactor; signal-peptide screening and coexpressed kinases | [[guo-2026-milk-proteins]] Table 1, p. 12 |
| Titer of human lactoferrin | 1.349 | g/L | [[trichoderma-reesei]] | bench | 5-L bioreactor; first *T. reesei* lactoferrin platform | [[guo-2026-milk-proteins]] Table 1, p. 12 |
| Titer of human lactoferrin | 1.02 | g/L | [[aspergillus-niger]] | bench | 5-L fermenter; filamentous-fungal expression | [[guo-2026-milk-proteins]] Table 1, p. 12 |
| Yield of human lactoferrin in planta | 40 | µg/g | [[nicotiana-benthamiana]] | not stated | antibacterial activity confirmed | [[guo-2026-milk-proteins]] Table 1, p. 12 |
| Recombinant lactoferrin titer range quoted in the text | 2.8–3.5 | g/L | [[komagataella-phaffii]] | not stated | cites the two studies that Table 1 lists at 2.8 and 3.1 g/L; see gaps item 1 | [[guo-2026-milk-proteins]] §4.1, p. 12 |
| Titer threshold for cost-efficiency | above roughly 50 | g/L | n/a (economic threshold) | industrial | food proteins vs pharmaceutical recombinant proteins | [[guo-2026-milk-proteins]] §4.2, p. 12 |
| Cost of recombinant milk protein | about $210–310 | per kg | n/a (cost) | not stated | no year, region or purity basis given | [[guo-2026-milk-proteins]] §4.2, p. 12 |
| Cost of conventionally produced milk protein | roughly $15–25 | per kg | n/a (cost) | not stated | no year or region given | [[guo-2026-milk-proteins]] §4.2, p. 13 |
| Downstream share of total production cost | 45–92 | % | n/a (process economics) | not stated | across recombinant milk protein routes | [[guo-2026-milk-proteins]] §3.4, p. 10 |
| Yeast mannan content of broth dry matter | 52–66 | % | yeast; species not stated | not stated | fermentation broth | [[guo-2026-milk-proteins]] §3.4, p. 10 |
| α-lactalbumin in mature human milk | 2.44 ± 0.64 | g/L | human | not stated | not stated | [[guo-2026-milk-proteins]] §2.2, p. 4 |
| Lactoferrin in mature human milk | 2–3 | g/L | human | not stated | human colostrum reaches up to 5 g/L | [[guo-2026-milk-proteins]] §2.4, p. 5 |
| Lactoferrin in mature cow's milk | 0.03–0.49 | g/L | bovine | not stated | cow colostrum 1–3 g/L | [[guo-2026-milk-proteins]] §2.4, p. 5 |
| Human vs bovine lactoferrin sequence identity | ∼69 | % | human vs bovine | in silico | divergence in surface loops and the N-terminal region | [[guo-2026-milk-proteins]] §2.4, p. 5 |
| Stability cost of the extra N-terminal methionine on recombinant α-LA | ~3.5 | kcal/mol | n/a (purified protein) | in vitro | *E. coli*-produced α-lactalbumin | [[guo-2026-milk-proteins]] §5.2, p. 14 |
| Denaturation temperature of recombinant β-lactoglobulin | 78–80.5 | °C | n/a (purified protein) | in vitro | vs approximately 77 °C native; an increase of roughly 1.3%–4.6% | [[guo-2026-milk-proteins]] §5.2, p. 15 |
| Shift in isoelectric point of recombinant β-casein | approximately 4.5 to approximately 5.5 | pH units | n/a (purified protein) | in vitro | with lower absolute ζ-potential and reduced calcium sensitivity | [[guo-2026-milk-proteins]] §5.1, p. 13 |
| Molecular weight of recombinant bovine lactoferrin | 84 | kDa | n/a (purified protein) | in vitro | vs 82–83 kDa native; predominantly high-mannose glycans | [[guo-2026-milk-proteins]] §5.3, p. 15 |
| Secretion gain from HAC1 + PDI1 coexpression | ~2.2 | fold | yeast; species not stated | not stated | UPR transcription factor with folding enzyme | [[guo-2026-milk-proteins]] §3.2, p. 9 |
| Secretion gain, full UPR-cascade engineering (α-amylase) | ~3.3 | fold | yeast; species not stated | not stated | baseline not stated; the engineered strains are described as "outperforming single HAC1 overexpression" | [[guo-2026-milk-proteins]] §3.2, p. 9 |
| Secretion gain, full UPR-cascade engineering (human serum albumin) | ~15.3 | fold | yeast; species not stated | not stated | baseline not stated; the engineered strains are described as "outperforming single HAC1 overexpression" | [[guo-2026-milk-proteins]] §3.2, p. 9 |
| Signal-peptide design gain (snake venom peptide, SPgo) | 154 | mg/L | not stated | not stated | about 150-fold above conventional intracellular systems | [[guo-2026-milk-proteins]] §6.2, p. 18 |
| Signal-peptide library gain (XPR2 presignal, NanoLuc) | up to 2.91 | fold | *Yarrowia lipolytica* | not stated | 447-variant library; transferable to β-galactosidase, α-amylase, PET hydrolase | [[guo-2026-milk-proteins]] §6.2, p. 18 |
| Experiments needed for Bayesian media optimization | 90 | experiments | [[komagataella-phaffii]] | not stated | 3- to 30-fold fewer than conventional DoE | [[guo-2026-milk-proteins]] §6.3, p. 19 |
| Biomass titer gain from batch Bayesian optimization | 28 | % | not stated | not stated | parallel microbioreactors, vessel scale not stated; over a design-of-experiments baseline; advantage preserved on transfer to 2 L | [[guo-2026-milk-proteins]] §6.3, p. 19; Table 2 |
| Experimental success-rate gain from a 20-metric filter | approximately 50%–150 | % | n/a (computational filter) | in silico | across three generative models; expression testing of over 500 enzymes | [[guo-2026-milk-proteins]] Table 2, p. 17 |
| Purity gain from anion-exchange chromatography | from 20%–41% to 64%–81% | % | yeast broth; species not stated | not stated | recovery only 32%–37% | [[guo-2026-milk-proteins]] §3.4, p. 10 |
| Purity of lactoferrin by cation exchange | 91.0–95.8 | % | not stated | pilot | pilot-scale monolithic process | [[guo-2026-milk-proteins]] §3.4, p. 10 |
| Purity gain, hexametaphosphate precipitation of β-lactoglobulin | from 26 to 72 | wt% | not stated | not stated | food-grade salt | [[guo-2026-milk-proteins]] §3.4, p. 10 |
| Recovery of recombinant β-lactoglobulin by alginate coacervation | about 95 | % | not stated | not stated | pH 3; retained alginate improved gelation | [[guo-2026-milk-proteins]] §3.4, p. 10 |
| Projected rise in global protein consumption by 2050 | 23 | % | n/a (demand projection) | not stated | above current levels | [[guo-2026-milk-proteins]] §1, p. 2 |

## Figures & Tables

- **Fig. 1** (p. 3): cross-species comparison of sequence, structure and modification sites for the four
  proteins, from [[uniprot|UniProt]] and visualized with Protter. Read via: visual, text-layer. →
  [[extracted/guo-2026-milk-proteins/figures/fig-1.md|description]]
- **Fig. 2** (p. 6): the production roadmap, target selection to purification (panels A–E). Read via:
  visual, text-layer. → [[extracted/guo-2026-milk-proteins/figures/fig-2.md|description]]
- **Fig. 3** (p. 7): comparison of the five classical chassis on growth, genetic engineering, secretion,
  PTM capability and folding. Read via: visual, text-layer. →
  [[extracted/guo-2026-milk-proteins/figures/fig-3.md|description]]
- **Fig. 4** (p. 14): PTM challenges and engineering strategies, per protein class (panels A–C). Read
  via: visual, text-layer. → [[extracted/guo-2026-milk-proteins/figures/fig-4.md|description]]
- **Fig. 5** (p. 16): AI-assisted optimization across codon design, signal peptides and process control
  (panels A–B). Read via: visual, text-layer. →
  [[extracted/guo-2026-milk-proteins/figures/fig-5.md|description]]
- **Table 1** (pp. 11–12): 16 recombinant milk protein studies — protein, source species, host,
  engineering strategy, expression level, key outcome, reference. Printed rotated. Read via:
  text-layer, visual. → [[extracted/guo-2026-milk-proteins/tables/table-1.md|table]]
- **Table 2** (pp. 17–18): 10 AI/ML applications mapped to precision-fermentation bottlenecks. Printed
  rotated. Read via: text-layer, visual. →
  [[extracted/guo-2026-milk-proteins/tables/table-2.md|table]]

## Limitations & Open Questions

Stated by the article:

- Reported titers come from optimized laboratory or pilot conditions; "translation to industrial
  bioreactors, with their inherent gradients in substrate, oxygen, and temperature, remains an
  underappreciated challenge" (§7, p. 19).
- AI cannot yet co-optimize yield, folding fidelity, PTM accuracy and end-use functionality (§7, p. 19).
- Scale-up for milk proteins specifically "has been reported … in only a few cases" and dedicated
  scale-up studies "are still scarce" (§3.3, p. 10).
- Downstream purification, especially removal of yeast polysaccharides, "remains comparatively
  underexplored relative to upstream expression engineering" (§7, p. 19).
- Regulatory approval needs toxicology, allergenicity profiling and "clearly defined acceptable
  thresholds for glycoform heterogeneity" (§7, p. 19).

Found during ingest:

- The text's lactoferrin range "2.8–3.5 g/L" does not reconcile with Table 1's 2.8 and 3.1 g/L for the
  same two studies, and the text does not note that the 2.8 g/L figure is for **porcine** protein
  `(ingest observation)`; see [[contradictions#lactoferrin-titre-text-versus-table-1]].
- Section 2.3 ends with a sentence that has no subject ("In contrast, necessitating more refined
  optimization in host selection and process scaling"), so the intended contrast is lost
  `(ingest observation)`.
- The article misprints "soft sensors" as "socaiwuft sensors" (§6.4, p. 19), verified at 400 dpi
  `(ingest observation)`.
- Table 1 leaves two cells empty without the "Not reported" marker it uses elsewhere, and writes the
  same protein as both "β-lactoglobulin" and "β-Lactoglobulin" in adjacent rows `(ingest observation)`.
- Three statements name an organism or a result that the cited reference's title contradicts
  `(ingest observation)`:

> [!contradiction] Host of the CRISPR/Cas9 knockout study
> The *Trichoderma reesei* paragraph places the agsA, agsB, sph3 and uge3 knockouts in that fungus
> (§3.1, p. 6), while the cited reference (Zhou et al. 2025, reference list, p. 24) is titled for
> *Aspergillus niger*.
> See [[contradictions#guo-crispr-knockouts-cited-to-aspergillus-niger]].

> [!contradiction] Host of the β-lactoglobulin optimization row
> Table 1 gives *Trichoderma reesei* as the host for the pH 6.9 / 36 °C / C-factor 1.23× row (Table 1,
> pp. 11–12), while the cited reference (M. B. Nielsen et al. 2025, reference list, p. 22) is titled for
> an industrial *Aspergillus oryzae* host.
> See [[contradictions#guo-beta-lactoglobulin-row-cited-to-aspergillus-oryzae]].

> [!contradiction] Which study gave the plasmid-yield and DBTL-titer gains
> "machine-learning process control has also raised plasmid yield by 71% at 50 L (Moreno-Paz et al.
> 2024) and product titer by 68% over two DBTL cycles (Z. Xu et al. 2024)" (§6.4, p. 19); by their
> titles the two references appear swapped — Xu et al. is the plasmid-DNA study in *E. coli* and
> Moreno-Paz et al. the p-coumaric-acid study in yeast (reference list, pp. 22–23).
> See [[contradictions#guo-plasmid-yield-cited-to-p-coumaric-study]].

- **Within-source problems** (ingest observation), all in
  [[extracted/guo-2026-milk-proteins/gaps.md|gaps]]: the text's lactoferrin band of 2.8–3.5 g/L has no
  counterpart in Table 1, which gives the same two studies as 3.1 and 2.8 g/L (item 1); two Table 1 cells
  are blank in print, an Expression level and an Engineering strategy (item 2); the same protein is
  capitalised two ways in adjacent rows (item 3); the cost figures carry no date, currency basis or scope
  (item 5); Figure 1 carries per-residue annotation its caption does not describe, and orange diamond
  markers the legend never defines (items 6, 10); §2.3 ends in an incomplete sentence (item 7); §6.4
  prints "socaiwuft sensors" where "soft" is meant (item 8); and Figures 2–5 carry small naming and
  spelling defects, including "Codon Transformer" for CodonTransformer (item 11).

## Entities

- [[precision-fermentation]]: process, the subject of the review
- [[post-translational-modification]], [[phosphorylation]], [[glycosylation]]: concepts, the fidelity
  axis the review is built on
- [[casein]], [[alpha-s1-casein]], [[beta-casein]], [[alpha-lactalbumin]], [[beta-lactoglobulin]],
  [[lactoferrin]], [[signal-peptide]]: gene-protein, the targets and the secretion determinant
- [[casein-micelle]], [[unfolded-protein-response]], [[molecular-farming]]: concepts
- [[whey-protein]]: substrate-ingredient, the fraction the two tractable targets belong to
- [[trichoderma-reesei]], [[corynebacterium-glutamicum]], [[nicotiana-benthamiana]],
  [[nicotiana-tabacum]]: organism-strain, hosts new to this wiki
- [[yarrowia-lipolytica]]: organism-strain, host of the XPR2-presignal signal-peptide library (§6.2, p. 18)
- [[cell-free-protein-synthesis]]: process, an emerging cell-free production platform (§3.1.1, p. 8)
- [[fermentation-scale-up]], [[downstream-processing]], [[ion-exchange-chromatography]],
  [[ultrafiltration]], [[isoelectric-precipitation]]: process
- [[codon-optimization]], [[glycoengineering]]: engineering-method
- [[deepcodon]], [[codontransformer]], [[codonbert]], [[spgo]], [[bayesian-optimization]]:
  computational-model
- [[eu-novel-food-regulation]]: regulatory-safety
- [[titer]], [[isoelectric-point]]: metric
- [[bioreactor]]: equipment
- [[komagataella-phaffii]], [[escherichia-coli]], [[bacillus-subtilis]], [[saccharomyces-cerevisiae]],
  [[aspergillus-niger]], [[milk]], [[gras]], [[efsa]], [[fda]], [[allergenicity-assessment]],
  [[disulfide-bond-engineering]], [[fed-batch-fermentation]], [[machine-learning]],
  [[transfer-learning]], [[proteinmpnn]], [[evolvepro]], [[inverse-folding]], [[crispr-cas9]]:
  existing pages this source adds to
- [[active-learning]]: computational-model, discussed at §6.3–§6.4, p. 19; Table 2, pp. 17–18
- [[deep-learning]]: concept, discussed at §6, pp. 15–16; §6.1, pp. 16, 18; §6.2, p. 18; §6.3, p. 19
- [[near-infrared-spectroscopy]]: analytical-method, discussed at §3.3, p. 10; §6, p. 16
- [[promoter]]: gene-protein, discussed at §3.1, pp. 5–8; Table 1, p. 11
- [[transformer]]: computational-model, discussed at §6.1, p. 18; Table 2, pp. 17–18

Mentioned without a page: αs2-casein, κ-casein, colloidal calcium phosphate, *Cupriavidus necator*,
*Xanthobacter*, *Chlamydomonas reinhardtii*, bovine mammary epithelial cell
culture (bMEC), Solar Foods / Solein, Amyris, transgenic silkworm, UniProt, Protter, PrkD,
YabT, HAC1, Ire1, PDI1, XBP1s, Tango1, p24 proteins, OCH1, the MNN gene series, DsbC, Dsb enzyme system,
T7-lac, P43, Pveg, PxylA, Pspac, PAOX1, PGAP, TEF1, PGK1, GPD, GAL1/GAL10, cbh1, cbh2, egl1, egl2, xyn2,
cdna1, pdc1, gpd1, CBH1 (Cel7A), Cel74A(S2), Hfb2(S1), α-factor presequence, PHO1, agsA, agsB, sph3,
uge3, LPD1, MDH1, ACS1, GDH1, GLN1, pcSecYeast, human milk oligosaccharides, 2′-fucosyllactose,
lacto-N-neotetraose, hexametaphosphate, alginate, mannan, Raman spectroscopy, digital twins, soft
sensors, CFD–metabolic modelling, TLR4.

## Relation to Other Sources

This is the wiki's first source whose subject *is* the production of a food protein end to end, and it
connects the three earlier strands.

- **[[wu-2026-food-enzymes]]** covers the same engineering toolkit for food **enzymes** — host choice,
  expression, folding, and the same hosts ([[escherichia-coli]], [[bacillus-subtilis]],
  [[komagataella-phaffii]]) — while this source applies it to **structural and bioactive milk
  proteins**, where the product's value depends on modifications rather than on catalytic turnover. The
  two agree that expression is rarely the limiting step and that downstream processing is economically
  decisive; Wu et al. put purification at the centre of enzyme cost (§6, pp. 14–15 there), and Guo et al.
  put downstream operations at 45%–92% of total cost (§3.4, p. 10) (synthesis of the citations above).
- **[[kim-2026-genai-synbio]]** is the methods-level account of the generative models that this source
  evaluates in a food context. Both discuss [[proteinmpnn]] and [[evolvepro]]; Kim et al. present them as
  advances in de novo design, while Guo et al. judge them against a food-production objective and
  conclude that "inverse-folding redesign alters the sequence, which conflicts with the goal of
  bovine-identical products; their use here lies in variant selection rather than wholesale redesign"
  (§6.4, p. 19). That is a genuine difference of purpose rather than of fact; see
  [[contradictions#inverse-folding-redesign-versus-molecular-identity]].
- **[[xiao-2025-ml-omics]]** surveys ML applied to omics data in food; this source uses ML at the
  process level (codon design, signal peptides, media and feeding). They overlap only in the general
  claim that data quality and transferability limit ML in food applications, which both make.
- **[[steuer-2026-bitter-peptides]]** shares no system with this source.
- On AI's maturity, this source is the most restrictive of the four: it holds that AI "cannot yet
  co-optimize yield, folding fidelity, and PTM accuracy" (§Abstract, p. 1), which sharpens rather than
  contradicts [[kim-2026-genai-synbio]]'s claim that generative design is limited by validation and
  biological context (synthesis of the citations above).
- **Register entries involving this source:**
  [[contradictions#thaumatin-eu-authorization-versus-no-pf-protein-authorized]],
  [[contradictions#lactoferrin-titre-text-versus-table-1]],
  [[contradictions#inverse-folding-redesign-versus-molecular-identity]],
  [[contradictions#figure-4-dsbc-labelled-kinase]],
  [[contradictions#human-alphas1-casein-deprioritized-then-featured]],
  [[contradictions#beta-casein-excluded-then-analysed]],
  [[contradictions#native-lactoferrin-molecular-weight]],
  [[contradictions#beta-lactoglobulin-disulfide-count]],
  [[contradictions#guo-crispr-knockouts-cited-to-aspergillus-niger]],
  [[contradictions#guo-beta-lactoglobulin-row-cited-to-aspergillus-oryzae]],
  [[contradictions#guo-plasmid-yield-cited-to-p-coumaric-study]],
  [[contradictions#c-glutamicum-maturity-milk-versus-globins]]   (auto-maintained, §8.1 step 8)
