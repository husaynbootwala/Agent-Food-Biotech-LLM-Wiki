---
title: "ZymCTRL"
type: entity
category: computational-model
aliases: []
sources: [steuer-2026-bitter-peptides]
model_class: [GenAI]
validation: both
code_or_weights_available: code and weights
created: 2026-10-20
updated: 2026-10-20
---

# ZymCTRL

**Definition:** A conditional protein language model "originally developed for the de novo generation of
artificial enzymes belonging to specific Enzyme Commission (EC) classes within the BRENDA database",
fine-tuned in [[steuer-2026-bitter-peptides]] to generate bitter peptides (§Methods, p. 5).

## Profile

| Field | Value |
|---|---|
| Architecture | transformer-based conditional language model; the paper singles out "ZymCTRL's internal transformer architecture, specifically its attention mechanism" as what captures sequence motifs (§Results and discussion, p. 2) |
| Task | conditional de novo generation of sequences: artificial enzymes by EC class originally, short bitter peptides after fine-tuning here (§Methods, p. 5) |
| Inputs | a conditioning tag — an EC number; here the synthetic, unassigned EC 1.2.3.16 chosen arbitrarily to stand for "bitter" (§Methods, p. 5) |
| Outputs | generated amino acid sequences; 1504 were produced, filtered to 161 unique peptides (§Methods, p. 5; §Results and discussion, p. 2) |
| Training data | pre-trained on enzyme sequences from BRENDA by EC class; fine-tuned here on bitter peptides curated from BPS-1000 (accessed 21.09.2024), excluding peptides with inconsistent or mixed taste reports, giving "a final bitter peptide dataset of 478 amino acids and peptide sequences", split 50 % training / 50 % evaluation (§Methods, p. 5) |
| Performance | not reported as a model metric; the generated library's quality is judged downstream — all generated peptides fell inside the known bitter chemical space (Fig. 2A, p. 3), and of the generated peptides taken to the panel, several were confirmed bitter (Table 2, p. 4) |
| Validation details | both: computational projection and classification, then human sensory testing of generated peptides including RAPF, RQPF, KLP, GPPG and TAEQ (Table 2, p. 4) |
| Code or weights | the pre-trained model is cited at https://huggingface.co/AI4PD/ZymCTRL, together with the fine-tuning protocol "Example 2: Fine-tuning on a set of user-defined sequences"; this work's own models and workflows are at https://github.com/DiPizio-Lab/bitter-peptide-design (§Methods, p. 5) |
| Source wording | "the conditional language model ZymCTRL" (§Abstract, p. 1); "ZymCTRL enables the generation of peptides that follow a learned probability distribution that reflects the desired properties present in a given dataset" (§Results and discussion, p. 2) |
| Classification rationale | `GenAI`: a language model that generates novel sequences conditioned on a label, used here as the generative half of the pipeline (unambiguous) |

## Key Details

### In [[steuer-2026-bitter-peptides]]

- Why this model and not a taste-specific one: the bitter dataset is small, so [[transfer-learning]] was
  used — pre-training on large protein databases, then fine-tuning on the taste-specific set
  (§Results and discussion, p. 2).
- The stated benefit of an enzyme-trained prior: "By sampling sequences from a space informed by stable,
  biologically active enzymes, it increases the likelihood that the generated short peptides are both
  stable and naturally occurring, avoiding the generation of purely random or unstable sequences"
  (§Results and discussion, p. 2).
- Fine-tuning hyperparameters, taken from the Huggingface proposal: 28 training epochs, learning rate
  0.8e−04 (§Methods, p. 5).
- The conditioning label is arbitrary: EC 1.2.3.16 was chosen only because it is unassigned in BRENDA, and
  every bitter sequence in the fine-tuning set was tagged with it (§Methods, p. 5). The paper does not
  discuss what an enzymatically meaningless tag implies for the model's learned conditioning
  (ingest observation).
- Output characteristics: peptides mostly up to nine residues with a marked enrichment of tripeptides, an
  amino acid composition close to the [[bps-1000|BPS-1000]] bitter set, and P, G and F most frequent — even though the
  training database is itself skewed toward dipeptides (§Results and discussion, p. 4; Fig. 2C–D, p. 3).
- Generated peptides confirmed bitter by the panel include RAPF, RQPF, KLP and GPPG; TAEQ, predicted
  non-bitter, was detected as bitter by 7 of 12 panelists (Table 2, p. 4).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Sequences generated | 1504 | sequences | n/a (computational) | in silico | conditioned on EC 1.2.3.16 after fine-tuning | [[steuer-2026-bitter-peptides]] §Methods, p. 5 |
| Unique peptides after filtering | 161 | peptides | n/a (computational) | in silico | novelty and duplicate filters | [[steuer-2026-bitter-peptides]] §Results and discussion, p. 2 |
| Generated peptides predicted bitter | 89 | peptides | n/a (computational) | in silico | by [[bitterpep-gcn]] | [[steuer-2026-bitter-peptides]] §Results and discussion, p. 4 |
| Generated peptides predicted non-bitter | 72 | peptides | n/a (computational) | in silico | by [[bitterpep-gcn]] | [[steuer-2026-bitter-peptides]] §Results and discussion, p. 4 |
| Fine-tuning dataset size | 478 | amino acids and peptide sequences (as printed) | n/a (computational) | in silico | curated from BPS-1000, accessed 21.09.2024; the wording is ambiguous | [[steuer-2026-bitter-peptides]] §Methods, p. 5 |
| Training epochs | 28 | epochs | n/a (computational) | in silico | hyperparameters from the Huggingface proposal | [[steuer-2026-bitter-peptides]] §Methods, p. 5 |
| Learning rate | 0.8e−04 | dimensionless | n/a (computational) | in silico | hyperparameters from the Huggingface proposal | [[steuer-2026-bitter-peptides]] §Methods, p. 5 |
| Train / evaluation split | 50 / 50 | % | n/a (computational) | in silico | random partition of the curated dataset | [[steuer-2026-bitter-peptides]] §Methods, p. 5 |

> [!uncertain] What "478 amino acids and peptide sequences" counts
> The fine-tuning set size is printed as "a final bitter peptide dataset of 478 amino acids and peptide
> sequences" ([[steuer-2026-bitter-peptides]] §Methods, p. 5). Whether 478 counts sequences, residues or a
> mixture of free amino acids and peptides is not stated anywhere in the article, and no other number
> resolves it ([[extracted/steuer-2026-bitter-peptides/gaps.md|gaps]] item 10).

## Relationships

- **is-a** [[protein-language-model]], used generatively
- **trained-on** enzyme sequences from BRENDA by EC class; fine-tuned on bitter peptides from BPS-1000
- **produces** candidate [[bitter-peptide]]s
- **uses** [[transfer-learning]]
- **used-in-process** the design pipeline together with [[bitterpep-gcn]]
- **part-of** [[de-novo-protein-design]], extended here from proteins to short peptides

## Sources

- [[steuer-2026-bitter-peptides]] (`de novo bitter peptides.pdf`): §Abstract, p. 1; §Results and
  discussion, pp. 2, 4; §Methods, p. 5; Table 2, p. 4; Fig. 2, p. 3
