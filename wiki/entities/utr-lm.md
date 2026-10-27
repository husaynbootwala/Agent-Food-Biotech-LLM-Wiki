---
title: "UTR-LM"
type: entity
category: computational-model
aliases: ["5' UTR language model"]
sources: [kim-2026-genai-synbio]
model_class: [Deep Learning]
validation: experimentally validated
code_or_weights_available: Not stated
created: 2026-10-22
updated: 2026-10-26
---

# UTR-LM

**Definition:** An RNA foundation model (RFM) for untranslated regions, "pre-trained on endogenous 5′ UTR
datasets and fine-tuned to predict ribosome loading", which "enabled the identification of functional
5′ UTRs" ([[kim-2026-genai-synbio]] p. 5).

## Profile

| Field | Value |
|---|---|
| Architecture | not stated for UTR-LM itself. The review introduces it as an instance of predictive RFMs, of which it says "BERT-based architectures with MLM objectives have been developed to learn RNA representations" (p. 5); applying that to UTR-LM specifically is not stated `(ingest inference)` |
| Task | predict ribosome loading from a 5′ [[untranslated-region]] sequence, and thereby identify and guide the optimisation of functional 5′ UTRs (p. 5) |
| Inputs | 5′ UTR sequences (p. 5); no detail on tokenisation, length limits or auxiliary inputs is given |
| Outputs | predicted ribosome loading for a given 5′ UTR; used downstream to rank candidate and mutated sequences (p. 5). The review stresses that predictive RFMs are "not explicitly generative" (p. 5) |
| Training data | "endogenous 5′ UTR datasets" for pre-training; the fine-tuning set for ribosome loading is not named. No dataset name, species breakdown or size is given (p. 5). The review's general statement for RFMs is that they are "pre-trained on massive transcriptomic datasets" (p. 5) |
| Performance | not stated; no correlation coefficient, R², ranking metric or expression fold-change is reported (p. 5) |
| Validation details | experimental, in human cells: identified 5′ UTRs "were subsequently optimized through iterative model-guided mutagenesis, with experimental validation confirming modulation of protein expression in human cells" (p. 5). Cell line, reporter, assay and all conditions are not stated |
| Code or weights | not stated in this source |
| Source wording | "Although not explicitly generative, predictive RFMs have demonstrated design-guiding potential. For instance, UTR-LM, pre-trained on endogenous 5′ UTR datasets and fine-tuned to predict ribosome loading, enabled the identification of functional 5′ UTRs. These sequences were subsequently optimized through iterative model-guided mutagenesis, with experimental validation confirming modulation of protein expression in human cells." (p. 5) |
| Classification rationale | `Deep Learning`, not `GenAI`: the review classes UTR-LM among predictive RFMs and says of them explicitly that they are "not explicitly generative", crediting them instead with "design-guiding potential"; the new sequences came from "iterative model-guided mutagenesis", i.e. the model scored mutants rather than emitting designs (p. 5) `(ingest inference)`. `experimentally validated`: expression modulation was confirmed in human cells (p. 5) |

## Key Details

### In [[kim-2026-genai-synbio]] (p. 5)

- The review places it inside its account of RNA foundation models, which it says are "pre-trained on
  massive transcriptomic datasets" and "capture sequence, structural, and evolutionary grammars embedded
  in large-scale RNA data" — an advance it calls "a major advance in RNA synthetic biology" (p. 5).
- The design loop has three stages as described: pre-train on endogenous 5′ UTRs, fine-tune to predict
  ribosome loading, then use the model to identify functional 5′ UTRs and to drive iterative mutagenesis
  of them (p. 5).
- The review uses UTR-LM to make a general point about the predictive–generative boundary: predictive
  RFMs are "not explicitly generative" yet have "design-guiding potential" (p. 5). It is therefore cited
  as a counterexample to the idea that only generative models can produce new functional sequences
  `(ingest inference)`.
- Context in the same section: the review separately describes using
  [[massively-parallel-reporter-assay]] (MPRA) datasets with a CNN-based activity predictor in a
  GAN-based iterative framework to produce short fragments within 5′ UTRs "that enhanced
  translation of a gene-editing enzyme in human cells" (two fragment lengths are given there, not
  reproduced here), and, in bacteria, a CNN plus GAN approach to
  design [[ribosome-binding-site]]s "that achieved targeted experimental outputs" (p. 5). Those are
  different frameworks, not UTR-LM.
- The review's closing assessment of this whole line of work is that "progress remains limited to a few
  well-characterized contexts, such as bacterial RBSs and human UTRs", with "data scarcity" as "a central
  bottleneck" (p. 6).
- The primary study is cited as reference 156, "A 5′ UTR language model for decoding untranslated regions
  of mRNA and function predictions" (ref. 156, p. 15).
- No performance or experimental numbers are reported for UTR-LM itself in this source, so this page has
  no `## Quantitative Data` table `(ingest observation)`. The only numbers anywhere in the surrounding
  paragraph `(ingest observation)` are the two fragment lengths (25 or 50 nt) of the MPRA/GAN framework above, which is not UTR-LM. That
  framework has no page of its own; the lengths are recorded on
  [[generative-adversarial-network]], with the assay and element pages
  [[massively-parallel-reporter-assay]] and [[untranslated-region]].

## Relationships

- **is-a** [[rna-foundation-model]]
- **is-a** [[biological-foundation-model]]
- **uses** [[transformer]] architecture — stated only generically for RFMs as "BERT-based architectures
  with MLM objectives", not for UTR-LM by name (p. 5) `(ingest inference)`
- **uses** [[transfer-learning]] — pre-training on endogenous 5′ UTRs followed by fine-tuning for
  ribosome loading; the review does not use the term (p. 5) `(ingest inference)`
- **trained-on** endogenous 5′ UTR datasets (not named, p. 5)
- **improves** protein expression from engineered 5′ [[untranslated-region]]s, via model-guided
  mutagenesis (p. 5)
- **part-of** [[messenger-rna]] design workflows (it acts on the 5′ UTR of an mRNA)
- **contrasts-with** [[gemorna]] (a predictive, design-guiding RFM versus an explicitly generative mRNA
  design framework)
- **part-of** [[synthetic-biology]] (presented as an RFM contribution to RNA synthetic biology)

## Sources

- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): "AI-guided design of de novo RNA elements", pp. 5–6;
  reference 156, p. 15
