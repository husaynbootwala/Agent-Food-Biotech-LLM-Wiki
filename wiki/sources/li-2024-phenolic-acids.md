---
title: "Recent Advances in Microbial Metabolic Engineering for Production of Natural Phenolic Acids"
type: source
source_type: paper
aliases: ["Li et al. 2024", "phenolic acid metabolic engineering review"]
sources: [li-2024-phenolic-acids]
raw_file: "08 metabolic engineering phenolic acids.pdf"
authors: [Jin Li, Xiumin Lu, Xiang Zou, Bang-Ce Ye]
year: 2024
venue: "Journal of Agricultural and Food Chemistry 72, 4538−4551"
doi: "10.1021/acs.jafc.3c07658"
article_type: "Review"
created: 2026-10-25
updated: 2026-10-27
---

# Recent Advances in Microbial Metabolic Engineering for Production of Natural Phenolic Acids

**One-line summary:** A review of how microbial cell factories are engineered to make the fourteen
[[phenolic-acid]]s of three families from renewable carbon sources — first by pushing carbon into the
[[shikimate-pathway]], then by building each product's branch, and finally by putting the branch under
[[dynamic-regulation]] so the cell grows before it produces (Abstract, p. 1).

**Extraction:** [[extracted/li-2024-phenolic-acids/fulltext.md|full text]] ·
[[extracted/li-2024-phenolic-acids/audit.md|audit]] ·
[[extracted/li-2024-phenolic-acids/gaps.md|gaps]]

## Overview

Phenolic acids are "secondary metabolites of plants and fungi [that] have been developed as food
additives, pharmaceutical components, cosmeceutical ingredients, and flavoring products" (§1, p. 1). The
review sets microbial fermentation against the two incumbent routes — plant extraction and chemical
synthesis — and argues for the microbial route on land use, growth cycle, solvent use, pollution and
scale-up (§1, p. 1). It then works through the engineering in the order the carbon flows: precursor
supply (§3), the hydroxybenzoic acid family (§4), the hydroxycinnamic acid family (§5), the
hydroxyphenylacetic acid family (§6), and dynamic regulation (§7), closing with three named obstacles
(§8, pp. 10–11).

The whole 14-page article was read, text, both tables and all four figures. The article cites no
supplementary material and no data repository, so nothing it refers to is outside `raw/`
([[extracted/li-2024-phenolic-acids/gaps.md|gaps]]).

## Key Contributions

- A two-table reference set: the chemical structures of the fourteen phenolic acids by family and
  substituent ([[extracted/li-2024-phenolic-acids/tables/table-1.md|Table 1]], p. 2), and 29 engineered
  production results with host, substrate, strategy, cultivation mode, titer and yield
  ([[extracted/li-2024-phenolic-acids/tables/table-2.md|Table 2]], p. 3).
- Two pathway maps drawn as engineering targets rather than biochemistry: Fig. 1 (p. 4) for the
  hydroxybenzoic acid family and Fig. 2 (p. 5) for the other two, marking gene deletions and the points
  of [[feedback-inhibition]] and transcriptional repression to be relieved.
- A synthesis of precursor-supply engineering: phosphoenolpyruvate (PEP) through
  phosphotransferase-system replacement and pyruvate-node edits, erythrose-4-phosphate (E4P) through the
  [[pentose-phosphate-pathway]] and a heterologous phosphoketolase route (§3.1–3.2, pp. 2–5).
- The case for [[dynamic-regulation]] as the answer to product toxicity, with the authors' own
  p-coumaric-acid-responsive biosensor circuit (Fig. 3, p. 9) and an Esa quorum-sensing circuit for
  [[4-hydroxyphenylacetic-acid]] (Fig. 4, p. 10) as the two worked examples (§7, pp. 9–10).

## Experimental System

A review; it reports others' results and runs no experiments of its own, except that §7 presents the
authors' laboratory's own autoregulatory platform ("Our lab developed an autoregulatory platform", p. 10).

- **Organisms and strains:** [[escherichia-coli]] (the most-used platform here), [[pseudomonas-putida]]
  (KT2440, the review's industrial workhorse for aromatics), [[corynebacterium-glutamicum]],
  [[saccharomyces-cerevisiae]], [[yarrowia-lipolytica]]. Named once or twice without further treatment:
  *P. taiwanensis* VLB120, *P. chlororaphis* P3, *Streptomyces lividans*, *Aspergillus tamarii*.
- **Enzymes and proteins:** [[dahp-synthase]] (AroF/G/H, the feedback-controlled entry step),
  [[4-hydroxybenzoate-hydroxylase]] (PobA and its Y385F/T294A variant),
  [[tyrosine-ammonia-lyase]] (TAL), [[phenylalanine-ammonia-lyase]] (PAL). Many further enzymes are
  named only as pathway steps (§3–§6; Figs. 1–2).
- **Computational models:** none. The review names "enzyme mining and in silico tools" for designing
  artificial pathways once, in the outlook (§8, p. 11), with no model named (ingest observation).
- **Substrates and products:** glucose, glycerol and crude glycerol as carbon sources;
  [[p-coumaric-acid]] and [[ferulic-acid]] as lignin-derived feedstocks, with depolymerized
  [[lignin]], terephthalic acid, tannic acid and L-phenylalanine as further substrates; the fourteen
  phenolic acids as products (Table 2, p. 3).

## Conditions & Scale

Conditions are reported per cited study and are usually incomplete; no temperature, pH or time is given
for any result in Table 2 (ingest observation).

- **Cultivation modes** named in Table 2: batch, fed-batch and "growth-arrested production", the last
  being the mode behind the two largest titres in the table (4-HBA 36.6 g/L and PCA 82.7 g/L; count
  over Table 2, ingest observation) (Table 2, p. 3).
- **Scale:** `flask` where the text says shake flask (e.g. 1.3 g/L gallic acid, §4.3, p. 6; 50.2 mg/L
  caffeic acid, §5.3, p. 8); `bench` where a reactor volume is given — 1 L for salicylic acid (§4.5,
  p. 7), 2 L for cinnamic acid (§5.1, p. 7) and for 4-HPA (§6.2, p. 9), 5 L for protocatechuic acid
  (§7, p. 10) and for caffeic acid (§5.3, p. 8). Elsewhere `not stated`.
- **Times** are given only occasionally: 72 h for the PCA08 shake-flask result (§3.1, p. 2) and for
  3-HBA batch fermentation (§4.6, p. 7), 36 h for gentisate (§4.7, p. 7).
- **Feeds and additives:** casamino acid in the cinnamic acid fed-batch (§5.1, p. 7); aromatic amino
  acids added to the 21.7 g/L PCA reactor, which the review notes "increased production costs" (§4.2,
  p. 6); methionine supplemented as a methyl donor for vanillic acid (§4.4, pp. 6-7).

## Scope & Structure

1. **Structures (§2, p. 1).** Three families by the carboxyl group's attachment: hydroxybenzoic acid,
   hydroxycinnamic acid and hydroxyphenylacetic acid, differing in "the positions and numbers of methoxy
   and hydroxy groups" (Table 1, p. 2).
2. **Precursor supply (§3.1–3.2, pp. 2–5).** PEP is freed by disrupting the glucose phosphotransferase
   system — "which consumes almost 50% intracellular PEP as the phosphate donor for glucose absorption" —
   and replacing it with permease-plus-kinase uptake, then by deleting pyruvate kinase and
   overexpressing PEP synthetase; E4P is raised through transketolase and transaldolase and through a
   heterologous phosphoketolase that splits fructose-6-phosphate into E4P and acetyl phosphate. The two
   must be balanced: a PEP:E4P ratio of 0.78 is the one quantified case (§3.2, p. 4).
3. **Regulatory relief (§3.3, p. 5).** Feedback-resistant enzyme variants (AroG D146N, S180F, P150L and
   others) and deletion of the TyrR and TrpR repressors.
4. **The three families (§4–§6, pp. 5–9).** One subsection per acid: biological activity and market,
   then the engineered routes and their titres.
5. **Dynamic regulation (§7, pp. 9–10).** Biosensor- and quorum-sensing-driven circuits that "precisely
   tune the metabolic flux between cell growth and product synthesis", answering the toxicity that
   "significantly limits large-scale production".

## Main Claims

- **Microbial production is the preferred route.** Plant extraction occupies land and gives low yields;
  chemical synthesis needs toxic solvents and harsh conditions and raises "concerns regarding safety for
  human consumption" (§1, p. 1).
- **Precursor balance, not any single enzyme, sets the ceiling of the shikimate route.** The
  tryptophan strain TRP8, built by setting the E4P:PEP ratio to 0.78, is the review's demonstration
  (§3.2, p. 4), and the 12.5 g/L p-coumaric acid result "laid the foundation for the industrial
  biosynthesis of p-CA" by the same argument (§5.2, p. 8).
- **Product toxicity is the binding constraint, and dynamic regulation is the answer.** "Phenolic acids
  are cytotoxic to the growth of the producing strains, which significantly limits large-scale
  production"; dynamic regulation achieves "the optimal balance between cell growth and production
  biosynthesis … through 'just-in-time transcription' of key genes" (§7, p. 10). Glycosidation is
  offered as the alternative: salicylate glucoside at 2.5 g/L, and vanillin β-D-glucoside showing no
  effect on biomass up to 25 g/L where vanillin itself "significantly affected the growth of
  *S. cerevisiae* at 0.5 g/L" (§4.5, p. 7).
- **Cofactor supply limits the methylated products.** For [[ferulic-acid]] "increasing the applicability
  of intracellular SAM is considered the critical rate-limiting step", and for [[caffeic-acid]] NADPH and
  FADH₂ recycling gave the 5.5 g/L strain (§5.4, p. 8; §5.3, p. 8). See [[s-adenosylmethionine]].
- **Three obstacles remain** (§8, pp. 10–11): pathways that are still partly unknown, cytotoxicity, and
  titres "typically too low … [for] large-scale industrial production", for which the review recommends
  non-rational methods — mutagenesis, high-throughput screening,
  [[adaptive-laboratory-evolution]] and genome shuffling.

> [!uncertain] Table 2 is not a complete list of the review's own results
> Two results the text calls the best known are absent from Table 2: 7.9 g/L caffeic acid, "the highest
> fermentation titer until now" (§5.3, p. 8), against the table's best caffeic acid row of 5.5 g/L; and
> 11.6 g/L phenylacetic acid, "the highest titer value recorded to date" (§6.1, pp. 8-9), against the
> table's 0.77 g/L. Seven further text-only values are listed in
> [[extracted/li-2024-phenolic-acids/gaps.md|gaps]] item 5. The review states no selection rule for the
> table, so a reader taking Table 2 as the state of the art would be misled (ingest observation). The
> wiki's Quantitative Results below therefore carry both the table's and the text's values, each with its
> locator.

## Quantitative Results

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Global ferulic acid market, expected by 2025 | exceed 750 | tons | n/a (market figure) | not stated | not stated | §1, p. 1 |
| Global vanillin market demand | approximately 20,000 | tons/year | n/a (market figure) | not stated | not stated | §4.4, pp. 6-7 |
| Annual growth of the salicylic acid market | 8.6 | % | n/a (market figure) | not stated | not stated | §4.5, p. 7 |
| Intracellular PEP consumed by the glucose phosphotransferase system | almost 50 | % | [[escherichia-coli]], [[corynebacterium-glutamicum]] | not stated | glucose uptake | §3.1, p. 2 |
| PCA titer increase in strain P25 (ΔptsI ΔiolR) | 38 | % | [[corynebacterium-glutamicum]] P25 | not stated | vs. control; glucose yield also +19.1% | §3.1, p. 2 |
| PCA titer increase from pyruvate kinase deletion (PCA08) | 2.7 | -fold | [[pseudomonas-putida]] KT2440 PCA08 | flask | 72 h shake flask | §3.1, p. 2 |
| Shikimate increase from feedback-resistant AroG^S180F | 85 | % | [[corynebacterium-glutamicum]] | not stated | multicopy plasmid pCRB237 | §3.3, p. 5 |
| Indirubin increase from TrpR inactivation (IND2) | up to 12.5 | % | not stated | flask | shake flasks | §3.3, p. 5 |
| p-CA improvement from heterologous phosphoketolase and phosphotransacetylase | >40 | % | [[saccharomyces-cerevisiae]] | not stated | PHK/PTA introduced | §3.2, p. 4 |
| Tryptophan titer of strain TRP8 | 4.7 | g/L | [[escherichia-coli]] TRP8 | not stated | batch fermentation; E4P:PEP ratio 0.78; +14.6% vs. control | §3.2, p. 4 |
| 4-HBA titer | 12 | g/L | [[escherichia-coli]] | not stated | CPL overexpression; Phe, Tyr, Trp branches deleted | §4.1, p. 6 |
| 4-HBA titer, strain S6 | 1.7 | g/L | [[pseudomonas-putida]] KT2440 S6 | not stated | fed-batch; ΔhexR; ubiC and aroG^D146N overexpressed; yield 18.1% (mol/mol) | §4.1, p. 6; Table 2, p. 3 |
| 4-HBA titer, highest in Table 2 | 36.6 | g/L | [[corynebacterium-glutamicum]] | not stated | growth-arrested production; yield 41% (mol/mol) | §4.1, p. 6; Table 2, p. 3 |
| 4-HBA titer | 9.9 | g/L | *P. taiwanensis* | not stated | fed-batch, glycerol; yield 19.2% (mol/mol) | Table 2, p. 3 |
| PCA titer from the 4-HBA route | 1.1 | g/L | not stated | not stated | CPL and PobA overexpressed; the first de novo route | §4.2, p. 6 |
| PCA titer with added aromatic amino acids | 21.7 | g/L | [[pseudomonas-putida]] KT2440 | bench | reactor supplemented with aromatic amino acids | §4.2, p. 6 |
| PCA titer, strain PCA3 (highest reported) | 82.7 | g/L | [[corynebacterium-glutamicum]] PCA3 | not stated | growth-arrested cells; both DHS and 4-HBA routes; yield 32.8% (mol/mol) | §4.2, p. 6; Table 2, p. 3 |
| PCA conversion from L-tyrosine | >99 | % | n/a (enzymatic cascade) | in vitro | artificial enzymatic cascade | §4.2, p. 6 |
| PCA titer from mixed p-CA and FA, strain KT17 | 12.7 | g/L | [[pseudomonas-putida]] KT17 | bench | 5 L reactor; autoregulatory p-CA-responsive circuit | §4.2, p. 6; §7, p. 10 |
| PCA titer from depolymerized lignin | 6.73 | mg/L | [[pseudomonas-putida]] | not stated | fed-batch; ΔpcaGH; yield 17.5% (w/w) | Table 2, p. 3 |
| Gallic acid titer, de novo | 1.3 | g/L | [[escherichia-coli]] | flask | shake flasks; PobA Y385F/T294A; aroL, ppsA, tktA, aroG^fbr | §4.3, p. 6; Table 2, p. 3 |
| Gallic acid yield from p-CA; from FA | 100; 97.9 | % | [[escherichia-coli]] | not stated | batch; no titer printed | Table 2, p. 3 |
| Vanillic acid yield from standard FA; from corn-bran FA | more than 95; 87 | % | [[pseudomonas-putida]] KT2440 ΔvanAB | not stated | batch | §4.4, pp. 6-7; Table 2, p. 3 |
| Vanillic acid titer, de novo | 0.42 | g/L | [[escherichia-coli]] | not stated | codon-optimized OMT; SAM regeneration; methionine fed | §4.4, pp. 6-7; Table 2, p. 3 |
| Salicylic acid titer | 1.2 | g/L | not stated (phenylalanine-overproducing strain) | not stated | batch; isochorismate synthase and pyruvate lyase coexpressed | §4.5, p. 7 |
| Salicylic acid titer | 11.5 | g/L | [[escherichia-coli]] | bench | 1 L reactor, glucose only; yield up to 40% (mol/mol) | §4.5, p. 7; Table 2, p. 3 |
| Salicylate 2-O-β-D-glucoside titer | 2.5 | g/L | n/a (coculture) | not stated | SA glucosyltransferase from *A. thaliana* | §4.5, p. 7 |
| Vanillin tolerance: free vanillin vs. its β-D-glucoside | 0.5; 25 | g/L | [[saccharomyces-cerevisiae]] | not stated | growth significantly affected at 0.5 g/L vanillin; no effect up to 25 g/L glucoside | §4.5, p. 7 |
| 3-HBA titer | 2.2 | g/L | [[escherichia-coli]] | not stated | 72 h batch; codon-optimized hyg5 | §4.6, p. 7; Table 2, p. 3 |
| 3-HBA titer, two-strain coculture | 294 | mg/L | *E. coli*−*E. coli* coculture | not stated | batch, glycerol; 5.3-fold over monoculture | §4.6, p. 7; Table 2, p. 3 |
| Gentisate titer, strain P3-GA4 | 365 | mg/L | *P. chlororaphis* P3-GA4 | not stated | 36 h batch; hyg5 and salicylate hydroxylase | §4.7, p. 7; Table 2, p. 3 |
| Cinnamic acid titer | 6.9 | g/L | [[escherichia-coli]] YHP05 | bench | 2 L fermenter, fed-batch with casamino acid; PAL from *S. maritimus* | §5.1, p. 7; Table 2, p. 3 |
| Cinnamic acid titer from phenyllactate | 1.7 | g/L | [[escherichia-coli]] | not stated | phenyllactate dehydratase from *C. sporogenes* | §5.1, p. 7 |
| Cinnamic acid titer, glycerol as sole carbon source | 33.5 (Table 2: "33.5 mM/L") | mM | *P. taiwanensis* VLB120 | not stated | fed-batch; efflux pump ttg integrated; yield 36.1% (mol/mol) | §5.1, p. 7; Table 2, p. 3 |
| p-Coumaric acid titer | 0.97 | g/L | [[escherichia-coli]] | flask | M9 minimal medium, shake flask; TAL from *S. espanaensis* | §5.2, p. 8; Table 2, p. 3 |
| p-Coumaric acid titer | 1.93 | g/L | [[saccharomyces-cerevisiae]] | not stated | TAL from *F. johnsoniae* | §5.2, p. 8 |
| p-Coumaric acid titer and yield | 12.5; 154.9 | g/L; mg/g glucose | [[saccharomyces-cerevisiae]] | not stated | fed-batch; phosphoketolase pathway; E4P:PEP balanced | §5.2, p. 8; Table 2, p. 3 |
| Caffeic acid titer | 150 | mg/L | not stated (tyrosine-overproducing strain) | not stated | batch; C3H-encoding Sam5 from *S. espanaensis* | §5.3, p. 8 |
| Caffeic acid titer, strain YL-5 | 50.2 | mg/L | [[escherichia-coli]] YL-5 | flask | shake flask; TAL from *R. capsulatus* plus endogenous HpaBC | §5.3, p. 8; Table 2, p. 3 |
| Caffeic acid titer, strain RB209HU | 5.5 | g/L | [[saccharomyces-cerevisiae]] RB209HU | not stated | fed-batch; cofactor supply and recycling; yield 31.8 mg/g | §5.3, p. 8; Table 2, p. 3 |
| Caffeic acid titer, strain CA20 (highest stated) | 7.9 | g/L | not stated | bench | 5 L fermenter; not in Table 2 | §5.3, p. 8 |
| Ferulic acid titer, de novo | 0.21 | g/L | not stated | not stated | tal-sam5-comt cassette; methionine kinase overexpressed | §5.4, p. 8 |
| Ferulic acid titer and productivity increase from a methyl-supply system | 12.6; 15.9 | -fold | [[escherichia-coli]] | not stated | betaine−homocysteine methyltransferase expressed | §5.4, p. 8 |
| Ferulic acid titer | 5.1 | g/L | [[escherichia-coli]] | not stated | fed-batch; SAM cycle activated via luxS and mtn | §5.4, p. 8; Table 2, p. 3 |
| Phenylacetic acid titer and transformation yield | 0.77; 94 | g/L; % (mol/mol) | [[escherichia-coli]] RARE | not stated | batch from phenylalanine; kdc, aldH, aro8 | §6.1, pp. 8-9; Table 2, p. 3 |
| Phenylacetic acid titer (highest recorded) | 11.6 | g/L | n/a (whole-cell cascade) | not stated | five-enzyme cascade from L-phenylalanine; not in Table 2 | §6.1, pp. 8-9 |
| 4-HPA titer after directed evolution and quorum-sensing control | 17.4 | g/L | [[escherichia-coli]] DOPA-30N background | not stated | fed-batch; error-prone PCR; Lux and Esa systems; yield 23.2% | §6.2, p. 9; Table 2, p. 3 |
| 4-HPA increase from the Esa quorum-sensing circuit alone | 46.4 | % | [[escherichia-coli]] | not stated | dynamic control by cell density | §7, p. 10 |
| 4-HPA titer, strain GS-2-4 | 25.4 | g/L | [[escherichia-coli]] GS-2-4 | bench | 2 L reactor; ARTP mutagenesis, ALE and genome shuffling | §6.2, p. 9; Table 2, p. 3 |
| 4-HPA titer, strain LXL06 | 1.82 | g/L | [[escherichia-coli]] LXL06 | flask | shake flasks | §6.3, p. 9 |
| 3,4-DHPA titer and yield, strain LXL09 | 1.86; 0.17 | g/L; g/g | [[escherichia-coli]] LXL09 | flask | shake flasks, mixed carbon sources; hpaBC overexpressed | §6.3, p. 9; Table 2, p. 3 |
| Yield gain from a fatty-acid/acyl-CoA biosensor circuit (biodiesel) | 3 | -fold | not stated | not stated | transcriptional dynamic activation and inhibition | §7, p. 9 |
| myo-Inositol; glucaric acid titer increase from Esa circuits | 5.5; 4 | -fold | not stated | not stated | flux split between glycolysis and the shikimate pathway | §7, p. 9 |
| Dencichine titer from glycerol | 1.29 | g/L | [[escherichia-coli]] | not stated | designed artificial pathway; systematic metabolic engineering | §8, p. 11 |

Values given as ranges or with "up to"/"more than" are copied as printed. Table 2 reports no temperature,
pH or time for any row, and 14 of its titer or yield cells are blank
([[extracted/li-2024-phenolic-acids/gaps.md|gaps]] item 3).

## Figures & Tables

- **Table 1** (p. 2): the fourteen phenolic acids by family, with the R1–R4 substituents on three shared
  skeletons. Read via: visual (the page carries no text layer for it).
  → [[extracted/li-2024-phenolic-acids/tables/table-1.md|Table 1]]
- **Table 2** (p. 3): 29 engineered production results — product, substrate, host, strategy, cultivation,
  titer, yield, reference. Printed sideways. Read via: text-layer, visual.
  → [[extracted/li-2024-phenolic-acids/tables/table-2.md|Table 2]]
- **Fig. 1** (p. 4): central carbon metabolism into the shikimate pathway and on to the hydroxybenzoic
  acid family, with deletions, feedback loops and the TyrR/TrpR regulation inset. Read via: visual,
  text-layer. → [[extracted/li-2024-phenolic-acids/figures/fig-1.md|description]]
- **Fig. 2** (p. 5): the hydroxycinnamic and hydroxyphenylacetic branches from chorismate. Read via:
  visual, text-layer. → [[extracted/li-2024-phenolic-acids/figures/fig-2.md|description]]
- **Fig. 3** (p. 9): the authors' p-CA- and FA-responsive autoregulatory device for PCA production. Read
  via: visual, text-layer. → [[extracted/li-2024-phenolic-acids/figures/fig-3.md|description]]
- **Fig. 4** (p. 10): the Esa quorum-sensing switch for 4-HPA, in its growth and production states. Read
  via: visual, text-layer. → [[extracted/li-2024-phenolic-acids/figures/fig-4.md|description]]
- No equations.

![[extracted/li-2024-phenolic-acids/figures/fig-3.png]]

## Limitations & Open Questions

- **Stated by the authors** (§8, pp. 10–11): many phenolic acid pathways are still partly or wholly
  unknown; cytotoxicity limits yield; and titres are "typically too low" for industry.
- **The review reports no conditions with its numbers** (ingest observation). Temperature, pH, medium and
  time are absent from Table 2 and from most of the text, so the titres in this wiki carry `not stated`
  for those fields and are not comparable across rows (§7.7).
- **Table 2 is not a complete results list** (ingest observation), as the callout above records; see
  [[extracted/li-2024-phenolic-acids/gaps.md|gaps]] item 5.
- **Within-source inconsistencies** (ingest observation), all in
  [[extracted/li-2024-phenolic-acids/gaps.md|gaps]]: the cytochrome P450 is `CYP1992A2` in Fig. 2 and
  `CYP199A2` in §5.3 and in the cited reference's title (item 9); Table 2 prints "33.5 mM/L" and
  "2.7 mM/L" where mM already means mmol/L, and the text prints the same result as "33.5 mM" (item 4);
  the Fig. 1 caption glosses AroF/G/H as "DHAP synthase" where the product is DAHP throughout (item 7)
  and leaves the `Ech` gloss incomplete (item 8); the figure draws a node `R4P` the caption never
  defines (item 6); §6.2's account of the 4-HPA strain's route from an L-DOPA-overproducing background
  is unclear as printed (item 13); and there are smaller label and caption slips (items 10–12, 14).
  None of these changes a number the wiki reports, so they stay here and in `gaps.md` rather than in the
  register (§7.4).
- **Food relevance is asserted, not evidenced** (ingest observation). Food uses are named for every acid
  in the opening of its subsection, but no sensory, stability or food-matrix data appear anywhere in the
  review; its evidence is titres in fermenters.

- **A printing slip in Table 2's caption** (ingest observation): it reads
  "Production of Natural Phenolic Acids in Metabolic Engineering Microbial", with no noun after
  "Microbial", where the abstract and §1 use "microbial cell factories"; kept verbatim in the extraction
  ([[extracted/li-2024-phenolic-acids/gaps.md|gaps]] item 1).

## Entities

- [[phenolic-acid]]: concept, the compound class the review is about
- [[4-hydroxybenzoic-acid]], [[protocatechuic-acid]], [[gallic-acid]], [[vanillic-acid]],
  [[salicylic-acid]], [[3-hydroxybenzoic-acid]], [[gentisate]]: compound-metabolite, the hydroxybenzoic
  acid family (§4)
- [[cinnamic-acid]], [[p-coumaric-acid]], [[caffeic-acid]], [[ferulic-acid]]: compound-metabolite, the
  hydroxycinnamic acid family (§5)
- [[phenylacetic-acid]], [[4-hydroxyphenylacetic-acid]], [[3-4-dihydroxyphenylacetic-acid]]:
  compound-metabolite, the hydroxyphenylacetic acid family (§6)
- [[vanillin]]: compound-metabolite, the flavour compound VA and FA lead to
- [[s-adenosylmethionine]]: compound-metabolite, the methyl donor that limits FA and VA
- [[shikimate-pathway]], [[pentose-phosphate-pathway]]: pathway, the precursor routes (§3)
- [[escherichia-coli]], [[pseudomonas-putida]], [[corynebacterium-glutamicum]],
  [[saccharomyces-cerevisiae]], [[yarrowia-lipolytica]]: organism-strain, the production platforms
- [[dahp-synthase]], [[4-hydroxybenzoate-hydroxylase]], [[tyrosine-ammonia-lyase]],
  [[phenylalanine-ammonia-lyase]]: enzyme, the engineered steps
- [[metabolic-engineering]], [[dynamic-regulation]], [[adaptive-laboratory-evolution]]:
  engineering-method, the approaches reviewed
- [[feedback-inhibition]], [[quorum-sensing]]: concept, the control mechanisms relieved and exploited
- [[lignin]]: substrate-ingredient, the renewable aromatic feedstock
- [[synthetic-biology]], [[genomics]], [[transcriptomics]], [[proteomics]]: named as what resolved the
  biosynthesis pathways this engineering depends on (§1, p. 1)

Mentioned without a page: *P. taiwanensis* VLB120, *P. chlororaphis* P3, *Streptomyces lividans*,
*Streptomyces maritimus*, *Saccharothrix espanaensis*, *Flavobacterium johnsoniae*,
*Rhodopseudomonas palustris*, *Clostridium sporogenes*, *Pantoea stewartii*, *Aspergillus tamarii*,
*Arabidopsis thaliana*, *Acinetobacter* sp. ADP1, phosphotransferase system (PTS), galactose permease
(GalP), glucose facilitator (GlF), pyruvate kinase (Pyk), PEP synthetase (PpsA), PEP carboxylase (PPC),
transketolase (TKT), transaldolase (TAL enzyme), phosphoketolase (PHK), chorismate pyruvate lyase (CPL),
isochorismate synthase, isochorismate pyruvate lyase, 3-HBA synthase (Hyg5), salicylate hydroxylase,
3-dehydroshikimate dehydratase (DSD), vanillate-O-demethylase (VanAB), ferulyl-CoA synthase (Fcs),
HpaBC, C3H, COMT, CYP199A2, ARO10, FeaB, AldH, keto acid decarboxylase, TyrR, TrpR, PadR, EsaR,
error-prone PCR, genome shuffling, ARTP mutagenesis, high-throughput screening, two-phase cultivation,
resting-cell biocatalysis, efflux pumps, glycosidation, dencichine, myo-inositol, glucaric acid,
indirubin, naringenin, resveratrol, terephthalic acid, tannic acid, casamino acid, crude glycerol.

## Relation to Other Sources

- **The wiki's first source on microbial production of small molecules.** Every earlier source makes a
  protein or peptide — milk proteins and globins by [[precision-fermentation]]
  ([[guo-2026-milk-proteins]], [[lu-2026-microbial-proteins]]), enzymes ([[wu-2026-food-enzymes]]),
  peptides ([[steuer-2026-bitter-peptides]]) — or models them ([[kim-2026-genai-synbio]],
  [[xiao-2025-ml-omics]]). Here the product is a metabolite, so the engineering target is the pathway
  rather than the gene and its folding, and the limit is toxicity and cofactor supply rather than
  secretion and post-translational modification.
- **Shared hosts, different problems.** [[escherichia-coli]], [[corynebacterium-glutamicum]],
  [[saccharomyces-cerevisiae]] and [[yarrowia-lipolytica]] already have pages from the protein sources.
  For [[corynebacterium-glutamicum]] the contrast is sharp: [[guo-2026-milk-proteins]] calls it "less
  mature" as a protein host (§3.1.1, p. 8) while this review gives it the largest titre in its whole
  Table 2, 82.7 g/L protocatechuic acid (count over Table 2; ingest observation) (Table 2, p. 3) — different products, so not a disagreement, and
  recorded on the host page rather than in the register.
- **No AI, by contrast with most of the wiki.** This review engineers organisms without a
  computational model: its optimisation is genetic and circuit-level, and the one gesture at
  computation is "enzyme mining and in silico tools" in the outlook (§8, p. 11). It is **one of three**
  such sources: with [[chen-2020-terpenoid-flavor]], which names only an unidentified "computer-aided
  predictive framework" for terpene synthases, a [[genome-scale-metabolic-model]] review cited rather
  than used, and one [[principal-component-analysis]] of proteomics; and with
  [[yin-2024-dcpf1-glutamicum]], a wholly experimental CRISPR study whose own source page records
  "Computational models: none" (scan of the sixteen source pages; ingest observation). Together the two are the wiki's baseline for what classical
  [[metabolic-engineering]] achieves, against which [[wu-2026-food-enzymes]]'s AI-designed enzymes and
  [[kim-2026-genai-synbio]]'s generative circuits can be read.
  *(Until 2026-10-27 this bullet claimed that no other ingested source was like it in this respect;
  [[chen-2020-terpenoid-flavor]]
  falsified that on ingest, and the claim has been corrected rather than removed.)*
- **Non-rational methods agree with [[wu-2026-food-enzymes]].** Both end by recommending
  [[directed-evolution]]-style and evolutionary methods — here error-prone PCR, ARTP mutagenesis,
  [[adaptive-laboratory-evolution]] and genome shuffling (§6.2, p. 9; §8, p. 11) — as the complement to
  rational design, from opposite starting points (pathway engineering vs. enzyme engineering).
- **A close methodological kin arrived later.** [[chen-2020-terpenoid-flavor]] reviews the same
  kind of work for [[terpenoid]]s — pathway engineering in *E. coli* and yeast for flavour-relevant
  metabolites, organised the same way from precursor supply to dynamic control, and ending with the
  same recommendation of non-rational methods. The binding constraint differs: here it is
  [[product-toxicity]] and cofactor supply, there it is precursor availability and, for carotenoids,
  storage capacity. The two also differ on how tolerant [[saccharomyces-cerevisiae]] is of its own
  products; see [[contradictions#yeast-robustness-to-product-toxicity]].
- **The feedback-resistant AroG allele it names is written differently by a later source.** This
  review has AroG^S180F^ on plasmid pCRB237 for an 85% shikimate increase in *C. glutamicum* (§3.3,
  p. 5); [[yin-2024-dcpf1-glutamicum]] introduces "*aroG*^S180^ from *E. coli*" into the same host for
  the same product (§3.3, p. 7). See
  [[contradictions#arog-feedback-resistant-allele-designation]].
- **Register entries involving this source:**
  [[contradictions#c-glutamicum-maturity-milk-versus-globins]],
  [[contradictions#yeast-robustness-to-product-toxicity]],
  [[contradictions#arog-feedback-resistant-allele-designation]].
