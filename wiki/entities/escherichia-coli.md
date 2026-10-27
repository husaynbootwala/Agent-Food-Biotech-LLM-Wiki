---
title: "Escherichia coli"
type: entity
category: organism-strain
aliases: ["E. coli"]
sources: [wu-2026-food-enzymes, kim-2026-genai-synbio, guo-2026-milk-proteins, lu-2026-microbial-proteins, li-2024-phenolic-acids, ullah-2026-enzyme-engineering, chen-2020-terpenoid-flavor, du-2024-synthetic-promoter, yin-2024-dcpf1-glutamicum]
engineering_approach: [Heterologous expression, Rational metabolic engineering, Adaptive laboratory evolution, Random mutagenesis, Synthetic biology circuit design, CRISPR/genome editing, Computational/ML-guided]
created: 2026-10-16
updated: 2026-10-27
---

# Escherichia coli

**Definition:** A bacterial production host listed by the review as one of the industrial microbial cell
factories whose choice imposes sequence-level constraints on enzyme design
([[wu-2026-food-enzymes]] §4.1, p. 12).

## Profile


| Field | Value |
|---|---|
| Species | *Escherichia coli* ([[wu-2026-food-enzymes]] §4.1, p. 12; [[kim-2026-genai-synbio]] p. 3; [[guo-2026-milk-proteins]] §3.1, p. 8; [[chen-2020-terpenoid-flavor]] Abstract, p. 1) |
| Food role | production host for heterologously expressed enzymes ([[wu-2026-food-enzymes]] §4.1, p. 12); validation host for AI-designed genetic parts ([[kim-2026-genai-synbio]] pp. 3, 6–9); "the most established host for recombinant-protein expression" and a casein and whey chassis ([[guo-2026-milk-proteins]] §3.1, p. 8; Table 1, p. 11); in [[lu-2026-microbial-proteins]] the titer leader for non-glycosylated structural proteins, which "demonstrated the high titers for collagen (13,600 mg/L) and ELPs (> 5000 mg/L) with robust scalability, though lacking eukaryotic PTMs" (§2.3.3, p. 10). In [[li-2024-phenolic-acids]] it is not a protein host at all but the commonest cell factory for small aromatic molecules, carrying 17 of the 29 tabulated [[phenolic-acid]] results (count of Table 2 rows naming the organism; ingest observation) (Table 2, p. 3). [[chen-2020-terpenoid-flavor]] uses it the same way for a different product class — one of "the two industrial platform microorganisms" for flavour and fragrance [[terpenoid]]s, carrying 20 of that review's 34 tabulated titers against 12 for *S. cerevisiae* and 2 cell-free (count of Table 2 rows naming the organism; ingest observation) (Abstract, p. 1; Table 2, p. 3). [[du-2024-synthetic-promoter]] uses it in a way none of the others do: as the organism whose own regulatory DNA is generated *de novo* and then tested in it — 24 AI-designed 50 bp promoters built and measured, all functional (§MDM-generated promoters…, p. 7). [[yin-2024-dcpf1-glutamicum]] uses it in none of these ways: it is the cloning host and the source of two genes moved into *C. glutamicum*, and nothing is produced in it (§3.1, p. 4; Table 2, p. 3; ingest observation) |
| Parent strain | not stated in [[wu-2026-food-enzymes]] (§4.1, p. 12) or [[kim-2026-genai-synbio]] (p. 3). [[guo-2026-milk-proteins]] names an "oxidizing *Escherichia coli* strain (trxB/gor double mutant)" (§5.2, p. 14). [[lu-2026-microbial-proteins]] names BL21 for the collagen and casein work, BL21 (DE3) for lactoferricin, Origami B for cytoplasmic CalB expression, and an unnamed strain engineered for spidroin production that beat "conventional BL21(DE3)" by 4–33× (§2.3.1, p. 9; §2.3.2, p. 9; §2.4.1, p. 10; §2.5.3, p. 12; §2.6.1, p. 12). [[chen-2020-terpenoid-flavor]] names no strain designation anywhere, for any of its 20 *E. coli* results (ingest observation). [[du-2024-synthetic-promoter]] names two, for two different jobs: K12 MG1655 as the genome the promoter benchmarks and the BLAST reference come from (pp. 3–4), and NEB 5-alpha as the cloning and reporter-assay host (§Construction of recombinant plasmid, p. 15). [[yin-2024-dcpf1-glutamicum]] names DH5α as the cloning host and MG1655 as the genome *soxS* was amplified from (Table 2, p. 3; Fig. 1a, p. 4) |
| Genetic modifications | designed promoters, repressors, activators and toehold switches introduced for testing ([[kim-2026-genai-synbio]] pp. 3, 6, 8); in [[guo-2026-milk-proteins]], T7-lac cassettes, periplasmic secretion with the Dsb system, coexpression of the [[bacillus-subtilis]] kinases PrkD or YabT, and DsbC in a trxB/gor double mutant (§3.1, p. 8; §5.1, pp. 13–14; §5.2, p. 14). [[lu-2026-microbial-proteins]] adds expression under a cspA promoter with a thioredoxin–CalB fusion and [[chaperone-coexpression]] for lipase, SUMO fusion tags with self-shearing intein peptides for spidroin, and [[signal-peptide]] engineering that raised the extracellular protease fraction from 10% to 91.5% (§2.5.1, p. 11; §2.5.3, p. 12; §2.6.1, p. 12). Not stated in [[wu-2026-food-enzymes]] (§4.1, p. 12). [[li-2024-phenolic-acids]] describes whole-pathway edits instead: deletion of the glucose phosphotransferase genes ptsH, ptsI and crr with galP, glf and glk restored, deletion of pykA/pykF, pheA, tyrA, trpE and tyrR, overexpression of ppsA, tktA, aroL and feedback-resistant aroG/aroF, and heterologous pathway enzymes for each product (§3.1, p. 2; §3.3, p. 5; Table 2, p. 3). [[chen-2020-terpenoid-flavor]] adds terpenoid-specific edits at every tier: the prenyltransferase point mutation ispA S81F to shift the pool toward [[geranyl-pyrophosphate]]; overexpression of the [[methylerythritol-phosphate-pathway]] enzymes to build a precursor-rich screening platform; FPP-responsive dynamic promoters PrstA and PgadE; [[crispr-cas9]] multiplex editing (12 kb knockout, 8 kb integration, up to three genes at once); the efflux combination tolC with macAB, emrAB or emrKY; tolR and nlpI knockouts for outer-membrane vesicle formation; overexpression of the glycosyltransferase Almgs with the membrane lipid pathways; and an ahpC mutation from evolution under limonene (§Transcriptional Control, p. 5; §Translational…, p. 6; §Genomic…, pp. 7–8). [[du-2024-synthetic-promoter]] introduces no chromosomal change at all: the whole study is one low-copy p15A plasmid, pMDM-P15A-DT5-RiboJ-B0034-SFGFP-B0015, carrying the designed promoter ahead of a RiboJ insulator, the B0034 RBS and sfGFP, with a DT5 terminator upstream and B0015 downstream — a context deliberately held constant so that what is measured is the promoter (§MDM-generated promoters…, p. 7; key resources table, p. 11) |
| Products | lycopene and isobutanol, raised by ML-driven promoter plus enzyme engineering with no titer, yield, strain or condition given ([[ullah-2026-enzyme-engineering]] §4.3, p. 12); no enzyme named ([[wu-2026-food-enzymes]] §4.1, p. 12); designed parts as readout ([[kim-2026-genai-synbio]] p. 6); bovine and human [[alpha-s1-casein]], [[alpha-lactalbumin]] and [[beta-lactoglobulin]] ([[guo-2026-milk-proteins]] Table 1, p. 11; §5.2, p. 14); and, in [[lu-2026-microbial-proteins]], [[collagen]], [[elastin-like-polypeptide]], [[silk-protein]], bovine αS1-casein, [[phycocyanin]] (as allophycocyanin), recombinant lactoferricin, [[protease]] and [[lipase]] (Table 1, pp. 5–8). In [[li-2024-phenolic-acids]], metabolites rather than proteins: [[4-hydroxybenzoic-acid]], [[protocatechuic-acid]], [[gallic-acid]], [[vanillic-acid]], [[salicylic-acid]], [[3-hydroxybenzoic-acid]], [[cinnamic-acid]], [[p-coumaric-acid]], [[caffeic-acid]], [[ferulic-acid]], [[phenylacetic-acid]], [[4-hydroxyphenylacetic-acid]] and [[3-4-dihydroxyphenylacetic-acid]] (Table 2, p. 3). In [[chen-2020-terpenoid-flavor]], terpenoid flavour and fragrance compounds: [[linalool]], [[1-8-cineole]], [[limonene]], [[geraniol]], [[alpha-ionone]], [[beta-ionone]], [[beta-copaene]], [[cubebol]], [[bisabolol]], [[viridiflorol]], [[lycopene]], [[beta-carotene]], [[zeaxanthin]] and [[astaxanthin]] (Table 2, p. 3). Titres in Quantitative Data. [[du-2024-synthetic-promoter]] produces no metabolite and no protein of interest: its product is DNA — 50 bp synthetic [[promoter]]s — with sfGFP only as the readout (p. 7). None in [[yin-2024-dcpf1-glutamicum]], which produces nothing in this organism |
| Approach combination | design-side in [[wu-2026-food-enzymes]]: conditioning of inverse folding on host codon usage, signal peptide design for secretion, and avoidance of N-linked glycosylation motifs when expressing eukaryotic enzymes in prokaryotes (§4.1, p. 12). Design-then-test in [[kim-2026-genai-synbio]]: generative models design the part, the host validates it (pp. 6–8). Host-side in [[guo-2026-milk-proteins]]: cassette and secretion engineering, then coexpression of heterologous kinases or folding enzymes to supply what the host lacks, then a low-pH salting-out purification in the β-lactoglobulin case (§5.1, pp. 13–14; §5.2, p. 14). Pathway-side in [[li-2024-phenolic-acids]]: free the precursor, relieve [[feedback-inhibition]], build the product branch, then — where the product is toxic — add [[dynamic-regulation]] or fall back on mutagenesis and [[adaptive-laboratory-evolution]] (§3, pp. 2–5; §6.2, p. 9; §7, p. 10). [[chen-2020-terpenoid-flavor]] runs the same tiers in a stated order — choose or invent the precursor route, balance expression transcriptionally then translationally, then rebuild the chassis genomically — and adds a fourth move this host needs for hydrophobic products: change where the product sits, by [[membrane-engineering]] or by [[in-situ-product-recovery]] (§Pathway Design, p. 1; §Genomic…, pp. 7–8; Fig. 3, p. 4). [[du-2024-synthetic-promoter]] runs a two-model loop with no strain engineering in it: a [[multinomial-diffusion-model]] generates candidate promoters, a [[convolutional-neural-network]] ranks them by predicted expression, the top 24 are synthesised and assayed, and the host is left otherwise untouched (pp. 4, 7, 13) |
| Source wording | "The choice of industrial microbial cell factory (e.g., *Escherichia coli*, *Bacillus subtilis*, or *Pichia pastoris*) imposes sequence-level constraints" ([[wu-2026-food-enzymes]] §4.1, p. 12); "experimentally validated in Escherichia coli (E. coli)" ([[kim-2026-genai-synbio]] p. 3); "*Escherichia coli* is the most established host for recombinant-protein expression" ([[guo-2026-milk-proteins]] §3.1, p. 8); "*E. coli* offers superior titers for structural proteins"; prokaryotic hosts "often accumulate target proteins in the form of inclusion bodies, which necessitate complex and costly denaturation and refolding procedures" ([[lu-2026-microbial-proteins]] §2.6.2, p. 13; §3.2, p. 14); "adaptive laboratory evolution (ALE) was performed to ensure that the PTS⁻Glucose⁺ strain imported glucose without a PEP donor to achieve fast growth rates in *E. coli*" ([[li-2024-phenolic-acids]] §3.1, p. 2); "the two industrial platform microorganisms: *Escherichia coli* and *Saccharomyces cerevisiae*" ([[chen-2020-terpenoid-flavor]] Abstract, p. 1); "a generative AI framework that incorporates a multinomial diffusion model (MDM)" and "MDM generated promoter successfully drive the expression of reporter gene, while some of our designed promoters even show higher expression levels compared with very strong natural promoter BBa_J23119" ([[du-2024-synthetic-promoter]] §INTRODUCTION, pp. 2–3) |
| Classification rationale | `Heterologous expression` covers [[wu-2026-food-enzymes]], [[kim-2026-genai-synbio]] and [[guo-2026-milk-proteins]]: the organism is used as a host for foreign enzymes ([[wu-2026-food-enzymes]] §4.1, p. 12), foreign designed parts ([[kim-2026-genai-synbio]] p. 3) and foreign milk proteins ([[guo-2026-milk-proteins]] Table 1, p. 11). `Rational metabolic engineering` is added for the deliberate coexpression of specified *B. subtilis* kinases and of DsbC in a defined redox-mutant background, which is strain-level engineering aimed at a named modification outcome rather than at expression alone ([[guo-2026-milk-proteins]] §5.1, pp. 13–14; §5.2, p. 14) (ingest inference). [[li-2024-phenolic-acids]] adds three more: `Adaptive laboratory evolution` (stated by name after the phosphotransferase deletion, §3.1, p. 2), `Random mutagenesis` (error-prone PCR and atmospheric and room temperature plasma mutagenesis for the 4-HPA strains, §6.2, p. 9) and `Synthetic biology circuit design` (the Lux and Esa [[quorum-sensing]] circuits, §7, p. 10). [[chen-2020-terpenoid-flavor]] adds `CRISPR/genome editing`, stated by name and quantified — an optimized CRISPR-Cas9 system knocking out 12 kb, integrating 8 kb and mutating up to three genes at once, used to test 33 genomic targets (§Genomic…, p. 7) — and independently supports `Adaptive laboratory evolution` (the ahpC mutation under limonene, p. 7) and `Rational metabolic engineering` (the ispA S81F design, p. 6). [[du-2024-synthetic-promoter]] adds `Computational/ML-guided`: the genetic parts introduced were not chosen from a library or rationally designed but generated by a diffusion model and ranked by a neural predictor before any was built (pp. 4, 7, 13) (ingest inference, since the source does not use the phrase). `Heterologous expression` also applies, the reporter being sfGFP on a plasmid. [[yin-2024-dcpf1-glutamicum]] adds no engineering approach for this organism: it supplies [[soxs]] and a feedback-resistant *aroG* and is otherwise a cloning host (ingest observation) |
| Sources reviewed | [[wu-2026-food-enzymes]], [[kim-2026-genai-synbio]], [[guo-2026-milk-proteins]], [[lu-2026-microbial-proteins]], [[li-2024-phenolic-acids]], [[ullah-2026-enzyme-engineering]], [[chen-2020-terpenoid-flavor]], [[du-2024-synthetic-promoter]], [[yin-2024-dcpf1-glutamicum]] |

## Key Details

Nine sources, and they ask this organism to do five different jobs: fold a foreign protein, push
carbon into a small molecule, host an AI-designed part for testing, supply the DNA that a generative
model learns and redesigns, and donate genes to another species. Grouped by theme rather than by
source (§6.3); every bullet cites the source it comes from.

### As a protein-expression host

- **The high-titer host for anything that does not need PTMs.** It holds
  [[lu-2026-microbial-proteins]]'s two largest values — [[collagen]] at 13,600 mg/L and
  [[elastin-like-polypeptide]] above 5000 mg/L — and the verdict is explicit: "*E. coli* demonstrated
  the high titers for collagen (13,600 mg/L) and ELPs (> 5000 mg/L) with robust scalability, though
  lacking eukaryotic PTMs… Overall, *E. coli* offers superior titers and scalability for
  nonglycosylated structural proteins, while *P. pastoris* is preferred when PTMs are required"
  (§2.3.3, p. 10).
- **Why it is limited for structural food proteins**, which [[guo-2026-milk-proteins]] states most
  clearly: disulfide bonds form in the periplasm with the Dsb enzyme system, but "the periplasmic
  folding environment is much less complex and efficient than the eukaryotic endoplasmic reticulum",
  so complex milk proteins such as [[alpha-lactalbumin]] misfold into inclusion bodies — "a major
  bottleneck in precision fermentation" (§3.1, p. 8).
- **Its standing cost is downstream.** "Bacterial systems, such as *E. coli*, often accumulate target
  proteins in the form of inclusion bodies, which necessitate complex and costly denaturation and
  refolding procedures. In contrast, eukaryotic hosts such as fungi and algae frequently possess the
  cellular machinery to secrete correctly folded proteins directly into the culture medium"
  ([[lu-2026-microbial-proteins]] §3.2, p. 14). Table 1 marks most of its rows as non-secreted
  (pp. 5–8).
- **Solubility engineering is the recurring answer:** a thioredoxin–CalB fusion with chaperone
  coexpression to express disulfide-bonded [[lipase]] in the cytoplasm of Origami B
  ([[lu-2026-microbial-proteins]] §2.5.3, p. 12); SUMO fusion tags and self-shearing intein peptides
  for [[silk-protein]] (§2.6.1, p. 12).
- **The design-side version of the same problem:** a sequence with high predicted activity may still
  fail if it cannot be efficiently expressed, secreted or formulated, so host constraints belong in
  the generative objective rather than downstream ([[wu-2026-food-enzymes]] §4.1, p. 12). Inclusion
  body formation is the specific production failure named, which [[proteinmpnn]] sequences are said to
  mitigate by optimising the folding funnel (§3.3.3, p. 11).
- **Growth rate as a process variable.** The collagen work is the one case in
  [[lu-2026-microbial-proteins]] with a controlled rate: 13,600 mg/L at 0.15 h⁻¹, "while both lower
  (0.1 h⁻¹) and higher (0.25 h⁻¹) rates resulted in reduced yields and increased acetate accumulation"
  (§2.3.2, p. 9).
- **Cheap feedstock works in it:** bovine αS1-casein at 1130 mg/L on "artificial wheat straw
  hydrolysate medium" ([[lu-2026-microbial-proteins]] §2.3.1, p. 9; Table 1, p. 6) — that review's main
  worked example of waste-derived feedstock reaching a titer. See [[precision-fermentation]].
- **It is also the clarification test case:** the comparison of tangential-flow modalities (hollow
  fiber, flat-sheet cassette, vibro membrane) was run on *E. coli* culture and lysate
  ([[lu-2026-microbial-proteins]] §3.5, p. 17). See [[tangential-flow-filtration]].

### Post-translational modification: what it cannot do, and one case where it did

- Two product-quality costs specific to milk proteins: *E. coli*-made α-lactalbumin carries an
  extra N-terminal methionine that costs about 3.5 kcal/mol of stability (removable, and the folding
  topology is unaffected; [[guo-2026-milk-proteins]] §5.2, p. 14), and the gram-per-litre casein it
  produces is unphosphorylated (§4.1, p. 12). See [[phosphorylation]].
- The counter-example is that source's most striking engineering result: coexpressing the
  [[bacillus-subtilis]] Ser/Thr kinases PrkD or YabT reconstituted site-specific phosphorylation of
  αs1-casein inside *E. coli*, with "PrkD cover[ing] all native phosphorylation sites, while YabT
  covered the majority" ([[guo-2026-milk-proteins]] §5.1, pp. 13–14). See [[alpha-s1-casein]].

### As a metabolite factory

- **A different kind of host.** Here *E. coli* is not asked to fold and secrete a foreign protein but to
  push carbon through its own central metabolism into an aromatic product. It carries 17 of the 29
  tabulated results in [[li-2024-phenolic-acids]], more than any other organism, for 12 of the fourteen
  [[phenolic-acid]]s (count of Table 2 rows naming the organism, including one *E. coli*–*E. coli*
  co-culture; ingest observation).
- **It carries the same majority for a second product class:** 20 of
  [[chen-2020-terpenoid-flavor]]'s 34 tabulated terpenoid titers, against 12 for
  [[saccharomyces-cerevisiae]] and 2 cell-free rows (count of Table 2 rows naming the organism; ingest
  observation) (Table 2, p. 3).
- **The standard chassis edits.** The glucose phosphotransferase system is deleted (ptsH, ptsI, crr) and
  uptake restored with galactose permease and a glucose facilitator plus glucokinase, because the system
  "consumes almost 50% intracellular PEP"; pyruvate kinase genes pykA and pykF go, ppsA and tktA are
  overexpressed, and the phenylalanine, tyrosine and tryptophan branches are cut to stop them draining
  chorismate ([[li-2024-phenolic-acids]] §3.1, p. 2; §4.5, p. 7; Table 2, p. 3). See
  [[shikimate-pathway]].
- **Its best phenolic-acid results:** 12 g/L [[4-hydroxybenzoic-acid]], 11.5 g/L [[salicylic-acid]] at
  40 % (mol/mol) yield from glucose alone, 25.4 g/L [[4-hydroxyphenylacetic-acid]] after mutagenesis and
  genome shuffling, and 6.9 g/L [[cinnamic-acid]] ([[li-2024-phenolic-acids]] §4.1, p. 6; §4.5, p. 7;
  §6.2, p. 9; §5.1, p. 7).
- **Where it loses.** The two highest titres in that review were reached in
  [[corynebacterium-glutamicum]] instead (82.7 g/L and 36.6 g/L), both in growth-arrested cells, and the
  12.5 g/L [[p-coumaric-acid]] record in [[saccharomyces-cerevisiae]], which the review calls "highly
  robust against the toxicity of secondary metabolites" — the property *E. coli* is not credited with
  ([[li-2024-phenolic-acids]] §4.1–4.2, pp. 5–6; §5.2, p. 8; ingest observation).
- **Its precursor pathway is the one it already has.** The [[methylerythritol-phosphate-pathway]] is
  "unique to eubacteria and plant plastids", so *E. coli* engineering starts from it, while yeast work
  starts from the [[mevalonate-pathway]] — the clearest structural difference between the two hosts in
  [[chen-2020-terpenoid-flavor]] (§Pathway Design, p. 2).
- **Its specific bottleneck is [[ispg]]**, found by metabolite profiling when MEC appeared in the
  medium; overexpressing it "resulted in limited improvement" because its product HMBPP is cytotoxic
  and the enzyme is poorly soluble ([[chen-2020-terpenoid-flavor]] §Pathway Design, p. 2).
- **A precursor-rich *E. coli* became a discovery platform**, not just a factory: overexpressing the
  nonmevalonate enzymes made it the strain in which the [[beta-copaene]] and [[cubebol]] synthases were
  found ([[chen-2020-terpenoid-flavor]] §Diversification…, pp. 3–4).
- **One point mutation moved the whole product class.** ispA S81F makes the enzyme "accumulate more GPP
  instead of FPP", which with synthase optimization gave 1,8-cineole and linalool in one batch
  ([[chen-2020-terpenoid-flavor]] §Translational…, p. 6). See [[prenyltransferase]].
- **It is the harder host for [[cytochrome-p450]] work:** "functional expression of CYPs in *E. coli*
  is difficult, because these enzymes are membrane-bound", so yeast "would be a preferred host"
  ([[chen-2020-terpenoid-flavor]] §Diversification…, p. 5).
- **Carotenoids physically damage it.** TEM images of carotene-overproducing cells "showed irregular
  cell shape and ruptured cell membranes" — the finding behind [[membrane-engineering]]
  ([[chen-2020-terpenoid-flavor]] §Genomic…, p. 8). See [[product-toxicity]].
- **CRISPR-Cas9 made strain engineering combinatorial here**: 33 genomic targets and >100 modification
  combinations tested, raising β-carotene from 7.5 to 212 mg/L in batch and to 2.0 g/L in fed-batch
  ([[chen-2020-terpenoid-flavor]] §Genomic…, p. 7).
- **Evolution and circuits, not only design.** [[li-2024-phenolic-acids]] is the only source that
  reports these techniques applied to *E. coli* strains with results — error-prone PCR, plasma
  mutagenesis and genome shuffling appear for no other host, and the one other source naming
  [[adaptive-laboratory-evolution]], [[chen-2020-terpenoid-flavor]], names it as a general
  strain-improvement means and runs its own evolution experiment in [[saccharomyces-cerevisiae]]
  (search over the sixteen extractions; ingest observation). It also supplies the Lux and Esa
  [[quorum-sensing]] circuits that gave the 4-HPA strains their [[dynamic-regulation]]
  ([[li-2024-phenolic-acids]] §3.1, p. 2; §6.2, p. 9; §7, p. 10).
- **One case at pathway level, without numbers:** "ML-driven promoter engineering along with enzyme
  engineering has increased the production of lycopene and isobutanol in E. coli by allowing
  simultaneous optimization of gene expression and enzyme kinetics" — [[ullah-2026-enzyme-engineering]]'s
  evidence that AI enzyme engineering "has already become an integral part of the pathway level
  synthetic biology approach" (§4.3, p. 12). No titer, yield, strain or condition is given for the
  lycopene or isobutanol result (ingest observation). See [[synthetic-biology]], [[promoter]].

### As the validation host for AI-designed parts

- In [[kim-2026-genai-synbio]] *E. coli* is the recurring validation host for AI-designed parts, not an
  engineering target in itself (pp. 3, 6, 7, 8, 9):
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
- That article gives no strain designation, medium, temperature or induction condition for any of these
  (ingest observation).
- It also notes the limit this implies for the field: "most circuit-level advances have focused on
  transcriptional circuits validated in bacterial and yeast systems, while expansion into mammalian
  synthetic biology and post-transcriptional networks represents the next frontier"
  ([[kim-2026-genai-synbio]] p. 9).

### When its own DNA is the design target

[[du-2024-synthetic-promoter]] is the one source on this page that designs *E. coli*'s own regulatory
DNA rather than expressing something foreign in it (of the eight others, seven introduce heterologous
genes or pathways into it and [[yin-2024-dcpf1-glutamicum]] uses it only as a cloning host and gene
donor; ingest observation). Citations below are to that source (pp. 3–4, 7, 13–16).

- **Two roles, two strains.** K12 MG1655 supplies the data — 14,098 50 bp σ70 promoters with dRNA-seq
  expression levels, and 13,972 165 bp upstream regions — and is the genome the designs are checked
  against by [[blast]]; NEB 5-alpha is the host everything is built and measured in (pp. 3–4, 15).
- **The host is a measuring instrument here, not a factory.** The construct is engineered so that the promoter is
  the variable under test, and the source gives a reason for each part of it: a low-copy p15A origin "to ensure that the expression level of the
  reporter gene is not masked by the effect of gene copy numbers", a RiboJ insulator "to ensure that
  5′ end of every transcript are identical regardless the nature and effect of synthetic promoter",
  and a DT5 terminator upstream "to prevent the influence of upstream components" (p. 6).
- **What *E. coli* promoter grammar is taken to be**, as this source states it: conserved motifs at
  −10 (TATAAT) and −35, separated by "around 17 bp for better RNA polymerase binding", with σ70
  recognition assumed throughout (pp. 3–4). That is the whole of the biological knowledge the
  knowledge-based criteria encode.
- **A host-specific risk this source names and tests for:** homologous recombination. Designed
  promoters "shall be distinct from natural promoters as high level of sequence resemblance will
  increase the likelihood of homologous recombination" (p. 4) — a constraint that only arises because
  the sequence is going back into the organism it was learned from.
- **Assay conditions, in full:** LB with 50 µg/mL chloramphenicol, overnight culture diluted 1:100 and
  shaken 8 h, 200 µl per well of a 96-well plate, three biological replicates, sfGFP at 485/510 nm
  over OD₆₀₀ on a Varioskan FLASH. Temperature and shaking speed are not stated (pp. 15–16).
- **Result:** 24 of 24 designs functional, best at 119% of [[bba-j23119]] (p. 7). See
  [[multinomial-diffusion-model]].

### As a parts supplier and cloning host

In [[yin-2024-dcpf1-glutamicum]] it is not a chassis at all, and that is what makes the appearance
worth recording: *E. coli* is a **parts supplier** and a precedent (§1, p. 2; §3.1, p. 4; Tables 1–2,
pp. 2–3).

- **Two parts come out of its genome and go into [[corynebacterium-glutamicum]]:** [[soxs]], the
  324 bp transcription activator that was the one of five dCpf1 fusions strong in both directions
  (§3.2, p. 6; Fig. 1a, p. 4; ingest observation), and the feedback-resistant [[dahp-synthase]]
  *aroG*^S180^ (§3.3, p. 7).
- **It is the cloning host**, DH5α, for every plasmid in the study (Table 2, p. 3).
- **And it is the precedent for the method:** CRISPRa "has resolved this issue and has been
  successfully applied in *Escherichia coli* and yeast" (§1, p. 2) — the work that paper is porting
  into a different organism.
- **Nothing was produced in it.** No titer, no fermentation, no strain engineering; the organism
  contributes genes and prior art (ingest observation).

### Food-grade status, endotoxin and safety

- Its biosafety limit for food is stated plainly: although engineered strains "themselves are nontoxic,
  their Gram-negative bacterial nature means that their products are often accompanied by endotoxin
  contamination", so downstream processing "usually requires cell disruption and complex purification to
  meet food-grade safety standards" ([[guo-2026-milk-proteins]] §3.1, p. 8). See
  [[downstream-processing]].
- Recombinant [[collagen]] produced in this host nonetheless holds US GRAS approval (GRAS Notice (GRN)
  No. 1171), the notice naming *E. coli* K-12 S9188 ([[lu-2026-microbial-proteins]] §2.3.2, p. 9;
  reference list, p. 26). See [[gras]].
- Unlike [[bacillus-subtilis]] and [[komagataella-phaffii]], *E. coli* is not named among the
  well-characterised hosts in [[wu-2026-food-enzymes]]'s safety section, so that review does not
  discuss its genomic safety assessment (§5.2, p. 13; ingest observation).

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
| Titer of zeaxanthin | 722.46 | mg/L | *Escherichia coli*; strain not stated | not stated | glucose; dynamic promoter control; text gives 722 mg/L in fed-batch | [[chen-2020-terpenoid-flavor]] Table 2, p. 3 |
| Titer of 1,8-cineole | 653 (Table 2); 635 (text) | mg/L | *Escherichia coli*; strain not stated | not stated | batch process; ispA S81F; the two figures disagree, see the register | [[chen-2020-terpenoid-flavor]] Table 2, p. 3; §Translational…, p. 6 |
| Titer of linalool | 505 | mg/L | *Escherichia coli*; strain not stated | not stated | glucose; push and pull, increase GPP | [[chen-2020-terpenoid-flavor]] Table 2, p. 3 |
| Titer of viridiflorol | 25.7 | g/L | *Escherichia coli*; strain not stated | not stated | carbon source not printed; transcription and translation control | [[chen-2020-terpenoid-flavor]] Table 2, p. 3 |
| Titer of bisabolol | 9.1 | g/L | *Escherichia coli*; strain not stated | not stated | glycerol; in situ recovery into vegetable oil | [[chen-2020-terpenoid-flavor]] Table 2, p. 3 |
| Titer of β-carotene | 2 | g/L | *Escherichia coli*; strain not stated | not stated | glucose; CRISPR-Cas9 genome editing; text says fed-batch | [[chen-2020-terpenoid-flavor]] Table 2, p. 3; §Genomic…, p. 7 |
| Titer of lycopene | 1500 | mg/L | *Escherichia coli*; strain not stated | not stated | glucose; multidimensional heuristic process | [[chen-2020-terpenoid-flavor]] Table 2, p. 3 |
| Titer of cubebol | 497 | mg/L | *Escherichia coli*; strain not stated | not stated | glycerol; synthase from *Coniophora puteana* | [[chen-2020-terpenoid-flavor]] Table 2, p. 3 |
| Titer of astaxanthin | 432.82 | mg/L | *Escherichia coli*; strain not stated | not stated | glycerol; genome modification, enzyme engineering, plasmid stability | [[chen-2020-terpenoid-flavor]] Table 2, p. 3 |
| Titer of α-ionone | 480 | mg/L | *Escherichia coli*; strain not stated | not stated | glucose; multidimensional heuristic process | [[chen-2020-terpenoid-flavor]] Table 2, p. 3 |
| Titer of β-copaene | 215 | mg/L | *Escherichia coli*; strain not stated | not stated | glycerol; synthase from *Coniophora puteana* | [[chen-2020-terpenoid-flavor]] Table 2, p. 3 |
| β-Carotene improvement by iterative CRISPR-Cas9 engineering | 7.5 → 212 | mg/L | *Escherichia coli*; strain not stated | not stated | batch; 33 genomic targets, >100 modification combinations | [[chen-2020-terpenoid-flavor]] §Genomic…, p. 7 |
| β-Carotene content increase from Almgs plus membrane lipid pathways | 2.7 | -fold | *Escherichia coli*; strain not stated | not stated | intracellular membrane vesicles induced | [[chen-2020-terpenoid-flavor]] §Genomic…, p. 8 |
| Amorphadiene titer increase from efflux transporter expression | more than 3 | -fold | *Escherichia coli*; strain not stated | not stated | tolC with macAB, emrAB or emrKY | [[chen-2020-terpenoid-flavor]] §Genomic…, p. 8 |
| Relative activity of the best AI-generated promoter | 119 | % of [[bba-j23119]] | *Escherichia coli* NEB 5-alpha | microplate | LB + 50 µg/mL chloramphenicol, 1:100 dilution, 8 h, 200 µl/well, triplicates, sfGFP 485/510 nm over OD₆₀₀; temperature not stated | [[du-2024-synthetic-promoter]] p. 7 |
| Functional fraction of AI-generated promoters tested | 100 | % (24 of 24) | *Escherichia coli* NEB 5-alpha | microplate | as above; candidates pre-ranked by a CNN expression predictor | [[du-2024-synthetic-promoter]] p. 7 |
| Sequences in the 50 bp σ70 promoter benchmark | 14,098 | sequences | *Escherichia coli* K12 MG1655 | in silico | dRNA-seq expression levels; from Thomason et al. | [[du-2024-synthetic-promoter]] p. 3 |
| Sequences in the 165 bp upstream-region benchmark | 13,972 | sequences | *Escherichia coli* K12 MG1655 | in silico | RNA-seq expression levels; 165 bp upstream of annotated start codons; from Johns et al. | [[du-2024-synthetic-promoter]] p. 4 |

The remaining *E. coli* terpenoid titers from this review are on the product pages and in
[[chen-2020-terpenoid-flavor]]'s Quantitative Results; none of them carries a temperature, pH, medium,
mode or time, so they are not comparable with one another or with the protein titers above (§7.7).

The protein titres above and the metabolite titres from [[li-2024-phenolic-acids]] and
[[chen-2020-terpenoid-flavor]] measure different
kinds of product in different units of merit and under conditions the sources mostly leave unstated, so
they are not comparable with one another (§7.7; ingest observation).

## Agreements & Contradictions

- [[contradictions#cineole-titer-text-vs-table-chen-2020]]: contradiction (within one source); status open

Register entries that involve this page:

- [[contradictions#figure-4-dsbc-labelled-kinase]]: contradiction (within one source, minor); status open
- [[contradictions#human-alphas1-casein-deprioritized-then-featured]]: tension (within one source); status open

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
- **produces** [[terpenoid]]s through the [[methylerythritol-phosphate-pathway]]: [[limonene]],
  [[geraniol]], [[linalool]], [[1-8-cineole]], [[alpha-ionone]], [[beta-ionone]], [[beta-copaene]],
  [[cubebol]], [[bisabolol]], [[viridiflorol]], [[lycopene]], [[beta-carotene]], [[zeaxanthin]],
  [[astaxanthin]] ([[chen-2020-terpenoid-flavor]])
- **uses** [[crispr-cas9]], [[membrane-engineering]], [[in-situ-product-recovery]],
  [[multidimensional-heuristic-process]] in [[chen-2020-terpenoid-flavor]]
- **contrasts-with** [[saccharomyces-cerevisiae]] a second way in [[chen-2020-terpenoid-flavor]]: the
  bacterial [[methylerythritol-phosphate-pathway]] against the eukaryotic [[mevalonate-pathway]], and
  the difficulty of expressing membrane-bound [[cytochrome-p450]] enzymes here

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
- [[chen-2020-terpenoid-flavor]] (`12 terpenoid flavor and fragrance.pdf`): §Pathway Design, p. 2;
  §Diversification of Terpenoid Structures, pp. 3–4; §Transcriptional Control, p. 5;
  §Translational and Post-Translational Control…, pp. 6–7; §Genomic and Strain Optimization,
  pp. 7–8; Table 2, p. 3; Figs. 1–3, pp. 2, 4
- [[du-2024-synthetic-promoter]] (`15 synthetic promoter e.coli.pdf`): §AI-assisted promoter design process…, pp. 3–4; §MDM generates sequences capturing essential biological features of high quality, p. 4; §MDM-generated promoters show high in vivo validation rate, p. 7; key resources table, p. 11; §Construction of recombinant plasmid and §Sample preparation, p. 15; §Intensity measurement, pp. 15–16; Fig. 4, p. 8
- [[yin-2024-dcpf1-glutamicum]] (`16 rewiring metabolic flux crispr.pdf`): §1. INTRODUCTION, p. 2; §2.1, p. 3; §3.1, p. 4; §3.3, p. 7; Tables 1–2, pp. 2–3; Fig. 1a, p. 4
