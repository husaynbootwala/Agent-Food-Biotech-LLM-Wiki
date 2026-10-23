---
title: "De novo protein design"
type: entity
category: engineering-method
aliases: ["de novo design"]
sources: [wu-2026-food-enzymes, steuer-2026-bitter-peptides, kim-2026-genai-synbio]
created: 2026-10-16
updated: 2026-10-23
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

## Agreements & Contradictions

Register entries that involve this page:
- [[contradictions#gan-limitations-versus-proteingan-success]]: tension (within one source); status open
- [[contradictions#allergenicity-prediction-for-de-novo-enzymes]]: open question; status open
- [[contradictions#scope-of-generative-design-parts-versus-pathways]]: tension; status open
- [[contradictions#maturity-of-de-novo-protein-design]]: tension; status open

- [[contradictions#inverse-folding-redesign-versus-molecular-identity]]: tension; status open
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
