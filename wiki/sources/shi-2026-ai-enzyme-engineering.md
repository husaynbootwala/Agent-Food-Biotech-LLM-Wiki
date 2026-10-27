---
title: "Artificial Intelligence-Driven Enzyme Engineering from Structural Prediction to De Novo Design"
type: source
source_type: paper
aliases: ["Shi et al. 2026", "AI-driven enzyme engineering review"]
sources: [shi-2026-ai-enzyme-engineering]
raw_file: "09 structural to de novo.pdf"
authors: [Hongling Shi, Xueyang Bai, Fangyuan Tian, Yangwan Li, Dandan Li, Lunguang Yao, Chuang Xue, Cunduo Tang]
year: 2026
venue: "Journal of Agricultural and Food Chemistry 74, 9975−9990"
doi: "10.1021/acs.jafc.6c01781"
article_type: "Review"
created: 2026-10-25
updated: 2026-10-26
---

# Artificial Intelligence-Driven Enzyme Engineering from Structural Prediction to De Novo Design

**One-line summary:** A review of AI in enzyme engineering along one axis — prediction (structure,
kinetics, function), then design (redesign of natural scaffolds vs. [[de-novo-protein-design]]), then the
algorithms behind both — whose central claim is a "profound decoupling between structural accuracy and
functional realization": folding is largely solved, catalysis is not (§4.6, p. 10).

**Extraction:** [[extracted/shi-2026-ai-enzyme-engineering/fulltext.md|full text]] ·
[[extracted/shi-2026-ai-enzyme-engineering/audit.md|audit]] ·
[[extracted/shi-2026-ai-enzyme-engineering/gaps.md|gaps]]

## Overview

The review starts from the "curse of dimensionality": for a 200-residue protein the sequence space is
20²⁰⁰, "a number that exceeds the estimated number of atoms in the observable universe", of which
natural and laboratory evolution have sampled "only an infinitesimal fraction" (§1, p. 1). Against that,
[[directed-evolution]] is called "inherently reactive rather than proactive; it optimizes existing
scaffolds but rarely identifies entirely novel structural solutions" (§1, p. 1). AI is presented as the
shift "from a stochastic search of sequence space to a data-driven, predictive, and generative approach"
(§1, p. 1).

Its structure is prediction (§2), design (§3), algorithms (§4), challenges (§5) and outlook (§6), with
five summary tables: redesign against de novo design (Table 1), seventeen engineered-enzyme cases with
their numbers (Table 2), four methodologies with their limitations (Table 3), thirteen tools by category
(Table 4) and quantitative benchmarks for five tool classes (Table 5).

The whole 16-page article was read, text, all five tables and all four figures. It cites no
supplementary material and no data repository, so nothing it refers to is outside `raw/`
([[extracted/shi-2026-ai-enzyme-engineering/gaps.md|gaps]] item 6).

## Key Contributions

- **The decoupling thesis, with numbers.** Structural tasks are mature — pLDDT above 90, folding success
  30–80 % — while "experimental hit rates for designing novel, high-efficiency catalysts remain notably
  low (often <5%)" (§4.6, p. 10; Table 5, p. 11). For food and agriculture the review draws the explicit
  conclusion that "while AI can now reliably 'scaffold' a potential enzyme, the transition from in silico
  folding to in vitro catalysis still requires extensive experimental directed evolution" (§4.6, p. 10).
- **A seventeen-case comparison table** of engineered enzymes with objective, strategy and measured gain,
  several of them food processes ([[extracted/shi-2026-ai-enzyme-engineering/tables/table-2.md|Table 2]],
  p. 7).
- **A dynamics-first account of the [[stability-activity-tradeoff]]:** rigidification is reframed as a
  blunt instrument, against "flexible region shifting", transition-zone targeting and distal-network
  analysis (§3.4.1, p. 7).
- **A tool taxonomy** by architecture and task
  ([[extracted/shi-2026-ai-enzyme-engineering/tables/table-4.md|Table 4]], p. 10) with benchmark metrics
  ([[extracted/shi-2026-ai-enzyme-engineering/tables/table-5.md|Table 5]], p. 11).
- **A food-specific research agenda:** "Physics-Informed Machine Learning" that takes pH, ionic strength
  and solvation into the model, because "Current AI models, predominantly trained on data reflecting
  standardized aqueous conditions, often exhibit limited generalizability" in food matrices (§5.3,
  p. 12). See [[physics-informed-machine-learning]].

## Experimental System

A review; it reports others' results and runs no experiments.

- **Enzymes discussed with results:** [[formate-dehydrogenase]], [[lipase]], [[carbonyl-reductase]],
  [[halide-methyltransferase]], [[xylanase]] (two cases), [[nattokinase]], [[superoxide-dismutase]],
  [[beta-galactosidase]], [[ene-reductase]], [[pet-hydrolase]], [[amine-transaminase]] (two cases),
  [[protein-glutaminase]], [[nitrilase]], [[l-rhamnose-isomerase]], [[glucose-oxidase]] (Table 2, p. 7);
  [[d-amino-acid-oxidase]] (§3.1.3, p. 5); [[malate-dehydrogenase]] (§3.2.3, p. 6).
- **Computational models:** [[alphafold2]] and [[alphafold3]], [[rosettafold]], [[rosetta]],
  [[proteinmpnn]], [[rfdiffusion]], [[proteingan]], [[clean]], [[ecnet]], [[dlkcat]], [[prekcat]],
  [[evolvepro]], [[alphatraj]], [[icase]], [[dccna]], [[grace]], [[esm]], [[evo]] (Table 4, p. 10;
  §§2–4, pp. 2–10).
- **Model classes:** [[graph-neural-network]], [[transformer]], [[protein-language-model]],
  [[diffusion-model]], [[generative-adversarial-network]], [[convolutional-neural-network]],
  [[recurrent-neural-network]], [[molecular-dynamics]] (§4, pp. 9–10).
- **Substrates and products named with a case:** galactooligosaccharides, the Vibegron intermediate,
  D-allose, soy protein, PET, cinnamic esters, GABA, formic acid from CO₂ (Table 2, p. 7).

## Conditions & Scale

- **Scale:** `in silico` for every prediction and design result; `in vitro` for the enzyme cases of
  Table 2, whose measurements are activities, half-lives and kinetic constants on purified enzymes. No
  fermentation, bioreactor or pilot result appears anywhere in the review (ingest observation).
- **Conditions are given only where a case states them:** 90 °C for the xylanase retention results,
  50 °C for the xylanase half-life, 80 °C for the superoxide dismutase half-life, 75 °C for the
  L-rhamnose isomerase half-life, 20 mM substrate for the BmATA conversion, 35 → 60 °C for the lipase
  thermal optimum (Table 2, p. 7; §3.5.1, p. 8). Elsewhere temperature, pH, buffer and substrate are
  `not stated`.
- **Hardware, unusually, is specified:** running [[alphafold2]] or ESM-3 on a 400-residue protein
  "typically requires a high-end consumer GPU (e.g., NVIDIA RTX 3090/4090 with 24 GB VRAM)", with cloud
  platforms as the alternative (§4.6, p. 10).

## Scope & Structure

1. **Prediction (§2, pp. 2–5).** Structure ([[alphafold2]], [[rosettafold]]), kinetics ([[dlkcat]],
   [[prekcat]]), binding pockets and dynamics ([[alphatraj]], AF2BIND, PepNN, CavityPlus), functional
   annotation ([[clean]]), and physicochemical properties ([[icase]]).
2. **Design (§3, pp. 5–9).** Redesign — the [[stability-activity-tradeoff]], flexible regions,
   [[consensus-sequence-design]] and [[ancestral-sequence-reconstruction]] — against de novo design —
   [[diffusion-model]]s, scaffolding and inpainting, [[generative-adversarial-network]]s — then the
   seventeen industrial cases and the trends read from them.
3. **Algorithms (§4, pp. 9–10).** [[graph-neural-network]]s, [[protein-language-model]]s and attention,
   generative models, contrastive learning, integrated workflows, and a benchmark comparison.
4. **Challenges (§5, pp. 10–12).** The data bottleneck and the sequence-function gap, interpretability,
   multimodal modelling, and lightweight architectures for [[biofoundry|biofoundries]].
5. **Outlook (§6, pp. 12–13).** Hallucination as the central technical bottleneck, programmable
   catalysis, autonomous biofoundries and the [[virtual-cell]].

## Main Claims

- **Folding is solved in a way catalysis is not.** "AI architectures have achieved substantial maturity
  in 'structural tasks' … However, a pronounced 'performance ceiling' persists in 'functional tasks'",
  which the review attributes to "the dynamic nuances of the transition state, the subtle flexibility of
  active site loops, and the influence of the local microenvironment—factors that go beyond static
  structural coordinates" (§4.6, p. 10).
- **Hallucination is the named failure mode:** "AI models produce structurally plausible scaffolds that
  ultimately fail to fold or function in vitro", arising "from an emphasis on geometric motifs rather
  than the underlying thermodynamic principles of protein folding" (§6.1, p. 12). See
  [[protein-hallucination]]. The proposed remedy is "discriminative gatekeepers" — pLDDT and
  [[proteinmpnn]] scoring — plus physics-based post-processing (§6.1, p. 12).
- **The future is hybrid, not generative-only.** "De novo design will be used to generate the initial,
  idealized 'scaffold seeds' for a target reaction. Subsequently, AI-guided in silico directed
  evolution, such as [[evolvepro]], will be employed to polish these artificial catalysts to
  industrial-grade efficiency" (§3.3, p. 6).
- **Rigidity is the wrong default for thermostability.** Against "a historical dogma … that
  thermostability is best achieved through global rigidification", the review sets the enzyme as "a
  dynamic system where entropy must be managed rather than simply suppressed", exemplified by
  [[nattokinase]]'s relocated flexible loops (§3.4.1, p. 7).
- **Global network design beats local hotspots, by a stated margin:** "Unlike the incremental 2−5 °C Tm
  gains of traditional mutagenesis, AI-driven global redesign … [achieves] 20−25 °C increases in a
  single cycle, while extending operational half-life up to 20-fold and improving catalytic efficiency
  by over 40-fold" (§3.5.1, p. 8).
- **Data, not architecture, is the binding constraint**, as in [[kim-2026-genai-synbio]]: functional data
  are "relatively sparse", negative data are missing, and models trained on natural sequences inherit
  "evolutionary biases" (§5.1, pp. 11–12; §1, p. 1). [[active-learning]] is the proposed answer,
  reportedly finding high-performance variants "by screening less than 1% of the potential sequence
  space" (§5.1, p. 11).

> [!uncertain] Three different de novo success rates, none reconciled
> §3.3 (p. 6) gives foldable-scaffold success as ">60%" with native-like catalytic efficiency at
> "<1−5%"; §4.6 (p. 10) gives "experimental folding success rates (30−80%)"; Table 5 (p. 11) gives
> RFdiffusion in-silico success of 42.5 % (TIM barrels) and 54.1 % (NTF2 folds) and experimental de novo
> binder success of 18−44 %. The review never says which measurement each figure refers to, so they
> cannot be reconciled from the text (ingest observation;
> [[extracted/shi-2026-ai-enzyme-engineering/gaps.md|gaps]] item 3). The wiki records each with its own
> locator and asserts no single rate.

## Quantitative Results

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Sequence space of a 200-residue protein | 20²⁰⁰ | sequences | n/a | in silico | stated as exceeding the number of atoms in the observable universe | §1, p. 1 |
| pLDDT of AlphaFold2/AlphaFold3 structures | >90 | dimensionless | n/a | in silico | high confidence for 60−80 % of residues | Table 5, p. 11 |
| Experimental success rate, AlphaFold2/3 | ∼90 | % | n/a (soluble proteins) | in vitro | Table 5's "experimental success rate (reported)" column; assay not stated | Table 5, p. 11 |
| DLKcat/PreKcat correlation; error | Pearson's r 0.71; RMSE 1.06 | dimensionless | n/a | in silico | test set | Table 5, p. 11 |
| DLKcat coverage expansion; correlation for mutants | 5 % to 80 %; r 0.94 | % ; dimensionless | n/a | in silico | enzyme mutants | Table 5, p. 11 |
| CLEAN F1 score at >50 % identity; at 10 % identity | 0.865; 0.67 | dimensionless | n/a | in silico | identity-split benchmarks | Table 5, p. 11 |
| RFdiffusion in-silico success, TIM barrels; NTF2 folds | 42.5; 54.1 | % | n/a | in silico | also solves 23 of 25 functional motif benchmarks | Table 5, p. 11 |
| RFdiffusion experimental success, de novo binders | 18−44 | % | n/a | in vitro | specific targets | Table 5, p. 11 |
| ProteinMPNN sequence recovery vs. Rosetta | 52.4 vs. 32.9 | % | n/a | in silico | native backbones | Table 5, p. 11 |
| De novo platforms: foldable scaffolds; native-like catalytic efficiency | >60; <1−5 | % | n/a | in silico | as stated in §3.3 | §3.3, p. 6 |
| Experimental folding success rates (de novo) | 30−80 | % | n/a | in vitro | as stated in §4.6 | §4.6, p. 10 |
| Experimental hit rate for novel high-efficiency catalysts | often <5 | % | n/a | in vitro | functional tasks | §4.6, p. 10 |
| Thermostability prediction accuracy (SVM/ANN, amino acid composition) | 91 | % | n/a | in silico | optimized models | §2.5, p. 4 |
| Accuracy discriminating thermophilic enzymes, multimodal | over 90 | % | n/a | in silico | nucleotide, sequence and structural descriptors combined | §5.1, p. 11 |
| Main-chain hydrogen-bond threshold for stability | exceeding 3.773 | % | n/a | in silico | structural ML analysis | §2.5, p. 4 |
| Sequence space screened by active learning | less than 1 | % | n/a | in silico | identification of high-performance variants | §5.1, p. 11 |
| Tm gain: traditional mutagenesis; AI-driven global redesign | 2−5; 20−25 | °C | n/a | not stated | per cycle | §3.5.1, p. 8 |
| Half-life extension; catalytic efficiency gain from global redesign | up to 20; over 40 | -fold | n/a | not stated | as stated | §3.5.1, p. 8 |
| Xylanase activity retained at 90 °C (four flexible regions modified) | over 80 | % | *Aspergillus niger* xylanase | in vitro | 90 °C; duration not stated in §3.1.2 | §3.1.2, p. 5 |
| Xylanase (xynA Mut) activity retained | >85 | % | not stated (Table 2 gives no host) | in vitro | 90 °C for 12 h | Table 2, p. 7 |
| Xylanase (xynAm1) half-life; specific activity increase | 137.6-; 1.3-fold | -fold | not stated (Table 2 gives no host) | in vitro | half-life at 50 °C | Table 2, p. 7 |
| Xylanase thermal optimum increase; catalytic efficiency gain (GNN) | 20; 42-fold | °C; -fold | industrial xylanase | in vitro | biobleaching | §3.5.1, p. 8 |
| Nattokinase half-life; catalytic efficiency increase | 20.7-; 2.0-fold | -fold | not stated (Table 2 gives no host) | in vitro | flexible region shifting | §3.4.1, p. 7; Table 2, p. 7 |
| Ene-reductase (SeER) kcat/Km enhancement | 358 | -fold | ene-reductase SeER | in vitro | pocket reshaping; bulky cinnamic esters; stereoselectivity inverted | §3.4.2, p. 7; Table 2, p. 7 |
| Protein-glutaminase specific activity; half-life increase | 4.28-; 1.23-fold | -fold | not stated (Table 2 gives no host) | in vitro | isothermal compressibility perturbation; soy protein processing | §3.4.3, p. 8; Table 2, p. 7 |
| Formate dehydrogenase kcat/Km enhancement | 19.4 | -fold | not stated (Table 2 gives no host) | in vitro | flexible-loop redesign by B-factor analysis; half-life extended | Table 2, p. 7 |
| β-Galactosidase kcat/Km increase; GOS yield | 4.8-fold; 47.9 | -fold; % | β-galactosidase | in vitro | sequence alignment and flexible region modification | Table 2, p. 7 |
| Transaminase (BmATA) conversion rate | from 4 to 95 | % | transaminase BmATA | in vitro | 20 mM substrate; ML-guided site selection and disulfide design | Table 2, p. 7 |
| L-Rhamnose isomerase half-life increase | 5.7 | -fold | not stated (Table 2 gives no host) | in vitro | 75 °C; D-allose synthesis | Table 2, p. 7 |
| Superoxide dismutase (CuZnSOD) half-life | doubled | -fold | CuZnSOD | in vitro | 80 °C; consensus sequence-based semirational design | Table 2, p. 7 |
| Lipase thermal optimum shift | 35 to 60 | °C | *Bacillus subtilis* lipase | in vitro | AI attribute ranking plus ZnO nanoparticle immobilization | §3.5.1, p. 8 |
| PET hydrolases discovered from metagenomes | 400+ | count | PET hydrolases from metagenomes | in silico | iterative ML-guided discovery | §3.5.2, p. 9; Table 2, p. 7 |
| PET hydrolase candidates validated active | >200 | count | PET hydrolases from metagenomes | in vitro | validation method not stated | Table 2, p. 7 |
| ProteinGAN mutations relative to the closest natural homologue | nearly 100 | mutations | n/a (designed sequences) | in vitro | variants remained active | §3.2.3, p. 6 |
| ESM3 evolution simulated | 500 million | years | n/a | in silico | generation of bright fluorescent proteins | §4.2, p. 9 |
| GPU memory for AlphaFold2 or ESM-3 | 24 | GB VRAM | n/a (400-residue protein) | in silico | NVIDIA RTX 3090/4090 | §4.6, p. 10 |

Values are copied as printed, including the review's minus-like dash in ranges. No reaction conditions
(buffer, pH, substrate concentration) are given for the kinetic gains in Table 2 beyond those shown
(ingest observation).

## Figures & Tables

- **Fig. 1** (p. 2): three-block schematic, traditional methods → AI engine → applications. Read via:
  visual, text-layer. → [[extracted/shi-2026-ai-enzyme-engineering/figures/fig-1.md|description]]
- **Fig. 2** (p. 3): AI-driven enzyme analysis, sequence to dynamic function to application. Read via:
  visual, text-layer. → [[extracted/shi-2026-ai-enzyme-engineering/figures/fig-2.md|description]]
- **Fig. 3** (p. 5): rational design as navigation of a fitness landscape. Read via: visual,
  text-layer. → [[extracted/shi-2026-ai-enzyme-engineering/figures/fig-3.md|description]]
- **Fig. 4** (p. 8): algorithms and tools, from structure and sequence to generative design. Read via:
  visual, text-layer. → [[extracted/shi-2026-ai-enzyme-engineering/figures/fig-4.md|description]]
- **Table 1** (p. 6): redesign against de novo design, six dimensions.
  → [[extracted/shi-2026-ai-enzyme-engineering/tables/table-1.md|Table 1]]
- **Table 2** (p. 7): seventeen engineered-enzyme cases with objective, strategy and measured gain.
  → [[extracted/shi-2026-ai-enzyme-engineering/tables/table-2.md|Table 2]]
- **Table 3** (p. 8): four methodologies with advantage and limitation.
  → [[extracted/shi-2026-ai-enzyme-engineering/tables/table-3.md|Table 3]]
- **Table 4** (p. 10): thirteen tools by category, architecture and application.
  → [[extracted/shi-2026-ai-enzyme-engineering/tables/table-4.md|Table 4]]
- **Table 5** (p. 11): benchmark metrics for five tool classes, printed sideways.
  → [[extracted/shi-2026-ai-enzyme-engineering/tables/table-5.md|Table 5]]
- No equations.

## Limitations & Open Questions

- **Stated by the authors:** the sequence-function gap and the scarcity of kinetic data (§5.1,
  pp. 11–12); the absence of negative data; the "black box" problem and the call for "Clear-Box" models
  (§5.2, p. 11), see [[explainable-ai]]; hallucination (§6.1, p. 12); and the poor generalization of
  models trained on standardized aqueous conditions to food matrices (§5.3, p. 12).
- **Natural enzymes still win on catalysis:** "natural enzymes still generally outperform artificial ones
  in terms of kcat and Km", which the review attributes to active-site preorganization and second-shell
  effects that AI does not capture (§3.3, p. 6).
- **No conditions with the numbers** (ingest observation). Table 2's fold-improvements are reported
  without buffer, pH or substrate concentration, and most without temperature, so rows are not
  comparable with one another (§7.7).
- **Within-source problems** (ingest observation), in
  [[extracted/shi-2026-ai-enzyme-engineering/gaps.md|gaps]]: a paragraph printed twice on p. 2, the first
  copy still carrying the editorial placeholder "[ref A]" (item 1); Fig. 4 naming ESM-1b and ProtTrans
  where the text discusses ESM3 (item 2); the three unreconciled de novo success rates of the callout
  above (item 3); inconsistent compound dashes (item 4); "significantly advance" for "significant
  advance", twice (item 5); and a quoted comparison whose wording is not attributed, so the wiki cites it
  to this review rather than to the cited work (item 7).
- **Section 5.4 is out of scope for this wiki** (ingest observation): three paragraphs on VLSI hardware,
  offset binary coding and circulant matrices for edge deployment, with four references, which concern
  chip design rather than enzymes or food and are recorded here but not given entity pages.

## Entities

- [[clean]], [[dlkcat]], [[prekcat]], [[ecnet]], [[icase]], [[dccna]], [[alphatraj]], [[grace]]:
  computational-model, the tools this review introduces to the wiki
- [[alphafold2]], [[alphafold3]], [[rosettafold]], [[rosetta]], [[rfdiffusion]], [[proteinmpnn]],
  [[proteingan]], [[evolvepro]], [[esm]], [[evo]]: computational-model, already in the wiki, extended
  here
- [[carbonyl-reductase]], [[halide-methyltransferase]], [[ene-reductase]], [[protein-glutaminase]],
  [[beta-galactosidase]], [[pet-hydrolase]], [[amine-transaminase]], [[nitrilase]],
  [[superoxide-dismutase]], [[l-rhamnose-isomerase]], [[glucose-oxidase]], [[d-amino-acid-oxidase]]:
  enzyme, the engineered cases
- [[formate-dehydrogenase]], [[lipase]], [[xylanase]], [[nattokinase]], [[malate-dehydrogenase]]:
  enzyme, already in the wiki, extended here
- [[biofoundry]], [[virtual-cell]], [[sequence-function-gap]],
  [[physics-informed-machine-learning]]: concept, introduced here
- [[stability-activity-tradeoff]], [[protein-hallucination]], [[explainable-ai]], [[active-learning]],
  [[de-novo-protein-design]], [[directed-evolution]], [[rational-design]],
  [[design-build-test-learn-cycle]], [[consensus-sequence-design]],
  [[ancestral-sequence-reconstruction]], [[active-site-engineering]], [[distal-site-engineering]],
  [[molecular-dynamics]], [[catalytic-efficiency]], [[melting-temperature]], [[half-life]]: concept,
  engineering-method and metric pages extended here
- [[graph-neural-network]], [[transformer]], [[protein-language-model]], [[diffusion-model]],
  [[generative-adversarial-network]], [[convolutional-neural-network]], [[recurrent-neural-network]],
  [[machine-learning]], [[deep-learning]]: computational-model, the architectures dissected in §4

Mentioned without a page: AlphaFold-Multimer, CavityPlus, AlphaTraj's CAVITY program, AF2BIND, PepNN,
FP-GNN, GT-Predict, SCUBA-D, GPlad, ESM-1b, ProtTrans, unspecific peroxygenases, cytochrome P450 (F87,
A264 hotspots), serine hydrolases, artificial luciferases, T7 RNA polymerase, glycoside hydrolases,
BLASTp, Gene Ontology annotation, Enzyme Commission numbers, pLDDT, RMSF, B-factor analysis,
isothermal compressibility, dynamic squeezing, flexible region shifting, highly flexible regions (HFRs),
inpainting, family-wide hallucination, scaffolding, model quantization, knowledge distillation,
reinforcement learning, VLSI, offset binary coding, COMET, Radix-r, distributed arithmetic,
block-circulant matrices, CRISPR-based in vivo engineering, Vibegron, GABA, D-allose, ZnO nanoparticles.

## Relation to Other Sources

- **The closest neighbour is [[wu-2026-food-enzymes]]**, also a J. Agric. Food Chem. review of AI-driven
  food-enzyme engineering, published months earlier. They share the arc from sequence and structure
  prediction to de novo design, the same tool set ([[alphafold2]], [[proteinmpnn]], [[rfdiffusion]],
  [[esm]]) and the same conclusion that data, not architecture, limits progress. The division of labour
  differs: [[wu-2026-food-enzymes]] carries safety and regulatory assessment, which this review does not
  mention at all; this one carries the kinetic-prediction tools ([[dlkcat]], [[prekcat]]), the
  annotation tools ([[clean]], [[ecnet]]) and the benchmark table that the earlier review lacks (ingest
  observation).
- **It sharpens the same gap [[kim-2026-genai-synbio]] names.** That perspective argues that data,
  biological context and experimental validation — not model architecture — are the binding constraints
  on generative design; this review supplies the enzyme-level numbers for exactly that claim (>60 %
  foldable, <5 % catalytically useful) and the same remedy, a hybrid of generation and
  [[directed-evolution]].
- **The two food cases are its contribution to this wiki's applied side:** [[protein-glutaminase]] for
  soy protein in [[plant-based-meat]] and [[beta-galactosidase]] for galactooligosaccharides are
  engineered here with measured gains, where [[lu-2026-microbial-proteins]] and
  [[guo-2026-milk-proteins]] treat the products rather than the enzymes that make them.
- **Against [[li-2024-phenolic-acids]]** it is the methodological opposite: that review engineers
  pathways in cells with no computational model at all, this one engineers single catalysts almost
  entirely in silico. Neither reports a fermentation titer for the other's kind of target.
- **Register entries involving this source:**
  [[contradictions#ai-tm-gain-claim-versus-reported-values]],
  [[contradictions#gan-limitations-versus-proteingan-success]],
  [[contradictions#maturity-of-de-novo-protein-design]],
  [[contradictions#alphafold2-docking-and-affinity-claim]],
  [[contradictions#data-versus-architecture-remedy-divergence]].
