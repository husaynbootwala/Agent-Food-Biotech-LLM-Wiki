---
title: "Active learning"
type: entity
category: computational-model
aliases: []
sources: [kim-2026-genai-synbio, guo-2026-milk-proteins, shi-2026-ai-enzyme-engineering, ullah-2026-enzyme-engineering]
model_class: [Machine Learning]
validation: experimentally validated
code_or_weights_available: Not stated
created: 2026-10-22
updated: 2026-10-26
---

# Active learning

**Definition:** A model-guided experimental strategy that "identifies experiments expected to yield
maximal information gain", so that a design campaign reaches high-performing variants with fewer rounds
of laboratory work ([[kim-2026-genai-synbio]] p. 4).

## Profile

| Field | Value |
|---|---|
| Architecture | not a model architecture in any of the four sources but a loop around one: a predictor proposes which candidates to test, results are fed back, and the cycle repeats ([[kim-2026-genai-synbio]] p. 4). [[guo-2026-milk-proteins]] names the surrogate in one case — "an active-learning loop with a Gaussian-process surrogate" (§6.3, p. 19) — and calls [[evolvepro]] "a few-shot active-learning framework combining protein language models with activity predictors" (Table 2, pp. 17–18) |
| Task | prioritize which designs or experiments to run: protein engineering ([[kim-2026-genai-synbio]] p. 4), and reducing "experimental load" in validation generally (p. 10). [[guo-2026-milk-proteins]] adds two production tasks — improving a target protein property in few rounds (§6.4, p. 19) and joint optimization of titer and glycosylation over a culture-medium design space (§6.3, p. 19) In [[shi-2026-ai-enzyme-engineering]] the stated task is mitigating data scarcity and generating the missing negative data by choosing which variants to test (§5.1, p. 11) |
| Inputs | a candidate set from a generative model, plus measurements from previous rounds ([[kim-2026-genai-synbio]] p. 4); for the medium case, "a 76-dimensional CHO medium space" ([[guo-2026-milk-proteins]] §6.3, p. 19) |
| Outputs | a ranked selection of experiments, and the variants that survive them ([[kim-2026-genai-synbio]] p. 4); improved variants (§6.4) and improved medium formulations (§6.3) ([[guo-2026-milk-proteins]] p. 19) |
| Training data | the campaign's own accumulating measurements; no external dataset is stated in any of the four sources ([[kim-2026-genai-synbio]] p. 4; [[guo-2026-milk-proteins]] §6.3–§6.4, p. 19) |
| Performance | not quantified in [[kim-2026-genai-synbio]]: [[evolvepro]] "enables the generation of highly active mutants with minimal evolutionary cycles", with no number of cycles or activity value (p. 4). [[guo-2026-milk-proteins]] gives one count — "about four rounds of in silico evolution" for [[evolvepro]] (§6.4, p. 19) — and no number for the titer and glycosylation gains of the medium loop (§6.3, p. 19) [[shi-2026-ai-enzyme-engineering]] gives the one number: active learning frameworks identified high-performance variants "by screening less than 1% of the potential sequence space" (§5.1, p. 11), without naming the enzyme or campaign |
| Validation details | experimentally validated in [[kim-2026-genai-synbio]] and [[guo-2026-milk-proteins]]; [[shi-2026-ai-enzyme-engineering]] reports only the in-silico screening fraction (less than 1 % of sequence space, §5.1, p. 11) and [[ullah-2026-enzyme-engineering]] describes the loop as alternating wet-lab assays with predictions inside [[mlde]] without its own result (Table 2, p. 11). [[kim-2026-genai-synbio]]: through [[evolvepro]], which "demonstrated functional optimization across diverse protein classes, including miniature CRISPR nucleases, antibodies, and RNA polymerases validated in human cells and mice" (p. 4). [[guo-2026-milk-proteins]]: the Gaussian-process medium loop improved titer and glycosylation jointly in CHO culture (§6.3, p. 19), and [[evolvepro]]'s gains were "scored on activity or solubility rather than on milk-specific function" (§6.4, p. 19) [[shi-2026-ai-enzyme-engineering]] reports the 1% screening result as an achieved outcome but describes no experiment of its own (§5.1, p. 11; ingest observation) |
| Code or weights | not stated in any of the four sources |
| Source wording | "Active learning within this framework identifies experiments expected to yield maximal information gain and enables the generation of highly active mutants with minimal evolutionary cycles" ([[kim-2026-genai-synbio]] p. 4). "Walsh et al. used an active-learning loop with a Gaussian-process surrogate over a 76-dimensional CHO medium space to improve titer and glycosylation jointly"; "few-shot active learning such as EVOLVEpro improves a target property in about four rounds of in silico evolution" ([[guo-2026-milk-proteins]] §6.3–§6.4, p. 19) |
| Classification rationale | `Machine Learning`: a selection and experiment-design strategy wrapped around a predictor, not itself a generative or deep model. [[kim-2026-genai-synbio]] presents it as a component of [[evolvepro]] rather than an architecture (p. 4), and [[guo-2026-milk-proteins]] pairs it with a Gaussian-process surrogate and activity predictors (§6.3–§6.4, p. 19) `(ingest inference)`. `validation: experimentally validated` because both sources report wet-lab outcomes from active-learning campaigns (synthesis of the citations above). `code_or_weights_available: Not stated` because neither source mentions code, weights or a server |
| Sources reviewed | [[kim-2026-genai-synbio]], [[guo-2026-milk-proteins]], [[shi-2026-ai-enzyme-engineering]], [[ullah-2026-enzyme-engineering]] |

## Key Details

### In [[kim-2026-genai-synbio]] (pp. 4, 10)

- It appears twice, and both times as an answer to the same problem — experiments cost more than
  generation. In protein engineering it is the mechanism inside [[evolvepro]] that makes in silico
  directed evolution cheap in wet-lab rounds (p. 4).
- In the closing section it is proposed as part of the fix for the validation bottleneck: "Integrating
  active learning frameworks could further prioritize informative designs and reduce experimental load"
  (p. 10), alongside high-throughput functional assays, [[cell-free-protein-synthesis|cell-free]] systems and automated experimental
  platforms.
- The article gives no numbers for either claim — no cycle counts, no hit rates, no cost comparison
  `(ingest observation)`.

### In [[guo-2026-milk-proteins]] (§6.3–§6.4, p. 19; Table 2, pp. 17–18)

- A second source, which uses the strategy at two different levels of a production workflow rather than
  only in protein design.
  - **Medium and feeding.** "Where product quality must be optimized alongside titer, Walsh et al. used
    an active-learning loop with a Gaussian-process surrogate over a 76-dimensional CHO medium space to
    improve titer and glycosylation jointly … a capability of direct relevance to milk proteins, whose
    value depends on correct PTM" (§6.3, p. 19). No titer or glycosylation value is given.
  - **Protein engineering.** "few-shot active learning such as [[evolvepro]] improves a target property
    in about four rounds of in silico evolution" (§6.4, p. 19); Table 2 records it as "a few-shot
    active-learning framework combining protein language models with activity predictors" (pp. 17–18).
- The two sources make the same argument from opposite ends: [[kim-2026-genai-synbio]] proposes active
  learning as a fix for the validation bottleneck in generative design (pp. 4, 10), while
  [[guo-2026-milk-proteins]] reports it already in use on the multiobjective design spaces of
  bioprocessing, where "conventional DOE approaches [are] poorly suited for multiobjective optimization"
  (§6.3, p. 19) (synthesis of the citations above).
- It is the only number any of the four sources puts on the strategy itself: about four rounds
  (§6.4, p. 19; ingest observation).

### In [[shi-2026-ai-enzyme-engineering]] (§5.1, p. 11)

- **Offered as the answer to the data bottleneck:** "To mitigate data scarcity, active learning (AL)
  frameworks have successfully streamlined experimental cycles, enabling the identification of
  high-performance variants, by screening less than 1% of the potential sequence space" (§5.1, p. 11).
- **And as the way to generate the missing negative data:** "The opportunity here lies in the development
  of Active Learning frameworks, where AI models guide the selection of variants for experimental
  testing, iteratively incorporating both positive and negative results to refine the predictive
  landscape" (§5.1, p. 11). The review notes that "the lack of “negative data”-experimental results where
  mutations led to a loss of function-limits the ability of models to learn the boundaries of protein
  fitness" (§5.1, p. 11).
- No enzyme, dataset or cycle count is attached to the 1% figure (ingest observation).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Rounds of in silico evolution to improve a target property ([[evolvepro]]) | about four | rounds | not stated | in silico | "few-shot active learning"; target property, protein and selection criterion not stated | [[guo-2026-milk-proteins]] §6.4, p. 19 |
| Dimensionality of the medium design space searched by an active-learning loop | 76 | dimensions | CHO cells; line not stated | not stated | Gaussian-process surrogate; titer and glycosylation optimized jointly; no temperature, pH, feed or time stated | [[guo-2026-milk-proteins]] §6.3, p. 19 |
| Sequence space screened by active learning | less than 1 | % | not stated | in silico | identification of high-performance variants; enzyme not stated | [[shi-2026-ai-enzyme-engineering]] §5.1, p. 11 |

### In [[ullah-2026-enzyme-engineering]] (§4.1, pp. 9–10; Table 2, p. 11)

- **It is the loop inside [[mlde]]:** the tool "Combines sequence encodings or PLM embeddings with
  supervised models (Ridge, RF, GBM, CNN); active learning loop alternates wet-lab assays with
  computational predictions" (Table 2, p. 11).
- **Its stated payoff is cost, not accuracy:** the method "enables efficient optimization with these
  tools through iterative processes that leverage new experimental results to adaptively optimize the
  protein libraries", which "significantly reduces experimental costs and enables fast screening to find
  highly optimized catalysts" (§4.1, pp. 9–10).
- **Uncertainty is what makes the selection work:** "probabilistic machine learning models enable the
  quantification of uncertainty and help researchers to focus on variants with the highest expected
  information gain during experimental validation" (§4.1, pp. 9–10). See [[bayesian-optimization]].

## Agreements & Contradictions

Register entries that involve this page:
- [[contradictions#data-versus-architecture-remedy-divergence]]: tension; status open


## Relationships

- **used-by** [[evolvepro]]
- **used-in-process** fermentation medium and feeding optimization ([[guo-2026-milk-proteins]] §6.3, p. 19)
- **used-in-process** [[directed-evolution]] in its in-silico form, and experimental validation planning
- **is-a** [[machine-learning]] strategy
- **improves** the experimental efficiency of [[generative-ai]]-driven design campaigns

## Sources

- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): pp. 4, 10
- [[guo-2026-milk-proteins]] (`rational design milk proteins.pdf`): §6.3–§6.4, p. 19; Table 2, pp. 17–18
- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §5.1, p. 11
- [[ullah-2026-enzyme-engineering]] (`10 AI driven biocatalyst design.pdf`): §4.1, pp. 9–10; Table 2, p. 11
