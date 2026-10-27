---
title: "Corynebacterium glutamicum"
type: entity
category: organism-strain
aliases: ["C. glutamicum"]
sources: [guo-2026-milk-proteins, lu-2026-microbial-proteins, li-2024-phenolic-acids, yin-2024-dcpf1-glutamicum]
engineering_approach: [Heterologous expression, Rational metabolic engineering, CRISPR/genome editing]
created: 2026-10-22
updated: 2026-10-27
---

# Corynebacterium glutamicum

**Definition:** A food-grade, endotoxin-free bacterium long used industrially for amino-acid
production that the reviews list among the emerging [[precision-fermentation]] platforms, being
increasingly developed as a secretory host for recombinant proteins
([[guo-2026-milk-proteins]] §3.1.1, p. 8) and, for hemoproteins, already "a GRAS bacterium [that]
achieved promising Hb titers with simplified PTMs" ([[lu-2026-microbial-proteins]] §2.1.3, p. 8).

## Profile

| Field | Value |
|---|---|
| Species | *Corynebacterium glutamicum*. [[guo-2026-milk-proteins]] gives no strain (§3.1.1, p. 8); [[lu-2026-microbial-proteins]] names the engineered HEME3-ΔhrtBA strain (§3.3.2, p. 15); [[li-2024-phenolic-acids]] names P25 and PCA3 (§3.1, p. 2; §4.2, p. 6) |
| Food role | established industrial amino-acid producer, now a secretory host for recombinant proteins ([[guo-2026-milk-proteins]] §3.1.1, p. 8) and a GRAS bacterial chassis for coloring proteins, where it gives the highest bacterial globin titers in [[lu-2026-microbial-proteins]] with "simplified PTMs" (§2.1.3, p. 4). In [[li-2024-phenolic-acids]] it is a cell factory for aromatic metabolites and holds that review's two highest titres (§4.1, p. 6; §4.2, p. 6). [[yin-2024-dcpf1-glutamicum]] uses it as a chassis for two amino-acid-adjacent fine chemicals rather than for a protein: [[shikimic-acid]] and [[l-serine]], the latter said to find "extensive application in the domains of medicine, cosmetics, and food" (§3.4, p. 8) |
| Parent strain | not stated in any source; HEME3-ΔhrtBA's parent is not named ([[lu-2026-microbial-proteins]] §3.3.2, p. 15), nor are those of P25 and PCA3 ([[li-2024-phenolic-acids]] §3.1, p. 2; §4.2, p. 6). [[yin-2024-dcpf1-glutamicum]] names three: wild-type ATCC 13032, the reporter derivative ATCC 13032::*rfp*::*gfp*, and ATCC 13032 SER, a Δ*sdaA* knockout used as the L-serine chassis (Table 2, p. 3) |
| Genetic modifications | [[guo-2026-milk-proteins]] names only fully synthetic [[signal-peptide]] libraries for secretion (§3.1.1, p. 8). [[lu-2026-microbial-proteins]] describes [[crispr-cas9]]-enabled "iterative multimodule optimization of heme biosynthesis, including precursor supply enhancement, metabolic flux redirection, and implementation of the coproporphyrin-dependent pathway", in the ΔhrtBA background (§3.3.2, p. 15). See [[heme-biosynthesis-pathway]]. [[li-2024-phenolic-acids]] describes central-metabolism edits instead: ΔptsI ΔiolR with the myo-inositol transporters freed from the IolR repressor (strain P25), and, for the aromatic products, deletions of ldhA, pcaGH, poxF, qsuABCD and pobA with tkt, tal, aroG^fbr, ubiC and the shikimate genes integrated into the genome (§3.1, p. 1; Table 2, p. 3). [[yin-2024-dcpf1-glutamicum]] is the one source here that makes **no chromosomal change at all** beyond the pre-existing Δ*sdaA* and reporter insertions: everything is plasmid-borne dCpf1-SoxS plus crRNA arrays, repressing *aroK*, *pyk*, *ptsH*, *hdpA* and activating *iolP*, *tkt*, *aroG*, *aroB*, *aroD*, *aroE* for shikimate, and repressing *glyA*, *pyk*, *gnd* and activating *serA*, *serB*, *serC* for L-serine, with feedback-resistant *aroG*^S180^ and *serA*^fbr^ supplied on the same plasmids (Table 1, p. 2; §3.3–§3.4, pp. 7–9) |
| Products | amino acids (industrially) and secreted recombinant [[beta-lactoglobulin]], level not given ([[guo-2026-milk-proteins]] §3.1.1, p. 8); clover [[hemoglobin]] 1120 mg/L, porcine [[myoglobin]] 1140 mg/L, bovine myoglobin 560 mg/L and [[soy-leghemoglobin]] 1100 mg/L ([[lu-2026-microbial-proteins]] Table 1, p. 5; §3.3.2, p. 15); and the metabolites [[protocatechuic-acid]] 82.7 g/L, [[4-hydroxybenzoic-acid]] 36.6 and 19 g/L, [[3-hydroxybenzoic-acid]] and shikimate ([[li-2024-phenolic-acids]] §4.1, p. 6; §4.2, p. 6; §4.6, p. 7; Table 2, p. 3). Titres in Quantitative Data. [[yin-2024-dcpf1-glutamicum]] adds [[shikimic-acid]] and [[l-serine]], both reported only as fold changes |
| Approach combination | the sources describe different programmes in the same host. Milk proteins: express the foreign gene, then fix secretion by screening synthetic signal-peptide libraries ([[guo-2026-milk-proteins]] §3.1.1, p. 8). Globins: rebuild the cofactor supply first — precursor, flux, an alternative heme route and deletion of hrtBA — then express the globin, for a 90.75-fold heme increase ([[lu-2026-microbial-proteins]] §3.3.2, p. 15). Metabolites: free the precursor by replacing phosphotransferase uptake, relieve [[feedback-inhibition]], integrate the whole branch into the genome, then run the conversion in growth-arrested cells ([[li-2024-phenolic-acids]] §3.1, p. 2; §4.1–4.2, pp. 5–6). [[yin-2024-dcpf1-glutamicum]] runs a different order again: build the regulator first — five activator fusions screened on a dual-fluorescence reporter until one works in both directions — then point it at a pathway, repressing the drains and the product-consuming step while activating the synthetic steps, all transcriptionally and all at once (§3.1–§3.4, pp. 4–9) |
| Source wording | "a food-grade, endotoxin-free organism long used industrially for amino-acid production, is increasingly developed as a secretory host for recombinant proteins" ([[guo-2026-milk-proteins]] §3.1.1, p. 8); "*C. glutamicum*, a GRAS bacterium, achieved promising Hb titers with simplified PTMs" ([[lu-2026-microbial-proteins]] §2.1.3, p. 8); "Another promising platform is *C. glutamicum*, in which glucose transport was controlled by PTS and myo-inositol transporters" ([[li-2024-phenolic-acids]] §3.1, p. 2); "a microorganism classified as generally recognized as safe for use in the industrial production of food raw materials and additives, has encountered challenges in achieving widespread adoption and popularization as microbial cell factories. These obstacles arise from the intricate nature of manipulating metabolic flux through conventional methods, such as gene knockout and enzyme overexpression" ([[yin-2024-dcpf1-glutamicum]] Abstract, p. 1) |
| Classification rationale | `Heterologous expression` covers both sources. `Rational metabolic engineering` and `CRISPR/genome editing` are added for [[lu-2026-microbial-proteins]], which describes multimodule heme-pathway redesign and CRISPR/Cas9 engineering in this host (§3.3.2, p. 15) (ingest inference). `Adaptive laboratory evolution` is **not** claimed: [[li-2024-phenolic-acids]] names ALE only for *E. coli* after phosphotransferase-system deletion, while the *C. glutamicum* strain in the same paragraph (P25) was built by deleting *ptsI* and *iolR* with no evolution step (§3.1, p. 2; ingest observation). [[yin-2024-dcpf1-glutamicum]] supports `CRISPR/genome editing` in an unusual sense and extends what the value covers on this page: the CRISPR machinery is present and programmed, but it is catalytically dead and edits nothing — it regulates transcription (ingest inference). `Heterologous expression` also applies, for the *E. coli*-derived [[soxs]] and *aroG*^S180^ |
| Sources reviewed | [[guo-2026-milk-proteins]], [[lu-2026-microbial-proteins]], [[li-2024-phenolic-acids]], [[yin-2024-dcpf1-glutamicum]] |

## Key Details

### As an emerging precision-fermentation platform ([[guo-2026-milk-proteins]] §3.1.1, p. 8)

- The review places *C. glutamicum* in a group of emerging platforms that "address specific
  limitations of the conventional hosts while improving productivity, sustainability, or process
  economics" (§3.1.1, p. 8).
- Its named advantages are that it is food-grade and endotoxin-free, and that it has a long
  industrial record in amino-acid production (§3.1.1, p. 8).
- It has already secreted recombinant [[beta-lactoglobulin]]; no expression level is given for that
  result, and the host does not appear in Table 1 (§3.1.1, p. 8) (ingest observation).
- Two constraints are named as limiting: low target [[titer]] and high native protein secretion
  (§3.1.1, p. 8).
- Fully synthetic [[signal-peptide]] libraries are described as beginning to relieve those
  constraints (§3.1.1, p. 8).
- The review's closing judgment on this group of platforms is that they "remain less mature than the
  hosts discussed above", while their food-grade status, design flexibility, native modification
  capacity and lower carbon and land footprint make them important directions for next-generation
  milk protein precision fermentation (§3.1.1, p. 8).

### As a hemoprotein chassis ([[lu-2026-microbial-proteins]] §2.1.1, p. 4; §2.1.3, p. 8; §3.3.2, p. 15)

- This source treats the host as proven for one protein class rather than emerging: it supplies four
  globin titers, three of which are above 1 g/L, and its summary of the coloring-protein class gives
  the organism a settled role — "*C. glutamicum*, a GRAS bacterium, achieved promising Hb titers with
  simplified PTMs" (§2.1.3, p. 8).
- The engineering is cofactor-side and extensive: "Through iterative multimodule optimization of heme
  biosynthesis, including precursor supply enhancement, metabolic flux redirection, and
  implementation of the coproporphyrin-dependent pathway, a 90.75-fold heme titer increase was
  achieved. The engineered HEME3-ΔhrtBA strain produced functional S-Hb (1100 mg/L), clover Hb
  (1120 mg/L), and porcine Mb (1140 mg/L) in shake flasks, with biochemical properties matching
  native proteins" (§3.3.2, p. 15).
- "Simplified PTMs" is given as an advantage here, not a limitation: the globins need heme, not
  glycosylation, so a bacterium loses nothing by lacking eukaryotic modification machinery (ingest
  inference from §2.1.3, p. 8 and §3.2, pp. 13–15).

> [!tension] How capable a host is it?
> [[guo-2026-milk-proteins]] names low target titer and high native protein secretion as the
> constraints that keep this organism "less mature" than the established hosts, with no expression
> level reported for its one milk-protein result (§3.1.1, p. 8).
> [[lu-2026-microbial-proteins]] reports 1100–1140 mg/L for three globins in shake flasks after
> heme-pathway engineering (§3.3.2, p. 15). The protein classes differ — secreted milk proteins
> against intracellular hemoproteins — so the two are not incompatible, but they give opposite
> impressions of the host's current standing.
> See [[contradictions#c-glutamicum-maturity-milk-versus-globins]].

### As an aromatic-metabolite cell factory ([[li-2024-phenolic-acids]])

- **The review's two highest titres are both in this host**, and both in growth-arrested cells:
  82.7 g/L [[protocatechuic-acid]] at 32.8 % (mol/mol) from strain PCA3, "representing the highest PCA
  production level to date", and 36.6 g/L [[4-hydroxybenzoic-acid]] at 41 % (mol/mol) (§4.2, p. 6;
  §4.1, p. 6). The 4-HBA case is explicit about why this host: the product is toxic, so "selection of a
  platform that is more tolerant to 4-HBA" was part of the solution.
- **Precursor engineering.** Glucose enters through the phosphotransferase system and the myo-inositol
  transporters IolT1/IolT2, whose genes the repressor IolR silences; deleting ptsI and iolR gave strain
  P25, with "a similar glucose uptake rate, a 38% increase of PCA production titer, and a 19.1% increase
  of glucose yield" (§3.1, p. 2). Extra copies of tkt and tal raised shikimate through the
  [[pentose-phosphate-pathway]] (§3.2, p. 4).
- **Feedback relief.** Heterologous expression of the feedback-resistant [[dahp-synthase]] variant
  AroG^S180F "resulted in an 85% increase in shikimate production" (§3.3, p. 5).
- This extends the standing in the tension above: a third source gives the organism the leading result
  in its field, for a product class neither of the other two considered (ingest observation).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Titer of clover hemoglobin | 1120 | mg/L | [[corynebacterium-glutamicum]] HEME3-ΔhrtBA | flask | shake flasks; coproporphyrin-dependent heme pathway | [[lu-2026-microbial-proteins]] §3.3.2, p. 15; Table 1, p. 5 |
| Titer of porcine myoglobin | 1140 | mg/L | [[corynebacterium-glutamicum]] HEME3-ΔhrtBA | flask | shake flasks; optimized heme biosynthesis | [[lu-2026-microbial-proteins]] §3.3.2, p. 15; Table 1, p. 5 |
| Titer of soy leghemoglobin | 1100 | mg/L | [[corynebacterium-glutamicum]] HEME3-ΔhrtBA | flask | shake flasks | [[lu-2026-microbial-proteins]] §3.3.2, p. 15 |
| Titer of bovine myoglobin | 560 | mg/L | [[corynebacterium-glutamicum]] | not stated | optimized heme biosynthesis pathways | [[lu-2026-microbial-proteins]] §2.1.2, p. 4; Table 1, p. 5 |
| Heme titer increase from multimodule optimization | 90.75 | -fold | [[corynebacterium-glutamicum]] | flask | precursor supply, flux redirection, coproporphyrin-dependent pathway; baseline strain not described | [[lu-2026-microbial-proteins]] §3.3.2, p. 15 |
| Titer of protocatechuic acid, strain PCA3 | 82.7 | g/L | [[corynebacterium-glutamicum]] PCA3 | not stated | growth-arrested cells, glucose; both routes; yield 32.8 % (mol/mol) | [[li-2024-phenolic-acids]] §4.2, p. 6 |
| Titer of 4-hydroxybenzoic acid | 36.6 | g/L | [[corynebacterium-glutamicum]] | not stated | growth-arrested production, glucose; yield 41 % (mol/mol) | [[li-2024-phenolic-acids]] §4.1, p. 6 |
| Titer of 4-hydroxybenzoic acid | 19 | g/L | [[corynebacterium-glutamicum]] | not stated | fed-batch, glucose; yield 9.7 % (mol/mol) | [[li-2024-phenolic-acids]] Table 2, p. 3 |
| PCA titer increase, strain P25 (ΔptsI ΔiolR) | 38 | % | [[corynebacterium-glutamicum]] P25 | not stated | vs. control; glucose yield +19.1 % | [[li-2024-phenolic-acids]] §3.1, p. 2 |
| Shikimate increase with AroG^S180F | 85 | % | [[corynebacterium-glutamicum]] | not stated | heterologous expression on plasmid pCRB237 | [[li-2024-phenolic-acids]] §3.3, p. 5 |
| Shikimic acid increase, ten targets transcriptionally regulated | 27 | -fold | *C. glutamicum* ATCC 13032 SYY-17 | flask | 500 mL baffled flask, fermentation medium I, 120 g/L glucose, 30 °C, 200 rpm, 72 h, 1 mM IPTG; initial OD₅₆₂ 1.0; no titer printed | [[yin-2024-dcpf1-glutamicum]] §3.3, p. 8 |
| L-serine increase, six targets transcriptionally regulated | 10 | -fold | *C. glutamicum* ATCC 13032 SER-12 (Δ*sdaA* chassis) | flask | 500 mL baffled flask, fermentation medium II, 100 g/L glucose, 30 °C, 200 rpm, 72 h, 1 mM IPTG; initial OD₅₆₂ 1.8; no titer printed | [[yin-2024-dcpf1-glutamicum]] §3.4, p. 9 |
| Shikimic acid increase, four genes repressed | nearly 9 | -fold | *C. glutamicum* SYY-11 | flask | as for SYY-17 above | [[yin-2024-dcpf1-glutamicum]] §3.3, p. 7 |
| L-serine increase, three genes repressed | 6.73 | -fold | *C. glutamicum* SER-07 | flask | as for SER-12 above; growth and glucose consumption reported unaffected, on evidence not in `raw/` | [[yin-2024-dcpf1-glutamicum]] §3.4, p. 9 |
| Residual glucose at 72 h, best single-repression shikimate strain | 3.6 | g/L | *C. glutamicum* SYY-02 | flask | fermentation medium I, 120 g/L glucose at the start | [[yin-2024-dcpf1-glutamicum]] §3.3, p. 7 |

### In [[yin-2024-dcpf1-glutamicum]] (§1–§3.4, pp. 2–9)

The one source on this page that changes what the organism does **without changing its genome** (the
other three all report knockouts, integrations or both; ingest observation).

- **Why the host matters to the argument.** The paper opens on the same two properties the other
  sources give — "generally recognized as safe by the United States Food and Drug Administration
  (FDA)", used industrially for "L-glutamate, L-isoleucine, and L-threonine" — and adds a third:
  "(i) free of endotoxins for the biosynthesis of products and (ii) a complete understanding of its
  genomic repertoire and metabolic pathways" (§1, p. 1). See [[gras]].
- **The complaint is about the tools, not the chassis.** Flux rewiring here has meant knockout on one
  side and plasmid or promoter overexpression on the other, and "the conventional gene knockout
  strategy invariably results in the imbalance of intracellular metabolic flux, thereby detrimentally
  impacting the growth of strains and the conversion of fermentation substrates" (§3.3, p. 7).
- **What was built instead:** [[crispr-transcriptional-regulation]] on a dCpf1-SoxS fusion
  ([[cas12a]], [[soxs]]), repressing and activating in the same cell according to where each crRNA
  binds. The paper states that CRISPRa in this organism did not exist before: "The CRISPRa system was
  constructed in *C. glutamicum* and the precise activation of target genes was achieved for the first
  time" (§3.1, p. 6).
- **Scale of regulation:** ten genes in one strain for [[shikimic-acid]] and six for [[l-serine]],
  carried on single crRNA arrays, which is possible because Cpf1 processes its own arrays (§3.3, p. 8;
  §3.4, p. 9).
- **The chassis strains are three:** wild-type ATCC 13032 for shikimate; ATCC 13032::*rfp*::*gfp*, a
  reporter strain with GFP downstream of *lysA* and RFP upstream of *idhA* under constitutive
  promoters, for every fluorescence measurement; and ATCC 13032 SER, a Δ*sdaA* knockout, for L-serine
  (Table 2, p. 3; §3.1, p. 4).
- **A striking negative result about where control sits in this organism:** repressing *gnd* alone did
  nothing for L-serine, "which could be attributed to the positioning of the *gnd* gene upstream of the
  precursor supply pathway" (§3.4, p. 8), while repressing *aroK* — the step that consumes the product
  — gave 4.75-fold against 2.28–3.33 for the three precursor-side genes, the highest of the four single
  repressions (§3.3, p. 7; comparison of the four reported fold changes; ingest observation).
- **Blocking an exit did not, however, beat feeding an entrance.** The best single activation, *aroG*
  at 12.33-fold, is larger than any single repression, and for L-serine the source reports no
  single-gene activation figure at all (comparison of the single-gene results on pp. 7–8; ingest
  observation).
- **What this source does not give is a titer.** Both headline results are fold changes against
  unlabelled mM axes, so none of the numbers here can be put beside the g/L titres this page already
  carries from [[li-2024-phenolic-acids]] and [[lu-2026-microbial-proteins]] (§7.7; ingest
  observation; [[extracted/yin-2024-dcpf1-glutamicum/gaps.md|gaps]] item 2).

## Variants

| Variant | Mutations or genotype | Parent | Approach | Measured change | Conditions & scale | Source |
|---|---|---|---|---|---|---|
| HEME3-ΔhrtBA | multimodule heme-pathway engineering with hrtBA deleted | not stated | Rational metabolic engineering, CRISPR/genome editing | 90.75-fold heme increase; S-Hb 1100, clover Hb 1120, porcine Mb 1140 mg/L | shake flasks | [[lu-2026-microbial-proteins]] §3.3.2, p. 15 |
| P25 | ΔptsI ΔiolR | not stated | Rational metabolic engineering | PCA titer +38 %; glucose yield +19.1 %; uptake rate unchanged | not stated | [[li-2024-phenolic-acids]] §3.1, p. 2 |
| PCA3 | both the DHS and 4-HBA routes to PCA; ΔldhA ΔpcaGH ΔpoxF; tkt, tal, aroG^fbr, ubiC, pobA and shikimate genes integrated | not stated | Rational metabolic engineering | 82.7 g/L protocatechuic acid at 32.8 % (mol/mol) | growth-arrested cells | [[li-2024-phenolic-acids]] §4.2, p. 6; Table 2, p. 3 |

## Agreements & Contradictions

Register entries that involve this page:

- [[contradictions#c-glutamicum-maturity-milk-versus-globins]]: tension; status open
- [[contradictions#arog-feedback-resistant-allele-designation]]: contradiction (minor); status open

## Relationships

- **is-a** prokaryotic secretory production host for [[precision-fermentation]]
- **produces** recombinant [[beta-lactoglobulin]] (secreted) and, industrially, amino acids;
  [[hemoglobin]], [[soy-leghemoglobin]] and [[myoglobin]] after heme-pathway engineering
- **used-in-process** [[precision-fermentation]] of milk proteins and coloring proteins
- **uses** fully synthetic [[signal-peptide]] libraries to raise secretion;
  [[heme-biosynthesis-pathway]] and [[crispr-cas9]] for the globin work
- **contrasts-with** [[escherichia-coli]] (endotoxin-bearing Gram-negative host) and
  [[bacillus-subtilis]] (the review's classic secretory prokaryote)
- **contrasts-with** [[komagataella-phaffii]] and [[trichoderma-reesei]] (the established
  high-titer secretory eukaryotes)
- **regulated-by** [[gras]]
- **produces** [[protocatechuic-acid]], [[4-hydroxybenzoic-acid]], [[3-hydroxybenzoic-acid]] via the
  [[shikimate-pathway]] ([[li-2024-phenolic-acids]])
- **used-in-process** [[metabolic-engineering]] of [[phenolic-acid]]s

## Sources

- [[guo-2026-milk-proteins]] (`rational design milk proteins.pdf`): §3.1.1, p. 8
- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §2.1.1, p. 4; §2.1.2, p. 4;
  §2.1.3, p. 8; §3.2, pp. 13–15; §3.3.2, p. 15; Table 1, p. 5
- [[li-2024-phenolic-acids]] (`08 metabolic engineering phenolic acids.pdf`): §3.1, p. 2; §3.2, p. 4;
  §3.3, p. 5; §4.1, p. 6; §4.2, p. 6; §4.6, p. 7; §5.1, p. 7; Table 2, p. 3
- [[yin-2024-dcpf1-glutamicum]] (`16 rewiring metabolic flux crispr.pdf`): §1. INTRODUCTION, p. 2; §2.1, p. 3; §2.5–2.6, p. 3; §3.1–§3.4, pp. 4–9; Tables 1–2, pp. 2–3; Figs 1–4, pp. 4–8
