---
title: "Escherichia coli"
type: entity
category: organism-strain
aliases: ["E. coli"]
sources: [wu-2026-food-enzymes, kim-2026-genai-synbio, guo-2026-milk-proteins, lu-2026-microbial-proteins, li-2024-phenolic-acids, ullah-2026-enzyme-engineering]
engineering_approach: [Heterologous expression, Rational metabolic engineering, Adaptive laboratory evolution, Random mutagenesis, Synthetic biology circuit design]
created: 2026-10-16
updated: 2026-10-26
---

# Escherichia coli

**Definition:** A bacterial production host listed by the review as one of the industrial microbial cell
factories whose choice imposes sequence-level constraints on enzyme design
([[wu-2026-food-enzymes]] §4.1, p. 12).

## Profile

| Field | Value |
|---|---|
| Species | *Escherichia coli* ([[wu-2026-food-enzymes]] §4.1, p. 12; [[kim-2026-genai-synbio]] p. 3; [[guo-2026-milk-proteins]] §3.1, p. 8) |
| Food role | production host for heterologously expressed enzymes ([[wu-2026-food-enzymes]] §4.1, p. 12); validation host for AI-designed genetic parts ([[kim-2026-genai-synbio]] pp. 3, 6–9); "the most established host for recombinant-protein expression" and a casein and whey chassis ([[guo-2026-milk-proteins]] §3.1, p. 8; Table 1, p. 11); in [[lu-2026-microbial-proteins]] the titer leader for non-glycosylated structural proteins, which "demonstrated the high titers for collagen (13,600 mg/L) and ELPs (> 5000 mg/L) with robust scalability, though lacking eukaryotic PTMs" (§2.3.3, p. 10). In [[li-2024-phenolic-acids]] it is not a protein host at all but the commonest cell factory for small aromatic molecules, carrying 17 of the 29 tabulated [[phenolic-acid]] results (count of Table 2 rows naming the organism; ingest observation) (Table 2, p. 3) |
| Parent strain | not stated in [[wu-2026-food-enzymes]] (§4.1, p. 12) or [[kim-2026-genai-synbio]] (p. 3). [[guo-2026-milk-proteins]] names an "oxidizing *Escherichia coli* strain (trxB/gor double mutant)" (§5.2, p. 14). [[lu-2026-microbial-proteins]] names BL21 for the collagen and casein work, BL21 (DE3) for lactoferricin, Origami B for cytoplasmic CalB expression, and an unnamed strain engineered for spidroin production that beat "conventional BL21(DE3)" by 4–33× (§2.3.1, p. 9; §2.3.2, p. 9; §2.4.1, p. 10; §2.5.3, p. 12; §2.6.1, p. 12) |
| Genetic modifications | designed promoters, repressors, activators and toehold switches introduced for testing ([[kim-2026-genai-synbio]] pp. 3, 6, 8); in [[guo-2026-milk-proteins]], T7-lac cassettes, periplasmic secretion with the Dsb system, coexpression of the [[bacillus-subtilis]] kinases PrkD or YabT, and DsbC in a trxB/gor double mutant (§3.1, p. 8; §5.1, pp. 13–14; §5.2, p. 14). [[lu-2026-microbial-proteins]] adds expression under a cspA promoter with a thioredoxin–CalB fusion and [[chaperone-coexpression]] for lipase, SUMO fusion tags with self-shearing intein peptides for spidroin, and [[signal-peptide]] engineering that raised the extracellular protease fraction from 10% to 91.5% (§2.5.1, p. 11; §2.5.3, p. 12; §2.6.1, p. 12). Not stated in [[wu-2026-food-enzymes]] (§4.1, p. 12). [[li-2024-phenolic-acids]] describes whole-pathway edits instead: deletion of the glucose phosphotransferase genes ptsH, ptsI and crr with galP, glf and glk restored, deletion of pykA/pykF, pheA, tyrA, trpE and tyrR, overexpression of ppsA, tktA, aroL and feedback-resistant aroG/aroF, and heterologous pathway enzymes for each product (§3.1, p. 2; §3.3, p. 5; Table 2, p. 3) |
| Products | lycopene and isobutanol, raised by ML-driven promoter plus enzyme engineering with no titer, yield, strain or condition given ([[ullah-2026-enzyme-engineering]] §4.3, p. 12); no enzyme named ([[wu-2026-food-enzymes]] §4.1, p. 12); designed parts as readout ([[kim-2026-genai-synbio]] p. 6); bovine and human [[alpha-s1-casein]], [[alpha-lactalbumin]] and [[beta-lactoglobulin]] ([[guo-2026-milk-proteins]] Table 1, p. 11; §5.2, p. 14); and, in [[lu-2026-microbial-proteins]], [[collagen]], [[elastin-like-polypeptide]], [[silk-protein]], bovine αS1-casein, [[phycocyanin]] (as allophycocyanin), recombinant lactoferricin, [[protease]] and [[lipase]] (Table 1, pp. 5–8). In [[li-2024-phenolic-acids]], metabolites rather than proteins: [[4-hydroxybenzoic-acid]], [[protocatechuic-acid]], [[gallic-acid]], [[vanillic-acid]], [[salicylic-acid]], [[3-hydroxybenzoic-acid]], [[cinnamic-acid]], [[p-coumaric-acid]], [[caffeic-acid]], [[ferulic-acid]], [[phenylacetic-acid]], [[4-hydroxyphenylacetic-acid]] and [[3-4-dihydroxyphenylacetic-acid]] (Table 2, p. 3). Titres in Quantitative Data |
| Approach combination | design-side in [[wu-2026-food-enzymes]]: conditioning of inverse folding on host codon usage, signal peptide design for secretion, and avoidance of N-linked glycosylation motifs when expressing eukaryotic enzymes in prokaryotes (§4.1, p. 12). Design-then-test in [[kim-2026-genai-synbio]]: generative models design the part, the host validates it (pp. 6–8). Host-side in [[guo-2026-milk-proteins]]: cassette and secretion engineering, then coexpression of heterologous kinases or folding enzymes to supply what the host lacks, then a low-pH salting-out purification in the β-lactoglobulin case (§5.1, pp. 13–14; §5.2, p. 14). Pathway-side in [[li-2024-phenolic-acids]]: free the precursor, relieve [[feedback-inhibition]], build the product branch, then — where the product is toxic — add [[dynamic-regulation]] or fall back on mutagenesis and [[adaptive-laboratory-evolution]] (§3, pp. 2–5; §6.2, p. 9; §7, p. 10) |
| Source wording | "The choice of industrial microbial cell factory (e.g., *Escherichia coli*, *Bacillus subtilis*, or *Pichia pastoris*) imposes sequence-level constraints" ([[wu-2026-food-enzymes]] §4.1, p. 12); "experimentally validated in Escherichia coli (E. coli)" ([[kim-2026-genai-synbio]] p. 3); "*Escherichia coli* is the most established host for recombinant-protein expression" ([[guo-2026-milk-proteins]] §3.1, p. 8); "*E. coli* offers superior titers for structural proteins"; prokaryotic hosts "often accumulate target proteins in the form of inclusion bodies, which necessitate complex and costly denaturation and refolding procedures" ([[lu-2026-microbial-proteins]] §2.6.2, p. 13; §3.2, p. 14); "adaptive laboratory evolution (ALE) was performed to ensure that the PTS⁻Glucose⁺ strain imported glucose without a PEP donor to achieve fast growth rates in *E. coli*" ([[li-2024-phenolic-acids]] §3.1, p. 2) |
| Classification rationale | `Heterologous expression` covers all three sources: the organism is used as a host for foreign enzymes ([[wu-2026-food-enzymes]] §4.1, p. 12), foreign designed parts ([[kim-2026-genai-synbio]] p. 3) and foreign milk proteins ([[guo-2026-milk-proteins]] Table 1, p. 11). `Rational metabolic engineering` is added for the deliberate coexpression of specified *B. subtilis* kinases and of DsbC in a defined redox-mutant background, which is strain-level engineering aimed at a named modification outcome rather than at expression alone ([[guo-2026-milk-proteins]] §5.1, pp. 13–14; §5.2, p. 14) (ingest inference). [[li-2024-phenolic-acids]] adds three more: `Adaptive laboratory evolution` (stated by name after the phosphotransferase deletion, §3.1, p. 2), `Random mutagenesis` (error-prone PCR and atmospheric and room temperature plasma mutagenesis for the 4-HPA strains, §6.2, p. 9) and `Synthetic biology circuit design` (the Lux and Esa [[quorum-sensing]] circuits, §7, p. 10) |
| Sources reviewed | [[wu-2026-food-enzymes]], [[kim-2026-genai-synbio]], [[guo-2026-milk-proteins]], [[lu-2026-microbial-proteins]], [[li-2024-phenolic-acids]], [[ullah-2026-enzyme-engineering]] |

## Key Details

### In [[wu-2026-food-enzymes]] (§4.1, p. 12)

- The review's broader point: a sequence with high predicted activity may still fail if it cannot be
  efficiently expressed, secreted or formulated, so host constraints belong in the generative objective
  rather than downstream (§4.1, p. 12).
- Inclusion body formation is the specific production failure named, which [[proteinmpnn]] sequences are
  said to mitigate by optimising the folding funnel (§3.3.3, p. 11).
- Unlike [[bacillus-subtilis]] and [[komagataella-phaffii]], *E. coli* is not named among the
  well-characterised hosts in the safety section, so the review does not discuss its genomic safety
  assessment (§5.2, p. 13; ingest observation).


### In [[kim-2026-genai-synbio]] (pp. 3, 6, 7, 8, 9)

- A second source, in which *E. coli* is the recurring validation host for AI-designed parts, not an
  engineering target in itself:
  - transcriptional repressors and activators designed with Rosetta plus DL modules, "experimentally
    validated in Escherichia coli (E. coli)" (p. 3);
  - a Wasserstein GAN "trained on native E. coli promoters to generate synthetic variants with tunable
    expression strengths, which were validated in E. coli" (p. 6);
  - [[deepseed]]-designed small-molecule-inducible promoters, "validated in E. coli and human cells"
    (p. 6);
  - [[promodgde]]-designed promoters with targeted expression strengths in *E. coli* and
    [[saccharomyces-cerevisiae]], "achieving over 60% experimental success" (p. 7);
  - de novo [[rna-toehold-switch]]es that "outperformed training-set sequences when tested in E. coli"
    (p. 8);
  - the host for the 16 viable designed phages (p. 9).
- The article gives no strain designation, medium, temperature or induction condition for any of these
  `(ingest observation)`.
- It also notes the limit this implies for the field: "most circuit-level advances have focused on
  transcriptional circuits validated in bacterial and yeast systems, while expansion into mammalian
  synthetic biology and post-transcriptional networks represents the next frontier" (p. 9).


### In [[guo-2026-milk-proteins]] (§3.1, p. 8; §4.1, p. 12; §5.1, pp. 13–14; §5.2, p. 14)

- A third source, which gives the clearest statement of why this host is both used and limited for
  **structural** food proteins rather than enzymes: disulfide bonds form in the periplasm with the Dsb
  enzyme system, but "the periplasmic folding environment is much less complex and efficient than the
  eukaryotic endoplasmic reticulum", so complex milk proteins such as [[alpha-lactalbumin]] misfold into
  inclusion bodies — "a major bottleneck in precision fermentation" (§3.1, p. 8).
- Two further product-quality costs specific to milk proteins: *E. coli*-made α-lactalbumin carries an
  extra N-terminal methionine that costs about 3.5 kcal/mol of stability (removable, and the folding
  topology is unaffected; §5.2, p. 14), and the gram-per-litre casein it produces is unphosphorylated
  (§4.1, p. 12). See [[phosphorylation]].
- The counter-example is this source's most striking engineering result: coexpressing the
  [[bacillus-subtilis]] Ser/Thr kinases PrkD or YabT reconstituted site-specific phosphorylation of
  αs1-casein inside *E. coli*, with "PrkD cover[ing] all native phosphorylation sites, while YabT covered
  the majority" (§5.1, pp. 13–14). See [[alpha-s1-casein]].
- Its biosafety limit for food is stated plainly: although engineered strains "themselves are nontoxic,
  their Gram-negative bacterial nature means that their products are often accompanied by endotoxin
  contamination", so downstream processing "usually requires cell disruption and complex purification to
  meet food-grade safety standards" (§3.1, p. 8). See [[downstream-processing]].

### In [[lu-2026-microbial-proteins]] (§2.1.3, p. 4; §2.3.1–§2.6.1, pp. 9–13; §3.2, p. 14; §3.5, p. 17; Table 1, pp. 5–8)

- **The high-titer host for anything that does not need PTMs.** It holds this review's two largest
  values — [[collagen]] at 13,600 mg/L and [[elastin-like-polypeptide]] above 5000 mg/L — and the
  verdict is explicit: "*E. coli* demonstrated the high titers for collagen (13,600 mg/L) and ELPs
  (> 5000 mg/L) with robust scalability, though lacking eukaryotic PTMs… Overall, *E. coli* offers
  superior titers and scalability for nonglycosylated structural proteins, while *P. pastoris* is
  preferred when PTMs are required" (§2.3.3, p. 10).
- **Its standing cost is downstream.** "Bacterial systems, such as *E. coli*, often accumulate target
  proteins in the form of inclusion bodies, which necessitate complex and costly denaturation and
  refolding procedures. In contrast, eukaryotic hosts such as fungi and algae frequently possess the
  cellular machinery to secrete correctly folded proteins directly into the culture medium" (§3.2,
  p. 14). Table 1 marks most of its rows as non-secreted (pp. 5–8).
- **Solubility engineering is the recurring answer:** a thioredoxin–CalB fusion with chaperone
  coexpression to express disulfide-bonded [[lipase]] in the cytoplasm of Origami B (§2.5.3, p. 12);
  SUMO fusion tags and self-shearing intein peptides for [[silk-protein]] (§2.6.1, p. 12).
- **Growth rate as a process variable.** The collagen work is the one case in the review with a
  controlled rate: 13,600 mg/L at 0.15 h⁻¹, "while both lower (0.1 h⁻¹) and higher (0.25 h⁻¹) rates
  resulted in reduced yields and increased acetate accumulation" (§2.3.2, p. 9).
- **Cheap feedstock works in it:** bovine αS1-casein at 1130 mg/L on "artificial wheat straw
  hydrolysate medium" (§2.3.1, p. 9; Table 1, p. 6) — the review's main worked example of
  waste-derived feedstock reaching a titer. See [[precision-fermentation]].
- **It is also the clarification test case:** the comparison of tangential-flow modalities (hollow
  fiber, flat-sheet cassette, vibro membrane) was run on *E. coli* culture and lysate (§3.5, p. 17).
  See [[tangential-flow-filtration]].
- Recombinant [[collagen]] produced in this host holds US GRAS approval (GRAS Notice (GRN) No. 1171),
  the notice naming *E. coli* K-12 S9188 (§2.3.2, p. 9; reference list, p. 26). See [[gras]].

### In [[li-2024-phenolic-acids]] (§3, pp. 2–5; §4–§7, pp. 5–10; Table 2, p. 3)

- **A different kind of host.** Here *E. coli* is not asked to fold and secrete a foreign protein but to
  push carbon through its own central metabolism into an aromatic product. It carries 17 of the 29
  tabulated results, more than any other organism, for 12 of the fourteen [[phenolic-acid]]s
  (count of Table 2 rows naming the organism, including one *E. coli*–*E. coli* co-culture;
  ingest observation).
- **The standard chassis edits.** The glucose phosphotransferase system is deleted (ptsH, ptsI, crr) and
  uptake restored with galactose permease and a glucose facilitator plus glucokinase, because the system
  "consumes almost 50% intracellular PEP"; pyruvate kinase genes pykA and pykF go, ppsA and tktA are
  overexpressed, and the phenylalanine, tyrosine and tryptophan branches are cut to stop them draining
  chorismate (§3.1, p. 2; §4.5, p. 7; Table 2, p. 3). See [[shikimate-pathway]].
- **Its best results:** 12 g/L [[4-hydroxybenzoic-acid]], 11.5 g/L [[salicylic-acid]] at 40 % (mol/mol)
  yield from glucose alone, 25.4 g/L [[4-hydroxyphenylacetic-acid]] after mutagenesis and genome
  shuffling, and 6.9 g/L [[cinnamic-acid]] (§4.1, p. 6; §4.5, p. 7; §6.2, p. 9; §5.1, p. 7).
- **Where it loses.** The two highest titres in the review were reached in
  [[corynebacterium-glutamicum]] instead (82.7 g/L and 36.6 g/L), both in growth-arrested cells, and the
  12.5 g/L [[p-coumaric-acid]] record in [[saccharomyces-cerevisiae]], which the review calls "highly
  robust against the toxicity of secondary metabolites" — the property *E. coli* is not credited with
  (§4.1–4.2, pp. 5–6; §5.2, p. 8; ingest observation).
- **Evolution and circuits, not only design.** This is the only source in the wiki that reports
  [[adaptive-laboratory-evolution]], error-prone PCR, plasma mutagenesis and genome shuffling in this
  host (the phrase appears in one of the eleven extractions; ingest observation), and the Lux and Esa
  [[quorum-sensing]] circuits that gave the 4-HPA strains their
  [[dynamic-regulation]] (§3.1, p. 2; §6.2, p. 9; §7, p. 10).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Titer of human-like collagen | 13,600 | mg/L | *Escherichia coli* BL21 | not stated | optimized fed-batch at specific growth rate 0.15 h⁻¹; 570 mg/L/h | [[lu-2026-microbial-proteins]] §2.3.2, p. 9; Table 1, p. 6 |
| Titer of recombinant human elastin-like polypeptide | > 5000 | mg/L | *Escherichia coli*; strain not stated | bench | automated bioreactors at 5, 200 and 500 L; high-cell-density fermentation | [[lu-2026-microbial-proteins]] §2.3.3, p. 10; Table 1, p. 6 |
| Titer of recombinant allophycocyanin | 3520 | mg/L | *Escherichia coli*; strain not stated | not stated | glucose-fed fermentation | [[lu-2026-microbial-proteins]] §2.1.3, p. 4; Table 1, p. 5 |
| Titer of bovine αS1-casein | 1130 | mg/L | *Escherichia coli* BL21 | not stated | artificial wheat-straw hydrolysate medium | [[lu-2026-microbial-proteins]] §2.3.1, p. 9; Table 1, p. 6 |
| Titer of spidroin rMaSp1s | 1112.2 | mg/L | *Escherichia coli*; strain not stated | bench | 5-L fermenter; SUMO fusion and self-shearing intein; metal ion supplementation | [[lu-2026-microbial-proteins]] §2.6.1, p. 12; Table 1, p. 8 |
| Titer of recombinant lactoferricin | 60 | mg/L | *Escherichia coli* BL21 (DE3) | not stated | lactoferricin–magainin fusion, multimerized, IPTG induction | [[lu-2026-microbial-proteins]] §2.4.1, p. 10; Table 1, p. 6 |
| Extracellular protease activity after signal-peptide engineering | 5200 ± 230 | U/mL | *Escherichia coli*; strain not stated | not stated | from 61.6 ± 9.6 U/mL; extracellular fraction 10% → 91.5%; unit not defined | [[lu-2026-microbial-proteins]] §2.5.1, p. 11; Table 1, p. 7 |
| Specific activity of *Candida antarctica* lipase B | 61 | U/mg | *Escherichia coli* Origami B | microplate | cytoplasmic expression under a cspA promoter; shake flask and microtiter plate | [[lu-2026-microbial-proteins]] §2.5.3, p. 12; Table 1, p. 7 |
| Titer of human αs1-casein | 1.45 | g/L | *Escherichia coli*; strain not stated | bench | 2-L bioreactor; lignocellulosic hydrolysates as carbon source | [[guo-2026-milk-proteins]] Table 1, p. 11 |
| Stability cost of the extra N-terminal methionine on recombinant α-lactalbumin | ~3.5 | kcal/mol | n/a (purified protein from *E. coli*) | in vitro | temperature, pH and buffer not stated | [[guo-2026-milk-proteins]] §5.2, p. 14 |
| Titer of 4-hydroxyphenylacetic acid, mutant GS-2-4 | 25.4 | g/L | *Escherichia coli* GS-2-4 | bench | 2 L reactor; ARTP mutagenesis, ALE and genome shuffling | [[li-2024-phenolic-acids]] §6.2, p. 9 |
| Titer of 4-hydroxyphenylacetic acid under quorum-sensing control | 17.4 | g/L | *Escherichia coli*, DOPA-30N background | not stated | fed-batch, glucose; error-prone PCR; Lux and Esa systems; yield 23.2 % | [[li-2024-phenolic-acids]] §6.2, p. 9 |
| Titer of 4-hydroxybenzoic acid | 12 | g/L | *Escherichia coli*; strain not stated | not stated | CPL overexpressed; Phe, Tyr, Trp branches deleted | [[li-2024-phenolic-acids]] §4.1, p. 6 |
| Titer of salicylic acid | 11.5 | g/L | *Escherichia coli*; strain not stated | bench | 1 L reactor, glucose only; yield up to 40 % (mol/mol) | [[li-2024-phenolic-acids]] §4.5, p. 7 |
| Titer of cinnamic acid | 6.9 | g/L | *Escherichia coli* YHP05 | bench | 2 L fermenter, fed-batch with casamino acid | [[li-2024-phenolic-acids]] §5.1, p. 7 |
| Titer of ferulic acid | 5.1 | g/L | *Escherichia coli*; strain not stated | not stated | fed-batch; SAM cycle activated via luxS and mtn | [[li-2024-phenolic-acids]] §5.4, p. 8 |
| Titer of protocatechuic acid | 4.2 | g/L | *Escherichia coli*; strain not stated | not stated | fed-batch, glucose; yield 18 % (mol/mol) | [[li-2024-phenolic-acids]] Table 2, p. 3 |
| Titer of 3-hydroxybenzoic acid | 2.2 | g/L | *Escherichia coli*; strain not stated | not stated | 72 h batch; codon-optimized hyg5 | [[li-2024-phenolic-acids]] §4.6, p. 7 |
| Titer of 3,4-dihydroxyphenylacetic acid, strain LXL09 | 1.86 | g/L | *Escherichia coli* LXL09 | flask | shake flasks, mixed carbon sources; yield 0.17 g/g | [[li-2024-phenolic-acids]] §6.3, p. 9 |
| Titer of gallic acid, de novo | 1.3 | g/L | *Escherichia coli*; strain not stated | flask | shake flasks; PobA Y385F/T294A | [[li-2024-phenolic-acids]] §4.3, p. 6 |
| Titer of p-coumaric acid | 0.97 | g/L | *Escherichia coli*; strain not stated | flask | M9 minimal medium, shake flask; TAL from *S. espanaensis* | [[li-2024-phenolic-acids]] §5.2, p. 8 |
| Titer of phenylacetic acid; transformation yield | 0.77; 94 | g/L; % (mol/mol) | *Escherichia coli* RARE | not stated | batch from phenylalanine | [[li-2024-phenolic-acids]] §6.1, pp. 8-9 |
| Titer of vanillic acid, de novo | 0.42 | g/L | *Escherichia coli*; strain not stated | not stated | codon-optimized OMT; methionine fed | [[li-2024-phenolic-acids]] §4.4, pp. 6-7 |
| Titer of caffeic acid, strain YL-5 | 50.2 | mg/L | *Escherichia coli* YL-5 | flask | shake flask; TAL plus endogenous HpaBC | [[li-2024-phenolic-acids]] §5.3, p. 8 |
| Titer of tryptophan, strain TRP8 | 4.7 | g/L | *Escherichia coli* TRP8 | not stated | batch; E4P:PEP ratio 0.78; +14.6 % vs. control | [[li-2024-phenolic-acids]] §3.2, p. 4 |
| Titer of dencichine | 1.29 | g/L | *Escherichia coli*; strain not stated | not stated | glycerol; designed artificial pathway | [[li-2024-phenolic-acids]] §8, p. 11 |

The protein titres above and the metabolite titres from [[li-2024-phenolic-acids]] measure different
kinds of product in different units of merit and under conditions the sources mostly leave unstated, so
they are not comparable with one another (§7.7; ingest observation).

## Agreements & Contradictions

Register entries that involve this page:

- [[contradictions#figure-4-dsbc-labelled-kinase]]: contradiction (within one source, minor); status open
- [[contradictions#human-alphas1-casein-deprioritized-then-featured]]: tension (within one source); status open

### In [[ullah-2026-enzyme-engineering]] (§4.3, p. 12)

- **One case, at pathway level:** "ML-driven promoter engineering along with enzyme engineering has
  increased the production of lycopene and isobutanol in E. coli by allowing simultaneous optimization
  of gene expression and enzyme kinetics" — the review's evidence that AI enzyme engineering "has
  already become an integral part of the pathway level synthetic biology approach" (§4.3, p. 12).
- No titer, yield, strain or condition is given for the lycopene or isobutanol result (ingest
  observation). See [[synthetic-biology]], [[promoter]].

## Relationships

- **is-a** bacterial production host
- **used-in-process** industrial enzyme production; [[metabolic-engineering]] of [[phenolic-acid]]s
- **produces** the metabolites listed in the Profile, via the [[shikimate-pathway]]
- **uses** [[dynamic-regulation]], [[quorum-sensing]], [[adaptive-laboratory-evolution]] in
  [[li-2024-phenolic-acids]]
- **contrasts-with** [[komagataella-phaffii]] (prokaryotic versus eukaryotic post-translational machinery)
- **contrasts-with** [[pseudomonas-putida]] (which needs no phosphotransferase-system replacement) and
  [[saccharomyces-cerevisiae]] (credited with the tolerance to secondary-metabolite toxicity that
  *E. coli* is not)
- **improves** with [[proteinmpnn]]-designed sequences (solubility, expression yield)

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §3.3.3, p. 11; §4.1, p. 12;
  §5.2, p. 13
- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): pp. 3, 6, 7, 8, 9
- [[guo-2026-milk-proteins]] (`rational design milk proteins.pdf`): §3.1, p. 8; §4.1, p. 12; §5.1, pp. 13–14; §5.2, p. 14
- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §2.1.3, p. 4; §2.3.1, p. 9;
  §2.3.2, p. 9; §2.3.3, p. 10; §2.4.1, p. 10; §2.5.1, p. 11; §2.5.3, p. 12; §2.6.1, p. 12; §2.6.2,
  p. 13; §3.2, p. 14; §3.5, p. 17; Table 1, pp. 5–8
- [[li-2024-phenolic-acids]] (`08 metabolic engineering phenolic acids.pdf`): §3.1, p. 2; §3.2, p. 4;
  §3.3, p. 5; §4.1, p. 6; §4.2, p. 6; §4.3, p. 6; §4.4, pp. 6-7; §4.5, p. 7; §4.6, p. 7; §5.1, p. 7;
  §5.2, p. 8; §5.3, p. 8; §5.4, p. 8; §6.1, pp. 8-9; §6.2, p. 9; §6.3, p. 9; §7, p. 10; §8, p. 11;
  Table 2, p. 3
- [[ullah-2026-enzyme-engineering]] (`10 AI driven biocatalyst design.pdf`): §4.3, p. 12
