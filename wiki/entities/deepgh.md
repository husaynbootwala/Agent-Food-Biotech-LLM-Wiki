---
title: "DeepGH"
type: entity
category: computational-model
aliases: []
sources: [wu-2026-food-enzymes]
model_class: [Deep Learning]
validation: Not stated
code_or_weights_available: Not stated
created: 2026-10-16
updated: 2026-10-16
---

# DeepGH

**Definition:** A convolutional neural network that classifies glycoside hydrolases and, through
interpretability analysis, identifies the sequence motifs that then guide mutant design
([[wu-2026-food-enzymes]] §2.3.2, p. 6; Table 2, p. 5).

## Profile

| Field | Value |
|---|---|
| Architecture | convolutional neural network (Table 2, p. 5) |
| Task | classify [[glycoside-hydrolase]] enzymes; with Grad-CAM, identify key sequence motifs critical for catalytic efficiency (§2.3.2, p. 6) |
| Inputs | raw protein sequences (§2.3.2, p. 6) |
| Outputs | class labels, plus motif attributions used to guide rational design (§2.3.2, p. 6) |
| Training data | not stated |
| Performance | not quantified; the review reports the downstream outcome as mutants with "significantly enhanced kcat/Km" (§2.3.2, p. 6) |
| Validation details | not stated; neither classification metrics nor experimental confirmation are given (ingest observation) |
| Code or weights | not stated in this source |
| Source wording | "This is exemplified by DeepGH, a CNN designed to classify glycoside hydrolases … By combining this classification capability with interpretability tools such as Grad-CAM, DeepGH identifies key sequence motifs critical for catalytic efficiency" (§2.3.2, p. 6) |
| Classification rationale | `Deep Learning`: a CNN classifier; the review uses it as the representative of the CNN stage between classical ML and transformers (§2.3.2, p. 6) |

## Key Details

### In [[wu-2026-food-enzymes]] (§2.3.2, p. 6; Table 2, p. 5)

- It is the review's example of interpretability turning a classifier into a design tool
  (§2.3.2, p. 6).
- The review immediately states the architectural limit it illustrates: CNNs capture local motifs but not
  global, long-range dependencies, which motivates the move to
  [[protein-language-model|protein language models]] (§2.3.2, p. 6).
- Table 2 describes its application as designing high-efficiency enzyme mutants with improved catalytic
  performance, which goes beyond the classification task named in the Algorithm column
  (Table 2, p. 5; ingest observation).

## Relationships

- **used-by** [[glycoside-hydrolase]] (classification and motif attribution)
- **contrasts-with** [[protein-language-model]] (local motifs versus global context)
- **improves** [[catalytic-efficiency]] indirectly, by guiding mutant design

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §2.3.2, p. 6; Table 2, p. 5
