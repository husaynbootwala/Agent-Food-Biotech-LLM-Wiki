---
title: "EVOLVEpro"
type: entity
category: computational-model
aliases: []
sources: [kim-2026-genai-synbio, guo-2026-milk-proteins]
model_class: [GenAI, Machine Learning]
validation: experimentally validated
code_or_weights_available: Not stated
created: 2026-10-22
updated: 2026-10-23
---

# EVOLVEpro

**Definition:** An "in silico directed evolution" platform that integrates [[protein-language-model]]-based
generative models with [[active-learning]], generating highly active mutants in few evolutionary cycles
([[kim-2026-genai-synbio]] p. 4).

## Profile

| Field | Value |
|---|---|
| Architecture | not stated as an architecture in either source. [[kim-2026-genai-synbio]] describes a platform that integrates PLM-based generative models with an active-learning loop for "model-guided exploration and iterative optimization" (p. 4); [[guo-2026-milk-proteins]] calls it "a few-shot active-learning framework combining protein language models with activity predictors" (Table 2, pp. 17–18) |
| Task | in silico [[directed-evolution]]: context-specific protein engineering, i.e. proposing mutants and selecting which experiments to run ([[kim-2026-genai-synbio]] p. 4); answering the bottleneck "Inefficient search of sequence space for active, well-folded variants" ([[guo-2026-milk-proteins]] Table 2, pp. 17–18) |
| Inputs | not stated in either source; implicitly a target protein and the measured activities fed back each cycle ([[kim-2026-genai-synbio]] p. 4; [[guo-2026-milk-proteins]] §6.4, p. 19) (ingest inference) |
| Outputs | "highly active mutants" proposed with minimal evolutionary cycles, plus the choice of experiments expected to yield maximal information gain ([[kim-2026-genai-synbio]] p. 4); an improved target property ([[guo-2026-milk-proteins]] §6.4, p. 19) |
| Training data | not stated in either source; [[kim-2026-genai-synbio]] says only that the generative component is PLM-based, and PLMs are pretrained on massive unlabeled datasets (pp. 3–4) |
| Performance | [[kim-2026-genai-synbio]] does not quantify it: "functional optimization across diverse protein classes" with "minimal evolutionary cycles", and no fold-improvements, cycle counts or library sizes (p. 4). [[guo-2026-milk-proteins]] puts a number on the cycle count: it "improves a target property in about four rounds of in silico evolution" (§6.4, p. 19; Table 2, pp. 17–18) |
| Validation details | experimental in [[kim-2026-genai-synbio]], across miniature CRISPR nucleases, antibodies and RNA polymerases, "validated in human cells and mice", with no cell line, dose, assay or animal model given (p. 4). [[guo-2026-milk-proteins]] cites the same primary study (Jiang et al. 2025) and adds two caveats for this field: the gains "were scored on activity or solubility rather than on milk-specific function", and the area "remain[s] less mature for milk protein workflows" (§6.4, p. 19) |
| Code or weights | not stated in either source |
| Source wording | "Integration of PLM-based generative models into in silico directed evolution platforms such as EVOLVEpro … is further accelerating context-specific protein engineering through model-guided exploration and iterative optimization. Active learning within this framework identifies experiments expected to yield maximal information gain and enables the generation of highly active mutants with minimal evolutionary cycles. EVOLVEpro demonstrated functional optimization across diverse protein classes, including miniature CRISPR nucleases, antibodies, and RNA polymerases validated in human cells and mice" (p. 4) |
| Classification rationale | `GenAI`: the mutant-proposing component is a PLM-based generative model ([[kim-2026-genai-synbio]] p. 4). `Machine Learning`: the loop that chooses experiments is active learning, a learning strategy rather than a generator — [[guo-2026-milk-proteins]] describes it as "few-shot active learning" combined with "activity predictors" (§6.4, p. 19; Table 2, pp. 17–18) (ingest inference). `validation: experimentally validated` because both sources report experimental outcomes and neither reports a purely computational claim for the platform (synthesis of the citations above). `code_or_weights_available: Not stated` because neither source mentions code, weights or a server |
| Sources reviewed | [[kim-2026-genai-synbio]], [[guo-2026-milk-proteins]] |

## Key Details

### In [[kim-2026-genai-synbio]] (pp. 3–4, 8)

- It is introduced as the answer to a stated limitation: PLM "application to synthetic biological systems
  remains limited", and their utility "can be extended through transfer learning approaches" and through
  integration into in silico directed evolution platforms such as EVOLVEpro (p. 4).
- Two mechanisms are named: model-guided exploration with iterative optimization, and [[active-learning]]
  that "identifies experiments expected to yield maximal information gain" (p. 4).
- The claimed benefit is sample efficiency rather than accuracy: highly active mutants "with minimal
  evolutionary cycles" (p. 4).
- Validated protein classes: "miniature CRISPR nucleases, antibodies, and RNA polymerases validated in
  human cells and mice" (p. 4; ref. 109, p. 14). The article says "CRISPR nucleases", not a Cas family,
  so the nucleases are left as the source words them here rather than tied to [[crispr-cas9]].
- The source treats this as evidence for "the emerging potential of PLM-guided synthetic biology" (p. 4).
- It is cited again in the module-and-circuit section, where the same reference (109) is listed under
  advances in gene-editing modules as "optimization of … CRISPR systems", alongside de novo generation of
  guide RNAs and of CRISPR systems by [[progen2]] (p. 8).
- (ingest inference) The platform is optimization of existing proteins, not de novo creation: it sits on
  the [[directed-evolution]] side of the source's framing, with the PLM supplying proposals instead of
  random mutagenesis (p. 4).

### In [[guo-2026-milk-proteins]] (§6.4, p. 19; Table 2, pp. 17–18)

- A second source, which reaches the platform from the production side: it lists EVOLVEpro among the AI
  tools for "protein engineering for foldability and solubility" in recombinant milk protein workflows,
  answering the bottleneck "Inefficient search of sequence space for active, well-folded variants"
  (Table 2, pp. 17–18).
- It supplies the cycle count the first source withholds: "few-shot active learning such as EVOLVEpro
  improves a target property in about four rounds of in silico evolution" (§6.4, p. 19). See
  Quantitative Data.
- Its qualification is about transfer, not the method: these tools are "attractive for the multidisulfide
  folding of lactoferrin, but the gains were scored on activity or solubility rather than on
  milk-specific function", and they "remain less mature for milk protein workflows" (§6.4, p. 19).
- Both sources cite the same primary study (Jiang et al. 2025) and agree on the mechanism — a protein
  language model inside an active-learning loop — differing only in the number of rounds reported
  (synthesis of the citations above).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Rounds of in silico evolution to improve a target property | about four | rounds | not stated | in silico | "few-shot active learning"; target property, protein and selection criterion not stated | [[guo-2026-milk-proteins]] §6.4, p. 19 |

## Relationships

- **uses** [[protein-language-model]]-based generative models
- **uses** [[active-learning]] to select the next round of experiments
- **is-a** in silico implementation of [[directed-evolution]]
- **improves** activity of miniature CRISPR nucleases, antibodies and RNA polymerases
- **used-by** [[crispr-cas9]] system optimization (gene-editing modules)
- **contrasts-with** [[progen2]] (optimization of existing proteins versus de novo generation of CRISPR
  effectors)
- **extends** [[transfer-learning]]-based routes for adapting PLMs to specific biological contexts

## Sources

- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): pp. 3–4; p. 8; ref. 109, p. 14
- [[guo-2026-milk-proteins]] (`rational design milk proteins.pdf`): §6.4, p. 19; Table 2, pp. 17–18
