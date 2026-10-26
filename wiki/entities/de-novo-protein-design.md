---
title: "De novo protein design"
type: entity
category: engineering-method
aliases: ["de novo design"]
sources: [wu-2026-food-enzymes, steuer-2026-bitter-peptides, kim-2026-genai-synbio, shi-2026-ai-enzyme-engineering, ullah-2026-enzyme-engineering, ren-2026-protein-generation]
created: 2026-10-16
updated: 2026-10-26
---

# De novo protein design

**Definition:** Constructing novel proteins that mimic or exceed natural catalytic functions, rather than
modifying an existing enzyme; it allows atomic-level planning of backbone architecture and sequence
compatibility ([[wu-2026-food-enzymes]] §4, p. 11).

## Key Details

### Two strategies ([[wu-2026-food-enzymes]] §4, p. 11; Fig. 7, p. 11)

- **Structure-based:** derive stable conformations from physical energy functions and spatial constraints —
  match predefined theozymes to scaffolds, then minimise energy iteratively ([[rosetta]] Match embedded
  catalytic dyads and oxyanion holes into inert scaffolds to design hydrolytic enzymes) (§4, p. 11).
- **Sequence-based:** use deep generative models to learn co-evolutionary patterns and generate functional
  sequences from random vectors ([[proteingan]], ProtGPT2, diffusion models such as [[rfdiffusion]])
  (§4, pp. 11–12).
- Both pathways end in experimental characterisation (Fig. 7, p. 11).

### The shift the review describes (§4, pp. 11–12)

- Physics-based methods are computationally demanding and limited by discrete sampling of conformational
  space; integrating deep generative models moved the paradigm "from energy minimization to pattern
  generation" (§4, pp. 11–12).
- Structure prediction models now serve as filters to validate designed sequences, while
  [[inverse-folding]] models generate sequences with high folding probability for a given backbone
  (§4, p. 12).

### Control and its costs (§4, p. 12)

- Three control strategies are contrasted: post-hoc ranking (CHASE — flexible but computationally expensive
  and dependent on downstream predictors), implicit conditioning ([[classifier-free-guidance|classifier-free guidance]] — no external
  classifier but unstable and hard to control finely), and exact generation-time guidance
  ([[proteinguide]]) (§4, p. 12).
- The trade-off: over-conditioning collapses the explorative power of generative models, forcing them into
  narrow local optima and sacrificing the diversity needed to find novel catalytic scaffolds (§4, p. 12).
- All guided frameworks depend on proxy predictor quality; if the oracles fail under distribution shift, the
  whole process is compromised (§4, p. 12).

### Food-specific requirements

- The geometric challenge is dual: global foldability of the remodelled scaffold and sub-angstrom precision
  at the catalytic site (§3.3.2, p. 10).
- Designed enzymes may contain amino-acid combinations rare or absent in nature, which creates the safety
  and regulatory problem the review addresses in §5 (§1, p. 2; §5, p. 12).
- A de novo designed esterase with verifiable catalytic activity is cited as an existing demonstration
  (§4, p. 11).

### Extension to short taste-active peptides ([[steuer-2026-bitter-peptides]])

- The same sequence-based strategy is applied outside catalysis: a conditional language model
  ([[zymctrl]]) generates short peptides designed for a **sensory** property, bitter or non-bitter taste,
  rather than for a catalytic one (§Abstract, p. 1; §Results and discussion, p. 2).
- The paper frames this as carrying the generative principle "from structural biology to flavor chemistry",
  and credits the shift of treating sequences as a functional language, "a paradigm shift recognized by the
  2024 Nobel Prize in Chemistry" (§Results and discussion, p. 2).
- The design targets are tiny by protein standards — the generated dataset "primarily includes peptides of
  up to nine amino acids, with a pronounced enrichment of tripeptides", and the set taken forward includes
  a dipeptide (KI) — so foldability, the dominant
  constraint in protein design, does not arise; the binding constraint is the [[tas2r]] pocket instead
  (§Results and discussion, pp. 2, 4; ingest inference).
- Control is exercised not by guidance at generation time but by a downstream classifier:
  [[bitterpep-gcn]] filters the generated library for high-confidence candidates before synthesis
  (§Abstract, p. 1; §Results and discussion, p. 4). This is the post-hoc ranking strategy that
  [[wu-2026-food-enzymes]] describes as flexible but dependent on the quality of the downstream predictor
  (§4, p. 12 there) (synthesis; [[steuer-2026-bitter-peptides]] §Results and discussion, p. 4;
  [[wu-2026-food-enzymes]] §4, p. 12).
- The validation endpoint differs from every case in [[wu-2026-food-enzymes]]: human perception rather than
  an in vitro assay, with 25 of 31 designed or selected peptides classified correctly
  ([[steuer-2026-bitter-peptides]] Fig. 3, p. 5).


### In [[kim-2026-genai-synbio]] (pp. 2–5)

- A third source, and the one that treats de novo design as a means to an end — proteins that work inside
  [[synthetic-gene-circuit]]s — rather than as the goal: "Progress along this trajectory is establishing a
  foundation for programmable protein modules capable of operating predictably within synthetic biological
  circuits" (p. 2).
- Its account of the toolkit matches the earlier sources and adds the diffusion-era frameworks by name:
  structure-centric work supported by prediction and [[inverse-folding]] models, [[protein-hallucination]]
  and [[protein-inpainting]], surface-fingerprint methods, then "generative diffusion and flow matching
  frameworks such as [[rfdiffusion]], ProteinSGM, and [[chroma]]" (p. 3), and sequence-centric design via
  [[protein-language-model]]s including [[esm]] and [[progen2]] (pp. 3–4).
- It adds a control dimension the earlier sources do not: [[chroma]] "allows precise user-defined control
  over designs through constraints such as structural features, semantic context, and natural-language
  prompts", and "zero-shot text-to-protein generation using natural-language prompts without supervised
  training or class-specific labeled examples has demonstrated early potential" (pp. 3–4).
- Its assessment is markedly more reserved than the earlier reviews': "much work remains focused on model
  sophistication for a limited set of proteins, with substantial gaps in designing proteins that operate
  in synthetic biological systems. High-performing de novo designs remain rare, and experimental
  validation continues to be a bottleneck, often limited to computational or in vitro assessments of
  protein folding, stability, or binding" (p. 4). See
  [[contradictions#maturity-of-de-novo-protein-design]].
- What it says is needed next: "Greater emphasis on experimental validation, alongside model development,
  is essential to bridge computational design and biological realization" (pp. 4–5).

### In [[shi-2026-ai-enzyme-engineering]] (§3.2, p. 6; §3.3, pp. 6–7; §4.6, pp. 9–10; Table 1, p. 6; Table 5, p. 11)

- **The aim, as this review states it:** de novo design "aims to create biocatalysts for any desired
  chemical reaction, potentially expanding the “biocatalytic repertoire” beyond the limits of natural
  evolution", driven by "generative models that can explore the dark matter of protein sequence space"
  (§3.2, p. 6).
- **A six-dimension comparison with redesign** (Table 1, p. 6): philosophical basis (evolutionary
  optimization vs. programming from first principles), scaffold source (natural "off-the-shelf" proteins
  vs. hallucinated/diffusion backbones), success rate ("high success in folding" vs. "historically low,
  but rising with AI"), catalytic efficiency ("often high (inherits natural evolution)" vs. "moderate,
  often requires laboratory DE"), innovation potential, and core tools.
- **The metaphor the review uses:** redesigning a natural scaffold is like "buying a suit from a thrift
  store", where the fit is rarely perfect, whereas de novo design acts as "bespoke tailoring", creating a
  structure specifically for a complex transition state (§3.3, pp. 6–7). The review attributes the
  comparison to Lauko et al. but does not say whether the wording is quoted from that paper, so it is
  cited here to this review ([[extracted/shi-2026-ai-enzyme-engineering/gaps.md|gaps]] item 7).
- **Its central limitation, quantified:** "while de novo design platforms (e.g., RFdiffusion) achieve
  high success in generating foldable scaffolds (>60%), the frequency of attaining native-like catalytic
  efficiency remains substantially lower (<1−5%), necessitating postcomputational experimental directed
  evolution" (§3.3, pp. 6–7). Two further, unreconciled figures appear elsewhere — see the source
  page's callout and [[extracted/shi-2026-ai-enzyme-engineering/gaps.md|gaps]] item 3.
- **Natural enzymes still win:** "natural enzymes still generally outperform artificial ones in terms of
  kcat and Km. This suggests that while AI can design the “ideal” geometry, the subtle preorganization of
  the active site and the second-shell residue effects are difficult to capture fully" (§3.3,
  pp. 6–7).
- **The recommended workflow is therefore hybrid:** de novo design produces "scaffold seeds", then
  AI-guided in silico [[directed-evolution]] such as [[evolvepro]] polishes them to industrial grade
  (§3.3, pp. 6–7). [[grace]] is the named integrated pipeline (§4.5, pp. 9–10).
- **Scaffolding and inpainting** place a catalytic site into a stable protein; inpainting "allows for the
  generation of missing structural segments around a fixed functional motif by fine-tuning the
  RoseTTAFold network", preserving residue orientation "with subangstrom precision" (§3.2.2, p. 6).
  Family-wide hallucination of artificial luciferases is the enzyme case (§3.2.2, p. 6). See
  [[protein-hallucination]].

### In [[ren-2026-protein-generation]] (§Introduction, pp. 1–2; §Method, p. 2; §Results, p. 5; §Conclusion, p. 11)

- **This is the wiki's first research article of de novo design rather than a review of it**, so it
  shows what such a paper reports in practice: distributional similarity, alignment conservation and
  predicted structures — and no expression, assay or activity measurement anywhere (ingest
  observation).
- **It defines the task as sequence design, explicitly upstream of structure prediction:** de novo
  protein design "involves designing the primary structure, or amino acid sequence, of a functional
  protein. This sequence is the starting point for models like AlphaFold, as it dictates the protein's
  physicochemical properties, molecular function, and ultimately, its 3D structure"
  (§Introduction, p. 1). See [[alphafold2]].
- **The method it displaces is physics-based search:** traditional approaches "often employ
  computational techniques like the Monte Carlo algorithm to deduce optimal sequences based on a given
  backbone scaffold, rather than specific functions. Such processes can be computationally intensive and
  time-consuming, especially when incorporating the functional attributes of proteins"
  (§Introduction, p. 1).
- **Its contribution is conditioning on function with little data**, by generating a representation
  before the sequence ([[regeneration-learning]], §Method, p. 2), evaluated against four generative
  baselines (Table 1, p. 10). See [[proteinrg]], [[data-scarcity]].
- **The validation gap is stated by the authors themselves:** "In specific applications, such as studies
  targeting certain drugs through protein sequence generation, laboratory experiments are necessary to
  validate the generated results" (§Conclusion, p. 11). This is the same gap
  [[shi-2026-ai-enzyme-engineering]] quantifies for the field (ingest observation).

## Agreements & Contradictions

Register entries that involve this page:
- [[contradictions#gan-limitations-versus-proteingan-success]]: tension (within one source); status open
- [[contradictions#allergenicity-prediction-for-de-novo-enzymes]]: open question; status open
- [[contradictions#scope-of-generative-design-parts-versus-pathways]]: tension; status open
- [[contradictions#maturity-of-de-novo-protein-design]]: tension; status open

- [[contradictions#inverse-folding-redesign-versus-molecular-identity]]: tension; status open
### In [[ullah-2026-enzyme-engineering]] (§4, pp. 8–9; §4.2, p. 10; Table 1, p. 4)

- **The pipeline is set out as three numbered steps:** [[rfdiffusion]] builds a backbone carrying "the
  desired catalytic residue at the required geometry"; [[proteinmpnn]] designs a sequence for that
  backbone "while maximizing the thermodynamic stability"; and [[alphafold2]] "validates the designed
  sequence through validation by pLDDT score and RMSD from RFdiffusion targets" (§4.2, p. 10).
- **Two routes, not one.** Table 1 distinguishes the physics-based route — enzymes "from scratch using
  QM-derived transition-state models (theozymes) fitted into protein scaffolds" — from "diffusion-based
  generative methods", listing RosettaEnzDes, RFdiffusion, ProteinMPNN, QM/MM theozyme modeling and
  RosettaMatch together as its tools (p. 4). See [[rosetta]], [[qm-mm]].
- **Its cost, tabulated:** "Low initial catalytic efficiency (subsequent directed evolution often
  required); computationally demanding; limited accuracy for complex multistep reactions", against
  "Access to truly novel activities; not constrained by natural evolution; can design metalloenzymes and
  symmetric assemblies"; library "Medium (10²−10⁴ designs tested)" and prior knowledge "High (reaction
  mechanism and TS geometry required)" (Table 1, p. 4).
- **The claimed reach:** "AI-designed enzymes have demonstrated the ability to catalyze reactions not
  found in nature, such as carbon−silicon bond formation, stereoselective carbon−carbon couplings, and
  novel oxidative reactions", and generative models "can be engineered to meet specific requirements for
  industrial processes such as solvent tolerance, high pH stability, and proteolytic stability" (§4.2,
  p. 10). No value accompanies either claim (ingest observation).
- **It is "dark protein space" that is being entered:** the models let researchers "explore uncharted
  regions of protein sequence space" and "discover new protein functions that are not part of any
  natural evolutionary route" (§4.2, p. 10).

## Relationships

- **uses** [[rosetta]], [[proteingan]], [[proteinmpnn]], [[inverse-folding]],
  [[adaptive-protein-tokenizer]], [[proteinguide]], [[zymctrl]], [[rfdiffusion]]
- **uses** [[transfer-learning]] when task-specific data are scarce
- **produces** [[bitter-peptide]]s, in the sensory-design application
- **contrasts-with** [[directed-evolution]] and [[rational-design]] (new scaffolds versus modified ones)
- **produces** [[malate-dehydrogenase]] variants
- **regulated-by** [[substantial-equivalence]], [[allergenicity-assessment]]
- **part-of** the review's three-part framework with sequence- and structure-based design

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §1, p. 2; §3.3.2, p. 10;
  §4, pp. 11–12; §5, p. 12; Fig. 7, p. 11
- [[steuer-2026-bitter-peptides]] (`de novo bitter peptides.pdf`): §Abstract, p. 1; §Results and
  discussion, pp. 2, 4; Fig. 3, p. 5
- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): pp. 2–5
- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §3.2, p. 6; §3.2.1–§3.2.3,
  p. 6; §3.3, pp. 6–7; §4.5–§4.6, pp. 9–10; Table 1, p. 6; Table 5, p. 11
- [[ullah-2026-enzyme-engineering]] (`10 AI driven biocatalyst design.pdf`): §4, pp. 8–9; §4.2, p. 10; Table 1, p. 4; Fig. 5, p. 9
- [[ren-2026-protein-generation]] (`11 data scarcity in LLMs.pdf`): §Introduction, pp. 1–2;
  §Method, p. 2; §Results, p. 5; §Conclusion, p. 11; Table 1, p. 10
