---
title: "MOFA"
type: entity
category: computational-model
aliases: ["Multi-Omics Factor Analysis"]
sources: [khan-2026-water-kefir]
model_class: [Statistical]
validation: [Not stated]
code_or_weights_available: [Not stated]
created: 2026-10-27
updated: 2026-10-27
---

# MOFA

**Definition:** A statistical multi-omics integration method, one of the two tools
[[khan-2026-water-kefir]] names on the face of its conceptual framework: "Selection of integration tools e.g.,
MOFA, mixOmics" (Fig. 1, p. 5).

## Profile

| Field | Value |
|---|---|
| Architecture | not described beyond "A statistical method for integration of multiple meta-omics data in an unsupervised fashion" (Table 2, p. 6) |
| Task | unsupervised integration of several omics layers; also used for statistical imputation — "Multi-omics integration tools, such as MOFA" use "statistical imputation to complete the datasets before the integrative analysis" (§Key challenges…, p. 5) |
| Inputs | metagenomics, metataxonomics, metatranscriptomics, metaproteomics and metabolomics (Table 2, p. 6) — the widest input set of any tool in that table, with mixOmics |
| Outputs | not stated; the review reports only that it "can handle heterogeneous and missing data" (Table 2, p. 6) |
| Training data | n/a (unsupervised, fitted per dataset) |
| Performance | not reported |
| Validation details | not stated |
| Code or weights | not stated |
| Source wording | "It can handle heterogeneous and missing data"; "It is originally designed for a human dataset, hence no built-in features for microbial community data" (Table 2, p. 6) |
| Classification rationale | `Statistical`: the review's own description is "a statistical method … in an unsupervised fashion", with no learned model named (Table 2, p. 6) (unambiguous) |

## Key Details

### In [[khan-2026-water-kefir]]

- **Its stated limitation is provenance, not capability**: "it is originally designed for a human
  dataset, hence no built-in features for microbial community data" (Table 2, p. 6) — a recurring
  theme in a review whose main complaint about reference resources is that fermented-food taxa are
  underrepresented.
- **It is the review's example of handling missing data by imputation**, which matters because
  "metabolomics and metaproteomics often does not detect all the metabolites or proteins", leaving
  sparsity across layers (§Key challenges…, pp. 4–5).
- It is one of two tools drawn on Figure 1, so the review treats it as a default choice rather than
  one option among twelve (Fig. 1, p. 5; ingest inference).

## Quantitative Data

No quantitative value is reported for this tool in [[khan-2026-water-kefir]].

## Relationships

- **part-of** [[multiomics-integration]]
- **uses** [[metagenomics]], [[transcriptomics]], [[proteomics]], [[metabolomics]]
- **contrasts-with** [[mixomics]] (the other named default)

## Sources

- [[khan-2026-water-kefir]] (`13 water kefir multi omics.pdf`): §Key challenges of multi-omics integration…, pp. 4–5; Table 2, p. 6;
  Fig. 1, p. 5
