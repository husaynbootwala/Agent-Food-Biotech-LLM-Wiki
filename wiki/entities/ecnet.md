---
title: "ECNet"
type: entity
category: computational-model
aliases: []
sources: [shi-2026-ai-enzyme-engineering]
model_class: [Deep Learning]
validation: Not stated
code_or_weights_available: Not stated
created: 2026-10-25
updated: 2026-10-26
---

# ECNet

**Definition:** A deep neural network for "mapping sequence to fitness/epistasis", listed among the
representative AI tools of enzyme engineering ([[shi-2026-ai-enzyme-engineering]] Table 4, p. 10).

ECNet appears only in the review's summary tables: Table 4 gives its one-line description, and Table 5
names it alongside [[clean]] in a shared "functional annotation" row. The body text never discusses it
(ingest observation).

## Profile

| Field | Value |
|---|---|
| Architecture | "deep neural network" (Table 4, p. 10); no further detail is given |
| Task | "mapping sequence to fitness/epistasis", filed by the review under "function" (Table 4, p. 10) |
| Inputs | not stated; implicitly protein sequences, from the stated task (ingest inference) |
| Outputs | not stated; implicitly a fitness or epistasis prediction (ingest inference) |
| Training data | not stated |
| Performance | no metric is reported for ECNet alone. Table 5's "functional annotation" row gives "F1 score: 0.865 (>50% identity split); F1 score: 0.67 (even at 10% identity)" for the pair "CLEAN/ECNet" and cites reference 33, which the body text uses for [[clean]]; the scores are therefore most plausibly CLEAN's (ingest observation) |
| Validation details | not stated. Table 5's validation column for that row — "in vitro validation SAM hydrolases. Identified the promiscuous enzyme SsFlA with three distinct functions" — describes CLEAN's result (p. 11; ingest observation) |
| Code or weights | not stated |
| Source wording | the whole of what the review says about it is one Table 4 row: category "function", tool "ECNet", core architecture "deep neural network", primary application "mapping sequence to fitness/epistasis", reference 70 (Table 4, p. 10) |
| Classification rationale | `Deep Learning`: the review's own architecture label, with no generative component (Table 4, p. 10). `validation: Not stated` and `code_or_weights_available: Not stated` because the review reports neither for this tool |

## Key Details

### In [[shi-2026-ai-enzyme-engineering]] (Table 4, p. 10; Table 5, p. 11)

- Table 4 is the only place ECNet's **architecture** is given (ingest observation): category "function", architecture
  "deep neural network", application "mapping sequence to fitness/epistasis", reference 70 (p. 10).
  Table 5 characterizes it too, but only jointly with [[clean]] and only by performance (next bullet),
  so no metric on this page belongs to ECNet alone (ingest observation).
- Table 5 pairs it with [[clean]] under "functional annotation" but attributes the row to reference 33,
  CLEAN's reference, so none of the metrics in that row can be assigned to ECNet with confidence
  (p. 11; ingest observation).
- The review's sections on functional annotation (§2.4, p. 4) and contrastive learning (§4.4, p. 9)
  discuss CLEAN, GT-Predict and Gene Ontology models, but not ECNet (ingest observation).
- Fitness and epistasis are nonetheless central to the review's argument elsewhere: §3.4 frames
  industrial engineering as navigating "traits that are frequently governed by complex epistatic
  interactions" (p. 7), and §3.1.1 discusses "long-range epistatic interactions in enzyme redesign"
  (p. 5) — a context ECNet's stated task would serve, although the review does not connect them
  (ingest observation).

## Relationships

- **contrasts-with** [[clean]] (both filed under "function" in Table 4: annotation versus
  sequence-to-fitness mapping)
- **used-in-process** prediction of mutational fitness, the same objective as [[evolvepro]]'s in silico
  [[directed-evolution]]
- **is-a** [[deep-learning]] sequence-to-function model

## Sources

- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): Table 4, p. 10; Table 5, p. 11
