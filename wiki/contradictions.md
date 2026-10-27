---
title: "Contradictions, Tensions & Open Questions"
type: meta
aliases: []
sources: [wu-2026-food-enzymes, steuer-2026-bitter-peptides, xiao-2025-ml-omics, kim-2026-genai-synbio, guo-2026-milk-proteins, lu-2026-microbial-proteins, li-2026-baijiu-yeasts, ren-2026-protein-generation, shi-2026-ai-enzyme-engineering, ullah-2026-enzyme-engineering, li-2024-phenolic-acids, chen-2020-terpenoid-flavor, du-2024-synthetic-promoter, yin-2024-dcpf1-glutamicum]
created: 2026-10-16
updated: 2026-10-27
---

# Contradictions, Tensions & Open Questions

Register of places where sources disagree or leave questions open. Each entry below is a level-2 heading
whose text is its anchor (`[[contradictions#<anchor>]]`). Types:
- **contradiction:** incompatible claims about the same thing under comparable conditions (also within one
  source, e.g. text vs. table).
- **tension:** different framings, emphases or conclusions that aren't strictly incompatible, including
  different numbers obtained under different conditions or scales.
- **open question:** something the sources explicitly leave unresolved.

Since 2026-10-23, a problem inside one source is registered only if it changes, or leaves undecidable,
what the wiki states (a number, unit, host, attribution, classification or count). Minor slips that
change no wiki statement, such as a citation pointing at the wrong reference for an undisputed fact,
are kept in the source's `gaps.md` and on its source page instead (`wiki-page-format` §7.4). Entries
made before that date stay as they were.

With sixteen sources ingested, nine entries span sources
(gan-limitations-versus-proteingan-success, alphafold2-docking-and-affinity-claim,
bitter-peptide-classifier-accuracy, scope-of-generative-design-parts-versus-pathways,
maturity-of-de-novo-protein-design, inverse-folding-redesign-versus-molecular-identity,
c-glutamicum-maturity-milk-versus-globins, yeast-robustness-to-product-toxicity,
arog-feedback-resistant-allele-designation); every other entry is within one source or an open
question a source states. Eight of the nine are tensions; the ninth,
arog-feedback-resistant-allele-designation, is the first cross-source **contradiction** — two sources
give the same enzyme allele two different designations.

## gan-limitations-versus-proteingan-success

- **Type:** tension (within one source)
- **Sources:** [[wu-2026-food-enzymes]], [[xiao-2025-ml-omics]] (update only), [[kim-2026-genai-synbio]] (update only), [[shi-2026-ai-enzyme-engineering]] (update only), [[ren-2026-protein-generation]] (update only), [[du-2024-synthetic-promoter]] (update only)
- **Claim A:** Early continuous-space generative models, "such as generative adversarial networks[,]
  struggled with this dual requirement due to mode collapse and the inherent difficulty of modeling
  high-dimensional physical constraints", a limitation "largely overcome by the advent of diffusion models"
  ([[wu-2026-food-enzymes]] §3.3.2, p. 10).
- **Claim B:** "ProteinGAN has been successfully used in the design of food enzymes", with 24% of generated
  malate dehydrogenase variants soluble and catalytically active, including variants with up to 106
  substitutions ([[wu-2026-food-enzymes]] §4, p. 12).
- **Conditions:** Claim A concerns generation of 3D structures, where physical constraints are
  high-dimensional; Claim B concerns generation of sequences, tested in vitro for solubility and activity.
  Neither claim states a scale beyond in vitro testing.
- **Notes:** The two claims are about different tasks, so they are not strictly incompatible: GANs may be
  weak at structure generation and still work for sequence generation. The review never says this explicitly,
  and reads as if GANs were superseded while its own strongest generative evidence comes from a GAN
  (ingest observation). Recorded as a tension so that a later source reporting GAN failures or successes for
  either task can be compared against it.
- **Update ([[xiao-2025-ml-omics]]):** The third source mentions GANs only once, for a third task: "Generative
  Adversarial Networks (GANs) for augmenting food image data sets and transfer learning for boosting model
  generalizability have enabled the reliable detection of appearance-related quality issues across diverse food
  categories" ([[xiao-2025-ml-omics]] §5.2, p. 11). This is a further GAN success claim, for image data, and
  says nothing about structure or sequence generation; it neither resolves nor sharpens the tension (ingest
  observation).
- **Update ([[kim-2026-genai-synbio]]):** The fourth source adds a fourth task, with experimental
  validation: GANs designed [[promoter]]s ("A pioneering study employed a Wasserstein GAN (WGAN) trained on
  native E. coli promoters to generate synthetic variants with tunable expression strengths, which were
  validated in E. coli"), [[enhancer]]s, [[ribosome-binding-site]]s, 5′ [[untranslated-region]] fragments
  and [[rna-toehold-switch]]es that "outperformed training-set sequences when tested in E. coli"
  ([[kim-2026-genai-synbio]] pp. 5, 6, 8). Like the earlier sources it says nothing about GANs for
  *structure* generation, so the tension is still untested; but it strengthens the pattern that GANs
  succeed on sequence-level tasks. It adds its own qualification, that early GAN work "remained confined to
  functional plausibility within isolated elements without capturing long-range or combinatorial
  dependencies" (p. 6) — a limitation of scope rather than of the architecture
  `(ingest observation)`.
- **Update ([[shi-2026-ai-enzyme-engineering]], [[ren-2026-protein-generation]]):** neither repeats
  wu's verdict. shi presents GANs and diffusion as "Two primary architectures [that] dominate this
  space" and restates the [[proteingan]] malate-dehydrogenase success directly (§3.2.3, p. 6; §4.3,
  p. 9); ren builds its own generator's third module on a conditional Wasserstein GAN and benchmarks
  two further GANs (§Method, p. 5; §Comparative analysis, pp. 7–8). Both concern sequence generation,
  so neither tests wu's structure-generation claim, and the entry stands (ingest observation).
- **Update ([[du-2024-synthetic-promoter]]):** the first source to report a GAN failing in its own
  hands, and it does so on **sequence** generation — the half the entry's Notes offered as the
  reconciliation. The group that published the WGAN [[kim-2026-genai-synbio]] calls "a pioneering
  study" writes that "Previous promoter generation approach with WGAN employed Wasserstein distance,
  gradient penalty, and residual block to address this issue, but we still encountered
  [[mode-collapse]] during the training process, where every sequence resembled a same pattern like
  "AAA … AAA"", adding that the phenomenon "is particularly severe in discrete data spaces, such as
  DNA" (p. 6). The failure is measured, not anecdotal: across a 60-epoch sweep the WGAN's
  intra-sample [[edit-distance]] is lowest and least stable, and in the published comparison it is
  trained for 12 epochs against 100 for two diffusion models "since higher training epochs might lead
  to mode collapse and unstable output" (p. 4; Fig. 3A, p. 7). **This does not resolve the entry** —
  no source still tests GANs on structure generation — but it removes the reconciliation the Notes
  proposed: mode collapse is not confined to structure-space GANs, and a GAN can succeed at a
  sequence task (the same WGAN produced validated promoters) while being unreliable at it. The
  honest reading across all six sources is that GAN success claims and GAN mode-collapse claims are
  about reliability, not capability (ingest inference).
- **Status:** open (no source yet tests GANs on structure generation directly)
- **Pages affected:** [[proteingan]], [[de-novo-protein-design]], [[xiao-2025-ml-omics]],
  [[generative-adversarial-network]], [[kim-2026-genai-synbio]], [[promoter]], [[enhancer]],
  [[ribosome-binding-site]], [[untranslated-region]], [[rna-toehold-switch]],
  [[shi-2026-ai-enzyme-engineering]], [[ren-2026-protein-generation]], [[proteinrg]], [[proteogan]],
  [[oplgan]], [[du-2024-synthetic-promoter]], [[mode-collapse]], [[diffusion-model]]

## allergenicity-prediction-for-de-novo-enzymes

- **Type:** open question
- **Sources:** [[wu-2026-food-enzymes]], [[steuer-2026-bitter-peptides]] (update only),
  [[ren-2026-protein-generation]] (update only), [[lu-2026-microbial-proteins]] (update only)
- **Question:** Can the allergenicity of de novo designed enzymes be predicted reliably enough for
  regulatory use?
- **Positions:** [[efsa]] "has explicitly acknowledged that current methods are insufficient to reliably
  predict the allergenicity of de novo designed enzymes", and "[t]he FDA framework does not provide
  dedicated, protein-specific guidelines for allergenicity prediction"
  ([[wu-2026-food-enzymes]] §5.4, p. 14). The review's own position is that static sequence- or
  structure-based prediction is insufficient because processing alters conformation and IgE/IgG binding, so
  assessment must extend to the final product matrix (§5.1, p. 13), and that future frameworks must combine
  computational prediction, high-throughput experimental screening and probabilistic risk modelling
  (§5.4, p. 14).
- **Conditions:** The 80-amino-acid sliding window at ≥ 35% identity is the current bioinformatic criterion;
  it is a sequence-similarity test, which is why it is said to fail for sequences with no natural homologue
  (§5.1, p. 13; §5.4, p. 14).
- **Notes:** This is the review's own framing of an unresolved regulatory gap, not a disagreement between
  sources. It bears directly on whether [[safe-by-design]] can be relied on, since the review states that
  SbD "must therefore operate as a supplementary strategy" (§5.3, p. 14).
- **Update ([[steuer-2026-bitter-peptides]]):** The second source designs novel food-relevant sequences —
  short peptides generated de novo and then eaten by a human panel — and reports no allergenicity, toxicity
  or safety assessment of any kind; its only pre-tasting checks are identity and purity by UHPLC-ToF-MS and
  qHNMR, plus ethics approval for the sensory study ([[steuer-2026-bitter-peptides]] §Results and
  discussion, p. 4; §Methods, p. 6). This neither answers nor sharpens the regulatory question, but it is
  evidence of the gap the review describes: a de novo design study that reaches human ingestion without
  engaging the allergenicity framework at all (ingest observation). Whether short peptides fall outside that
  framework is not discussed in either source.
- **Update ([[ren-2026-protein-generation]]):** A third source makes the gap concrete in the opposite
  direction: it sets out to design around an allergen. Lysozyme is introduced as an enzyme used in "food
  preservation" whose natural source is a problem — "Most natural lysozyme is derived from bird species,
  which poses a problem for individuals allergic to egg white" — and the stated aim is "to obtain protein
  sequences with desired functions that could remove the effect of allergenicity"
  ([[ren-2026-protein-generation]] §Introduction, pp. 1–2). The paper then reports no allergenicity
  measurement, prediction or assessment of any kind; its evaluation is distributional and structural
  (ingest observation). Set against [[lu-2026-microbial-proteins]], which records that the FDA requires
  the "egg white lysozyme" label whatever organism produced it, the open question sharpens into a
  specific one that no source in this wiki answers: whether a designed sequence that is no longer the
  natural allergen would be treated as one (ingest inference). See [[lysozyme]].
- **Status:** open
- **Pages affected:** [[allergenicity-assessment]], [[efsa]], [[fda]], [[safe-by-design]],
  [[de-novo-protein-design]], [[steuer-2026-bitter-peptides]], [[ren-2026-protein-generation]],
  [[lu-2026-microbial-proteins]],
  [[lysozyme]]

## t50-superscript-definition-unstated

- **Type:** tension (minor) (uncertain)
- **Sources:** [[wu-2026-food-enzymes]]
- **Claim A:** The thermostability gain of the DON-degrading mutant Anc216_M5 is reported as "a 16.3 °C
  increase in T50^10" ([[wu-2026-food-enzymes]] §2.2, p. 4), without defining the symbol.
- **Claim B:** Elsewhere the same property is reported as melting temperature Tm ([[mannanase]] +2 °C,
  [[pullulanase]] +3.8 °C; §3.1.1, p. 7) or as a thermal denaturation limit from a thermal shift assay
  ([[protease]] M84, 85 → 92 °C; Table 1, p. 2).
- **Conditions:** Each measure uses a different assay and a different definition of "stability"; none of the
  three is reported with assay conditions beyond the temperature.
- **Notes:** Not a factual conflict but a comparability problem: the review's thermostability numbers cannot
  be placed on one scale. By convention T50^10 is the temperature leaving 50% residual activity after 10 min
  (background, not from sources), but the review does not say so, so the wiki does not treat the three
  measures as equivalent. The expression is also garbled by text extraction and was read visually at 300 dpi
  (ingest observation).
- **Status:** open (a later source defining the measure, or reporting the same enzyme with Tm, would resolve
  it)
- **Pages affected:** [[melting-temperature]], [[deoxynivalenol-degrading-enzyme]]

## selection-lists-versus-table-2-predictions

- **Type:** contradiction (within one source)
- **Sources:** [[steuer-2026-bitter-peptides]]
- **Claim A:** The 30 selected peptides comprise "14 predicted bitter peptides (EVF, FFR, FPE, FRP, LEQ,
  PEV, PNS, RPP, RRP, LDL, RPY, GDFF, WGG, GPPG) and 16 candidate non-bitter peptides (AME, EVM, PQN, PVR,
  QPE, QQK, QQP, QTP, RPL, RAPF, RQPF, KALPQ, KAP, KLP, KI, VAEQ)"
  ([[steuer-2026-bitter-peptides]] §Results and discussion, p. 4).
- **Claim B:** Table 2 lists 30 peptides whose "BitterPep-GCN prediction" column gives 18 bitter and 12
  non-bitter. RPL, RAPF, RQPF, KLP and KI are labelled bitter there, not non-bitter; WGG does not appear in
  the table at all; TAEQ appears in the table (predicted non-bitter) but in neither text list
  ([[steuer-2026-bitter-peptides]] Table 2, p. 4).
- **Conditions:** Both claims describe the same 30-peptide selection and the same model's output; no
  difference in conditions, scale or assay can explain the difference.
- **Notes:** The two statements cannot both be right. Which version the confusion matrix (Fig. 3, p. 5) used
  cannot be determined from the article. Table 2's prediction column, applied to the 26 conclusive
  peptides, gives 15 predicted bitter (14 true positives, 1 false positive: GDFF) and 11 predicted
  non-bitter (10 true negatives, 1 false negative: TAEQ). The matrix's 15 / 5 / 1 / 10 then requires that
  only one of the five Table 1 agonists was predicted bitter and the other four were false negatives. The
  article states neither this nor the predictions for the Table 1 peptides, so whether Table 2 is the
  operative version stays open (Table 2, p. 4; Fig. 3, p. 5) (ingest inference), and the text is never
  corrected. The missing peptide WGG is the
  sharper problem: it is named as a selected, predicted-bitter peptide and then has no result anywhere in
  the article, so whether it was tested is unknown. Recorded in
  [[extracted/steuer-2026-bitter-peptides/gaps.md|gaps]] item 5.
- **Status:** open (resolvable only from the supplementary file or the authors' repository, neither of which
  is in `raw/`)
- **Pages affected:** [[bitterpep-gcn]], [[steuer-2026-bitter-peptides]]

## non-bitter-count-versus-stated-criterion

- **Type:** contradiction (within one source)
- **Sources:** [[steuer-2026-bitter-peptides]]
- **Claim A:** The decision rule: "a peptide was classified as bitter if the bitter taste was detected by at
  least 7 of the 12 panelists (n ≥ 7), and classified as non-bitter if the bitter taste was detected by no
  more than 4 panelists (n ≤ 4)", with 5 or 6 panelists leaving a peptide inconclusive. On that basis the
  paper reports "15 novel bitter peptides and 11 non-bitter peptides" and four inconclusive peptides (LDL,
  RPY, KALPQ, KI) ([[steuer-2026-bitter-peptides]] §Results and discussion, p. 4).
- **Claim B:** Applying that rule to Table 2 gives 15 bitter (n ≥ 7) — which matches — but 10 non-bitter
  (n ≤ 4) and five inconclusive, the fifth being QPE, for which bitterness was reported by 5 panelists
  ([[steuer-2026-bitter-peptides]] Table 2, p. 4; ingest observation).
- **Conditions:** Same panel, same 30 peptides, same criterion; the counts are of the same quantity.
- **Notes:** Fig. 3 encodes 11 true non-bitter peptides (10 + 1), so the figure follows the reported count
  rather than the stated rule. If QPE were moved to inconclusive, the matrix would cover 30 peptides, not
  the 31 its caption states. So the discrepancy is not a typographical slip in one place; either QPE was
  classified by a criterion other than the printed one, or the printed criterion is not the one used. The
  arithmetic of the reported metrics (80 %, 93 %, 0.83) follows from the matrix as printed, so the headline
  performance figures are internally consistent whichever way this is resolved. Recorded in
  [[extracted/steuer-2026-bitter-peptides/gaps.md|gaps]] item 6.
- **Status:** open
- **Pages affected:** [[bitterpep-gcn]], [[sensory-panel]], [[bitter-peptide]],
  [[steuer-2026-bitter-peptides]]

## threshold-unit-mismatch-in-table-2

- **Type:** contradiction (within one source) (uncertain)
- **Sources:** [[steuer-2026-bitter-peptides]]
- **Claim A:** Table 2 reports each bitter taste threshold twice, in µmol/L and in mg/L, as two
  measurements of the same quantity ([[steuer-2026-bitter-peptides]] Table 2, p. 4).
- **Claim B:** The two columns imply a molar mass per peptide (mg/L ÷ µmol/L × 1000). That implied mass
  agrees with the peptide's actual molecular mass, within rounding, for 16 of the 26 peptides carrying both
  values across Tables 1 and 2 (all 5 in Table 1; 11 of the 21 in Table 2 — VAEQ has a µmol/L value
  but no mg/L value), but differs by more than 5 % for ten Table 2 peptides: FRP (−6 %), RPL (+9 %), RAPF (+30 %), RQPF (−64 %),
  GDFF (+25 %), GPPG (+25 %), TAEQ (−37 %), LDL (+50 %), RPY (−39 %) and KALPQ (+105 %)
  (ingest observation; Table 2, p. 4).
- **Conditions:** All thresholds are geometric means over the panel, in water at pH 5.5 (GDFF: pH 6.1), at
  22–25 °C, 12 panelists (11 for RQPF and VAEQ). The conditions are identical across the rows that agree and
  the rows that do not, so conditions cannot explain the pattern.
- **Notes:** The check uses standard amino-acid residue masses plus one water, which are general knowledge
  and not stated in the article (background, not from sources); the comparison is an ingest observation. A
  salt or counter-ion form of a purchased peptide would raise the mass-based value and could explain the
  positive deviations, but not the negative ones (RQPF, TAEQ, RPY, FRP), so no single explanation covers the
  set. Because it cannot be determined which of the two printed values is intended for these ten peptides,
  the wiki records the µmol/L values as the primary ones and carries this caveat wherever a mass-based value
  is used. Recorded in [[extracted/steuer-2026-bitter-peptides/gaps.md|gaps]] item 7.
- **Status:** open
- **Pages affected:** [[taste-recognition-threshold]], [[bitter-peptide]], [[molecular-weight]],
  [[steuer-2026-bitter-peptides]]

## alphafold2-docking-and-affinity-claim

- **Type:** tension
- **Sources:** [[wu-2026-food-enzymes]], [[xiao-2025-ml-omics]]
- **Claim A:** AlphaFold2 is a structure prediction model: such models "accurately infer protein tertiary
  structures from primary sequences", and "AlphaFold2 has been extensively used to predict the structures of
  various food enzymes" ([[wu-2026-food-enzymes]] §3.3.1, p. 9). In the same review, the enzyme–substrate
  complex "is established by molecular docking" (§3, p. 6), and "QM/MM models can further elevate the
  prediction accuracy of enzyme-substrate binding affinity" beyond docking (§3.2.1, p. 9) — docking and
  affinity are separate steps done by other tools.
- **Claim B:** "DL-assisted molecular docking tools like AlphaFold2 offer predictions of nutrient-receptor
  binding affinities, supporting the rational design of novel food formulations" ([[xiao-2025-ml-omics]] §2.2,
  p. 4).
- **Conditions:** no numbers are involved. Claim A concerns food enzymes; Claim B concerns nutrient–receptor
  interactions and encapsulation of hydrophobic vitamins (reference 48). Neither source reports an AlphaFold2
  affinity prediction.
- **Notes:** Not strictly incompatible: the first source never says AlphaFold2 cannot be used in a docking
  workflow, and a predicted structure can be the input to docking. But the two describe the model's function
  differently, and the second assigns it a task (binding-affinity prediction) that the first assigns to
  docking and QM/MM. AlphaFold2 as published predicts structures, not binding affinities (background, not from
  sources); Claim B is best read as AlphaFold2 supplying structures to a docking pipeline (ingest inference).
  A source describing that pipeline explicitly would resolve the entry.
- **Update ([[shi-2026-ai-enzyme-engineering]], [[ullah-2026-enzyme-engineering]]):** both sharpen the
  picture without closing it. shi describes AF2BIND "leverag[ing] the internal pair representation of
  AlphaFold2 to predict ligand-binding sites" (§2.4, p. 4) — binding sites from the representation, not
  affinities from the structure predictor; ullah notes AlphaFold3 extending "beyond single protein
  monomers to multimolecular complexes" (§3.2, p. 7). Neither describes a structure-to-affinity
  pipeline of the kind Claim B implies (ingest observation).
- **Status:** open
- **Pages affected:** [[alphafold2]], [[wu-2026-food-enzymes]], [[xiao-2025-ml-omics]],
  [[molecular-docking]], [[alphafold3]], [[shi-2026-ai-enzyme-engineering]],
  [[ullah-2026-enzyme-engineering]]

## bitter-peptide-classifier-accuracy

- **Type:** tension
- **Sources:** [[xiao-2025-ml-omics]], [[steuer-2026-bitter-peptides]]
- **Claim A:** A bitter-peptide classification model for milk-derived peptides achieved "an impressive 90.3%
  accuracy in independent tests" ([[xiao-2025-ml-omics]] §5.3, p. 13; reference 158).
- **Claim B:** [[bitterpep-gcn]] classified 25 of 31 sensory-tested peptides correctly: accuracy 80 %,
  precision 93 %, F1 0.83 ([[steuer-2026-bitter-peptides]] §Results and discussion, p. 5; Fig. 3, p. 5).
- **Conditions:** Claim A: unnamed model; milk-derived peptides identified by peptidomics; accuracy on an
  "independent" test set, i.e. against existing labels (in silico); test-set size not stated. Claim B: a graph
  convolutional network; the 26 newly tested peptides with a panel consensus (of 30 tested; four
  inconclusive) plus five known agonists from Table 1; accuracy against a
  prospective human panel of 12 assessors (human sensory).
- **Notes:** Different numbers under different conditions, so a tension, not a contradiction (§7.4). The gap
  between them is what one would expect from in silico test sets vs. prospective sensory validation, but
  neither source compares the two, and the models and peptide populations also differ (ingest inference).
  The review presents 90.3 % as evidence that ML reveals "the molecular basis of milk bitterness"; the second
  source shows how a classifier fares when its predictions are actually tasted.
- **Status:** open (a source testing one classifier both ways would resolve it)
- **Pages affected:** [[bitter-peptide]], [[bitterpep-gcn]], [[flavor-prediction]], [[xiao-2025-ml-omics]],
  [[steuer-2026-bitter-peptides]]

## gastrodia-grading-model-description

- **Type:** contradiction (within one source)
- **Sources:** [[xiao-2025-ml-omics]]
- **Claim A:** "utilizing metabolomics data, a combined model of SVM and CNNs can distinguish different grades
  of phenolic glycoside markers in Gastrodiae rhizoma, such as parishin B, parishin A, and parishin L"
  ([[xiao-2025-ml-omics]] §4.2, p. 8; reference 97).
- **Claim B:** Table 1 lists the same study (reference 97) as "the combination of traditional ML and DL" using
  a "combined model of SVM and GNNs" ([[xiao-2025-ml-omics]] Table 1, p. 6).
- **Claim C:** Table 2 credits DNNs (references 94−99) with "Identification of tianmacin glycosides and its
  association with antioxidant activity" ([[xiao-2025-ml-omics]] Table 2, p. 9).
- **Conditions:** same study, same data (metabolomics), same task (grading by phenolic glycoside markers).
- **Notes:** CNN and GNN are different architectures, so A and B cannot both be right; C is compatible with
  either only in the loose sense that both are deep networks. The title of reference 97 ("…Using Metabolomics
  and Machine Learning") does not settle it. Recorded in
  [[extracted/xiao-2025-ml-omics/gaps.md|gaps]] items 1 and 3.
- **Status:** open (resolvable only from reference 97, which is not in `raw/`)
- **Pages affected:** [[support-vector-machine]], [[convolutional-neural-network]], [[graph-neural-network]],
  [[xiao-2025-ml-omics]]

## two-auc-0-91-claims

- **Type:** tension (within one source) (uncertain)
- **Sources:** [[xiao-2025-ml-omics]]
- **Claim A:** "in predicting metabolic syndrome intervention outcomes—such as changes in diastolic blood
  pressure and body weight—extreme gradient boosting (XGBoost) model achieved an area under the curve (AUC) of
  0.91 when applied to microbiome data" ([[xiao-2025-ml-omics]] §2.2, p. 4; reference 46).
- **Claim B:** "models trained on gut microbial features can predict glycemic responses to high-fiber diets in
  metabolic syndrome patients, with one reported model achieving an AUC of 0.91" ([[xiao-2025-ml-omics]] §3,
  p. 5; reference 68).
- **Conditions:** both on gut microbiome data from people with metabolic syndrome (risk); Claim A predicts
  blood pressure and body weight changes, Claim B glycaemic responses; Claim A names the intervention study's
  reference (a peanut intervention, by its title), Claim B cites a review.
- **Notes:** The same value, population and data type with different outcomes and references suggests the
  same result may be described twice, once with the wrong outcome (ingest inference). It cannot be settled
  from the article. Until it is, the wiki records both values as printed and does not treat them as
  independent evidence. Recorded in [[extracted/xiao-2025-ml-omics/gaps.md|gaps]] item 4.
- **Status:** open
- **Pages affected:** [[area-under-the-curve]], [[gradient-boosting]], [[xiao-2025-ml-omics]]

## reference-47-cited-for-two-studies

- **Type:** tension (within one source) (uncertain)
- **Sources:** [[xiao-2025-ml-omics]]
- **Claim A:** Genome-scale metabolic models with reinforcement learning were "used to efficiently determine
  optimal polysaccharide supplementation strategies in kefir fermentation, leading to notable improvements in
  the antioxidant activity and stability of probiotic consortia" (reference 47) ([[xiao-2025-ml-omics]] §2.2,
  p. 4).
- **Claim B:** "an ML-driven analysis of synbiotic fermented beverage interventions under hypobaric hypoxia
  revealed a correlation between butyrate production and Intestinimonas abundance" (reference 47)
  ([[xiao-2025-ml-omics]] §2.2, p. 4).
- **Conditions:** reference 47 is "Brassica Rapa L. Crude Polysaccharide Meditated Synbiotic Fermented Whey
  Beverage Ameliorates Hypobaric Hypoxia Induced Intestinal Damage" (Food Funct. 2024) (reference list, p. 21).
- **Notes:** The title matches Claim B; nothing in it suggests genome-scale metabolic models, reinforcement
  learning or kefir. Claim A — the review's only example of GEMs in food fermentation — therefore has no
  identifiable source (ingest observation). Several other citations on p. 4 also do not match their claims
  ([[extracted/xiao-2025-ml-omics/gaps.md|gaps]] items 5–6).
- **Status:** open
- **Pages affected:** [[genome-scale-metabolic-model]], [[xiao-2025-ml-omics]]

## rice-cultivar-name-text-versus-table-2

- **Type:** contradiction (within one source) (minor)
- **Sources:** [[xiao-2025-ml-omics]]
- **Claim A:** "GC−MS combined with RF successfully distinguished “Daohuaxiang” rice and its products by origin"
  ([[xiao-2025-ml-omics]] §4.1, p. 7; reference 86).
- **Claim B:** "GC−MS combined with RF algorithm for identifying the origin of Donghua Xiang rice"
  ([[xiao-2025-ml-omics]] Table 2, p. 9; reference 86).
- **Conditions:** same reference, same method, same task.
- **Notes:** A naming inconsistency; which spelling is correct cannot be determined from the article (the
  title of reference 86 names no cultivar). Recorded in [[extracted/xiao-2025-ml-omics/gaps.md|gaps]] item 2.
- **Status:** open
- **Pages affected:** [[random-forest]], [[xiao-2025-ml-omics]]

## scope-of-generative-design-parts-versus-pathways

- **Type:** tension
- **Sources:** [[kim-2026-genai-synbio]], [[wu-2026-food-enzymes]]
- **Claim A:** The subject of generative design is the de novo creation of biological *parts and systems*:
  "we focus on this emerging frontier: the use of AI not merely to analyze or predict but to
  forward-engineer and create de novo biological parts and systems", and "While metabolic engineering,
  pathway design, and retrobiosynthesis remain critical areas of synthetic biology, they are not the focus
  of this perspective" ([[kim-2026-genai-synbio]] §Introduction, p. 1).
- **Claim B:** The same generative toolkit is presented as one stage of an engineering workflow whose
  endpoint is a food process: the review proposes "an integrated computational framework to guide the
  rational selection of appropriate tools for food enzyme performance optimization and de novo enzyme
  generation", and carries it through expression host, downstream processing and safety assessment
  ([[wu-2026-food-enzymes]] §1, p. 2; §4, pp. 11–12; §6, pp. 14–15).
- **Conditions:** Not a numeric comparison. Both sources describe the same model families
  ([[diffusion-model]]s, [[protein-language-model]]s, [[inverse-folding]]) and the same bottleneck
  (experimental validation); they differ in where the design problem is said to end.
- **Notes:** The two framings are not incompatible — a part designed under Claim A could be the enzyme of
  Claim B — but they select different success criteria. Under Claim A a design succeeds if it folds, binds
  or regulates as specified; under Claim B it succeeds only if it also expresses in a food-grade host,
  survives processing conditions and passes safety assessment. For this wiki the consequence is concrete:
  nothing in [[kim-2026-genai-synbio]] may be read as a claim about food applicability, because that
  source excludes the pathway and process layer by design `(ingest observation)`.
- **Status:** open (a source applying generative part design end-to-end in a food process would resolve
  it)
- **Pages affected:** [[kim-2026-genai-synbio]], [[wu-2026-food-enzymes]], [[generative-ai]],
  [[de-novo-protein-design]], [[synthetic-biology]]

## maturity-of-de-novo-protein-design

- **Type:** tension
- **Sources:** [[kim-2026-genai-synbio]], [[wu-2026-food-enzymes]]
- **Claim A:** De novo design is still rarely successful: "much work remains focused on model
  sophistication for a limited set of proteins, with substantial gaps in designing proteins that operate
  in synthetic biological systems. High-performing de novo designs remain rare, and experimental
  validation continues to be a bottleneck, often limited to computational or in vitro assessments of
  protein folding, stability, or binding" ([[kim-2026-genai-synbio]] p. 4).
- **Claim B:** Generative sequence design already yields functional enzymes at a usable rate: 24% of
  [[proteingan]]-generated [[malate-dehydrogenase]] variants were soluble and catalytically active,
  including variants with up to 106 substitutions, and the review builds a design framework around de novo
  enzyme generation ([[wu-2026-food-enzymes]] §4, p. 12).
- **Conditions:** The two claims are measured differently and on different objects. Claim B is a yield of
  functional variants within one well-characterized enzyme family, assayed in vitro for solubility and
  activity. Claim A is about proteins with new specified functions that must work inside a biological
  system, where the assays reported are folding, stability and binding. Neither source states a scale
  beyond in vitro work, and no shared metric exists, so the two numbers are not comparable (§7.7).
- **Notes:** Both sources name experimental validation as the bottleneck, so they agree on the constraint
  and differ on how far the field has got within it. The difference may be entirely one of target
  difficulty — redesigning within a known family versus designing a new function — which neither source
  states explicitly `(ingest inference)`.
- **Update ([[shi-2026-ai-enzyme-engineering]], [[ullah-2026-enzyme-engineering]]):** shi reports
  figures on both sides of the disagreement — "experimental folding success rates (30−80%)" for de novo
  designs (§5.2, p. 11) and ∼90 % experimental success for soluble proteins (Table 5, p. 11) — while
  also putting functional de novo success "substantially lower (<1−5%)" (§3.3, p. 6). ullah ranks
  inverse folding as producing "structurally viable designs" whose "experimental functional
  verification still needs to occur" (§4, pp. 8–9). Both therefore support the reading that the split
  is structure-versus-function rather than optimism-versus-pessimism, without stating it
  (ingest observation).
- **Status:** open
- **Pages affected:** [[kim-2026-genai-synbio]], [[wu-2026-food-enzymes]], [[de-novo-protein-design]],
  [[proteingan]], [[generative-ai]], [[shi-2026-ai-enzyme-engineering]],
  [[ullah-2026-enzyme-engineering]]

## figure-4b-genome-design-scope-versus-text

- **Type:** contradiction (within one source) (minor)
- **Sources:** [[kim-2026-genai-synbio]]
- **Claim A:** Figure 4B, titled "Synthetic genomes", lines up eight host types — bacteriophage, bacteria,
  yeast, algae, mammalian cells, plants, animals, humans — under a "Genome-scale DNA" arrow, with no mark
  distinguishing what has been designed from what has not ([[kim-2026-genai-synbio]] Fig. 4B, p. 8; image).
- **Claim B:** The text states that experimental success is confined to short phage genomes: "While short
  synthetic bacteriophage genomes have been successfully designed and validated, comparable success with
  larger and more complex prokaryotic or eukaryotic genomes has yet to be achieved" (p. 10), and the
  in silico bacterial genomes "remain to be experimentally validated" (p. 9).
- **Conditions:** Not numeric. The figure is a scope illustration without a legend; the text is an explicit
  statement of what has been achieved.
- **Notes:** Minor, because the figure makes no written claim and the caption says only "(B) synthetic
  genomes". It is registered because the panel read on its own — which is how figures are often read —
  reverses the article's own conclusion about the state of genome-scale design `(ingest observation)`.
  Recorded also in [[extracted/kim-2026-genai-synbio/gaps.md|gaps]] item 7.
- **Status:** open (resolvable only by the authors)
- **Pages affected:** [[kim-2026-genai-synbio]], [[synthetic-genome]], [[evo]], [[evo-2]]

## lactoferrin-titre-text-versus-table-1

- **Type:** contradiction (within one source)
- **Sources:** [[guo-2026-milk-proteins]]
- **Claim A:** "In Komagataella phaffii … recombinant lactoferrin 2.8–3.5 g/L (L. Wang, Li, et al. 2024;
  Yen et al. 2024)" ([[guo-2026-milk-proteins]] §4.1, p. 12).
- **Claim B:** Table 1 gives those same two studies as 3.1 g/L in a 3-L bioreactor (L. Wang, Li, et al.
  2024, **human** lactoferrin) and 2.8 g/L in a 5-L bioreactor (Yen et al. 2024, **porcine**
  lactoferrin) (Table 1, pp. 11–12).
- **Conditions:** Same host ([[komagataella-phaffii]]) in both, bench scale, a 3-L and a 5-L bioreactor
  (Table 1 gives no working volume); no other conditions are stated. The two table rows differ in source species, which the
  text's sentence does not mention.
- **Notes:** The lower bound of the range matches Yen et al.; the upper bound of 3.5 g/L has no
  counterpart anywhere in the article, and the highest lactoferrin titer in Table 1 is 3.1 g/L. Either
  the text rounds up from a figure not tabulated, or it includes a study the table omits
  `(ingest observation)`. The species mismatch matters separately: a porcine-lactoferrin titer is being
  used in a sentence about recombinant lactoferrin in a review whose targets are human and bovine
  proteins. Pages citing this number should cite the table rows rather than the range.
- **Status:** open (resolvable only against the primary studies, which are not in `raw/`)
- **Pages affected:** [[guo-2026-milk-proteins]], [[lactoferrin]], [[komagataella-phaffii]], [[titer]]

## figure-4-dsbc-labelled-kinase

- **Type:** contradiction (within one source) (minor)
- **Sources:** [[guo-2026-milk-proteins]]
- **Claim A:** Figure 4B captions its expression cassette "DsbC kinase", over a gene box reading
  "Heterologous kinase", with "Heterologous kinase coexpression" beneath; panel C reuses the same
  "Heterologous kinase" box under the label "Glycosyltransferase" (Fig. 4, p. 14; image).
- **Claim B:** The body text describes DsbC as a disulfide bond isomerase — "Ponniah et al. (2010)
  coexpressed disulfide bond isomerase DsbC in an oxidizing Escherichia coli strain" (§5.2, p. 15) — and
  the same figure panel's other caption reads "Coexpression of disulfide bond isomerases".
- **Conditions:** Not numeric. The figure is a schematic of engineering strategies; the text is the
  account of the cited study.
- **Notes:** The text is right and the figure's label is wrong; the figure appears to reuse one cassette
  graphic across all three panels without relabelling the gene box `(ingest observation)`. Minor, because
  no claim in the article depends on it, but registered because a reader taking the figure alone would
  carry away the wrong mechanism for whey-protein folding. See also
  [[extracted/guo-2026-milk-proteins/gaps.md|gaps]] item 9.
- **Status:** open (resolvable only by the authors)
- **Pages affected:** [[guo-2026-milk-proteins]], [[beta-lactoglobulin]],
  [[disulfide-bond-engineering]], [[escherichia-coli]]

## inverse-folding-redesign-versus-molecular-identity

- **Type:** tension
- **Sources:** [[guo-2026-milk-proteins]], [[kim-2026-genai-synbio]]
- **Claim A:** Inverse-folding design is a general gain for protein engineering. The methods source
  counts "structure-to-sequence inverse folding frameworks such as ProteinMPNN and LigandMPNN" among the
  advances behind robust de novo proteins ([[kim-2026-genai-synbio]] p. 2), and the milk-protein review
  itself grants that "Inverse-folding networks such as ProteinMPNN can recover expression, stability,
  and function in poorly folding proteins" ([[guo-2026-milk-proteins]] §6.4, p. 19).
- **Claim B:** For precision-fermented milk proteins the same technique is partly self-defeating:
  "inverse-folding redesign alters the sequence, which conflicts with the goal of bovine-identical
  products; their use here lies in variant selection rather than wholesale redesign"
  ([[guo-2026-milk-proteins]] §6.4, p. 19).
- **Conditions:** Not a numeric comparison. The difference is in the objective: Kim et al. judge a design
  by whether it folds and functions; Guo et al. add the constraint that the product must be molecularly
  identical to the animal-derived protein, which is what makes it a dairy substitute at all
  (§1, p. 2 there).
- **Notes:** Not incompatible — both can be true at once — but the pair is worth keeping because it
  shows a food-specific constraint that the methods literature does not carry: in this domain, sequence
  novelty is a cost rather than a benefit, and the same tool is therefore used only to rank natural
  variants. The same logic applies to the review's note that designed hypoallergenic variants "would
  themselves require rigorous safety validation" (§7, p. 20)
  `(ingest inference)`.
- **Status:** open
- **Pages affected:** [[guo-2026-milk-proteins]], [[kim-2026-genai-synbio]], [[proteinmpnn]],
  [[inverse-folding]], [[precision-fermentation]], [[de-novo-protein-design]]

## human-alphas1-casein-deprioritized-then-featured

- **Type:** tension (within one source)
- **Sources:** [[guo-2026-milk-proteins]]
- **Claim A:** Human αs1-casein is a poor target: in human milk "casein composition is dominated by
  β-casein, while CSN1S1 is present only in trace amounts … This makes CSN1S1 a less suitable target for
  precision fermentation systems intended to replicate human milk proteins"
  ([[guo-2026-milk-proteins]] §2.1, p. 4).
- **Claim B:** Table 1 nonetheless records two human αs1-casein programmes, and the human-sequence
  *E. coli* work supplies the highest casein titer in the review, 1.45 g/L on lignocellulosic
  hydrolysates; §4.1 cites that figure as "casein" without naming the source species
  (Table 1, p. 11; §4.1, p. 12).
- **Conditions:** Claim A is about which protein is worth making for a human-milk-replicating product;
  Claim B is about what has been expressed and at what titer. Bench scale, 2-L bioreactor, no other
  conditions stated.
- **Notes:** Not incompatible — a target can be well expressed and still be the wrong choice — but the
  review never reconciles them, and a reader taking Table 1 alone would rank human αs1-casein highly
  `(ingest observation)`. The wiki records the titer on [[alpha-s1-casein]] together with the §2.1
  judgment, so neither is read without the other.
- **Status:** open
- **Pages affected:** [[guo-2026-milk-proteins]], [[alpha-s1-casein]], [[casein]], [[escherichia-coli]]

## beta-casein-excluded-then-analysed

- **Type:** tension (within one source)
- **Sources:** [[guo-2026-milk-proteins]]
- **Claim A:** β-casein is out of scope: conventional extraction from bovine milk "remains substantially
  more cost-effective than biosynthetic production … Precision fermentation therefore offers limited
  competitive advantage for this particular target. For that reason, it will not be discussed further
  here" ([[guo-2026-milk-proteins]] §2.1, p. 4).
- **Claim B:** It is then discussed twice: the §2 summary groups β-casein with α-LA and lactoferrin as
  proteins for which "human-derived sequences generally hold higher functional development value"
  (§2, p. 5), and §5.1 gives a one-paragraph native-versus-recombinant comparison of β-casein, including the
  isoelectric-point shift from ~4.5 to ~5.5 and the gelation behaviour (§5.1, p. 13).
- **Conditions:** Claim A is an economic judgment about bovine β-casein; Claim B covers human-derived
  β-casein (§2, p. 5) and recombinant β-casein as a structural comparison (§5.1, p. 13). The
  species and the purpose differ, which may be the whole explanation `(ingest inference)`.
- **Notes:** Recorded because the exclusion is stated absolutely ("will not be discussed further here")
  and then not honoured, which affects how much weight the §5.1 comparison should carry.
- **Status:** open
- **Pages affected:** [[guo-2026-milk-proteins]], [[beta-casein]], [[casein]], [[isoelectric-point]]

## native-lactoferrin-molecular-weight

- **Type:** tension (within one source) (minor)
- **Sources:** [[guo-2026-milk-proteins]]
- **Claim A:** "lactoferrin has a relatively large molecular weight, approximately 80 kDa"
  ([[guo-2026-milk-proteins]] §2.4, p. 5).
- **Claim B:** Recombinant bovine lactoferrin "exhibits a slightly elevated molecular weight (84 kDa vs.
  82–83 kDa for the native form)" (§5.3, p. 15).
- **Conditions:** Both are for native lactoferrin; §2.4 speaks of lactoferrin generally across species,
  §5.3 specifically of the bovine protein. Neither states a method, and glycosylation state — which is
  exactly what §5.3 is about — changes the measured mass.
- **Notes:** Minor: "approximately 80 kDa" and "82–83 kDa" are compatible as a round figure and a
  measured one. Registered because the 84 vs 82–83 kDa difference is the article's evidence for
  glycosylation divergence, so the reader needs to know which baseline is meant
  `(ingest observation)`.
- **Status:** open
- **Pages affected:** [[guo-2026-milk-proteins]], [[lactoferrin]], [[glycosylation]]

## beta-lactoglobulin-disulfide-count

- **Type:** tension (within one source) (uncertain)
- **Sources:** [[guo-2026-milk-proteins]]
- **Claim A:** Bovine β-lactoglobulin "does not rely on complex PTMs, containing only two pairs of
  critical disulfide bonds" ([[guo-2026-milk-proteins]] §2.3, p. 4).
- **Claim B:** "Structural stability is maintained cooperatively by two internal disulfide bonds
  (Cys66–Cys160 and Cys106–Cys119) and a free cysteine residue" (§5.2, p. 14).
- **Conditions:** Not numeric in the measurement sense; both describe the same protein.
- **Notes:** Read as "two pairs of cysteines", the statements agree and the protein has two disulfide
  bonds. Read literally, "two pairs of disulfide bonds" would mean four. §5.2 is explicit and names the
  pairings, so the wiki follows it: [[beta-lactoglobulin]] records two disulfide bonds plus a free
  cysteine `(ingest inference)`. Registered as uncertain so the §2.3 wording is not mistaken for a
  second claim.
- **Status:** open
- **Pages affected:** [[guo-2026-milk-proteins]], [[beta-lactoglobulin]],
  [[disulfide-bond-engineering]]

## guo-crispr-knockouts-cited-to-aspergillus-niger

- **Type:** contradiction (within one source)
- **Sources:** [[guo-2026-milk-proteins]]
- **Claim A:** In the paragraph on *Trichoderma reesei*, the review states that "it is possible to promote
  mycelial dispersion by knocking out genes such as agsA, agsB, sph3, and uge3 via CRISPR/Cas9, thereby
  optimizing the fermentation process (Zhou et al. 2025)" ([[guo-2026-milk-proteins]] §3.1, p. 6).
- **Claim B:** The cited reference is "Engineering Dispersed Mycelium Morphology in Aspergillus niger for
  Enhanced Mycoprotein Production via CRISPR/Cas9-Mediated Genome Editing" (Zhou et al. 2025, reference
  list, p. 24).
- **Conditions:** Not numeric. Same knockouts, same citation; the text places them in *T. reesei*, the
  cited study's title in *A. niger*.
- **Notes:** The paragraph opens with *T. reesei* and never names another fungus, so a reader takes the
  knockouts as *T. reesei* work. The reference title says otherwise. Only the primary study (not in
  `raw/`) can settle which organism was edited (ingest observation). The wiki keeps the review's statement
  on [[trichoderma-reesei]], attributed to the review, with this caveat. Recorded in
  [[extracted/guo-2026-milk-proteins/gaps.md|gaps]] item 12.
- **Status:** open (resolvable only against the primary study)
- **Pages affected:** [[guo-2026-milk-proteins]], [[trichoderma-reesei]], [[aspergillus-niger]],
  [[crispr-cas9]]

## guo-beta-lactoglobulin-row-cited-to-aspergillus-oryzae

- **Type:** contradiction (within one source)
- **Sources:** [[guo-2026-milk-proteins]]
- **Claim A:** Table 1 lists bovine β-lactoglobulin expressed in *Trichoderma reesei* with
  "Fermentation-condition optimization (pH 6.9, 36°C, C-factor 1.23×)" and "Carbon-conversion efficiency
  > 70%", citing M. B. Nielsen et al. (2025) ([[guo-2026-milk-proteins]] Table 1, pp. 11–12).
- **Claim B:** That reference is "Enhanced Production of Bovine β-Lactoglobulin in an Industrial
  Aspergillus oryzae Host: A Step Forward in Alternative Protein Biomanufacturing" (Nielsen et al. 2025,
  reference list, p. 22).
- **Conditions:** Same protein, same citation; the table names *T. reesei* as host, the cited study's
  title names *A. oryzae*.
- **Notes:** *A. oryzae* appears nowhere else in the review. The row's host cell is therefore uncertain,
  and the conditions and efficiency are recorded on [[trichoderma-reesei]] and [[beta-lactoglobulin]]
  as the table prints them, with this caveat (ingest observation). Recorded in
  [[extracted/guo-2026-milk-proteins/gaps.md|gaps]] item 13.
- **Status:** open (resolvable only against the primary study)
- **Pages affected:** [[guo-2026-milk-proteins]], [[trichoderma-reesei]], [[beta-lactoglobulin]],
  [[titer]]

## guo-plasmid-yield-cited-to-p-coumaric-study

- **Type:** contradiction (within one source)
- **Sources:** [[guo-2026-milk-proteins]]
- **Claim A:** "machine-learning process control has also raised plasmid yield by 71% at 50 L
  (Moreno-Paz et al. 2024) and product titer by 68% over two DBTL cycles (Z. Xu et al. 2024)"
  ([[guo-2026-milk-proteins]] §6.4, p. 19).
- **Claim B:** The two references are "Machine Learning-Guided Optimization of p-Coumaric Acid Production
  in Yeast" (Moreno-Paz et al. 2024, reference list, p. 22) and "A Machine Learning-Based Approach for
  Improving Plasmid DNA Production in Escherichia coli Fed-Batch Fermentations" (Z. Xu et al. 2024,
  reference list, p. 23).
- **Conditions:** 71 % at 50 L and 68 % over two DBTL cycles; no organism, medium or other condition is
  given in the text.
- **Notes:** By their titles the two citations look swapped: the plasmid result fits Xu et al.
  (*E. coli*) and the DBTL titer result fits Moreno-Paz et al. (yeast, p-coumaric acid) (ingest
  inference). The wiki keeps both numbers as printed but does not attach an organism to either. Recorded
  in [[extracted/guo-2026-milk-proteins/gaps.md|gaps]] item 14.
- **Status:** open (resolvable only against the primary studies)
- **Pages affected:** [[guo-2026-milk-proteins]], [[fermentation-scale-up]], [[bioreactor]]

## wu-wang-2021-glutaminase-versus-transglutaminase

- **Type:** contradiction (within one source)
- **Sources:** [[wu-2026-food-enzymes]]
- **Claim A:** Table 3 lists docking with Discovery Studio applied to "Glutaminase (Wang et al., 2021)"
  ([[wu-2026-food-enzymes]] Table 3, p. 7).
- **Claim B:** The text says the same reference engineered a different enzyme: "Wang et al. (Wang et al.,
  2021) used Discovery Studio to perform virtual docking and mutation screening of glutamine
  transaminase TGm1 from Streptomyces mobaraenesis" (§3.2.1, p. 9). The reference list has one Wang et
  al. 2021 entry, on *S. mobaraenesis* transglutaminase.
- **Conditions:** Not numeric. One citation, two enzymes.
- **Notes:** Glutaminase and glutamine transaminase (transglutaminase) are different enzymes. The text
  and the reference title agree on transglutaminase, so the Table 3 label is most likely an error
  (ingest inference). The Discovery Studio application is therefore recorded on [[transglutaminase]],
  and the Table 3 glutaminase entry is kept on [[glutaminase]] only with this caveat. Recorded in
  [[extracted/wu-2026-food-enzymes/gaps.md|gaps]].
- **Status:** open
- **Pages affected:** [[wu-2026-food-enzymes]], [[glutaminase]], [[transglutaminase]],
  [[discovery-studio]], [[molecular-docking]]

## wu-glide-cited-to-autodock-paper

- **Type:** contradiction (within one source) (minor)
- **Sources:** [[wu-2026-food-enzymes]]
- **Claim A:** "Common docking tools such as AutoDock (Goodsell et al., 1996), Schrödinger Glide
  (Goodsell et al., 1996), and SwissDock (Bitencourt-Ferreira and de Azevedo Jr., 2019) can simulate the
  binding modes" ([[wu-2026-food-enzymes]] §3.2, p. 8).
- **Claim B:** Table 3 cites Glide to "Friesner et al., 2004" (Table 3, p. 7), and the reference list has
  both "Goodsell, D.S., Morris, G.M., Olson, A.J., 1996. Automated docking of flexible ligands:
  applications of AutoDock" and "Friesner, R.A., … 2004. Glide: a new approach for rapid, accurate docking
  and scoring" (reference list, p. 16).
- **Conditions:** Not numeric. One tool, two citations.
- **Notes:** A citation slip in the text: the AutoDock paper is cited for Glide, and Table 3 and the
  reference list give Glide's own paper (ingest observation). No claim in the wiki depends on it; it is
  registered so that a reader following the §3.2 citation is not misled. Recorded in
  [[extracted/wu-2026-food-enzymes/gaps.md|gaps]].
- **Status:** open
- **Pages affected:** [[wu-2026-food-enzymes]], [[molecular-docking]]

## thaumatin-host-awamori-vs-oryzae

- **Type:** contradiction (within one source)
- **Sources:** [[lu-2026-microbial-proteins]]
- **Claim A:** The text names *Aspergillus awamori* as the host: "*Aspergillus awamori* strains
  engineered with BiPA chaperone overexpression demonstrated 2–2.5-fold increases in secretion
  efficiency (Table 1; Lombraña et al. 2004)" ([[lu-2026-microbial-proteins]] §2.2.1, p. 8). The cited
  reference is itself titled "…*Aspergillus awamori* Thaumatin Secretion by Modification of bipA Gene
  Expression" (reference list, p. 27).
- **Claim B:** Table 1 gives the host for the same study as *A. oryzae*: the thaumatin row reads
  "P. pastoris; A. oryzae" against "Masuda et al. (2010)" and "Lombraña et al. (2004)"
  ([[lu-2026-microbial-proteins]] Table 1, p. 5).
- **Conditions:** The disputed value is a 2- to 2.5-fold increase in secretion efficiency from BiPA
  chaperone overexpression. No scale, temperature, pH, medium or duration is given on either side, and
  no absolute titer is reported for this host at all.
- **Notes:** The reference title settles which organism the primary study used, so the table is very
  likely the slip (ingest inference). The wiki does not resolve it on the authority of a title it
  cannot read: [[thaumatin]] and [[aspergillus-oryzae]] both record the disagreement, and the fold-change
  is attributed to neither host alone. This matters because it decides which organism a reported result
  belongs to, which is exactly what [[aspergillus-oryzae]]'s Products and Profile rows state. Recorded
  in [[extracted/lu-2026-microbial-proteins/gaps.md|gaps]] item 2.
- **Status:** open
- **Pages affected:** [[lu-2026-microbial-proteins]], [[thaumatin]], [[aspergillus-oryzae]]

## eu-approval-status-figure-vs-table

- **Type:** contradiction (within one source)
- **Sources:** [[lu-2026-microbial-proteins]]
- **Claim A:** Figure 5 lists soybean hemoglobin, thaumatin and whey protein against the European Union
  with no status attached, under a caption that says the figure shows jurisdictions "where specific
  products derived from microbial synthesis have received regulatory authorization"
  ([[lu-2026-microbial-proteins]] Fig. 5, p. 22; image).
- **Claim B:** Table 2 and the text say only one of the three is authorized in the EU: "S-Hb remains
  pending; Thaumatin approved; Whey protein remains under evaluation" (Table 2, p. 21), and S-Hb
  "obtained a favorable safety opinion from EFSA in 2024, though it still awaits final authorization by
  the Commission", while Perfect Day's whey protein application "remains under EFSA evaluation"
  (§4.5.2.1, p. 21).
- **Conditions:** Not numeric. Regulatory status in one jurisdiction, as of the article's 2026
  publication.
- **Notes:** Table 2 and the body text agree with each other and are specific, so the wiki follows them:
  [[soy-leghemoglobin]], [[whey-protein]] and [[novel-food-authorization]] record the EU status as
  pending and under evaluation respectively, and note that Figure 5 does not distinguish the two from
  approval. The figure is not merely coarser than the table — its caption asserts authorization for
  everything it shows — so on its own it would make the wiki state that three EU approvals exist where
  one does (ingest observation). Recorded in
  [[extracted/lu-2026-microbial-proteins/gaps.md|gaps]] item 3.
- **Status:** open
- **Pages affected:** [[lu-2026-microbial-proteins]], [[soy-leghemoglobin]], [[whey-protein]],
  [[novel-food-authorization]], [[efsa]]

## c-glutamicum-maturity-milk-versus-globins

- **Type:** tension
- **Sources:** [[guo-2026-milk-proteins]], [[lu-2026-microbial-proteins]]
- **Claim A:** *Corynebacterium glutamicum* is an emerging, not-yet-mature host: it is "increasingly
  developed as a secretory host for recombinant proteins", its constraints are "low target titer and
  high native protein secretion", and the platforms in its group "remain less mature than the hosts
  discussed above". Its one milk-protein result, secreted β-lactoglobulin, is reported with no
  expression level ([[guo-2026-milk-proteins]] §3.1.1, p. 8).
- **Claim B:** The same organism is a settled chassis for coloring proteins, which "achieved
  promising Hb titers with simplified PTMs": the engineered HEME3-ΔhrtBA strain gave S-Hb 1100 mg/L,
  clover Hb 1120 mg/L and porcine Mb 1140 mg/L "in shake flasks, with biochemical properties matching
  native proteins", after a 90.75-fold increase in heme titer
  ([[lu-2026-microbial-proteins]] §2.1.3, p. 4; §3.3.2, p. 15).
- **Conditions:** The protein classes are different, and so is what each needs from the host. Claim A
  concerns secreted milk proteins, where the host's native secretion background and low titers are
  the problem, and gives no value, scale or conditions. Claim B concerns intracellular hemoproteins
  in shake flasks, where the limiting factor is heme supply rather than secretion, and where lacking
  eukaryotic PTMs costs nothing. Neither source states a temperature, pH, medium or duration.
- **Notes:** Not incompatible: a host can be immature for one protein class and productive for
  another, and the two reviews are reporting different literatures (ingest inference). The tension is
  recorded because a reader meeting only one of them would form the opposite impression of the
  organism's standing, and because the wiki's own page has to state both. Guo et al. and Lu et al.
  were published the same year in the same journal and neither cites the other's examples here.
- **Update ([[li-2024-phenolic-acids]]):** a third source gives the organism the highest titre in its
  whole Table 2 — 82.7 g/L protocatechuic acid in *C. glutamicum* (Table 2, p. 3) — which is a
  different product class again (phenolic acids, not proteins), so it neither resolves the milk-protein
  judgement nor contradicts it, but it tells against reading guo's "less mature" as a general verdict
  on the host (ingest observation).
- **Status:** open
- **Pages affected:** [[corynebacterium-glutamicum]], [[guo-2026-milk-proteins]],
  [[lu-2026-microbial-proteins]], [[li-2024-phenolic-acids]]

## us-casein-approval-pending-versus-granted

- **Type:** contradiction (within one source)
- **Sources:** [[lu-2026-microbial-proteins]]
- **Claim A:** US approval for precision-fermented casein has not been granted: "PF-based companies
  including Perfect Day and New Culture are advancing recombinant caseins toward animal-free dairy
  products, although GRAS approval in the United States for PF-derived casein remains pending (GRAS
  Notice (GRN) No. 1228…)" (§2.3.1, p. 9). Table 2's list of US approvals does not include casein
  (p. 21).
- **Claim B:** It has been granted: "New Culture has approval for PF casein (New Culture 2023)"
  (§4.5.2.2, p. 22), and Figure 5 prints "Casein" first in the United States callout (Fig. 5, p. 22;
  image). The cited reference is titled "'GRAS' for New Culture Animal-Free Casein" (reference list,
  p. 27).
- **Conditions:** Not numeric. US regulatory status of one ingredient class, as of the article's 2026
  publication. The two claims may be about different routes — GRN 1228 is an FDA notice under
  review, while a company may self-affirm GRAS without one, as the review says TurtleTree did for
  lactoferrin (§4.5.2.2, p. 22) — but the review never draws that distinction for casein, and §2.3.1
  states the status without qualification (ingest inference).
- **Notes:** This decides whether the wiki can say precision-fermented casein is approved in the
  United States. [[casein]] and [[novel-food-authorization]] therefore record both statements and
  assert neither; [[gras]] notes that the review uses "approval" for both FDA notices and
  self-affirmation. Recorded in [[extracted/lu-2026-microbial-proteins/gaps.md|gaps]] item 14.
- **Status:** open
- **Pages affected:** [[lu-2026-microbial-proteins]], [[casein]], [[novel-food-authorization]],
  [[gras]], [[fda]]

## f12d-38-predicted-optimum-text-versus-figure
- **Type:** contradiction (within one source)
- **Sources:** [[li-2026-baijiu-yeasts]]
- **Claim A:** "Under globally optimal conditions, F12D-38 exhibited the highest predicted yield … Notably,
  its peak yield occurred under moderate conditions (6.00% ethanol and 0.09% acetic acid)"
  ([[li-2026-baijiu-yeasts]] §3.9, p. 14).
- **Claim B:** The XGBoost response surface for F12D-38 has its highest predicted cell at 4% ethanol and
  0.15% acetic acid; the 6% × 0.10% cell is lower, and 0.09% acetic acid is not a level of the plotted
  grid (0.05, 0.10, 0.15, 0.20, 0.25%) ([[li-2026-baijiu-yeasts]] Fig. 7A, p. 16; image).
- **Conditions:** both are predictions of the same model for the same strain ([[wickerhamomyces-anomalus]]
  F12D-38) over the ethanol 2.00%–10.00% × acetic acid 0.05%–0.25% grid (§3.9, p. 14); `in silico`.
- **Notes:** the text may refer to a finer grid than the one plotted (ingest inference), but it does not say
  so. The wiki therefore records both locations and asserts neither as the optimum. The measured data
  (single-factor design) peak at 4%–6% ethanol and at 0.10% acetic acid (§3.4–3.5, pp. 7–10), which
  does not decide between the two. Recorded in [[extracted/li-2026-baijiu-yeasts/gaps.md|gaps]] item 4.
- **Status:** open
- **Pages affected:** [[li-2026-baijiu-yeasts]], [[wickerhamomyces-anomalus]], [[gradient-boosting]]

## inoculum-volume-peak-stated-two-ways
- **Type:** contradiction (within one source)
- **Sources:** [[li-2026-baijiu-yeasts]]
- **Claim A:** "most strains exhibited the highest total concentrations at 14%–16% IV, with strain F12D-38
  reaching a peak at 16% (2103671.66 µg/L) and strain F15D-28 peaking at 14% (2034491.04 µg/L)"
  ([[li-2026-baijiu-yeasts]] §3.6, p. 12).
- **Claim B:** "High-potential strains like F12D-38 showed a continuous linear increase (from 1593929.11
  µg/L to 2103671.66 µg/L)" as IV increased from 12% to 20%, and "Strains F9D-19, F15D-20, and F15D-28
  also reached peak levels at 20% IV (1988463.30–2034491.04 µg/L)" (§3.6, p. 12).
- **Conditions:** the same experiment — bench simulated solid-state fermentation of [[baijiu]], inoculum
  12%–20% of starter powder, no added ethanol or acetic acid (§2.7, p. 4); the values are total volatiles.
- **Notes:** the same maximum values are attached to two different inoculum levels, so it cannot be
  decided at which level F12D-38 and F15D-28 peaked. This matters for the paper's recommended inoculum of
  14%–16%, which the authors also support with the clustering (§3.6, pp. 12–13). The conclusion reuses
  2103671.66 µg/L as F12D-38's validation result (§4, p. 16). Recorded in
  [[extracted/li-2026-baijiu-yeasts/gaps.md|gaps]] items 5–6.
- **Status:** open
- **Pages affected:** [[li-2026-baijiu-yeasts]], [[wickerhamomyces-anomalus]]

## esm-ezy-target-text-versus-reference-title
- **Type:** contradiction (within one source)
- **Sources:** [[wu-2026-food-enzymes]]
- **Claim A:** the review's text and Table 2 say the tool discovers asparaginases: "ESM-Ezy model
  leverages the advanced protein language model ESM-1b to discover novel asparaginases with improved
  properties (Qian et al., 2025)" (§2.3.2, p. 6), and the Table 2 row reads "ESM-Ezy | ESM-1b |
  Asparaginase | Discovers novel asparaginases with improved performance (Qian et al., 2025)"
  (Table 2, p. 5).
- **Claim B:** the review's own reference list titles the cited study for a different enzyme class:
  "ESM-Ezy: a deep learning strategy for the mining of novel multicopper oxidases with superior
  properties. Nat. Commun. 16, 3274" (References, p. 18).
- **Conditions:** n/a (an attribution, not a measurement). Both statements are in the same review and
  cite the same primary study, Qian et al. 2025.
- **Notes:** it decides what the wiki can state about the tool's demonstrated target, so it is a
  register entry under §7.4 rather than a Limitations note. The wiki follows the review's text and
  table, and flags the discrepancy on both affected pages. Resolvable only against the primary study,
  which is not in `raw/` (ingest observation).
- **Status:** open (resolvable only against Qian et al. 2025)
- **Pages affected:** [[esm-ezy]], [[asparaginase]], [[wu-2026-food-enzymes]]

## thaumatin-eu-authorization-versus-no-pf-protein-authorized
- **Type:** tension
- **Sources:** [[guo-2026-milk-proteins]], [[lu-2026-microbial-proteins]]
- **Claim A:** "[S]o far, no precision-fermented protein ingredient has been authorized there" in the
  European Union ([[guo-2026-milk-proteins]] §4.2, p. 13).
- **Claim B:** "Thaumatin (E957), a sweet protein derived from fermentation, has already been approved
  for use, however, other PF-sourced sweet proteins such as brazzein and monellin currently lack
  authorization" ([[lu-2026-microbial-proteins]] §4.5.2, p. 22; Table 2, p. 21, which records
  "Thaumatin approved" for the EU).
- **Conditions:** n/a (regulatory status, not a measurement). The two may not be incompatible: E957 is
  authorized as a sweetener additive, while guo's claim is about protein *ingredients* under the novel
  food route. Neither source states the distinction, so the wiki records both (ingest observation).
- **Notes:** the scope difference is the likely reconciliation but is not asserted by either source.
- **Status:** open (a source stating thaumatin's authorization route would resolve it)
- **Pages affected:** [[eu-novel-food-regulation]], [[thaumatin]], [[precision-fermentation]],
  [[novel-food-authorization]]

## ai-tm-gain-claim-versus-reported-values
- **Type:** tension
- **Sources:** [[shi-2026-ai-enzyme-engineering]], [[wu-2026-food-enzymes]]
- **Claim A:** "Unlike the incremental 2−5 °C Tm gains of traditional mutagenesis, AI-driven global
  redesign … [achieves] 20−25 °C increases in a single cycle" ([[shi-2026-ai-enzyme-engineering]]
  §3.5.1, p. 8). No enzyme, baseline or measure is named for the band.
- **Claim B:** the computation-assisted Tm results [[wu-2026-food-enzymes]] actually reports are all
  below that band, and two fall inside the range shi calls traditional: [[mannanase]] mut5 +2 °C and
  [[lipase]] G692M +3.8 °C (§3.2.3, p. 7), and [[deoxynivalenol-degrading-enzyme]] Anc216_M5 +16.3 °C,
  measured as T50^10 rather than Tm (§2.2, p. 4).
- **Conditions:** different enzymes, methods and measures; shi gives a general claim with no case
  attached, wu gives per-case values with their own assays. Not directly comparable (§7.7).
- **Notes:** recorded because the wiki states both, and a reader comparing them would otherwise read
  shi's band as describing wu's cases (ingest observation). See also
  [[contradictions#t50-superscript-definition-unstated]] for wu's own measure ambiguity.
- **Status:** open (a source reporting a 20−25 °C Tm gain with its enzyme and assay would resolve it)
- **Pages affected:** [[melting-temperature]], [[stability-activity-tradeoff]],
  [[shi-2026-ai-enzyme-engineering]], [[wu-2026-food-enzymes]]

## data-versus-architecture-remedy-divergence
- **Type:** tension
- **Sources:** [[ren-2026-protein-generation]], [[shi-2026-ai-enzyme-engineering]],
  [[ullah-2026-enzyme-engineering]], [[kim-2026-genai-synbio]]
- **Question:** all four name data rather than model architecture as the binding constraint on
  generative biodesign, and each proposes a different remedy.
- **Positions:** make the model need less data, by moving the hard modelling step into a pretrained
  representation ([[ren-2026-protein-generation]] §Introduction, pp. 1–2); choose the next experiment
  better, through active learning that screens "less than 1% of the potential sequence space"
  ([[shi-2026-ai-enzyme-engineering]] §5.1, p. 11); standardize and share what exists
  ([[ullah-2026-enzyme-engineering]] §5, p. 12); and build the missing data on purpose
  ([[kim-2026-genai-synbio]] p. 10).
- **Conditions:** n/a (methodological positions, not measurements).
- **Notes:** no source argues against another's remedy; they differ in emphasis, which is why this is a
  tension and not a contradiction (synthesis of the citations above).
- **Status:** open
- **Pages affected:** [[data-scarcity]], [[active-learning]], [[transfer-learning]],
  [[ren-2026-protein-generation]], [[shi-2026-ai-enzyme-engineering]],
  [[ullah-2026-enzyme-engineering]], [[kim-2026-genai-synbio]]

## cineole-titer-text-vs-table-chen-2020
- **Type:** contradiction (within one source)
- **Sources:** [[chen-2020-terpenoid-flavor]]
- **Claim A:** the body text reports "a total of 635 mg/L 1,8-cineole and 505 mg/L linalool were
  produced in a batch process, respectively" ([[chen-2020-terpenoid-flavor]] §Translational and
  Post-Translational Control…, p. 6).
- **Claim B:** Table 2's 1,8-cineole row gives **653 mg/L**
  ([[chen-2020-terpenoid-flavor]] Table 2, p. 3).
- **Conditions:** the same study is cited in both places (reference 87), the same host
  ([[escherichia-coli]]) and the same strategy — raising [[geranyl-pyrophosphate]] via ispA S81F and
  increasing cineole synthase copy number. The text adds "batch process"; Table 2 adds the carbon
  source (glucose) and states no conditions at all. The companion [[linalool]] figure, 505 mg/L,
  agrees in both places, so the disagreement is confined to this one value.
- **Notes:** the two figures are digit transpositions of each other, which makes a typesetting slip the
  likeliest explanation, but the review gives no way to decide which is printed correctly and the wiki
  does not guess (ingest observation). Both values are therefore recorded, each with its own locator,
  on [[1-8-cineole]], [[geranyl-pyrophosphate]], [[prenyltransferase]] and [[escherichia-coli]]. It is
  registered rather than left in `gaps.md` because it changes a number the wiki reports (§7.4). Also
  [[extracted/chen-2020-terpenoid-flavor/gaps.md|gaps]] item 1.
- **Status:** open — resolvable only against reference 87 itself, which is not in `raw/`.
- **Pages affected:** [[1-8-cineole]], [[geranyl-pyrophosphate]], [[prenyltransferase]],
  [[escherichia-coli]], [[chen-2020-terpenoid-flavor]]

## yeast-robustness-to-product-toxicity
- **Type:** tension
- **Sources:** [[li-2024-phenolic-acids]], [[chen-2020-terpenoid-flavor]]
- **Claim A:** [[saccharomyces-cerevisiae]] is chosen as a host because it "is highly robust against
  the toxicity of secondary metabolites and exhibits superior expression of membrane-bound cytochrome
  P450 oxidases" ([[li-2024-phenolic-acids]] §5.2, p. 8).
- **Claim B:** the same species has its growth inhibited by [[limonene]] at 60 mg/L, and tolerance had
  to be built rather than assumed: "after adapting *S. cerevisiae* to limonene through 200-generations
  of evolution, fitness of *S. cerevisiae* improved by 9-fold"
  ([[chen-2020-terpenoid-flavor]] §Genomic and Strain Optimization, p. 7).
- **Conditions:** different compound classes and different measurements. Claim A is a qualitative
  reason for host choice, given without a concentration, in a review of [[phenolic-acid]]s; the same
  review nevertheless reports [[vanillin]] significantly affecting growth of this species at 0.5 g/L
  (§4.5, p. 7). Claim B is a stated growth-inhibition threshold for a monoterpene, 60 mg/L — roughly
  an order of magnitude below the vanillin figure, and three to four orders below the titers both
  reviews report for this host. Neither source states temperature, medium or growth phase for its
  toxicity claim.
- **Notes:** not a contradiction: monoterpenes are membrane-active antimicrobials and phenolic acids
  are not, so robustness toward one class says nothing about the other (ingest inference). It is
  registered as a tension because the wiki carries the robustness claim as a reason for choosing this
  host, and a reader applying it to terpenoids would be misled — [[chen-2020-terpenoid-flavor]] treats
  tolerance as something to be evolved, and reaches for [[adaptive-laboratory-evolution]] exactly where
  the phenolic acid review reaches for [[dynamic-regulation]]. The two reviews **agree** on the other
  half of claim A, the superior expression of [[cytochrome-p450]] enzymes in this host
  ([[chen-2020-terpenoid-flavor]] §Diversification of Terpenoid Structures, p. 4); that agreement is
  recorded on the host page and needs no register entry.
- **Status:** open — a direct comparison would need both compound classes tested in one strain under
  one set of conditions, which no ingested source reports.
- **Pages affected:** [[saccharomyces-cerevisiae]], [[product-toxicity]], [[limonene]],
  [[adaptive-laboratory-evolution]], [[chen-2020-terpenoid-flavor]], [[li-2024-phenolic-acids]]

## mdm-vs-ddsm-motif-pair-count

- **Type:** contradiction (within one source) (minor)
- **Sources:** [[du-2024-synthetic-promoter]]
- **Claim A:** "MDM outperforms WGAN on 34/36(94.4%) motif pairs and outperforms DDSM on 24/
  36(66.7%) motif pairs (Figure 3D, also see Figures S6 and S7)"
  ([[du-2024-synthetic-promoter]] §MDM decouples the weak signal mixing, p. 6).
- **Claim B:** Figure 3D, the panel cited for the MDM-versus-DDSM number, is a 6 × 6 heat map in which
  the (306, 306) cell is left white and carries no value: **35 of the 36 pairs are drawn**, and of the
  35 labelled cells 23 are positive, 11 negative and one reads `-0.0`
  ([[du-2024-synthetic-promoter]] Fig. 3D, p. 7; every cell transcribed in
  [[extracted/du-2024-synthetic-promoter/figures/fig-3.md|the figure description]]).
- **Conditions:** one simulation, so conditions are identical for both claims: 36,000 pseudo-sequences
  of 50 bp built from six JASPAR fungal motifs (MA0266, MA0267, MA0277, MA0280, MA0300, MA0306) in all
  36 pairs with a 13 bp spacer, 1,000 sequences per pair; MDM and DDSM trained 100 epochs each; 36,000
  sequences sampled per model; the cell value is val(MDM) − val(DDSM), where val is the negative
  log₂ cross-entropy between the generated and original spacer-length distributions
  (§Simulations for decoupling mixed weak signals, p. 14; equation E2).
- **Notes:** the text and the figure can both be right only if the undrawn cell is positive, which
  would make 24 of 36. Nothing in the article states a value for that cell or says why it is blank; nothing
  in the article accounts for the blank, and the figure description records no value for it
  ([[extracted/du-2024-synthetic-promoter/figures/fig-3.md|the figure description]]; ingest
  observation). The MDM-versus-WGAN figure of
  34/36 cannot be checked at all, because its panel is Figures S6 and S7, which are in the supplemental
  information and not in `raw/`.
- **Why it is registered:** it changes what the wiki can state. 24/36 (66.7%) is the headline margin
  over the closest competitor, it is carried on four pages, and the figure supports 23 of 35 rather
  than 24 of 36. Registered as `(minor)` because the qualitative conclusion — MDM ahead of DDSM on
  roughly two thirds of pairs — holds either way.
- **Status:** open — resolvable only from the underlying data or the supplemental figures, neither of
  which is in `raw/`.
- **Pages affected:** [[multinomial-diffusion-model]], [[dirichlet-diffusion-score-model]],
  [[du-2024-synthetic-promoter]]

## arog-feedback-resistant-allele-designation

- **Type:** contradiction (minor)
- **Sources:** [[li-2024-phenolic-acids]], [[yin-2024-dcpf1-glutamicum]]
- **Claim A:** the feedback-resistant [[dahp-synthase]] allele is **AroG^S180F^**. The review lists
  it among the feedback-resistant AroG variants "including D146N, S180F and P150L", and reports that
  AroG^S180F^ on multicopy plasmid pCRB237 "resulted in an 85% increase in shikimate production" in
  *C. glutamicum* ([[li-2024-phenolic-acids]] §3.3, p. 5).
- **Claim B:** the allele is ***aroG*^S180^**: "a feedback-resistant DAHP synthase encoded by the gene
  *aroG*^S180^ from *E. coli* was introduced to improve the yield of SA further"
  ([[yin-2024-dcpf1-glutamicum]] §3.3, p. 7). Checked against a 450 dpi render of page 7: the
  superscript reads S180, with no F.
- **Conditions:** the two describe the same intervention in the same host for the same product — a
  feedback-resistant *E. coli* AroG expressed from a plasmid in *C. glutamicum* to raise shikimate —
  so there is no difference in organism, scale or purpose to explain the difference in name. The
  numbers attached are not comparable: an 85% increase over an unstated baseline in one, and a
  12.33-fold increase that also includes CRISPRa of the chromosomal copy in the other.
- **Notes:** a point mutation is named by the residue, its position and the substitution, so "S180"
  without a substituting residue is an incomplete designation, and "S180F" is the form that appears in
  the literature the review cites. The likely reading is that [[yin-2024-dcpf1-glutamicum]] dropped
  the F, but **neither source states the other's form**, and nothing in either lets the wiki decide
  that they are the same allele rather than two mutations at the same position (ingest inference).
- **Why it is registered:** the wiki carries a mutation designation. [[dahp-synthase]]'s Variants table
  has a row for AroG^S180F^ with a measured change attached, and a second source now attaches a second
  measured change to a differently named allele. Registered as `(minor)` because both sources agree on
  everything that matters biologically — the enzyme, the position, the feedback resistance, the host
  and the effect.
- **Status:** open — resolvable only from the primary papers each source cites, neither of which is in
  `raw/`.
- **Pages affected:** [[dahp-synthase]], [[shikimic-acid]], [[shikimate-pathway]],
  [[corynebacterium-glutamicum]], [[li-2024-phenolic-acids]], [[yin-2024-dcpf1-glutamicum]]
