---
title: "ESM (Evolutionary Scale Modeling)"
type: entity
category: computational-model
aliases: ["ESM", "Evolutionary Scale Modeling", "ESM series", "ESM-3", "ESM3"]
sources: [kim-2026-genai-synbio]
model_class: [Deep Learning, GenAI]
validation: Not stated
code_or_weights_available: Not stated
created: 2026-10-22
updated: 2026-10-22
---

# ESM (Evolutionary Scale Modeling)

**Definition:** Meta's series of [[protein-language-model]]s, given as the representative example of
BERT-style masked-language-model pretraining, "with ESM-3 supporting generative modeling through
integrated sequence, structure, and function representations" ([[kim-2026-genai-synbio]] p. 3).

## Profile

| Field | Value |
|---|---|
| Architecture | bidirectional transformer encoders (BERTs) with masked language modeling (MLM) objectives; ESM-3 additionally integrates sequence, structure and function representations. No layer counts, parameter counts or other detail are given (p. 3) |
| Task | for the series: recovering masked amino acids, i.e. learning representations of protein sequences; for ESM-3: generative modeling as well (p. 3) |
| Inputs | amino acid sequences (masked during pretraining); for ESM-3, integrated sequence, structure and function representations (p. 3) |
| Outputs | recovered amino acids and learned representations; ESM-3 additionally generates (p. 3) |
| Training data | not stated beyond the general statement that PLMs are pretrained "on massive unlabeled datasets" (p. 3) |
| Performance | not stated; no benchmark, metric or comparison is reported for any ESM model (p. 3) |
| Validation details | not stated; no experimental or computational validation of ESM is described in this source |
| Code or weights | not stated in this source |
| Source wording | "Common pretraining strategies include bidirectional transformer encoders (BERTs) with masked language modeling (MLM) objectives that learn to recover masked amino acids. … Representative examples include Meta’s Evolutionary Scale Modeling (ESM) series, … with ESM-3 supporting generative modeling through integrated sequence, structure, and function representations." (p. 3) |
| Classification rationale | `Deep Learning`: the series is presented as masked-language-model transformer encoders, i.e. learned representation models; `GenAI` is added only because the source says ESM-3 supports generative modeling (p. 3) (ingest inference) |

## Key Details

### In [[kim-2026-genai-synbio]] (p. 3)

- The series is cited in the source's account of sequence-based de novo protein design, which it says
  "has been transformed by protein language models (PLMs)" (p. 3).
- The function attributed to PLMs generally: through pretraining on massive unlabeled datasets they
  "capture physicochemical, structural, functional, and evolutionary information encoded in amino acid
  sequences" (p. 3).
- ESM is the named example of one of the two pretraining strategies the source distinguishes: BERT-style
  masked language modeling, as against autoregressive PLMs exemplified by [[progen2]] and discrete
  diffusion-based PLMs such as EvoDiff and DPLM (pp. 3–4).
- ESM-3 is singled out as the point at which the series supports generative modeling, by integrating
  sequence, structure and function representations (p. 3; cited to ref. 91, p. 13).
- The series is cited as refs. 89–91, i.e. three papers spanning the line of work, with ESM-3 as ref. 91
  (p. 3; refs. 89–91, p. 13).
- No application of ESM to a synthetic biological system is reported here; the source states that PLM
  "application to synthetic biological systems remains limited" and points to [[transfer-learning]] and
  to platforms such as [[evolvepro]] as the routes by which PLM utility is extended (p. 4).
- (ingest observation) Three related models carrying the ESM name appear elsewhere in the wiki only as
  plain-text mentions — ESMFold (structure prediction), ESM-IF (on [[inverse-folding]]) and ESM-1b (the
  backbone of [[esm-ezy]]). No ingested source discusses the ESM series itself apart from this one, so
  this page claims no alias belonging to those models and they stay plain text.

## Relationships

- **is-a** [[protein-language-model]] series
- **is-a** [[transformer]]-based masked language model (BERT-style encoder)
- **contrasts-with** [[progen2]] (masked-language-model pretraining versus autoregressive generation)
- **used-by** [[de-novo-protein-design]] on its sequence-based side
- **used-by** [[transfer-learning]] approaches that couple PLM-derived embeddings with specialized
  modules
- **is-a** candidate [[biological-foundation-model]] for proteins (large-scale pretraining on unlabeled
  sequence data, p. 3; ingest inference)

## Sources

- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): p. 3; p. 4; refs. 89–91, p. 13
