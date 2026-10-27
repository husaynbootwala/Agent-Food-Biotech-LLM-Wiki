---
title: "Rewiring Metabolic Flux in Corynebacterium glutamicum Using a CRISPR/dCpf1-Based Bifunctional Regulation System"
type: source
source_type: paper
aliases: ["Yin et al. 2024", "dCpf1 bifunctional regulation paper"]
sources: [yin-2024-dcpf1-glutamicum]
raw_file: "16 rewiring metabolic flux crispr.pdf"
authors: [Lianghong Yin, Dandan Xi, Yuefeng Shen, Nana Ding, Qingsong Shao, Yongchang Qian, Yu Fang]
year: 2024
venue: "Journal of Agricultural and Food Chemistry 72, 3077−3087"
doi: "10.1021/acs.jafc.3c08529"
article_type: "Research paper"
created: 2026-10-27
updated: 2026-10-27
---

# Rewiring Metabolic Flux in Corynebacterium glutamicum Using a CRISPR/dCpf1-Based Bifunctional Regulation System

**One-line summary:** A catalytically dead [[cas12a]] fused to the *E. coli* transcription activator
[[soxs]] both represses and activates genes in [[corynebacterium-glutamicum]] depending only on where
its crRNA binds, and the resulting system — ten regulated targets in one strain — raised
[[shikimic-acid]] 27-fold and [[l-serine]] 10-fold over the parent (Abstract, p. 1; §3.3–3.4,
pp. 7–9).

**Extraction:** [[extracted/yin-2024-dcpf1-glutamicum/fulltext.md|full text]] ·
[[extracted/yin-2024-dcpf1-glutamicum/audit.md|audit]] ·
[[extracted/yin-2024-dcpf1-glutamicum/gaps.md|gaps]]

## Overview

The problem the paper sets itself is not a new pathway but a new *control surface*. Rewiring flux in
*C. glutamicum* has meant gene knockout on one side and plasmid or promoter overexpression on the
other — "time-consuming and labor-intensive", and knockouts in particular "invariably result[] in the
imbalance of intracellular metabolic flux, thereby detrimentally impacting the growth of strains and
the conversion of fermentation substrates" (§1, p. 1; §3.3, p. 7). [[crispr-transcriptional-regulation]]
replaces both with a dial.

The enabling observation is that **one fusion protein can do both jobs, and the crRNA decides which.**
dCpf1-SoxS bound inside a coding region represses; bound 61–132 bp upstream of the transcription start
site it recruits RNA polymerase and activates (§3.2, p. 7). Five candidate activators were fused to the
C-terminus of dCpf1 and tested side by side; Sigma and Omega repress well and activate poorly, Lrp and
SigH the reverse, and **SoxS alone does both** (§3.2, pp. 6–7; Fig. 2c).

The proof of concept is two amino-acid-adjacent products. For [[shikimic-acid]], four genes were
repressed and six activated in one strain, with a feedback-resistant [[dahp-synthase]] supplied on the
plasmid. For [[l-serine]], three were repressed and three activated in a *sdaA* knockout chassis.

What was read: all 11 PDF pages, all four figures panel by panel, both tables and the 52 references.
**The Supporting Information is not in `raw/`**, and it carries every growth curve, glucose-consumption
trace, transcription-level panel and byproduct measurement the Results rely on
([[extracted/yin-2024-dcpf1-glutamicum/gaps.md|gaps]] item 1).

## Key Contributions

- **A CRISPRa system for *C. glutamicum*,** which the paper says did not exist: "The CRISPRa system was
  constructed in *C. glutamicum* and the precise activation of target genes was achieved for the first
  time" (§3.1, p. 5).
- **A bifunctional system in one protein.** "the simultaneous utilization of CRISPRi and CRISPRa for
  bidirectional gene regulation in *C. glutamicum* remains unreported" (§1, p. 1) — dCpf1-SoxS closes
  that gap, and does it with a single fusion rather than two orthogonal machines.
- **A mapped binding-site dependence:** six crRNA positions tested across 61–132 bp upstream, with −91
  best and −72 indistinguishable from the control, which the authors read as periodicity (§3.1, p. 5).
- **Ten-target regulation in one strain** (SYY-17: four genes repressed, six activated), and
  six-target regulation in another (SER-12), using Cpf1's native ability to process a crRNA array
  (§3.3–3.4, pp. 7–9).
- **27-fold and 10-fold product increases** without a knockout, and — for L-serine — explicitly without
  cost to growth or glucose uptake (§3.3, p. 8; §3.4, p. 9).

## Experimental System

- **Organisms and strains:** [[corynebacterium-glutamicum]] ATCC 13032 throughout — the wild type for
  SA, a reporter derivative ATCC 13032::*rfp*::*gfp* for the fluorescence work, and ATCC 13032 SER, a
  *sdaA* knockout, as the L-serine chassis (Table 2, p. 3). [[escherichia-coli]] DH5α is the cloning
  host only, and is also the source organism of [[soxs]] and of the feedback-resistant *aroG*
  (Tables 1–2; §3.1, p. 4).
- **Enzymes and proteins:** [[cas12a]] (Cpf1) in its catalytically dead form dCpf1 and five C-terminal
  fusions; [[dahp-synthase]] as plasmid-borne *aroG*^S180^; sfGFP and RFP as reporters. The repressed
  and activated endogenous genes are named in Quantitative Results.
- **Computational models:** none. This is a wholly experimental paper; AI appears once, in a
  discussion sentence saying deep learning "presents a novel avenue" for picking better activators and
  targets (§3.4, p. 8; ingest observation).
- **Substrates and products:** glucose as the carbon source; [[shikimic-acid]] and [[l-serine]] as
  products; pyruvate, alanine, aromatic amino acids and glycine as the byproducts measured.

## Conditions & Scale

| Experiment | `scale` | Conditions as stated |
|---|---|---|
| Fluorescence assays (Figs 1–2) | `microplate` | LBG medium, 12 h preculture, then fresh LBG with 1 mM IPTG, 30 °C and 200 rpm for 24 h; cells washed in phosphate buffer (pH 7.4) at 5000*g*, 4 °C, 10 min; GFP 490/530 nm and RFP 560/607 nm read in 96-well opaque plates on a Tecan Spark (§2.4, p. 3) |
| SA production (Fig. 3) | `flask` | Seed activation medium (25 g/L glucose, 30 g/L corn steep liquor, 0.5 g/L KH₂PO₄, 1.25 g/L urea, 0.5 g/L (NH₄)₂SO₄, 1 g/L MgSO₄·7H₂O, pH 7.0) at 30 °C for 18 h; then fermentation medium I (120 g/L glucose, 15 g/L corn steep liquor, 1 g/L yeast extract, 40 g/L (NH₄)₂SO₄, trace salts, 50 µg biotin, 200 µg thiamine, 20 g/L CaCO₃, pH 7.2) at initial OD₅₆₂ = 1.0; 500 mL baffled flasks, 30 °C, 200 rpm, 72 h, with 1 mM IPTG, 30 mg/L kanamycin and 5 mg/L chloramphenicol (§2.5, p. 3) |
| L-serine production (Fig. 4) | `flask` | Same seed medium and 18 h; then fermentation medium II (100 g/L glucose, 20 g/L corn steep liquor, 1 g/L yeast extract, 20 g/L (NH₄)₂SO₄, trace salts, 50 µg/L biotin, 200 µg/L thiamine, 20 g/L CaCO₃, pH 7.2) at initial OD₅₆₂ = 1.8; otherwise as above (§2.5, p. 3) |
| Transcript levels (RT-qPCR) | `in vitro` | RNA from logarithmic-phase cells; HiScript III cDNA synthesis; ChamQ SYBR on a Bio-Rad CFX Connect; 16S rRNA as internal reference (§2.3, p. 3) |
| Metabolite analysis | `in vitro` | Sampling every 12 h; biomass as OD₅₆₂ on a Shimadzu UV-1900, converted by `DCW = 0.6495 × OD₅₆₂ − 2.7925`; SA and organic acids by HPLC on an Aminex HPX-87H (300 × 7.8 mm, 9 µm) after centrifugation at 13,000*g*; L-serine by OPA/3-MPA pre-column derivatization (§2.6, p. 3; equation E1) |

Shaking speed and temperature are given for every culture step; **the one condition missing throughout
is the fermentation working volume** in the 500 mL flasks (ingest observation).

## Methods

**Building the activator fusions.** Five candidates were chosen — SigH and Lrp (transcription factors
of *C. glutamicum*), [[soxs]] (*E. coli*), and the RNA polymerase subunits Sigma and Omega of
*C. glutamicum* — and each was fused to the C-terminus of dCpf1 through a flexible GGGGS linker
(encoded GGTGGCGGTGGAAGC), giving pdCpf1-Sigma, -Omega, -Lrp, -SigH and -SoxS from the parent
pdCpf1-07 (§2.2, p. 3; §3.1, p. 4; Fig. 1a). dCpf1 itself is Cpf1 with D917A and E1006A in the RuvC
domain, which "loses the ability to cut DNA" while retaining crRNA-guided binding (§1, p. 1).

**The dual-reporter assay.** A strain carrying a chromosomal GFP cassette downstream of *lysA* and an
RFP cassette upstream of *idhA*, both under constitutive promoters, lets activation and repression be
read at once (§3.1, p. 5; §3.2, p. 5). Activation targets the template strand upstream of promoter
F11; repression targets the *rfp* coding region.

**Reading the system onto a pathway.** For SA, repression removes precursor drains and product
consumption (*pyk*, *ptsH*, *hdpA*, and *aroK*, which converts SA onward to S3P), while activation
raises glucose uptake and E4P supply (*iolP*, *tkt*) and the four pathway steps (*aroG*, *aroB*,
*aroD*, *aroE*); plasmid-borne feedback-resistant *aroG*^S180^ bypasses aromatic-amino-acid inhibition
(§3.3, p. 7; Fig. 3a). For L-serine, repression removes the drains (*glyA* to glycine, *pyk* to
pyruvate, *gnd* to the pentose phosphate pathway) in a chassis whose *sdaA* is already deleted, while
*serA*, *serB* and *serC* are activated with plasmid-borne *serA*^fbr^ (§3.4, p. 9; Fig. 4a).

**Which strain carries which genes** is not stated in the text. Table 2 gives ranges, and the mapping
has to be read off Table 1's plasmid list together with the gene matrices under Figures 3b, 3c, 4b and
4c. The mapping those two agree on is in Quantitative Results below
([[extracted/yin-2024-dcpf1-glutamicum/gaps.md|gaps]] item 7).

## Results

- **Activation works, modestly.** Against the control, dCpf1-SigH gave 1.36-fold and dCpf1-SoxS
  1.41-fold GFP; at the transcript level Lrp, SigH and SoxS gave 1.07-, 1.46- and 1.42-fold (§3.1,
  p. 4; §3.2, p. 7). dCpf1-Lrp raised transcript without raising fluorescence, "which suggests that the
  translation process may exert an influence" (§3.1, p. 5).
- **Repression is stronger than activation**, and the two trade off. dCpf1-Sigma, -Omega and -SoxS
  brought *rfp* to 0.21, 0.08 and 0.24 of natural expression; Sigma and Omega "exhibited a robust
  inhibitory impact and a comparatively modest activation capacity", Lrp and SigH the reverse (§3.2,
  p. 7). SoxS is the one fusion strong in both directions, which is the basis for everything that
  follows (§3.2, p. 6; ingest observation).
- **Binding site matters and is not monotonic.** −91 was best; −72 was "comparable to that of the
  control group"; the authors suggest "the binding site efficiency of CRISPRa exhibits periodic
  fluctuations" (§3.1, p. 5; Fig. 1d).
- **SA.** Single repressions gave 3.33- to 4.75-fold, with *aroK* at 4.75 the highest of the four (comparison of the four reported fold changes; ingest observation); all four
  together (SYY-11) gave "nearly 9 times", with aromatic amino acids, alanine and pyruvate down 64.3,
  84.6 and 50.6%. Activation alone peaked at 12.33-fold (SYY-14, *aroG*), with glucose consumption down
  18.3%. Repression and activation together (SYY-17) gave **27-fold** (§3.3, pp. 7–8).
- **L-serine.** *gnd* repression alone did nothing — attributed to its position "upstream of the
  precursor supply pathway" — while all three together (SER-07) gave 6.73-fold "without significantly
  affect[ing] the growth and glucose consumption of the strain". Adding the three activations (SER-12)
  gave **ten-fold**, with pyruvate and glycine down 29.64 and 21.65% (§3.4, p. 9).

## Quantitative Results

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| SA increase over the original strain, ten targets regulated | 27 | -fold | *C. glutamicum* ATCC 13032 SYY-17 (repressed *aroK*, *pyk*, *ptsH*, *hdpA*; activated *iolP*, *tkt*, *aroG*, *aroB*, *aroD*, *aroE*; plasmid *aroG*^S180^) | flask | 500 mL baffled flask, fermentation medium I, 120 g/L glucose, 30 °C, 200 rpm, 72 h, 1 mM IPTG | Abstract, p. 1; §3.3, p. 8 |
| L-serine increase over the control strain, six targets regulated | 10 | -fold | *C. glutamicum* ATCC 13032 SER-12, a Δ*sdaA* chassis (repressed *glyA*, *pyk*, *gnd*; activated *serA*, *serB*, *serC*; plasmid *serA*^fbr^) | flask | 500 mL baffled flask, fermentation medium II, 100 g/L glucose, 30 °C, 200 rpm, 72 h, 1 mM IPTG | Abstract, p. 1; §3.4, p. 9 |
| SA increase, all four genes repressed | nearly 9 | -fold | *C. glutamicum* SYY-11 (*pyk*, *aroK*, *ptsH*, *hdpA* repressed) | flask | as for SA above | §3.3, p. 7 |
| SA increase, *aroG* activated | 12.33 | -fold | *C. glutamicum* SYY-14 | flask | as for SA above; the strain also carries plasmid *aroG*^S180^ | §3.3, p. 8 |
| SA increase, single repression of *pyk* | 3.33 | -fold | *C. glutamicum* SYY-01 | flask | as for SA above; strain-to-gene mapping from Table 1 and Fig. 3b, not from the sentence that gives the number | §3.3, p. 7; Table 1, p. 1; Fig. 3b, p. 6 |
| SA increase, single repression of *aroK* | 4.75 | -fold | *C. glutamicum* SYY-02 | flask | as above; the best single target, consistent with the paper's own conclusion | §3.3, p. 7 |
| SA increase, single repression of *ptsH* | 2.28 | -fold | *C. glutamicum* SYY-03 | flask | as above | §3.3, p. 7 |
| SA increase, single repression of *hdpA* | 2.53 | -fold | *C. glutamicum* SYY-04 | flask | as above | §3.3, p. 7 |
| L-serine increase, three genes repressed | 6.73 | -fold | *C. glutamicum* SER-07 (*glyA*, *pyk*, *gnd*) | flask | as for L-serine above; growth and glucose consumption reported unaffected | §3.4, p. 9 |
| Residual glucose at the end of fermentation, best single-repression SA strain | 3.6 | g/L | *C. glutamicum* SYY-02 | flask | fermentation medium I, 120 g/L glucose at the start, 72 h | §3.3, p. 7 |
| Reduction in glucose consumption, *aroG*-activated strain | 18.3 | % | *C. glutamicum* SYY-14 | flask | relative to the other activation strains | §3.3, p. 8 |
| Byproduct reduction in SYY-11: aromatic amino acids; alanine; pyruvate | 64.3; 84.6; 50.6 | % | *C. glutamicum* SYY-11 | flask | supporting panels are Figure S2a,b, not in `raw/` | §3.3, p. 7 |
| Byproduct reduction in SER-12: pyruvate; glycine | 29.64; 21.65 | % | *C. glutamicum* SER-12 | flask | supporting panel is Figure S5c, not in `raw/` | §3.4, p. 9 |
| GFP activation by dCpf1-SigH; by dCpf1-SoxS | 1.36; 1.41 | -fold | *C. glutamicum* ATCC 13032::*rfp*::*gfp* with pcrRNA-*gfp* (G3) | microplate | LBG + 1 mM IPTG, 30 °C, 200 rpm, 24 h; GFP 490/530 nm per OD₅₆₂ | §3.1, p. 4 |
| *gfp* transcript increase by dCpf1-Lrp; -SigH; -SoxS | 1.07; 1.46; 1.42 | -fold | as above | in vitro | RT-qPCR, 16S rRNA reference | §3.2, p. 7 |
| *rfp* transcript remaining under dCpf1-Sigma; -Omega; -SoxS | 0.21; 0.08; 0.24 | × natural expression | as above, with pcrRNA-*rfp* | in vitro | RT-qPCR, 16S rRNA reference | §3.2, p. 7 |
| Best crRNA binding position for activation | −91 | bp upstream of the TSS | *C. glutamicum* ATCC 13032::*rfp*::*gfp* | microplate | six positions tested from −66 to −132 | §3.1, p. 5; Fig. 1d, p. 4 |
| Initial OD₅₆₂, SA fermentation; L-serine fermentation | 1.0; 1.8 | OD₅₆₂ | *C. glutamicum* | flask | fermentation medium I and II respectively | §2.5, p. 3 |

**No absolute titer is printed for either product.** Concentrations appear only as the unlabelled y
axes of Figures 3b/3c/3e (Shikimic Acid, mM) and 4b/4c/4e (L-Serine, mM), so this
table carries fold changes and nothing in mM or g/L
([[extracted/yin-2024-dcpf1-glutamicum/gaps.md|gaps]] item 2). That matters for comparison: other
sources in this wiki report shikimate and aromatic-acid work in g/L, and those numbers cannot be put
beside these (§7.7).

## Figures & Tables

- **Table 1** (p. 2): all 24 plasmid rows — the dCpf1 fusions and every crRNA construct, which is where
  each strain's gene set is actually defined. Read via: `layout-tool`, `visual`.
  → [[extracted/yin-2024-dcpf1-glutamicum/tables/table-1.md|table]]
- **Table 2** (p. 3): the eight strain rows, given as ranges. Read via: `layout-tool`, `visual`.
  → [[extracted/yin-2024-dcpf1-glutamicum/tables/table-2.md|table]]
- **Fig. 1** (p. 4): the fusion cloning scheme, the activation mechanism, the five fusions compared,
  and the six crRNA positions. Read via: `visual`.
  → [[extracted/yin-2024-dcpf1-glutamicum/figures/fig-1.md|description]]
- **Fig. 2** (p. 5): repression by each fusion, simultaneous GFP activation and RFP repression, and the
  transcript levels behind them. Read via: `visual`.
  → [[extracted/yin-2024-dcpf1-glutamicum/figures/fig-2.md|description]]
- **Fig. 3** (p. 6): the engineered SA pathway, the eleven repression strains, the five activation
  strains, the three strain designs and the fermentation time course. Read via: `visual`.
  → [[extracted/yin-2024-dcpf1-glutamicum/figures/fig-3.md|description]]
- **Fig. 4** (p. 8): the same five panels for L-serine. Read via: `visual`.
  → [[extracted/yin-2024-dcpf1-glutamicum/figures/fig-4.md|description]]
- **Formula E1** (p. 3): dry cell weight from OD₅₆₂. The article prints no display equation.
  → [[extracted/yin-2024-dcpf1-glutamicum/equations.md|equations]]

![[extracted/yin-2024-dcpf1-glutamicum/figures/fig-3.png]]

## Limitations & Open Questions

**Stated by the paper:** activation efficiency is the weak half of the system — "due to the selection
of transcriptional activators and the limited adaptability of targeted binding sites, the enhancement
of transcriptional activation can be further optimized", and "further investigation is warranted to
screen more efficient dCpf1 fusion transcription factors" (§3.1, p. 5). For SA specifically, "the yield
of SA needs to be improved", and two routes are proposed: better binding sites, and combining the
system with conventional knockout of non-essential genes (§3.3, p. 8). For L-serine the authors suggest
AI — "through the establishment of large databases and the prediction of deep learning, it is possible
to identify more efficient activators and target genes" (§3.4, p. 9).

**Found during ingest.** Each is also in [[extracted/yin-2024-dcpf1-glutamicum/gaps.md|gaps]], numbered
there:

- **No absolute titer is reported for either product.** Every headline result is a fold change, and
  every concentration axis is unlabelled, so the wiki cannot state what 27-fold or 10-fold amounts to
  in g/L — or whether either is industrially meaningful (gaps item 2).
- **The sentence that reports the four single-repression fold changes lists its genes in a different
  order from its strains.** "the genes *aroK*, *pyk*, *ptsH*, and *hdpA* were individually inhibited …
  SYY-01, SYY-02, SYY-03, and SYY-04 … 3.33-, 4.75-, 2.28- and 2.53-fold" (§3.3, p. 7). Read as
  parallel lists it gives *aroK* 3.33-fold, which contradicts the paper's own next sentence that
  "*aroK* is the most critical gene". Table 1 (pcrRNA-03 to 06 "containing the *pyk*, *aroK*, *ptsH*,
  and *hdpA* crRNA") and the gene matrix under Figure 3b both give the strain order *pyk*, *aroK*,
  *ptsH*, *hdpA*, which makes *aroK* the 4.75-fold result and resolves the conflict. **This wiki uses
  the Table 1 / Figure 3b mapping** (ingest inference, from the two independent agreeing sources
  against one ambiguous sentence).
- **The activation strains also carry a heterologous gene, which the fold changes do not separate.**
  SYY-12 to SYY-17 are built on pcrRNA-02-*aroG*^fbr^, so they express plasmid-borne *aroG*^S180^ as
  well as activating endogenous genes (Table 1, p. 1). The 12.33-fold for SYY-14 and the 27-fold for
  SYY-17 are therefore the combined effect of CRISPRa and heterologous expression, and the paper does
  not report either alone (ingest observation).
- **The supporting evidence for growth, substrate use, transcript levels and byproducts is all in the
  Supporting Information, which is not in `raw/`** (gaps item 1). The claim that gets least support
  here is the L-serine one — that 6.73-fold came "without significantly affect[ing] the growth and
  glucose consumption", which rests entirely on Figure S4a,b.
- **No statistical test is named for any production result.** Figures 1 and 2 mark `**` as p < 0.01
  without naming a test; Figures 3 and 4, which carry every fold change the paper claims, have no
  significance marks at all (gaps item 8).
- **Table 1 lists five crRNA target distances for six plasmids** — "132, 99, 91, 81, and 72 bp" for
  `pcrRNA-G1 to G6`. Figure 1d supplies the missing sixth, −66, on its x axis
  ([[extracted/yin-2024-dcpf1-glutamicum/gaps.md|gaps]] item 3).
- **The Figure 1 caption and Figure 1d disagree about the shortest distance:** the caption says
  "61−132 bp upstream TSS", the axis reads −66 (gaps item 4).
- **Table 1's `pcrRNA-31` row names "*pick*"** where the body, Table 2's companion rows and Figures 4b
  and 4d all write *pyk* (gaps item 5).
- **Three figure labels are misspelled or inconsistently cased:** "Oemga" for Omega on the Figure 1c
  axis, "sigH" on the Figure 2d axis against "SigH" elsewhere, and "*arok*" in the Figure 3b matrix
  against *aroK* everywhere else (gaps item 6). All transcribed as printed.
- **Table 2 gives strain ranges, not genotypes** (item 7), which is why the mapping above had to be
  reconstructed.
- ***ptsH* appears on both sides of the same section.** §3.3 first says the system was used "to
  activate the expression of genes ptsH, iolP, and tkt" (p. 7), then twice lists *ptsH* among the
  repressed genes on the same page. Table 1 and the Figure 3b matrix both put it with the repressed
  genes, so the wiki follows them (ingest inference) (gaps item 9).

## Entities

- [[cas12a]]: enzyme, the protein engineered here (dCpf1 and its five activator fusions)
- [[crispr-transcriptional-regulation]]: engineering-method, the system this paper builds
- [[soxs]]: gene-protein, the one activator that both represses and activates
- [[corynebacterium-glutamicum]]: organism-strain, the host for everything
- [[escherichia-coli]]: organism-strain, cloning host and source of *soxS* and *aroG*^S180^
- [[shikimic-acid]]: compound-metabolite, product, 27-fold
- [[l-serine]]: compound-metabolite, product, 10-fold
- [[shikimate-pathway]]: pathway, the route engineered for SA
- [[dahp-synthase]]: enzyme, supplied feedback-resistant on the plasmid
- [[pentose-phosphate-pathway]]: pathway, the branch *gnd* repression closes and *tkt* activation feeds
- [[crispr-cas9]]: engineering-method, the system this one is contrasted with
- [[metabolic-engineering]]: concept, the practice the paper argues it changes

Mentioned without a page: SigH, Lrp, Sigma, Omega (the four other activators), sfGFP, RFP, *sdaA*,
*lysA*, *idhA*, *aroK*, *pyk*, *ptsH*, *hdpA*, *iolP*, *tkt*, *aroB*, *aroD*, *aroE*, *glyA*, *gnd*,
*serA*, *serB*, *serC*, the GGGGS linker, Golden Gate Assembly, In-Fusion, IPTG, corn steep liquor,
CaCO₃, Tecan Spark, Shimadzu UV-1900, Aminex HPX-87H, OPA derivatization, VPR, SunTag, SAM,
*Streptococcus pyogenes*, [[bacillus-subtilis]] (CRISPRa precedent), *N*-acetylglucosamine, acetoin,
isobutanol, 4-hydroxyisoleucine, γ-aminobutyrate.

## Relation to Other Sources

- **It supplies the mechanism behind a number the wiki already carries.** [[li-2024-phenolic-acids]]
  records that feedback-resistant **AroG^S180F^** on plasmid pCRB237 "resulted in an 85% increase in
  shikimate production" in *C. glutamicum* (§3.3, p. 5), and that figure sits on [[dahp-synthase]] and
  [[corynebacterium-glutamicum]]. This source puts the same enzyme, from the same organism, in the same
  host for the same purpose — and writes the allele ***aroG*^S180^**, without the F. The two cannot both
  be the full designation; see [[contradictions#arog-feedback-resistant-allele-designation]].
- **It is the wiki's first source that regulates a pathway without changing the genome.** Everything on
  [[metabolic-engineering]] and [[corynebacterium-glutamicum]] until now is knockout, integration or
  plasmid overexpression. This one leaves the chromosome alone except for the pre-existing Δ*sdaA*
  chassis, and argues that this is the point: knockouts "invariably result[] in the imbalance of
  intracellular metabolic flux" (§3.3, p. 7).
- **It extends [[crispr-cas9]] beyond cutting.** The existing page treats CRISPR as a genome-editing
  tool; this source uses a *dead* nuclease as a programmable transcription factor, and explains why
  Cpf1 suits that better than Cas9: it processes its own crRNA arrays, and its direct repeat is ~20 nt
  against Cas9's ~60 nt handle, "which makes synthesis and assembly of the Cpf1 crRNA array cheaper and
  easier" (§1, p. 1).
- **It is the second source on [[shikimate-pathway]]**, and the first to act on it in
  *C. glutamicum* by transcriptional control rather than by deletion and overexpression.
- **No other contradiction with an ingested source was found.** The rest of the disagreements this
  ingest recorded are within this source and are listed above.
- **Register entries involving this source:**
  [[contradictions#arog-feedback-resistant-allele-designation]]
