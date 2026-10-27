---
title: "From evolution to rational design: AI-driven engineering of safe and highly efficient food enzymes"
type: source
source_type: paper
aliases: ["Wu et al. 2026", "AI-driven engineering of food enzymes"]
sources: [wu-2026-food-enzymes]
raw_file: "From evolution to rational design.pdf"
authors: [Xinming Wu, Yuxuan Yuan, Fuhao Wang, Fuping Lu, Fufeng Liu]
year: 2026
venue: "Biotechnology Advances 90 (2026) 108901"
doi: "10.1016/j.biotechadv.2026.108901"
article_type: "Review"
created: 2026-10-16
updated: 2026-10-26
---

# From evolution to rational design: AI-driven engineering of safe and highly efficient food enzymes

**One-line summary:** A review that joins sequence-based, structure-based and de novo computational design of
food enzymes into one framework, argues that AI has shifted the field from [[directed-evolution]] to
[[rational-design]] and generative design, and adds safety and regulatory assessment as part of the design
loop rather than a step after it (§1, p. 2).

**Extraction:** [[extracted/wu-2026-food-enzymes/fulltext.md|full text]] ·
[[extracted/wu-2026-food-enzymes/audit.md|audit]] · [[extracted/wu-2026-food-enzymes/gaps.md|gaps]]

## Overview

Food enzymes must combine high catalytic efficiency with stability under harsh processing conditions such as
high-temperature starch liquefaction and acidic fermentation, while meeting [[gras]] standards; natural enzymes
often fail there (§1, p. 1). The review surveys the computational toolkit that has grown up in response:
evolutionary sequence methods ([[consensus-sequence-design]], [[ancestral-sequence-reconstruction]]),
structure-based engineering of [[distal-site-engineering|distal]] and [[active-site-engineering|active]] sites
supported by [[molecular-dynamics]] and [[qm-mm]], AI models from classical machine learning to
[[protein-language-model|protein language models]] and generative models, and [[de-novo-protein-design]]
(§1, p. 2; Fig. 1, p. 3). Its stated gap is that earlier reviews treat single tools or therapeutic targets and
rarely connect evolutionary, structural and AI strategies with safety evaluation for food applications
(§1, p. 2).

This is a review: every quantitative result below is reported from a cited primary study, not measured by the
authors. The article states "No data was used for the research described in the article" (§Data availability,
p. 15) and has no supplementary material. The whole PDF was read, including all 8 figures and 3 tables; two
small items could not be transcribed (see the gaps file).

## Key Contributions

- Proposes an integrated framework spanning sequence-based, structure-based and de novo design, presented as
  one continuum rather than isolated tools (§1, p. 2; Fig. 1, p. 3).
- Compares how computationally designed enzymes perform in purified buffer versus real food matrices, in a
  dedicated table (Table 1, p. 2), which is the review's main food-specific contribution (ingest observation).
- Surveys sequence-based AI from feature engineering through [[protein-language-model|PLMs]] to offline
  [[model-based-optimization]], and sets out guardrails against out-of-distribution failure
  (§2.3.3, p. 6; Fig. 3, p. 5).
- Catalogues structure-based AI in four classes: structure prediction, structure generation, inverse folding
  and holistic physics-informed approaches (§3.3, pp. 9–11; Fig. 6, p. 10).
- Argues for a shift from post-hoc safety screening to proactive [[safe-by-design]], in which safety
  constraints enter the generative objective itself (§5.3, pp. 13–14; Fig. 8, p. 13).
- Describes how the regulatory basis is moving from [[substantial-equivalence]] toward intrinsic safety
  evidence for AI-designed enzymes (§5.4, p. 14).
- Identifies industrial translation constraints — host choice, secretion, glycosylation, immobilisation,
  formulation — as explicit design objectives (§4.1, p. 12).

## Experimental System

A review; it reports others' results. What it covers substantively:

- **Enzymes:** [[maltogenic-amylase]], [[protease]], [[zearalenone-degrading-enzyme]], [[pectin-lyase]],
  [[xylanase]], [[glutaminase]], [[mannanase]], [[pullulanase]], [[phytase]], [[nattokinase]],
  [[beta-glucosidase]], [[transglutaminase]], [[formate-dehydrogenase]], [[amidase]],
  [[cellobiose-2-epimerase]], [[glutamic-acid-decarboxylase]], [[alpha-galactosidase]],
  [[deoxynivalenol-degrading-enzyme]], [[glycosyltransferase]], [[malate-dehydrogenase]], [[lipase]],
  [[cellulase]], [[asparaginase]], [[glycoside-hydrolase]].
- **Computational models and software:** [[alphafold2]], [[alphafold3]], [[rosettafold]], [[proteinmpnn]],
  [[proteingan]], [[esm-ezy]], [[deepgh]], [[pro-prime]], [[caclens]], [[residpo]], [[emocpd]], [[thermorl]],
  [[proteinguide]], [[nevermore]], [[adaptive-protein-tokenizer]], [[rosetta]], [[foldx]],
  [[discovery-studio]], [[molecular-dynamics]], [[qm-mm]], [[protein-language-model]], [[inverse-folding]].
- **Organisms and strains:** [[komagataella-phaffii]], [[bacillus-subtilis]], [[escherichia-coli]] (production
  hosts, §4.1, p. 12; §5.2, p. 13), [[aspergillus-niger]] (mannanase source, §3.1.1, p. 7),
  [[lactobacillus-plantarum]] (phytase gene source, §3.1.2, p. 8), [[streptomyces-mobaraensis]]
  (transglutaminase source, §3.2.1, p. 9).
- **Substrates, products and matrices:** wheat flour and dough/bread, orange and apple juice, high-acid fruit
  pulp, toxin-contaminated cereal, soybean oligosaccharides, phenylethanol/phenylethyl glucoside
  (Table 1, p. 2; §2.2, p. 4; §3.3.1, p. 9).
- **Mycotoxins:** [[deoxynivalenol]], [[zearalenone]] (§2.2, p. 4; Table 1, p. 2).

## Conditions & Scale

The review reports conditions unevenly; most entries in Table 1 and the prose give temperature and sometimes
pH, rarely substrate concentration, buffer or enzyme dose.

- **Purified-enzyme assays** (`in vitro`): Table 1 labels one column "Performance in purified laboratory
  conditions" and names "purified buffer" for the mycotoxin case and "pH 3.0–5.0 purified buffer" for pectin
  lyase (Table 1, p. 2). Thermostability work is reported at a stated temperature (55–80 °C, 60 °C, 70 °C,
  80 °C, 100 °C) with an incubation time where given (§2.1–§3.1.2, pp. 3–8).
- **Food-matrix trials** (scale not stated): wheat flour rheology, bread baking, orange and apple juice, and
  real wheat flour for mycotoxin degradation (Table 1, p. 2; §2.2, p. 4). The source never says whether these
  were bench, pilot or industrial, so the scale is recorded as `not stated` throughout.
- **Computational results** (`in silico`): classifier accuracies and F1 scores (§2.3.1–§2.3.2, pp. 5–6).
- **Regulatory assays:** 90-day oral toxicity in rodents; in vitro simulated digestion with pepsin at pH 1.2
  and 37 °C (§5, p. 12; §5.4, p. 14).

## Scope & Structure

- **§2 Sequence-based design.** [[consensus-sequence-design]] (§2.1, pp. 2–3) and
  [[ancestral-sequence-reconstruction]] (§2.2, pp. 3–4) mine evolutionary information; §2.3 covers AI from SVMs
  and random forests through [[deep-learning|deep learning]] and CNNs to
  [[protein-language-model|PLMs]], then regression, hybrid ML+ASR
  strategies, and offline [[model-based-optimization]] with its [[out-of-distribution]] risks (pp. 4–6;
  Fig. 2, p. 4; Fig. 3, p. 5; Table 2, p. 5).
- **§3 Structure-based design.** [[molecular-docking]], MD and free-energy prediction (§3, p. 6;
  Table 3, p. 7), then
  [[distal-site-engineering]] via non-covalent interactions and [[disulfide-bond-engineering]]
  (§3.1, pp. 6–8; Fig. 4, p. 7), [[active-site-engineering]] for affinity, steric hindrance and flexibility
  (§3.2, pp. 8–9; Fig. 5, p. 8), and structure-based AI in four classes (§3.3, pp. 9–11; Fig. 6, p. 10).
- **§4 De novo design.** From [[rosetta]] theozyme matching to generative models, controlled generation
  (post-hoc ranking, [[classifier-free-guidance|classifier-free guidance]], exact guidance), and industrial
  translation
  (§4, pp. 11–12; Fig. 7, p. 11).
- **§5 Safety and regulation.** Allergenicity, toxicity, production-strain genomic safety,
  [[safe-by-design]], and the regulatory landscape (pp. 12–14; Fig. 8, p. 13).
- **§6 Conclusion and perspectives.** Obstacles and the proposed response: transfer learning, zero-shot
  prediction, physics-informed frameworks, and a move from single-enzyme optimisation to system-level
  metabolic engineering (pp. 14–15).

## Main Claims

- AI has moved enzyme engineering from the stochastic exploration of [[directed-evolution]] toward systematic
  study of sequence–structure–function relationships; the two are presented as complementary rather than
  opposed (§6, p. 14).
- Physics-based simulation is accurate but too costly for high-throughput screening of large mutational
  spaces, which is why it is being combined with AI (§1, p. 2).
- Computationally designed enzymes can keep their performance in real food matrices, which the review treats
  as the decisive test for food applications (§1, p. 2; Table 1, p. 2).
- Generative models create a new safety problem: designed sequences may contain amino-acid combinations that
  are rare or absent in nature, so safety assessment must enter the design stage (§1, p. 2; §5, p. 12).
- [[substantial-equivalence]] no longer works for enzymes generated or wholly synthesised by AI, and EFSA has
  acknowledged that current methods cannot reliably predict the allergenicity of de novo designed enzymes
  (§5.4, p. 14).
- Remaining obstacles: scarce high-quality functional data generated under realistic food-processing
  conditions; designed proteins that fail at expression, folding or in vivo activity; overfitting on sparse
  data; and downstream purification as the main economic bottleneck (§6, pp. 14–15).

## Quantitative Results

Every value is as printed in the source. "Scale" is `not stated` wherever the source does not say whether work
was bench, pilot or industrial (§7.7).

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Specific activity of maltogenic amylase V296F/K418I vs. wild type | 2.16 | -fold vs. wild type | not stated | in vitro | purified laboratory conditions; not stated | [[wu-2026-food-enzymes]] Table 1, p. 2 |
| Optimal temperature of maltogenic amylase V296F/K418I | 60 → 65 | °C | not stated | in vitro | purified laboratory conditions | [[wu-2026-food-enzymes]] Table 1, p. 2 |
| Residual activity of maltogenic amylase V296F/K418I | > 60 | % | not stated | in vitro | 30 min at 55–80 °C | [[wu-2026-food-enzymes]] Table 1, p. 2 |
| Dose of maltogenic amylase V296F/K418I for anti-staling vs. wild type | 45 vs. 60 | ppm | not stated | not stated | wheat flour rheological system | [[wu-2026-food-enzymes]] Table 1, p. 2 |
| Thermal denaturation limit of protease M84 | 85 → 92 | °C | not stated | in vitro | thermal shift assay | [[wu-2026-food-enzymes]] Table 1, p. 2 |
| ZEN and α-ZOL degraded by ZD7 | > 80 | % | not stated | not stated | real wheat flour; not stated | [[wu-2026-food-enzymes]] Table 1, p. 2 |
| Optimal pH of pectin lyase S514D/S538E | 4.0 | pH | not stated | in vitro | purified buffer | [[wu-2026-food-enzymes]] Table 1, p. 2 |
| Residual activity of pectin lyase S514D/S538E | > 90 | % | not stated | in vitro | 2-h incubation in pH 3.0–5.0 purified buffer | [[wu-2026-food-enzymes]] Table 1, p. 2 |
| Orange juice transmittance with pectin lyase S514D/S538E | 8.39 | -fold | not stated | not stated | orange juice; not stated | [[wu-2026-food-enzymes]] Table 1, p. 2 |
| Orange juice yield with pectin lyase S514D/S538E | 3.73 | -fold | not stated | not stated | orange juice; not stated | [[wu-2026-food-enzymes]] Table 1, p. 2 |
| Apple juice transmittance with pectin lyase S514D/S538E | 99.2 | % | not stated | not stated | apple juice; not stated | [[wu-2026-food-enzymes]] Table 1, p. 2 |
| Optimal temperature of xylanase TmxN3 | 100 | °C | not stated | in vitro | purified laboratory conditions | [[wu-2026-food-enzymes]] Table 1, p. 2 |
| Half-life of xylanase TmxN3 vs. wild type | 55 → 330 | min | not stated | in vitro | 100 °C | [[wu-2026-food-enzymes]] Table 1, p. 2 |
| Bread height with xylanase TmxN3 | ~30 | % increase | not stated | not stated | wheat dough/bread; not stated | [[wu-2026-food-enzymes]] Table 1, p. 2 |
| Bread hardness/gumminess with xylanase TmxN3 | > 50 | % reduction | not stated | not stated | wheat dough/bread; not stated | [[wu-2026-food-enzymes]] Table 1, p. 2 |
| Half-life (t1/2) of glutaminase mutant mPG-5M | 55.1 | -fold increase | not stated | in vitro | 60 °C; not stated | [[wu-2026-food-enzymes]] §2.1, p. 3 |
| Vmax of xylanase TmxN3 | 2.7 | -fold increase | not stated | in vitro | not stated | [[wu-2026-food-enzymes]] §2.2, p. 4 |
| Catalytic efficiency of xylanase TmxN3 | 1.7 | -fold improvement | not stated | in vitro | not stated | [[wu-2026-food-enzymes]] §2.2, p. 4 |
| Activity retained by xylanase TmxN3 | 87.3 | % | not stated | in vitro | 120 min at 100 °C | [[wu-2026-food-enzymes]] §2.2, p. 4 |
| Hardness, chewiness, stickiness of baking matrices with xylanase TmxN3 | 55.2, 40.1, 53.5 | % attenuation | not stated | not stated | "incorporation into baking matrices"; matrix, dose and conditions not stated | [[wu-2026-food-enzymes]] §2.2, p. 4 |
| T50^10 of DON-degrading mutant Anc216_M5 vs. wild type | 16.3 | °C increase | not stated | in vitro | not stated | [[wu-2026-food-enzymes]] §2.2, p. 4 |
| DON-degrading activity of Anc216_M5 vs. glyoxalase I enzyme OR9 | ~40 | % higher | not stated | in vitro | not stated | [[wu-2026-food-enzymes]] §2.2, p. 4 |
| Prediction accuracy of an SVM model for psychrophilic enzymes | 80.6 | % | n/a (computational) | in silico | amino acid composition descriptors | [[wu-2026-food-enzymes]] §2.3.1, p. 5 |
| Accuracy of the ACE model for acidophilic proteins | 91 | % | n/a (computational) | in silico | PLM embeddings + logistic regression | [[wu-2026-food-enzymes]] §2.3.2, p. 6 |
| F1-score of the ACE model | 93 | % | n/a (computational) | in silico | PLM embeddings + logistic regression | [[wu-2026-food-enzymes]] §2.3.2, p. 6 |
| Thermal stability of mannanase mutant mut5 | 70 | % increase | [[aspergillus-niger]] CBS513.8 | in vitro | 70 °C; not stated | [[wu-2026-food-enzymes]] §3.1.1, p. 7 |
| Melting temperature (Tm) of mannanase mutant mut5 | 2 | °C increase | [[aspergillus-niger]] CBS513.8 | in vitro | not stated | [[wu-2026-food-enzymes]] §3.1.1, p. 7 |
| Half-life of mannanase mutant mut5 | 7.8 | -fold increase | [[aspergillus-niger]] CBS513.8 | in vitro | not stated | [[wu-2026-food-enzymes]] §3.1.1, p. 7 |
| Melting temperature (Tm) of pullulanase mutant G692M | 3.8 | °C increase | not stated | in vitro | not stated | [[wu-2026-food-enzymes]] §3.1.1, p. 7 |
| Half-life of pullulanase mutant G692M vs. wild type | 2.1 | -fold increase | not stated | in vitro | 70 °C | [[wu-2026-food-enzymes]] §3.1.1, p. 7 |
| Catalytic efficiency of a glutamic acid decarboxylase mutant | 43.5 | -fold increase | not stated | in vitro | pH-driven; not stated | [[wu-2026-food-enzymes]] §3.1.1, p. 8 |
| Optimal reaction temperature of the phytase LpPH mutant | 15 | °C increase | [[lactobacillus-plantarum]] (gene source) | in vitro | not stated | [[wu-2026-food-enzymes]] §3.1.2, p. 8 |
| Half-life of nattokinase variants F50C-N109C and A15C-Q271C vs. wild type | 2.50 and 5.17 | -fold increase | not stated | in vitro | 55 °C | [[wu-2026-food-enzymes]] §3.1.2, p. 8 |
| Specific activity of nattokinase variants F50C-N109C and A15C-Q271C | 2.37 and 1.66 | -fold increase | not stated | in vitro | not stated | [[wu-2026-food-enzymes]] §3.1.2, p. 8 |
| Half-life of xylanase rMxylcd with an extra disulfide bond | > 5 | -fold increase | not stated | in vitro | 80 °C | [[wu-2026-food-enzymes]] §3.1.2, p. 8 |
| Catalytic efficiency of β-glucosidase Bgl3A mutants vs. wild type | 1.4–2.3 | -fold increase | not stated | in vitro | not stated | [[wu-2026-food-enzymes]] §3.2.1, p. 9 |
| Enzyme activity of transglutaminase TGm1 mutant E28T vs. wild type | 23.7 | % increase | [[streptomyces-mobaraensis]] | in vitro | not stated | [[wu-2026-food-enzymes]] §3.2.1, p. 9 |
| Screening radius around catalytic residue Cys64 (TGm1) | 15 | Å | [[streptomyces-mobaraensis]] | in silico | Discovery Studio virtual docking | [[wu-2026-food-enzymes]] §3.2.1, p. 9 |
| Enzymatic activity of formate dehydrogenase variant P68G vs. wild type | 11 | % increase | not stated | in vitro | not stated | [[wu-2026-food-enzymes]] §3.2.2, p. 9 |
| Catalytic activity of amidase variant I97L/G195A vs. wild type | 6.2 | -fold increase | not stated | in vitro | not stated | [[wu-2026-food-enzymes]] §3.2.3, p. 9 |
| Soluble, catalytically active malate dehydrogenase variants from ProteinGAN | 24 | % | n/a (in vitro test) | in vitro | in vitro test conditions; not stated | [[wu-2026-food-enzymes]] §4, p. 12 |
| Amino acid substitutions in ProteinGAN variants | up to 106 | substitutions | n/a (designed sequences) | in vitro | the substituted variants were among those "soluble and showed malate dehydrogenase catalytic activity under in vitro test conditions"; conditions not stated | [[wu-2026-food-enzymes]] §4, p. 12 |
| Allergenicity screening window and identity threshold | 80 aa; > 35 | amino acids; % identity | n/a (bioinformatic) | in silico | sliding window vs. known allergens | [[wu-2026-food-enzymes]] §5.1, p. 13 |
| Regulatory allergenicity criterion | ≥ 35 | % identity over an 80-aa window | n/a (bioinformatic) | in silico | OECD/FAO/WHO frameworks | [[wu-2026-food-enzymes]] §5.4, p. 14 |
| Subchronic oral toxicity study duration | 90 | days | rodents | not stated | OECD test guidelines | [[wu-2026-food-enzymes]] §5, p. 12; §5.4, p. 14 |
| Simulated digestion conditions for degradation stability | pH 1.2; 37 | pH; °C | n/a (in vitro) | in vitro | pepsin | [[wu-2026-food-enzymes]] §5.4, p. 14 |

## Figures & Tables

- **Fig. 1** (p. 3): the integrated rational-design framework as three concentric rings (sequence-based,
  structure-based, de novo). Read via: visual. →
  [[extracted/wu-2026-food-enzymes/figures/fig-1.md|description]]
- **Fig. 2** (p. 4): sequence-based workflow — collection, alignment, consensus analysis, ASR — with tool
  lists. Read via: visual. → [[extracted/wu-2026-food-enzymes/figures/fig-2.md|description]]
- **Fig. 3** (p. 5): sequence-to-function AI workflow, from traditional ML to PLMs, and downstream tasks
  through to food applications. Read via: visual. →
  [[extracted/wu-2026-food-enzymes/figures/fig-3.md|description]]
- **Fig. 4** (p. 7): tools for distal-site design, split into non-covalent and disulfide pathways, with an
  inset keying four interaction types. Read via: visual. →
  [[extracted/wu-2026-food-enzymes/figures/fig-4.md|description]]
- **Fig. 5** (p. 8): active-site design — docking, binding-energy and pocket tools, plus affinity, steric
  hindrance and flexibility mechanisms. Read via: visual. →
  [[extracted/wu-2026-food-enzymes/figures/fig-5.md|description]]
- **Fig. 6** (p. 10): structure-based AI in four panels (prediction, generation, inverse folding, holistic).
  Read via: visual. → [[extracted/wu-2026-food-enzymes/figures/fig-6.md|description]]
- **Fig. 7** (p. 11): de novo design as two pathways, structure-based matching and generative sequence design.
  Read via: visual. → [[extracted/wu-2026-food-enzymes/figures/fig-7.md|description]]
- **Fig. 8** (p. 13): the three-stage safety and regulatory framework. Read via: visual. →
  [[extracted/wu-2026-food-enzymes/figures/fig-8.md|description]]
- **Table 1** (p. 2): performance of five computationally designed enzymes in purified conditions versus
  complex food matrices. Read via: text-layer, visual. →
  [[extracted/wu-2026-food-enzymes/tables/table-1.md|table]]
- **Table 2** (p. 5): eight sequence-based AI applications, with algorithm, enzyme and application. Read via:
  text-layer, visual. → [[extracted/wu-2026-food-enzymes/tables/table-2.md|table]]
- **Table 3** (p. 7): structure-based tools by method (docking, MD, folding free energy), with applications and
  websites. Read via: text-layer, visual. → [[extracted/wu-2026-food-enzymes/tables/table-3.md|table]]
- **Equations:** none in the source. One inline expression needed a visual read; see
  [[extracted/wu-2026-food-enzymes/equations.md|equations]].

![[extracted/wu-2026-food-enzymes/figures/fig-1.png]]

## Limitations & Open Questions

Stated by the review:

- High-quality functional data generated under realistic food-processing conditions remain scarce, and
  overfitting on sparse data limits generalisation to new functional spaces (§6, pp. 14–15).
- Designed proteins often fail at efficient expression, proper folding or in vivo activity (§6, p. 14).
- Downstream purification (chromatography, filtration) is a major economic bottleneck, with purification costs
  significantly higher than for crude formulations (§6, p. 15).
- Proxy models in offline [[model-based-optimization]] suffer [[out-of-distribution]] failure and objective
  exploitation, producing inflated in-silico predictions for sequences that may misfold (§2.3.3, p. 6).
- Token-based structure generation sacrifices continuous spatial resolution and shows limited active-site
  fidelity (§3.3.2, p. 10).
- Controlled generation faces a trade-off between guidance strength and sequence diversity; over-conditioning
  collapses exploration (§4, p. 12).
- Integrating reliable safety predictors is hard for de novo proteins beyond existing training distributions,
  so [[safe-by-design]] must remain supplementary to experimental validation (§5.3, p. 14).
- EFSA has explicitly acknowledged that current methods cannot reliably predict the allergenicity of de novo
  designed enzymes, and the FDA framework has no dedicated protein-specific allergenicity guidance
  (§5.4, p. 14).
- Static allergenicity prediction is insufficient because processing changes protein conformation and IgE/IgG
  binding, so assessment must extend to the final product matrix (§5.1, p. 13).

Found during ingest:

- The review gives no reaction conditions for most reported results (substrate, buffer, enzyme dose, and often
  time), and never states whether food-matrix trials were bench, pilot or industrial. Cross-study comparison of
  the numbers above is therefore limited (ingest observation).
- Table 1 reports the two protease and mycotoxin rows without any numeric value for the complex-matrix column
  beyond ">80%", so "maintained high degradation efficiency" cannot be quantified (ingest observation).
- Several figures name tools that the body text never mentions (Fig. 2: MAFFT, MUSCLE, ClustalO, WebLogo,
  GRASP, Ancescon, PAML, MEGA 11, Kingfisher; Fig. 4: PROSS, VMD; Fig. 5: MOE, SYBYL-X, Vina, LIGSITE, PAR-3D,
  molsoft, fpocket). The figures are broader than the text; this is not a conflict (ingest observation).
- ([[extracted/wu-2026-food-enzymes/gaps.md|gaps]] item 3) Table 3 attributes the [[discovery-studio]] docking study of Wang et al. (2021) to
  "Glutaminase", while
  §3.2.1 (p. 9) attributes the same reference to glutamine transaminase TGm1, i.e. [[transglutaminase]]
  (Table 3, p. 7; §3.2.1, p. 9; ingest observation).

> [!contradiction] Which enzyme the Table 3 docking row belongs to
> Table 3 lists docking with [[discovery-studio]] applied to "Glutaminase (Wang et al., 2021)"
> (Table 3, p. 7), while the text says that reference used Discovery Studio on "glutamine transaminase TGm1
> from Streptomyces mobaraenesis" (§3.2.1, p. 9); the reference list has one Wang et al. 2021 entry, on
> *S. mobaraensis* transglutaminase. The Table 3 label is most likely an error (ingest inference), so the
> application is recorded on [[transglutaminase]] and only with a caveat on [[glutaminase]].
> See [[contradictions#wu-wang-2021-glutaminase-versus-transglutaminase]].

- ([[extracted/wu-2026-food-enzymes/gaps.md|gaps]] item 4) §3.2 cites Schrödinger Glide to Goodsell et al. (1996), the AutoDock paper, while
  Table 3 cites it to
  Friesner et al. (2004), Glide's own paper in the reference list (§3.2, p. 8; Table 3, p. 7; p. 16;
  ingest observation). A citation slip with no effect on any claim; see
  [[contradictions#wu-glide-cited-to-autodock-paper]] and [[molecular-docking]].
- Minor internal inconsistencies, all recorded in the audit: the figure spelling "DISULFID" versus the text's
  "DISULFIND" (§3.1.2, p. 8); Fig. 8's tiered-assessment pyramid runs apex-down while §5.4 (p. 14) lists the
  same four steps bottom-up; and figure typos ("Ancestral Squence Reconstruction", "Residuse", "Function
  Protein") (ingest observation).

- **Two image-level losses** (ingest observation), in [[extracted/wu-2026-food-enzymes/gaps.md|gaps]]: the illustrative amino-acid
  strings drawn in Figs. 1, 2, 3, 7 and 8 are decorative sequence art, not data, and were not
  transcribed (item 1); and the two residue labels on the hydrophobic-interaction cartoon of Fig. 4's
  top-right inset are illegible even at 400 dpi, so that pair is recorded as unread (item 2).

## Entities

- [[maltogenic-amylase]]: enzyme, engineered example (Table 1)
- [[protease]]: enzyme, engineered example (Table 1) and RoseTTAFold modelling target
- [[zearalenone-degrading-enzyme]]: enzyme, AI-mined example (Table 1)
- [[pectin-lyase]]: enzyme, engineered example (Table 1)
- [[xylanase]]: enzyme, ancestral and disulfide-engineered examples
- [[glutaminase]]: enzyme, consensus + stability-prediction example
- [[mannanase]]: enzyme, virtual saturation mutagenesis example
- [[pullulanase]]: enzyme, folding-free-energy example
- [[phytase]]: enzyme, disulfide engineering example
- [[nattokinase]]: enzyme, disulfide engineering example
- [[beta-glucosidase]]: enzyme, substrate-affinity example
- [[transglutaminase]]: enzyme, active-site screening and disulfide example
- [[formate-dehydrogenase]]: enzyme, steric-hindrance example
- [[amidase]]: enzyme, loop-flexibility example
- [[cellobiose-2-epimerase]]: enzyme, loop-exchange example
- [[glutamic-acid-decarboxylase]]: enzyme, CpHMD-guided example
- [[alpha-galactosidase]]: enzyme, AlphaFold + MD example
- [[deoxynivalenol-degrading-enzyme]]: enzyme, ASR example
- [[glycosyltransferase]]: enzyme, ancestral UGTAn85 and tool-application example
- [[malate-dehydrogenase]]: enzyme, ProteinGAN generative example
- [[lipase]], [[cellulase]], [[asparaginase]], [[glycoside-hydrolase]]: enzyme, AI application targets (Table 2)
- [[alphafold2]], [[alphafold3]], [[rosettafold]]: computational-model, structure prediction
- [[proteinmpnn]], [[inverse-folding]]: computational-model, sequence design from structure
- [[proteingan]], [[adaptive-protein-tokenizer]], [[rfdiffusion]]: computational-model, generative design
- [[esm-ezy]], [[deepgh]], [[pro-prime]], [[caclens]], [[protein-language-model]]: computational-model,
  sequence-based AI
- [[residpo]], [[proteinguide]], [[nevermore]], [[emocpd]], [[thermorl]]: computational-model, guidance and
  optimisation
- [[rosetta]], [[foldx]], [[discovery-studio]], [[molecular-dynamics]], [[qm-mm]],
  [[molecular-docking]]: computational-model, physics-based tools (docking is one of the three structure-based
  method groups of Table 3, p. 7, and is used in the ASR, affinity and steric-hindrance cases, §2.2, p. 4;
  §3.2.1, p. 9; §3.2.2, p. 9)
- [[classifier-free-guidance]]: computational-model, one of the three controlled-generation strategies
  compared in §4 (p. 12)
- [[directed-evolution]], [[rational-design]], [[consensus-sequence-design]],
  [[ancestral-sequence-reconstruction]], [[de-novo-protein-design]], [[disulfide-bond-engineering]],
  [[distal-site-engineering]], [[active-site-engineering]], [[protein-hallucination]]: engineering-method
- [[model-based-optimization]], [[out-of-distribution]], [[stability-activity-tradeoff]], [[safe-by-design]],
  [[food-matrix-effects]]: concept
- [[komagataella-phaffii]], [[bacillus-subtilis]], [[escherichia-coli]], [[aspergillus-niger]],
  [[lactobacillus-plantarum]], [[streptomyces-mobaraensis]]: organism-strain
- [[gras]], [[allergenicity-assessment]], [[toxicity-assessment]], [[production-strain-safety]],
  [[substantial-equivalence]]: regulatory-safety
- [[efsa]], [[fda]]: organization
- [[catalytic-efficiency]], [[melting-temperature]], [[half-life]]: metric
- [[deoxynivalenol]], [[zearalenone]]: compound-metabolite
- [[diffusion-model]]: computational-model, discussed at §3.3.2, p. 10; §4, pp. 11–12; Fig. 1, p. 3
- [[generative-adversarial-network]]: computational-model, discussed at §3.3.2, p. 10; §4, p. 12
- [[generative-ai]]: concept, discussed at §1, p. 2; §4, pp. 11–12
- [[machine-learning]]: concept, discussed at §2.3, pp. 4–5; §2.3.1, p. 5; §2.3.3, p. 6; §6, p. 15
- [[optimal-temperature]]: metric, discussed at §1, p. 1; §3.1.2, p. 8; Table 1, p. 2; Table 2, p. 5; Fig. 3, p. 5
- [[protein-data-bank]]: dataset, discussed at §3.2.1, p. 9; reference list, pp. 18–19
- [[transfer-learning]]: concept, discussed at §6, pp. 14–15
- [[transformer]]: computational-model, discussed at §2.3.2, pp. 5–6
- [[uniprot]]: dataset, discussed at §2.3.2, p. 6 (UniRef50); §5.2, p. 13 (ToxProt); reference list, p. 16

Mentioned without a page: JECFA, OECD, FAO, WHO, Codex-style weight-of-evidence framework, AllergenOnline,
AlgPred 2.0, SDAP, ToxProt, ToxinPred2, BLASTp, ChEMBL, SignalP 6.0, CamSol, Aggrescan3D, Modeller,
Swiss-PdbViewer, iCn3D, DISULFIND, DeepSulf, DbDv2.0, MODIP, BridgeD, I-Mutant3.0, dDFIRE, DynaMut2, FireProt,
Dezyme, DDG, PROSS, BLAST/Psi-BLAST, CD-HIT, ClustalX, ClustalO, MAFFT, MUSCLE, ESPript 3.0, Consensus Finder,
PSSM, WebLogo, GRASP, Ancescon, PAML, MEGA 11, FastML, Swiss-Model, AutoDock, Glide, SwissDock, Vina, MOE,
SYBYL-X, GROMACS, AMBER, NAMD, CHARMM, CP2K, Gaussian ONIOM, PLUMED, PyMOL, UCSF Chimera/ChimeraX, VMD,
SiteMap, CASTp, LIGSITE, PAR-3D, fpocket, molsoft, MM/PBSA, Prime MM/GBSA, Grad-CAM, ESM-IF, ESMFold,
OmegaFold, ProtGPT2, trRosetta, CHASE, UniRef50, GT-Predict, GASP,
MCIC, DeEPn, EZYDeep, ACE model, Gaussian processes, deep ensembles, carrageenase, alginate lyase, lytic
polysaccharide monooxygenase, sucrose phosphorylase, inulosucrase, fructosyltransferase, esterase, serine
protease, 4,6-α-glucanotransferase, endo-α-N-acetylgalactosaminidase, glyoxalase I (OR9), α-ZOL,
phenylethyl glucoside, soybean oligosaccharides, programmed cell death protein 1.

## Relation to Other Sources

[[steuer-2026-bitter-peptides]] (2026) applies the same families of tools — a protein language model for
generation, a learned classifier for filtering — outside catalysis, to short taste-active peptides. It is a
second, independent source for [[protein-language-model]] and [[de-novo-protein-design]], and its validation
endpoint is human sensory perception rather than an in vitro assay, so none of its numbers can be compared
with this review's catalytic and thermal values (§7.7). Where this review treats experimental validation of
generated sequences as the field's bottleneck (§4, p. 12), that paper validates every selected design but
does not report how many generated candidates were discarded (ingest observation).

Points to watch as further sources arrive:

- Its quantitative claims are second-hand, taken from primary studies. Where a later source reports the same
  experiment at first hand, the primary account governs, and any difference in conditions or scale must be
  stated next to the comparison (§7.7).
- Its framing of [[directed-evolution]] as superseded by rational and AI-driven design is a review's
  perspective; sources arguing the opposite would create a tension rather than a contradiction.
- Its claim that [[substantial-equivalence]] fails for AI-designed enzymes is attributed to one cited group
  (Kedar et al., 2024) and repeated three times in §5.4 (p. 14); treat it as that group's position until a
  second source confirms it (ingest observation).
- Its regulatory argument has a counterpart in practice: [[steuer-2026-bitter-peptides]] takes de novo
  designed sequences to human tasting with no allergenicity or toxicity assessment reported
  ([[contradictions#allergenicity-prediction-for-de-novo-enzymes]]).

[[xiao-2025-ml-omics]] (2025) reviews ML with omics data in food analysis and nutrition. It shares the
toolbox but not the task: it uses ML to classify and predict, not to design proteins, and contains no enzyme
engineering. It adds the classical methods this review barely mentions ([[random-forest]],
[[support-vector-machine]], [[principal-component-analysis]]) and is a second source for
[[convolutional-neural-network]]s and [[graph-neural-network]]s, the architectures behind [[deepgh]] and
[[caclens]]. Its one sentence on [[alphafold2]] calls it a docking tool that predicts binding affinities,
which differs from this review's account of it as a structure predictor
([[contradictions#alphafold2-docking-and-affinity-claim]]); its one mention of GANs, for food-image
augmentation, is appended to [[contradictions#gan-limitations-versus-proteingan-success]].

- **Register entries involving this source:**
  [[contradictions#esm-ezy-target-text-versus-reference-title]],
  [[contradictions#ai-tm-gain-claim-versus-reported-values]], [[contradictions#gan-limitations-versus-proteingan-success]],
  [[contradictions#allergenicity-prediction-for-de-novo-enzymes]],
  [[contradictions#t50-superscript-definition-unstated]],
  [[contradictions#alphafold2-docking-and-affinity-claim]],
  [[contradictions#scope-of-generative-design-parts-versus-pathways]],
  [[contradictions#maturity-of-de-novo-protein-design]],
  [[contradictions#wu-wang-2021-glutaminase-versus-transglutaminase]],
  [[contradictions#wu-glide-cited-to-autodock-paper]]   (auto-maintained, §8.1 step 8)
