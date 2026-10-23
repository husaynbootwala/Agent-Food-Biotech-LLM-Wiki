---
title: "CACLENS"
type: entity
category: computational-model
aliases: []
sources: [wu-2026-food-enzymes]
model_class: [Deep Learning]
validation: experimentally validated
code_or_weights_available: Not stated
created: 2026-10-16
updated: 2026-10-16
---

# CACLENS

**Definition:** A deep multi-task graph neural network which, combined with metagenomic mining, produced the
AI-mined mycotoxin-degrading enzyme ZD7 ([[wu-2026-food-enzymes]] Table 1, p. 2).

## Profile

| Field | Value |
|---|---|
| Architecture | deep multi-task graph neural network (Table 1, p. 2) |
| Task | mine metagenomic data for novel enzymes with a target activity (mycotoxin degradation) (Table 1, p. 2) |
| Inputs | not stated; metagenomic sequence data in combination with the mining workflow (Table 1, p. 2) |
| Outputs | the enzyme [[zearalenone-degrading-enzyme]] ZD7 (Table 1, p. 2) |
| Training data | not stated |
| Performance | through its enzyme: exceptionally high catalytic turnover and specificity for zearalenone and α-ZOL in purified buffer; > 80% degradation of both in real wheat flour (Table 1, p. 2) |
| Validation details | experimentally validated: the mined enzyme was characterised in buffer and in a cereal matrix (Table 1, p. 2) |
| Code or weights | not stated in this source |
| Source wording | "Deep multi-task graph neural network (CACLENS) combined with metagenomic mining" (Table 1, p. 2) |
| Classification rationale | `Deep Learning`: a graph neural network for prediction and ranking; the review reports no generative step (ingest inference) |

## Key Details

### In [[wu-2026-food-enzymes]] (Table 1, p. 2)

- It is the review's only named model for enzyme mining, as opposed to enzyme modification, and the only
  graph neural network mentioned anywhere (ingest observation).
- Like [[pro-prime]], it appears only in Table 1 and is never discussed in the body text
  (ingest observation).
- The multi-task framing is not explained: the review does not say which tasks are learned jointly
  (ingest observation).

## Relationships

- **produces** [[zearalenone-degrading-enzyme]] (ZD7)
- **used-in-process** metagenomic mining for food-safety enzymes
- **contrasts-with** [[esm-ezy]] (graph neural network versus language model, for the same discovery goal)

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): Table 1, p. 2
