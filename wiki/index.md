---
title: "Wiki Index"
type: meta
aliases: ["catalog"]
sources: []
created: 2026-10-16
updated: 2026-10-27
---

# Wiki Index

A catalog of every page in the wiki. The schema is in `CLAUDE.md` and `.claude/skills/wiki-*`.
Extraction folders (`extracted/`) are not pages and are not listed; each source page links its own.

## Meta
- [[log]]: Append-only record of operations.
- [[contradictions]]: Register of contradictions, tensions and open questions between sources.

## Sources
- [[chen-2020-terpenoid-flavor]]: *Metabolic Engineering Strategies for Sustainable Terpenoid Flavor
  and Fragrance Synthesis* (2020). Review of how E. coli and S. cerevisiae are engineered to make
  flavour and fragrance terpenoids: four routes to the C5 precursors compared on energetics, then
  transcriptional, translational and genomic tools, then 34 published titers. The wiki's earliest
  source, and one of three that engineer organisms without a computational model.
- [[xiao-2025-ml-omics]]: *Recent Advances in Integrating Machine Learning with Omics Approaches in Food
  Science and Nutrition Research* (2025). Review of classical and deep ML on omics data for food composition,
  quality, safety, flavour and personalised nutrition, with a guide to data-quality and interpretability problems.
- [[wu-2026-food-enzymes]]: *From evolution to rational design: AI-driven engineering of safe and highly
  efficient food enzymes* (2026). Review joining sequence-based, structure-based and de novo computational
  design of food enzymes with safety and regulatory assessment.
- [[steuer-2026-bitter-peptides]]: *De novo design and experimental characterization of bitter peptides*
  (2026). A language model generates peptides, a graph network classifies them bitter or not, and a human
  panel tests 31 of them; 25 were classified correctly.
- [[kim-2026-genai-synbio]]: *Generative AI for synthetic biology: Designing biological parts, circuits,
  and genomes* (2026). Perspective on generative design level by level — proteins, RNA and DNA elements,
  circuits, genomes — arguing that data, biological context and experimental validation, not model
  architecture, are the binding constraints. The methods source behind this wiki's food-facing papers;
  it contains no food content itself.
- [[guo-2026-milk-proteins]]: *Toward Rational Design of Precision-Fermented Milk Proteins: Integrating
  Cross-Species Selection, Post-Translational Modification, and AI Optimization* (2026). Review of
  precision fermentation for caseins, α-lactalbumin, β-lactoglobulin and lactoferrin: which species'
  sequence to choose, which post-translational modifications a microbial host cannot supply, and where
  AI actually helps. Argues that titer is no longer the limiting step — fidelity, downstream processing
  and scale-up are.
- [[lu-2026-microbial-proteins]]: *Microbial Production of Alternative Proteins for Food
  Applications: Advances, Industrial Challenges, and Regulatory Status* (2026). Review of precision
  fermentation across six protein classes, from soy leghemoglobin and sweet proteins to collagen,
  enzymes and silk, with the enabling technologies, the safety and nutrition challenges, and a
  jurisdiction-by-jurisdiction account of novel-food authorization.
- [[khan-2026-water-kefir]]: *Water kefir as a paradigm for multi-omics and genome-scale metabolic
  modelling in fermented food* (2026). Review arguing that water kefir is simple enough to model and
  rich enough to be worth modelling: a census of its omics studies, a roadmap for an integrated
  multi-omics study, and a six-step workflow for designing a minimal synthetic community to replace
  the grain inoculum. The wiki's second traditional-fermentation source, and the first to treat a
  microbial community as the thing being designed and regulated.
- [[li-2026-baijiu-yeasts]]: *Screening and Identification of Ester-Producing Strains From Fengxiang
  Taibai Baijiu Fermentation: Machine Learning-Assisted Evaluation Under Ethanol-Acetic Acid Co-Stress*
  (2026). 156 yeasts isolated from a baijiu fermentation; seven ester-producing *W. anomalus* strains
  profiled under ethanol, acetic acid and inoculum stress; an XGBoost model (R² 0.89) ranks strains and
  picks a 14%–16% inoculum. The wiki's first traditional-fermentation source.
- [[du-2024-plm4alg]]: *pLM4Alg: Protein Language Model-Based Predictors for Allergenic Proteins and
  Peptides* (2024). Five allergenicity classifiers pairing ESM-2 embeddings with a small CNN, on a
  balanced 16 058-sequence set; accuracy rises monotonically with embedding width from 93.4% to
  95.1%, and the models accept sequences with missing or nonstandard residues. The wiki's source for
  what a larger protein language model is worth on a downstream task.
- [[yin-2024-dcpf1-glutamicum]]: *Rewiring Metabolic Flux in Corynebacterium glutamicum Using a
  CRISPR/dCpf1-Based Bifunctional Regulation System* (2024). A dead Cpf1 fused to the *E. coli*
  activator SoxS represses or activates a gene depending only on where its crRNA binds; ten targets
  regulated in one strain raised shikimic acid 27-fold, and a six-target strain raised L-serine
  10-fold. The wiki's first source
  that rewires a pathway without touching the genome — and it reports no titer.
- [[du-2024-synthetic-promoter]]: *Synthetic promoter design in Escherichia coli based on
  multinomial diffusion model* (2024). A discrete diffusion model generates 50 bp *E. coli*
  promoters and is benchmarked against two other diffusion models and a WGAN on six criteria; 24
  designs were built and all 24 worked, the best at 119% of BBa_J23119. The wiki's first primary study of
  generative **DNA** design — [[steuer-2026-bitter-peptides]] and [[ren-2026-protein-generation]] came
  first for peptides and proteins — and its first *in vivo* test of fully *de novo* DNA.
- [[li-2024-phenolic-acids]]: *Recent Advances in Microbial Metabolic Engineering for Production of
  Natural Phenolic Acids* (2024). Review of microbial cell factories for the fourteen phenolic acids:
  precursor supply into the shikimate pathway, one engineered branch per acid, and dynamic regulation
  against product toxicity. The wiki's first source on small-molecule production, and one of three that
  engineer organisms without a computational model.
- [[shi-2026-ai-enzyme-engineering]]: *Artificial Intelligence-Driven Enzyme Engineering from Structural
  Prediction to De Novo Design* (2026). Review of AI across prediction, redesign and de novo design of
  enzymes, with seventeen engineered cases and a benchmark table. Its thesis is the decoupling of
  structural accuracy from functional realization: folding succeeds, catalysis does not.
- [[ullah-2026-enzyme-engineering]]: *Enzyme Engineering: From Classical Strategies to AI-Driven
  Biocatalyst Design* (2026). Review setting the classical methods beside the AI ones, with a six-strategy
  comparison, a twelve-tool table, and two autonomous DBTL platforms that reached their gains while
  searching 1–2% of the space. States the food constraints AI-designed enzymes must meet: GRAS-equivalent
  approval, 4–50 °C, and real food matrices.
- [[ren-2026-protein-generation]]: *De novo functional protein sequence generation: overcoming data
  scarcity through regeneration and large language models* (2026). Research article introducing ProteinRG,
  a two-stage model that generates an ESM-2 representation from Gene Ontology labels before the sequence,
  so functional proteins can be designed from small datasets. Cases: lysozyme and malate dehydrogenase.
  The wiki's first research article on generative protein design — and it reports no experiment.

## Entities

### Enzymes
- [[4-hydroxybenzoate-hydroxylase]]: PobA; its Y385F/T294A variant switches the reaction from 4-HBA to gallic acid.
- [[alpha-amylase]]: Second most produced enzyme class globally; made at 3806.7 U/mL in *B. subtilis* and 25,000 U/mL in *P. pastoris*.
- [[alpha-galactosidase]]: Degrades soybean oligosaccharides; mutants screened from an AlphaFold model plus MD.
- [[amidase]]: Loop-flexibility case: the I97L/G195A variant gained 6.2-fold catalytic activity.
- [[amine-transaminase]]: Two AI-engineered transaminase cases; one raised conversion from 4% to 95% at 20 mM substrate.
- [[asparaginase]]: Discovery target of the ESM-1b pipeline ESM-Ezy; also a docking and MD application.
- [[beta-galactosidase]]: Engineered for galactooligosaccharide production; 4.8-fold kcat/Km and 47.9% GOS yield.
- [[beta-glucosidase]]: Bgl3A, redesigned for substrate affinity; catalytic efficiency up 1.4-2.3-fold.
- [[carbonyl-reductase]]: Transition-zone redesign (EaSDR6) that improved thermal stability and activity together.
- [[carotenoid-cleavage-dioxygenase]]: Cleaves carotenoids to the C13 ionones; the limiting step for apocarotenoids in both platform hosts.
- [[cas12a]]: Cpf1; its dead form dCpf1, plus five C-terminal activator fusions, is the scaffold of CRISPR transcriptional regulation.
- [[cellobiose-2-epimerase]]: Flexible loop exchange widened the active-site entrance (variants RmC and StC).
- [[cellulase]]: Target of ML discovery (MCIC) and of optimal pH and temperature prediction.
- [[chymosin]]: The cheese protease, expressed in *P. pastoris* under methanol-free glycolytic promoters; its titer is printed only as `N.D.`
- [[cytochrome-p450]]: Oxidizes inert terpene skeletons; hard to express in E. coli, so yeast is preferred.
- [[d-amino-acid-oxidase]]: Ancestral sequence reconstruction raised both half-life and melting temperature.
- [[dahp-synthase]]: The feedback-controlled entry step of the shikimate pathway; AroG S180F raised shikimate 85%.
- [[deoxynivalenol-degrading-enzyme]]: Ancestral Anc216 and its mutant Anc216_M5, 16.3 degrees C gain in T50.
- [[ene-reductase]]: Pocket reshaping (SeER) inverted stereoselectivity and gave a 358-fold kcat/Km gain.
- [[formate-dehydrogenase]]: Steric-hindrance case: P68G eased substrate entry for 11% more activity.
- [[glucose-oxidase]]: Biosensing and food manufacturing case; rational design plus directed evolution.
- [[glutamic-acid-decarboxylase]]: CpHMD found its salt-bridge switch; the designed mutant gained 43.5-fold efficiency.
- [[glutaminase]]: Consensus design plus stability prediction gave mPG-5M, 55.1-fold half-life at 60 degrees C.
- [[glycoside-hydrolase]]: Classified by the CNN DeepGH, whose motif attributions then guided mutant design.
- [[glycosyltransferase]]: Ancestral UGTAn85 for green biocatalysis; GT1 enzymes as ML discovery targets.
- [[halide-methyltransferase]]: Engineered by dynamic cross-correlation network analysis of distal sites.
- [[hmg-coa-reductase]]: The reductase step of the mevalonate pathway, and one of its four rate-limiting enzymes.
- [[ispg]]: The [4Fe-4S] bottleneck of the nonmevalonate pathway; its product HMBPP is cytotoxic.
- [[l-rhamnose-isomerase]]: Rare-sugar (D-allose) synthesis; loop redesign gave 5.7-fold longer half-life at 75 °C.
- [[lipase]]: Deep-learning annotation target, disulfide-engineering case, and MD test case.
- [[lysozyme]]: Antimicrobial enzyme reaching 2340 mg/L in *P. pastoris*; GRAS, but still labelled "egg white lysozyme" for allergen reasons.
- [[malate-dehydrogenase]]: ProteinGAN's demonstration enzyme: 24% of generated variants were active.
- [[maltogenic-amylase]]: Pro-PRIME variant V296F/K418I; anti-staling at a lower dose than wild type.
- [[mannanase]]: From A. niger CBS513.8; virtual saturation mutagenesis gave mut5, 70% more thermostable.
- [[nattokinase]]: Two disulfide variants gained both half-life and specific activity.
- [[nitrilase]]: Substrate-channel and steric redesign for aliphatic nitrile synthesis.
- [[pectin-lyase]]: S514D/S538E for acidic juice; 8.39-fold orange juice transmittance.
- [[pectinase]]: Deep-learning-guided engineering improved its catalytic performance; the application named is tobacco, not food.
- [[pet-hydrolase]]: 400+ candidates found in metagenomes by ML-guided discovery, over 200 validated active.
- [[phenylalanine-ammonia-lyase]]: PAL, the phenylalanine-branch counterpart; 6.9 g/L cinnamic acid.
- [[phytase]]: LpPH from L. plantarum; disulfide engineering raised the optimum by 15 degrees C.
- [[prenyltransferase]]: Condenses IPP and DMAPP into GPP, FPP and GGPP, so it sets the product class.
- [[protease]]: Structure-guided variant M84 for high-acid fruit systems; 85 to 92 degrees C.
- [[protein-glutaminase]]: Engineered for soy protein in plant-based meat by simulating high-pressure food processing; 4.28-fold specific activity.
- [[pullulanase]]: G692M from three stability predictors; Tm up 3.8 degrees C, half-life 2.1-fold.
- [[superoxide-dismutase]]: Food antioxidant; consensus design doubled its half-life at 80 °C.
- [[terpene-synthase]]: Cyclizes prenyl precursors into terpenes; low activity and unpredictable from sequence.
- [[transglutaminase]]: TGm1 from S. mobaraensis; the E28T variant gained 23.7% activity.
- [[tyrosine-ammonia-lyase]]: TAL, the gateway from tyrosine to p-coumaric acid and the hydroxycinnamic family.
- [[xylanase]]: Ancestral TmxN3 (half-life 55 to 330 min at 100 degrees C) and disulfide-engineered rMxylcd.
- [[zearalenone-degrading-enzyme]]: ZD7, mined by the graph network CACLENS; over 80% ZEN degraded in wheat flour.
### Organisms & strains

- [[aspergillus-niger]]: Filamentous fungus: donor of the engineered mannanase (strain CBS513.8) and a 1.02 g/L human-lactoferrin expression platform.
- [[aspergillus-oryzae]]: Filamentous host for glycosylated taste proteins (miraculin, curculin, both at 2 mg/L) and an industrial lipase.
- [[bacillus-megaterium]]: Secretes spider silk via the Sec pathway at about 100 mg/L; secretion here relieves product toxicity, not just purification.
- [[bacillus-subtilis]]: Bacterial production host for food enzymes and milk proteins; secretion and glycosylation constraints, a genome-reduced strain.
- [[bifidobacterium-aquikefiri]]: Water kefir Bifidobacterium; linked to mannitol production and a member of reported SynComs.
- [[brettanomyces-bruxellensis]]: Non-conventional water kefir yeast; a SynCom member and a hard case for GEM reconstruction.
- [[brevibacillus-choshinensis]]: Secretes Rec1 resilin at 530 mg/L regardless of signal peptide, with column-free purification.
- [[corynebacterium-glutamicum]]: Food-grade, endotoxin-free secretory host; has made β-lactoglobulin, but at low titer.
- [[escherichia-coli]]: Bacterial production host for enzymes, designed DNA parts and milk proteins (αs1-casein up to 1.45 g/L); codon usage constrains inverse folding.
- [[kluyveromyces-lactis]]: Yeast host of a 107 mg/L brazzein process, a sixth of what *P. pastoris* reaches for the same protein.
- [[kluyveromyces-marxianus]]: Holds the review's highest hemoglobin titer, 7270 mg/L intracellular, at the cost of cell disruption.
- [[komagataella-phaffii]]: Yeast production host (Pichia pastoris in one source); the review's highest lactoferrin and α-lactalbumin titres.
- [[lacticaseibacillus-paracasei]]: Cheese-fermentation strain SMN-LBK; integrated metabolomics and transcriptomics of its flavour metabolism.
- [[lactobacillus-plantarum]]: Source of the phytase gene LpPH.
- [[liquorilactobacillus-hilgardii]]: Water kefir LAB linked by functional metagenomics to mannitol production from fructose.
- [[liquorilactobacillus-hordei]]: Water kefir LAB whose removal from a SynCom markedly raised gluconic acid.
- [[listeria-monocytogenes]]: Foodborne pathogen; transcriptomics under lactic acid stress found plasmid genes upregulated.
- [[nicotiana-benthamiana]]: Plant host used as a green bioreactor; lactoferrin at 40 µg/g with antibacterial activity confirmed.
- [[nicotiana-tabacum]]: Tobacco chloroplast expression of α-lactalbumin, including from freeze-dried chloroplasts.
- [[pseudomonas-putida]]: KT2440, the review's industrial platform for aromatics and lignin-derived feedstocks.
- [[saccharomyces-cerevisiae]]: Yeast host for milk proteins and for testing DL-designed promoters; the baker's-yeast fed-batch example is linked here as background.
- [[streptomyces-mobaraensis]]: Source of the glutamine transaminase TGm1.
- [[trichoderma-reesei]]: GRAS filamentous fungus with direct secretion; a leading high-titer chassis for β-lactoglobulin and lactoferrin.
- [[wickerhamomyces-anomalus]]: Ester-producing baijiu yeast; seven wild isolates, F12D-38 the most stress-tolerant (+15.0% total volatiles).
- [[yarrowia-lipolytica]]: Yeast host of the 447-variant XPR2-presignal library whose ML-decoded signal peptides raised extracellular NanoLuc activity up to 2.91-fold.
- [[zygotorulaspora-florentina]]: Non-conventional water kefir yeast; half of a demonstrated LAB-yeast mutualism.
- [[zymomonas-mobilis]]: Water kefir bacterium present in all nine reported SynCom designs.

### Genes & proteins
- [[alpha-lactalbumin]]: Small calcium-binding whey protein; with β-lactoglobulin, the most tractable precision-fermentation target.
- [[alpha-s1-casein]]: The calcium-sensitive casein scaffold; human and bovine forms differ in length, cysteines and phosphorylation.
- [[aptamer]]: Short structured RNA that binds a ligand; an early target of generative RNA design.
- [[bba-j23119]]: The strongest reported constitutive *E. coli* promoter; the denominator of every in vivo number in the MDM paper.
- [[beefy-meaty-peptide]]: The umami example: 3160 mg/L in *B. subtilis* against 160 mg/L in *P. pastoris*.
- [[beta-casein]]: The most abundant casein; cheap to extract, so a weak fermentation target, yet the best-compared recombinant casein.
- [[beta-lactoglobulin]]: Lipocalin β-barrel of ruminant whey, absent from human milk; a major dairy allergen and an easy expression target.
- [[brazzein]]: 54-amino-acid sweet protein, 500–2000× sucrose; 639.11 mg/L in 5-L bioreactors; GRAS 2024, unauthorized in the EU.
- [[casein]]: The micellar scaffold protein family; low folding burden, but function depends on multisite phosphorylation.
- [[cis-regulatory-element]]: Promoters, enhancers, silencers and insulators; the DNA design target class.
- [[collagen]]: Highest titer in the review, 13,600 mg/L in *E. coli* at a controlled growth rate; gelatin's food functions are covered here.
- [[curculin]]: Glycosylated dimer that sweetens and modulates sourness; 2.0 mg/L, needing subunit coexpression and UPR modulation.
- [[elastin-like-polypeptide]]: Designed repeat biopolymer; the only result carried to 200-L and 500-L vessels, above 5000 mg/L.
- [[enhancer]]: Distal regulatory element acting over up to 100 kb; designed cell-type-specifically by CODA.
- [[hemoglobin]]: The coloring-protein family, seven source variants in four hosts; every gain comes from heme supply, not the globin.
- [[lactoferrin]]: Iron-binding glycoprotein needing 17–19 disulfide bonds and N-glycosylation; the hardest target and the best business case.
- [[messenger-rna]]: Coding RNA with 5' UTR, CDS and 3' UTR; designed end to end by GEMORNA.
- [[miraculin]]: Taste-modifying glycoprotein that turns sour sweet below pH 6.5; 2 mg/L in *A. oryzae*.
- [[monellin]]: Sweet protein, ~3000× sucrose; its single-chain variant reaches 2620–2710 mg/L, the highest of the sweet proteins.
- [[myoglobin]]: Coloring protein produced in yeast and *C. glutamicum*; gave a 3.5-fold colour gain in plant-based patties.
- [[opencrispr-1]]: The best-performing Cas9-like effector generated by a fine-tuned protein language model.
- [[phycocyanin]]: The blue coloring protein: 3520 mg/L as recombinant allophycocyanin in *E. coli*, or 70 mg/L per day phototrophically.
- [[promoter]]: Core regulatory element for transcription; the most-designed DNA part in the literature surveyed here.
- [[resilin-like-protein]]: Elastic, photocrosslinkable protein at 530 mg/L; food uses are prospective.
- [[ribosome-binding-site]]: Bacterial translation-initiation element designed by CNN-guided GANs.
- [[ribozyme]]: Catalytic RNA; de novo designs have shown validated catalytic and aminoacylation activity.
- [[rna-toehold-switch]]: RNA sensor that exposes a ribosome binding site on target hybridization; designed de novo by a WGAN.
- [[signal-peptide]]: The sequence that decides secretion; screened from libraries and now designed generatively.
- [[silk-protein]]: Spidroins to 1112.2 mg/L in *E. coli*; sericin and fibroin are the food-packaging route.
- [[soxs]]: The *E. coli* activator that, fused to dCpf1, is the only one of five good at both repressing and activating.
- [[soy-leghemoglobin]]: The most-approved precision-fermentation protein: approved in five jurisdictions, pending in the EU.
- [[tas2r]]: The bitter taste receptor family whose constrained pockets motivate the short-motif hypothesis.
- [[thaumatin]]: The only sweet protein approved in both the US and the EU; 300 mg/L in *P. pastoris*.
- [[untranslated-region]]: Untranslated mRNA flank; 5' UTR design is one of the few well-characterized generative RNA contexts.
### Compounds & metabolites
- [[1-8-cineole]]: C10 monoterpene ether; the titer its own source gives twice, as 635 and 653 mg/L.
- [[3-4-dihydroxyphenylacetic-acid]]: Reached from 4-HPA by HpaBC; 1.86 g/L, still too low for industry.
- [[3-hydroxybenzoic-acid]]: From chorismate via Hyg5; 2.2 g/L, and a 5.3-fold gain from a two-strain coculture.
- [[4-hydroxybenzoic-acid]]: Typical phenolic acid; 36.6 g/L in growth-arrested C. glutamicum despite its toxicity.
- [[4-hydroxyphenylacetic-acid]]: 25.4 g/L after plasma mutagenesis, ALE and genome shuffling; quorum sensing added 46.4%.
- [[acetic-acid]]: One of water kefir's two major acids; functionally redundant across the community.
- [[alpha-ionone]]: C13 apocarotenoid; 50-100 tons of raspberries per gram by extraction, 480 mg/L by fermentation.
- [[astaxanthin]]: C40 ketocarotenoid; raised 2-fold by fusing its two modifying enzymes to a membrane transporter.
- [[beta-carotene]]: C40 carotenoid; 33 CRISPR targets took it from 7.5 mg/L to 2 g/L, and it ruptures E. coli membranes.
- [[beta-copaene]]: C15 sesquiterpene found by screening fungal synthases in a precursor-rich E. coli strain.
- [[beta-farnesene]]: C15 sesquiterpene; 130 g/L in 200 000 L bioreactors, the wiki's largest terpenoid titer.
- [[beta-ionone]]: C13 apocarotenoid from beta-carotene; CCD engineering raised it 4-fold.
- [[biogenic-amine]]: An undesired fermentation product a designed community is specified to avoid.
- [[bisabolol]]: C15 sesquiterpene alcohol; 9.1 g/L, with >98% recovered into vegetable oil during the run.
- [[caffeic-acid]]: Three routes from tyrosine; cofactor recycling gave 5.5 g/L, and 7.9 g/L is the stated record.
- [[cinnamic-acid]]: The unsubstituted hydroxycinnamic parent, made from phenylalanine by PAL.
- [[cubebol]]: C15 sesquiterpene alcohol, 497 mg/L, drawn nowhere in its own source's figure.
- [[deoxynivalenol]]: Mycotoxin degraded by ancestral-reconstructed enzymes.
- [[dextran]]: The exopolysaccharide the water kefir grain matrix is built from.
- [[dimethylallyl-pyrophosphate]]: One of the two C5 building blocks of every terpenoid; only two routes make it directly.
- [[ethyl-acetate]]: The dominant fruity ester of Fengxiang baijiu and the unit of total esters; peaks at moderate acid and ethanol stress.
- [[farnesyl-pyrophosphate]]: The C15 prenyl precursor, plentiful enough that sesquiterpenoids reach near-theoretical yields.
- [[ferulic-acid]]: The only precursor for vanillin that EU and US rules accept as nature-identical; SAM-limited.
- [[gallic-acid]]: From protocatechuic acid by a PobA double variant; 1.3 g/L de novo.
- [[gentisate]]: The least-developed member; 365 mg/L from a P. chlororaphis strain.
- [[geraniol]]: C10 monoterpene alcohol; nine natural synthases differ more than tenfold in the titer they give.
- [[geranyl-pyrophosphate]]: The C10 prenyl precursor whose scarcity holds back every monoterpenoid.
- [[geranylgeranyl-pyrophosphate]]: The C20 precursor to the carotenoids; the second scarce prenyl pool.
- [[isopentenyl-pyrophosphate]]: The other C5 building block; its accumulation is itself toxic.
- [[l-serine]]: Amino acid raised 10-fold in *C. glutamicum*; the clearest case that blocking a degradation exit beats feeding an entrance.
- [[lactic-acid]]: Water kefir's other major acid, and the measurable the designed communities fell short on.
- [[limonene]]: Citrus monoterpene; inhibits yeast growth at 60 mg/L, which is why tolerance had to be evolved.
- [[linalool]]: C10 monoterpene alcohol used in perfumery; 505 mg/L, the one titer both of its source's tables agree on.
- [[lycopene]]: C40 carotenoid engineered five different ways; storage capacity, not flux, limits it.
- [[mannitol]]: Sugar alcohol from fructose; the review's one worked species-to-metabolite link.
- [[neryl-pyrophosphate]]: The cis isomer of GPP, used to build monoterpenoid routes the host cannot compete with.
- [[p-coumaric-acid]]: Hub compound and precursor-balance showcase; 12.5 g/L once E4P and PEP were balanced.
- [[phenylacetic-acid]]: 0.77 g/L by fermentation, 11.6 g/L by a five-enzyme whole-cell cascade.
- [[protocatechuic-acid]]: The review's best-produced compound, 82.7 g/L in growth-arrested C. glutamicum.
- [[s-adenosylmethionine]]: The methyl donor whose scarcity is the rate-limiting step for ferulic and vanillic acid.
- [[salicylic-acid]]: 11.5 g/L from glucose; its glucoside is the review's glycosidation example.
- [[shikimic-acid]]: The aromatic-amino-acid precursor; raised 27-fold by transcriptional regulation, with no titer reported anywhere in the wiki.
- [[short-chain-fatty-acid]]: Acetic, propionic and butyric acids from microbial fibre fermentation; low in diabetes.
- [[vanillic-acid]]: Flavour ingredient and vanillin precursor; over 95% yield from ferulic acid by deleting vanAB.
- [[vanillin]]: 20,000 tons a year; toxic to yeast at 0.5 g/L, tolerated at 25 g/L as its glucoside.
- [[viridiflorol]]: C15 sesquiterpene; 25.7 g/L at 0.22 g/g glucose, the one near-theoretical yield in its source.
- [[zearalenone]]: Mycotoxin degraded by ZD7, with its metabolite alpha-ZOL.
- [[zeaxanthin]]: C40 xanthophyll; doubled by letting FPP-responsive promoters balance its own pathway.
### Substrates & ingredients

- [[daqu]]: Traditional baijiu starter for saccharification and fermentation; source of the ester-producing yeasts.
- [[dietary-fiber]]: The main dietary lever on the gut microbiota; effects depend on the individual's microbes.
- [[lignin]]: The renewable aromatic feedstock; its released acids work far better than the depolymerized polymer.
- [[water-kefir-grains]]: The dextran matrix and microbial consortium used as water kefir's inoculum.
- [[whey-protein]]: The whey fraction as an ingredient: α-lactalbumin and β-lactoglobulin, hard to separate from each other.

### Food products

- [[baijiu]]: Chinese distilled spirit, twelve aroma types; Fengxiang Taibai type made by 30-day pit solid-state fermentation.
- [[beer]]: Subject of a 250-beer flavour model; reformulated beers scored 12.7% higher in blind tests.
- [[cultivated-meat]]: Cultured animal cells: the sibling category, and the one that sets the FDA/USDA jurisdictional split.
- [[milk]]: The review's most worked example of ML for spoilage, adulteration, grading and composition.
- [[olive-oil]]: Standard authentication case: SVM for adulteration, NMR with PCA and RF for varieties.
- [[plant-based-meat]]: Where most of these proteins end up; also the review's main microbial-safety and shelf-life case.
- [[water-kefir]]: Plant-based fermented beverage; the review's paradigm for modelling a food community.
- [[wine]]: Aroma (ANN), origin (GC-MS with PCA) and sensory-score (XGBoost) prediction.

### Processes

- [[cell-free-protein-synthesis]]: Lysate-based coupled transcription–translation for rapid prototyping, AI-guided DBTL yield gains, and validation of designed parts.
- [[downstream-processing]]: Recovery from a crowded broth; 45%–92% of production cost, and mostly documented only in patents.
- [[fed-batch-fermentation]]: Fermentation with substrate feeding; ML- and Bayesian-optimised feeding; one Table 1 milk-protein row (12 L) names the mode.
- [[fermentation-scale-up]]: Laboratory to industrial, where gradients in oxygen, substrate, pH and temperature drive metabolic drift.
- [[in-situ-product-recovery]]: An organic overlay that captures a volatile product as it is secreted, relieving toxicity.
- [[ion-exchange-chromatography]]: Charge-based capture; high purity for lactoferrin, poor recovery for the rest.
- [[isoelectric-precipitation]]: Cheap casein-selective recovery near pH 4.5, trading purity for cost.
- [[precision-fermentation]]: Expressing a milk protein in a microbial or fungal host to get a molecularly identical product.
- [[solid-state-fermentation]]: Fermentation on moist solid grain; baijiu pits and a 20 kg jar simulation profiled one factor at a time, then ML-guided.
- [[tangential-flow-filtration]]: Standard clarification step; vibro membrane filtration beat hollow fiber on recovery at equal loading.
- [[ultrafiltration]]: Size-based separation that mannan defeats, used to fractionate the two whey proteins.

### Pathways

- [[heme-biosynthesis-pathway]]: The most-engineered pathway in the wiki: every globin titer turns on heme supply and loss.
- [[isoprenoid-alcohol-pathway]]: Two artificial routes that phosphorylate a fed alcohol; the most carbon-efficient and the least sustainable.
- [[methylerythritol-phosphate-pathway]]: The bacterial route to both C5 precursors; will not transplant into yeast.
- [[mevalonate-pathway]]: The eukaryotic route from acetyl-coA to IPP, and the one that transplants well.
- [[pentose-phosphate-pathway]]: Supplies erythrose-4-phosphate; a heterologous phosphoketolase diverts more flux to it.
- [[shikimate-pathway]]: Where every phenolic acid starts; its PEP and E4P supply and its feedback controls are the targets.
- [[unfolded-protein-response]]: The ER stress-signalling pathway that limits secretion, and the engineering target that relieves it.

### Analytical methods
- [[16s-rrna-gene-sequencing]]: Marker-gene profiling of gut microbes; sparse, limited taxonomic resolution.
- [[duo-trio-test]]: Discrimination test against a reference; the procedure behind every taste threshold.
- [[electronic-nose]]: Odour sensor array; with PCA and HCA it separated pig breeds; fused with e-tongue for flavour.
- [[gc-ms]]: Volatile profiling feeding ML for wine aroma, rice origin and baijiu yeast screening (HS-SPME); instrument biases noted.
- [[genomics]]: Host genotype, raw-material authentication and microbial tracking in the omics stack.
- [[lc-ms]]: Metabolomics platform; matrix effects in LC-MS/MS can teach models spurious associations.
- [[mass-spectrometry]]: LRMS for targeted profiling vs. HRMS fingerprinting about 1,000 volatiles at once.
- [[massively-parallel-reporter-assay]]: High-throughput reporter assay; the data source behind AI-designed 5' UTRs and enhancers.
- [[metabolomics]]: The most used omics layer in the review, on LC-MS, GC-MS, HRMS and NMR platforms.
- [[metagenomics]]: Whole-community sequencing of the gut microbiota; shows potential, not activity.
- [[multiple-sequence-alignment]]: Aligning sequences column by column; with Shannon entropy it shows which positions are conserved.
- [[near-infrared-spectroscopy]]: Rapid, nondestructive component analysis; with SVM, R2 0.996 for pork fat.
- [[nmr-spectroscopy]]: NMR metabolomics for olive-oil varieties and apple nutritional quality.
- [[proteomics]]: Microbial protein expression under different diets; MS-based nutrient profiling.
- [[sensory-panel]]: Twelve trained assessors; the ground truth the bitter-peptide pipeline is judged against.
- [[sequence-logo]]: WebLogo-style conservation plot; the qualitative knowledge-based check on generated promoters.
- [[t-sne]]: Dimensionality reduction used to compare whole sets of generated and natural sequences visually.
- [[transcriptomics]]: Gene expression under diet or stress; revealed plasmid genes in acid-stressed Listeria.
- [[volatilomics]]: Measurement of a fermentation's volatiles; the layer whose output is most species-specific.
- [[whole-genome-sequencing]]: The cornerstone of production-strain risk assessment, and EFSA's standard method since 2025.
### Metrics
- [[area-under-the-curve]]: AUC; the review's two AUC values are both 0.91, possibly one result reported twice.
- [[catalytic-efficiency]]: kcat/Km and related activity measures; gains from 11% to 43.5-fold.
- [[coefficient-of-determination]]: R2 for regression models and PERMANOVA; values from 0.5 (wine) to 0.996 (pork fat), not comparable.
- [[edit-distance]]: Levenshtein distance, nearest-neighbour then averaged: the operational definition of sample diversity, and how mode collapse is detected.
- [[gc-content]]: Scored as a Jensen–Shannon divergence between distributions; a marginal statistic a position-independent model passes easily.
- [[half-life]]: The review's most-reported stability measure, always with a temperature.
- [[isoelectric-point]]: A fidelity readout: recombinant caseins and whey proteins shift pI relative to native.
- [[k-mer-frequency]]: 6-mer frequency correlation: the joint statistic that separates a deep generative model from a base-frequency table.
- [[logp]]: Computed octanol–water partition coefficient; central for bitter peptides, yet it fails to separate tripeptides.
- [[matthews-correlation-coefficient]]: Confusion-matrix summary that does not flatter a classifier on imbalanced data.
- [[maximum-mean-discrepancy]]: Two-sample statistic testing whether generated sequences match the training distribution.
- [[mean-reciprocal-rank]]: Whether a conditional model's output really matches the label it was given.
- [[melting-temperature]]: Tm and a thermal denaturation limit as thermostability measures; the undefined T50^10 is kept apart.
- [[molecular-weight]]: Size axis of peptide chemical space; also the link between the two threshold units.
- [[optimal-temperature]]: Activity optimum; both a design target and an ML prediction target.
- [[pearson-correlation-coefficient]]: PCC; both the score of the k-mer criterion and the reported accuracy of kinetic and expression predictors.
- [[postprandial-glucose-response]]: PPGR; identical meals vary up to 3-fold between people; gradient boosting predicts it.
- [[shelf-life]]: Predicted by neural networks; avocado CNN error 0.92 days.
- [[taste-recognition-threshold]]: Panel geometric mean; lower means more potent. WWW is the lowest at 4.13 micromol/L.
- [[titer]]: Grams per litre — and the review's warning that it is an unreliable proxy for a market-ready product.
### Regulatory & safety

- [[allergenicity-assessment]]: 80-residue sliding window above 35% identity, plus structure-based predictors.
- [[eu-novel-food-regulation]]: The EU route for precision-fermented ingredients, under which none has yet been authorized.
- [[genetically-modified-microorganism]]: The production organism as regulatory object: SDN1/2/3 edits, product- versus process-based frameworks.
- [[gras]]: The US 'Generally Recognized As Safe' standard food enzymes must meet.
- [[novel-food-authorization]]: The global premarket approval landscape, jurisdiction by jurisdiction, with what is approved where.
- [[production-strain-safety]]: Whole-genome sequencing against resistance genes and toxic gene clusters.
- [[substantial-equivalence]]: The similarity-based principle the review says fails for AI-designed enzymes.
- [[toxicity-assessment]]: Toxin-database homology screening plus the 90-day rodent oral toxicity study.

### Organizations

- [[efsa]]: European authority behind the production-strain guidelines; admits allergenicity prediction limits.
- [[fda]]: US regulator behind GRAS; no protein-specific allergenicity guidance.
- [[impossible-foods]]: The review's worked commercial example: *P. pastoris*, PAOX1, >65% purity, 0.8% S-Hb in the burger.

### Concepts
- [[alternative-protein]]: The review's subject and its six-class taxonomy; what limits the field is integration, not yield.
- [[biocontainment]]: Physical barriers and auxotrophic strains, against the escape of engineered production organisms.
- [[biofoundry]]: Robotic laboratories running a closed-loop design-build-test-learn cycle without a person in it.
- [[biological-foundation-model]]: Self-supervised model pre-trained on biological corpora, supplying priors for generative design.
- [[bitter-peptide]]: Peptides from protein breakdown that taste bitter; the off-flavour problem of hydrolysates.
- [[casein-micelle]]: Phosphorylation-driven calcium phosphate assembly that recombinant caseins cannot organize unaided.
- [[core-microbiome]]: The 13 genera shared across 69 water kefir communities, with redundancy for the major acids.
- [[cross-feeding]]: Metabolite exchange between community members; what GEM-guided design sets out to exploit.
- [[data-scarcity]]: Too few labelled sequences to train a generative model; named as the binding constraint by four sources, which disagree on the remedy.
- [[deep-learning]]: Multilayer-neural-network branch of machine learning; automated feature extraction and its food, enzyme and synbio applications across four sources.
- [[design-build-test-learn-cycle]]: Synthetic biology's iterative framework, said to be reordering into learn-design-build-test.
- [[digital-twin]]: A simulation standing in for a living culture, to predict metabolic behaviour under stress or feeding.
- [[explainable-ai]]: XAI: SHAP, LIME, attention and hybrid models against black-box predictions.
- [[feedback-inhibition]]: Product inhibition of the shikimate enzymes, relieved by feedback-resistant variants.
- [[flavor-prediction]]: ML from composition to perceived taste and aroma; two bitter-peptide classifiers compared; baijiu total-volatile prediction.
- [[food-authentication]]: Origin and adulteration checks; the most frequent foodomics use of ML.
- [[food-matrix-effects]]: Viscosity, inhibitors and heterogeneity that degrade performance outside buffer.
- [[foodomics]]: Omics applied to the food production system; defined 2009.
- [[generative-ai]]: Models that create new designs rather than only predict; the subject of the 2026 Cell Systems perspective.
- [[genomic-foundation-model]]: Genomic language model for long-range, single-nucleotide-resolution sequence modelling.
- [[glycosylation]]: Lactoferrin's shielding, protease resistance and immune signalling; where yeast hosts diverge most from native.
- [[gut-microbiota]]: The diet-host mediator; fibre, SCFAs and individual responses.
- [[horizontal-gene-transfer]]: The main environmental risk of these organisms, and what the genome screens look for.
- [[machine-learning]]: Classical ML and its deep-learning subset, the workflow, and its data and interpretability limits.
- [[metagenome-assembled-genome]]: A genome binned from a metagenome; the evidence standard when a strain cannot be cultured.
- [[mode-collapse]]: The GAN failure the wiki has one first-hand account of: every sequence resembling “AAA … AAA”.
- [[model-based-optimization]]: Optimising against a proxy model offline, with guardrails against OOD failure.
- [[molecular-farming]]: Producing milk proteins in plant tissue, seed or chloroplast; cheap biomass, low titer, plant-specific glycans.
- [[multiomics-integration]]: Early, intermediate and late fusion; feature-level most accurate, decision-level most interpretable.
- [[nutriomics]]: Omics in in vitro and in vivo nutrition studies; host and microbiome pathways.
- [[off-flavor]]: The unsolved sensory problem: musty in microbial protein, beany in plant protein, masked with additives.
- [[out-of-distribution]]: Confident but wrong predictions for sequences unlike the training data.
- [[personalized-nutrition]]: No one-size-fits-all diet; ML predicts individual responses from microbiome and genotype.
- [[phenolic-acid]]: Fourteen plant compounds in three families, used as food additives, flavourings and preservatives.
- [[phosphorylation]]: The Ser/Thr modification behind casein's calcium binding, absent in microbial hosts until kinases are coexpressed.
- [[physics-informed-machine-learning]]: Putting pH, ionic strength and solvation into the model, so designs survive real food matrices.
- [[post-translational-modification]]: The review's organizing idea: sequence fidelity is necessary but not sufficient for function.
- [[product-toxicity]]: When the cell factory's own product harms it; four distinct remedies, one per product type.
- [[protein-binder]]: Designed proteins and minibinders that engage a chosen target; the most experimentally validated class of de novo design.
- [[quorum-sensing]]: Cell-density switches used as timers, turning production on once the culture is dense.
- [[regeneration-learning]]: Generate an easier intermediate representation first, then the hard high-dimensional target.
- [[rna-foundation-model]]: Transcriptome-pre-trained model for RNA, split by this wiki's sources into predictive and generative kinds.
- [[safe-by-design]]: Embedding safety constraints in the generative objective rather than screening after.
- [[sequence-function-gap]]: Structure can be predicted; catalytic activity and specificity still cannot.
- [[stability-activity-tradeoff]]: Active-site gains often cost stability; the reason for distal-site work.
- [[starter-culture]]: The defined inoculum industrial fermentation needs; absent for traditional foods.
- [[synthetic-biology]]: Engineering discipline aiming at predictable, programmable control of living systems.
- [[synthetic-gene-circuit]]: Engineered networks of sensors, processors and actuators; the level where generative AI has made least progress.
- [[synthetic-genome]]: Genome-length designed DNA; generated in silico up to megabase scale, built and validated only at phage scale.
- [[synthetic-microbial-community]]: A deliberately built community meant to replace an undefined traditional inoculum.
- [[terpenoid]]: The 50 000-compound class behind most natural flavour and fragrance molecules.
- [[transfer-learning]]: Pre-train large, fine-tune small; how a tiny taste dataset was made usable.
- [[virtual-cell]]: Simulating an enzyme inside a whole modelled cell rather than in isolation.
- [[zero-shot-prediction]]: Ranking mutations without having measured any, using a protein language model's own scores.
### Engineering methods
- [[active-site-engineering]]: Remodelling first-shell residues for affinity, steric relief or flexibility.
- [[adaptive-laboratory-evolution]]: Non-rational evolution used to recover growth after deletions and to beat product toxicity.
- [[ancestral-sequence-reconstruction]]: Inferring ancestral sequences for stable, plastic scaffolds.
- [[chaperone-coexpression]]: The most-repeated strategy in the review: BiPA, Hac1p, Pdi1/Ero1, PPIase, and 31 chaperones at once.
- [[codon-optimization]]: Rewriting a gene in synonymous codons; a multiobjective problem that deep learning now handles.
- [[consensus-sequence-design]]: Using the most frequent residue at each aligned position to raise stability.
- [[crispr-cas9]]: Gene-editing system that AI is used to optimize, guide and now generate de novo.
- [[crispr-transcriptional-regulation]]: CRISPRi and CRISPRa from one dead nuclease: the crRNA's binding site, not the protein, decides repression or activation.
- [[de-novo-protein-design]]: Building novel enzymes from theozyme matching or generative models.
- [[directed-evolution]]: Iterative mutagenesis and screening; the baseline the review moves away from.
- [[distal-site-engineering]]: Stabilising through residues far from the catalytic centre.
- [[disulfide-bond-engineering]]: Adding covalent bridges to reduce unfolded-state entropy.
- [[dna-shuffling]]: Recombining beneficial mutations from several sequences into one, the recombination half of directed evolution.
- [[dynamic-regulation]]: Biosensor and quorum-sensing circuits that separate growth from production in time.
- [[enzyme-fusion]]: Joining pathway enzymes, or anchoring them to membranes, so intermediates pass directly.
- [[error-prone-pcr]]: The standard way of generating random mutations for directed evolution.
- [[glycoengineering]]: Rebuilding a yeast host's glycosylation toward the human pattern, by knockout and by added glycosyltransferases.
- [[high-throughput-screening]]: Microplates, fluorescence reporters and liquid handling; the assay side that makes random libraries usable.
- [[lipid-engineering]]: Creating lipid droplets so a hydrophobic product has somewhere to go.
- [[membrane-engineering]]: Expanding or destabilizing membranes to store or export carotenoids.
- [[metabolic-engineering]]: Redesigning central metabolism and pathway branches to overproduce a metabolite.
- [[mlde]]: ML-guided directed evolution: a model, not chance, proposes the variants; up to 42-fold reported in pharmaceutical synthesis.
- [[multicopy-integration]]: Raising gene dosage, always paired with folding capacity because the secretory pathway saturates.
- [[multidimensional-heuristic-process]]: A stepwise search over many pathway genes when exhaustive combination is impossible.
- [[protein-hallucination]]: Holistic design coupling structure and sequence to invent new proteins.
- [[protein-inpainting]]: Rebuilding masked backbone regions around predefined motifs to create functional scaffolds.
- [[rational-design]]: Design from sequence and structural analysis; the review's organising method.
- [[saturation-mutagenesis]]: Trying every amino acid at chosen positions, the commonest semirational tactic.
- [[semi-rational-design]]: Focused libraries at computationally chosen positions; the hinge between rational design and directed evolution.
- [[site-directed-mutagenesis]]: The technique by which rational design is carried out, once structure says which residues matter.
### Computational models
- [[active-learning]]: Chooses the experiments expected to be most informative, cutting wet-lab rounds in model-guided design.
- [[adaptive-protein-tokenizer]]: Discretises 3D structure into tokens; trades local fidelity for efficiency.
- [[algpred]]: Hybrid allergenicity predictor adding BLAST and MERCI epitope mapping to a k-NN model.
- [[allergenfp]]: 2014 allergenicity predictor, the lowest-scoring comparator with a full metric row.
- [[allerstat]]: 2023 predictor on a 1:8 imbalanced set; a respectable AUC beside a poor MCC.
- [[allertop]]: 2014 allergenicity predictor; one of two beaten by pLM4Alg on its own data set.
- [[alphafold2]]: Structure prediction; the starting point for two of the five Table 1 cases.
- [[alphafold3]]: Diffusion-based prediction extended to ligands, ions and modifications.
- [[alphatraj]]: Subpocket analysis of pocket correlation, stability and survival time during relaxation.
- [[artificial-neural-network]]: ANNs, DNNs and MLPs; flavour, texture, shelf life and biomarkers; black-box limits.
- [[autoencoder]]: Compresses and integrates multiomics data; flags dairy anomalies by reconstruction error.
- [[bayesian-optimization]]: Experiment-efficient search over fermentation media and feeding (90 runs where DoE needs 3–30 times more); also used to fine-tune food formulas.
- [[bitterpep-gcn]]: Graph network classifying peptides bitter or not; 80% accurate against a human panel.
- [[blast]]: Alignment search used four ways across the wiki, including as a dissimilarity test that designed DNA must pass.
- [[caclens]]: Deep multi-task graph network that mined the enzyme ZD7.
- [[carveme]]: The one top-down GEM reconstruction tool of the nine surveyed.
- [[cello]]: Rule-based circuit design automation that compiles Verilog specifications into genetic constructs; the pre-AI baseline.
- [[chroma]]: Generative protein design framework with user control through structural, semantic and natural-language constraints.
- [[classifier-free-guidance]]: Implicit conditioning (CFG) for generative protein design without an external classifier; a gradient-free route to safety constraints.
- [[clean]]: Contrastive learning for EC-number annotation; F1 0.865 at high identity, 0.67 at 10%.
- [[cobra-toolbox]]: The constraint-based analysis package most of the review's community tools extend.
- [[coda]]: CNN-guided optimization platform that engineers cell-type-specific enhancers validated in human cell lines.
- [[codonbert]]: BERT-based codon-optimization model with cross-attention; accuracy reported only in words, validation not stated.
- [[codontransformer]]: Transformer trained across 164 species for host-specific coding-sequence generation.
- [[convolutional-neural-network]]: Image and spectral models for food quality and shelf life; DeepGH is one.
- [[dccna]]: Dynamic cross-correlation network analysis, used to find distal mutation sites.
- [[deepcodon]]: Deep-learning codon designer trained on 1.5 million sequences that preserves rare-codon clusters.
- [[deepgh]]: CNN classifying glycoside hydrolases; its Grad-CAM motifs guide design.
- [[deepseed]]: Conditional GAN that designs inducible promoters around transcription-factor binding sites.
- [[diffusion-model]]: Deep generative family that denoises noise into designs; behind RFdiffusion, RiboDiffusion and much current structure design.
- [[dirichlet-diffusion-score-model]]: DDSM; the closest competitor to MDM, and the one model that beats it, on GC content at 1,000 bp.
- [[discovery-studio]]: Modelling suite behind two experimentally confirmed variants.
- [[dlkcat]]: Deep learning predictor of turnover number from substrate structure and sequence.
- [[ecnet]]: Sequence-to-fitness and epistasis model; present in the review's tables only.
- [[emocpd]]: Physics-informed AI modelling per-residue microenvironments.
- [[esm]]: Meta's Evolutionary Scale Modeling protein language models; ESM-3 adds generative sequence-structure-function modelling.
- [[esm-ezy]]: ESM-1b pipeline that discovers novel asparaginases.
- [[esmfold]]: Single-sequence structure prediction without an alignment; 650M–15B parameters, about 60× faster than AlphaFold2.
- [[evo]]: Generative genomic foundation model (131 kb context) that generated megabase-scale bacterial genomes in silico; with Evo 2, fine-tuned to design experimentally validated phage genomes.
- [[evo-2]]: Successor to Evo with a one-million-base context, extending genome generation to eukaryotic chromosomes.
- [[evolvepro]]: In silico directed evolution platform that uses active learning to reach active variants in few cycles.
- [[flow-matching]]: Generative framework paired with diffusion throughout the literature on protein and DNA design.
- [[flux-balance-analysis]]: The commonest COBRA method; suitable for communities of up to about ten members.
- [[foldx]]: Empirical energy function for the stability effect of mutations.
- [[gapseq]]: Bottom-up GEM reconstruction with the most elaborate gap-filling of the nine.
- [[gemorna]]: Multimodal transformer that designs mRNA coding sequences and UTRs, validated in vaccinated mice.
- [[generative-adversarial-network]]: Generator-discriminator pair; the architecture behind most experimentally validated AI-designed regulatory DNA and RNA.
- [[generative-pre-trained-transformer]]: The autoregressive, decoder-only transformer; one kind of autoregressive language model, used for protein and RNA sequence generation.
- [[genome-scale-metabolic-model]]: Mechanistic model paired with reinforcement learning and in MINN; kefir claim uncited.
- [[gpro]]: The Python package that implements MDM, the WGAN and the expression predictor; also where results that did not fit the paper live.
- [[grace]]: Automated pipeline chaining RFdiffusion, ProteinMPNN and CLEAN.
- [[gradient-boosting]]: XGBoost: the PPGR predictor that cut prediction error by 28%, and the baijiu-yeast model (R² 0.89) checked by fermentation.
- [[graph-convolutional-network]]: Residues as nodes, peptide bonds as edges; the architecture of BitterPep-GCN.
- [[graph-neural-network]]: Networks on biological graphs for cross-omics integration; CACLENS is one.
- [[hierarchical-cluster-analysis]]: Tree-based clustering; separated pig breeds by odour after PCA, and baijiu yeast strains by key volatiles.
- [[icase]]: Compressibility-based ML strategy for the stability-activity trade-off.
- [[inverse-folding]]: Mapping structures to sequences; where industrial robustness is decided.
- [[k-means-clustering]]: Partition clustering of dietary patterns and users for diet recommendation.
- [[metage2metabo]]: Graph-based network expansion; tolerates draft genomes, predicts fluxes less accurately.
- [[mixomics]]: R package for multivariate integration of omics datasets.
- [[modelseed]]: Bottom-up reconstruction tool and the database five of the nine tools build on.
- [[mofa]]: Unsupervised statistical integration of several omics layers, with imputation.
- [[molecular-docking]]: Structure-based simulation of enzyme–substrate binding modes and mutation effects; first step of the rational-design pipeline.
- [[molecular-dynamics]]: Atomic-level simulation; the dynamic check that static structures lack.
- [[multinomial-diffusion-model]]: MDM; discrete diffusion over the four DNA bases with a 12-layer transformer denoiser; 24 of 24 designs functional in vivo.
- [[nevermore]]: Multi-objective safety optimisation blueprint borrowed from ligand design.
- [[oplgan]]: One GAN per label, 50 in all; the baseline that tests whether conditioning can be replaced by separate models.
- [[partial-least-squares]]: PLS-DA for supervised group separation, PLSR for spectral content prediction, OPLS-DA for VIP compound selection.
- [[plm4alg]]: Five ESM-2-plus-CNN allergenicity classifiers; accuracy rises monotonically with embedding width.
- [[position-specific-scoring-matrix]]: PSSM/PFM; motif representation, feature embedding, and the position-independent null a generative model has to beat.
- [[prekcat]]: Turnover-number predictor used to mine tyrosine ammonia lyases with higher activity.
- [[principal-component-analysis]]: Linear dimensionality reduction; foundational but descriptive.
- [[pro-prime]]: Language model credited with the maltogenic amylase variant.
- [[progen2]]: Autoregressive protein language model; fine-tuned on CRISPR operons it generated the Cas9-like effector OpenCRISPR-1, functional in human cells.
- [[promodgde]]: Diffusion-GAN promoter design with reinforcement learning, reporting over 60% experimental success.
- [[promodiff]]: Continuous diffusion with a UNet; the weakest model in the comparison, and the paper's argument for discrete diffusion.
- [[protein-language-model]]: Transformer models learning evolutionary constraints from sequence databases.
- [[proteingan]]: GAN whose malate dehydrogenase variants were 24% active.
- [[proteinguide]]: Exact continuous-time Markov chain guidance for generative models.
- [[proteinmpnn]]: Inverse folding model whose sequences express better than natural ones.
- [[proteinrg]]: Two-stage generative model: GO labels to an ESM-2 representation, then to a sequence; built for small datasets.
- [[proteogan]]: Conditional GAN on hierarchical GO annotations; the source of the 157,890-sequence benchmark.
- [[qm-mm]]: Quantum and classical hybrid for transition states and bond breaking.
- [[random-forest]]: Tree ensemble; the review's workhorse for authentication, spoilage and microbiome markers; runner-up for baijiu yeasts.
- [[raptgen]]: Generates aptamers by interpolating across SELEX-enriched sequence space.
- [[recurrent-neural-network]]: RNNs, LSTM and GRU for time series in processing, storage and metabolism.
- [[residpo]]: Residue-level preference optimisation against misfolding, using AlphaFold confidence.
- [[response-surface-methodology]]: Factorial-design regression for fermentation and medium optimization; the counterpart to ANNs.
- [[rfdiffusion]]: Diffusion model that builds protein backbones from randomized residue frames, steerable to motifs and binding sites.
- [[rhodesign]]: Tertiary-structure-aware RNA design that produced experimentally active fluorescent aptamers.
- [[ribodiffusion]]: Structure-conditioned discrete diffusion for regulatory RNA; validated in silico only.
- [[rnagenesis]]: Generative RNA foundation model (named only in the reference list) behind de novo structurally constrained sgRNAs validated in human cells.
- [[rosetta]]: Physics-based suite for energy scoring, inverse folding and theozyme matching.
- [[rosettafold]]: Structure prediction for large, multi-domain proteins.
- [[smetana]]: Scores metabolic exchanges between community members by mixed-integer programming.
- [[spgo]]: Generative designer of Sec-type signal peptides that beat natural ones, by region-partitioned modelling.
- [[support-vector-machine]]: Kernel classifier and regressor; adulteration, origin and nutrient content.
- [[thermorl]]: Hierarchical reinforcement learning for global stabilising mutations.
- [[transformer]]: The attention architecture under every protein, RNA and genomic foundation model in this wiki.
- [[utr-lm]]: 5' UTR language model predicting ribosome loading; design-guiding rather than generative.
- [[variational-autoencoder]]: Encoder-latent-decoder generative model; named in the taxonomy but with no worked biological example.
- [[zymctrl]]: Conditional language model for enzymes, fine-tuned to generate bitter peptides.
### Datasets

- [[allergen-database]]: ALLERGOME, COMPARE, ALLERGEN ONLINE and IUIS: the curated allergen collections.
- [[bigg]]: Model database behind CarveMe and in two other tools' database lists.
- [[bps-1000]]: Database of 570 bitter and 423 non-bitter peptides; the source of both designed libraries.
- [[gene-ontology]]: The annotation vocabulary supplying the conditioning labels for generative protein design.
- [[kegg]]: Pathway and orthology database; also the unit of the water/milk kefir comparison.
- [[protein-data-bank]]: Public protein structure archive; a data foundation for AI protein design and the source of static crystal structures used as docking input.
- [[uniprot]]: Public protein sequence repository credited as a data foundation for AI protein design, and the source of the milk-protein sequences in a figure.

### Equipment

- [[bioreactor]]: The vessel and its scale-up problem: industrial gradients that bench titers never see.
