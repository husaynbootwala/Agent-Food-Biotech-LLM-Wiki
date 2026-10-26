---
title: "PreKcat"
type: entity
category: computational-model
aliases: []
sources: [shi-2026-ai-enzyme-engineering]
model_class: [Deep Learning]
validation: experimentally validated
code_or_weights_available: Not stated
created: 2026-10-25
updated: 2026-10-25
---

# PreKcat

**Definition:** A turnover-number predictor that "utilizes a deep learning approach to achieve
high-accuracy predictions of turnover numbers, facilitating the mining of novel Tyrosine ammonia lyases
(RgTALs) with significantly higher activity than known wild-types"
([[shi-2026-ai-enzyme-engineering]] §2.2, p. 3).

## Profile

| Field | Value |
|---|---|
| Architecture | "deep learning" (Table 4, p. 10); the review gives no layer types, and unlike [[dlkcat]] no CNN/GNN split is described (§2.2, p. 3; ingest observation) |
| Task | "high-throughput enzyme mining" through high-accuracy prediction of turnover numbers (Table 4, p. 10; §2.2, p. 3) |
| Inputs | not stated |
| Outputs | predicted turnover numbers, used to rank candidate enzymes for mining (§2.2, p. 3) |
| Training data | not stated |
| Performance | no metric is reported for PreKcat alone. Table 5 gives "Pearson's r: 0.71 (test set); RMSE: 1.06" and "expanded coverage 5% to 80%, strong correlation (r:0.94) with experimental data for enzyme mutants" for the pair "DLKcat/PreKcat", citing reference 25, which §2.2 attributes to DLKcat; the figures are therefore most plausibly DLKcat's (ingest observation) |
| Validation details | the review reports an applied outcome rather than a benchmark: novel tyrosine ammonia lyases (RgTALs) were mined "with significantly higher activity than known wild-types" (§2.2, p. 3). No assay, substrate, activity value or condition is given, and the comparison can only have been made experimentally (ingest inference) |
| Code or weights | not stated |
| Source wording | "Similarly, PreKcat utilizes a deep learning approach to achieve high-accuracy predictions of turnover numbers, facilitating the mining of novel Tyrosine ammonia lyases (RgTALs) with significantly higher activity than known wild-types" (§2.2, p. 3) |
| Classification rationale | `Deep Learning`: so named in both the body text and Table 4, with no generative component (§2.2, p. 3; Table 4, p. 10). `validation: experimentally validated` (ingest inference): the only reported outcome — enzymes with "significantly higher activity than known wild-types" — is a measured comparison, although the review describes no experiment. `code_or_weights_available: Not stated` |

## Key Details

### In [[shi-2026-ai-enzyme-engineering]] (§2.2, p. 3; Tables 4–5, pp. 10–11)

- It is introduced in one sentence, immediately after [[dlkcat]], as the second tool in the review's
  kinetic-prediction section; the two are grouped in Table 4 under "kinetics" and share a single row of
  Table 5 (§2.2, p. 3; Table 4, p. 10; Table 5, p. 11).
- **Its distinctive use is discovery rather than parametrization:** where DLKcat is used to parametrize
  metabolic models, PreKcat is credited with mining new enzymes — tyrosine ammonia lyases, the enzyme
  class this wiki also records as [[tyrosine-ammonia-lyase]] from a different source (§2.2, p. 3;
  ingest observation).
- Both tools are presented as a way to "bypass the labor-intensive initial screening of enzyme
  libraries, focusing resources on candidates with the highest catalytic proficiency" (§2.2, p. 3).
- The review says nothing about PreKcat's architecture, inputs, training data or availability, so this
  page is thin by the source's own limits (ingest observation).

## Relationships

- **measured-by** [[catalytic-efficiency]] — it predicts turnover numbers
- **contrasts-with** [[dlkcat]] (the same prediction task; DLKcat is used for model parametrization,
  PreKcat for enzyme mining)
- **used-in-process** discovery of [[tyrosine-ammonia-lyase]] variants with higher activity
- **is-a** [[deep-learning]] predictor of enzyme kinetics

## Sources

- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §2.2, p. 3; Table 4, p. 10;
  Table 5, p. 11
