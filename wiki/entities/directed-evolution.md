---
title: "Directed evolution"
type: entity
category: engineering-method
aliases: ["DE"]
sources: [wu-2026-food-enzymes, kim-2026-genai-synbio, lu-2026-microbial-proteins]
created: 2026-10-16
updated: 2026-10-23
---

# Directed evolution

**Definition:** Engineering enzymes by iterative mutagenesis and high-throughput screening, without needing
structural knowledge; the review treats it as the historical starting point that rational and AI-driven
design were developed to overcome ([[wu-2026-food-enzymes]] §1, pp. 1–2).

## Key Details

### In [[wu-2026-food-enzymes]] (§1, pp. 1–2)

- Stated strengths and limits: it does not require structural knowledge, but is labour-intensive and
  "often constrained by the local fitness landscape, making it difficult to reach global optima in the
  vastness of sequence space" (§1, p. 1).
- This limitation is the review's stated reason for the emergence of semi-rational and rational design
  strategies (§1, p. 1).
- The contrast is repeated when sequence-based design is introduced: compared with directed evolution, which
  relies on random mutation screening, sequence-based rational design analyses evolutionary signals to find
  variants already optimised by natural selection (§2, p. 2).
- The conclusion frames the whole field as having "shifted from the stochastic exploration of directed
  evolution toward a systematic investigation of sequence–structure–function relationships" (§6, p. 14).
- It is not dismissed: the review notes that an ancestral scaffold with stability and plasticity lays a
  foundation "for subsequent design and directed molecular evolution", so the two are presented as
  complementary (§2.2, p. 4).
- [[de-novo-protein-design]] is contrasted with it as well: de novo design enables atomic-level planning of
  backbone and sequence, which directed evolution cannot do (§4, p. 11).


### In [[kim-2026-genai-synbio]] (pp. 4, 7)

- A third source, which reports the method being moved in silico rather than performed in the laboratory:
  "Integration of PLM-based generative models into in silico directed evolution platforms such as
  [[evolvepro]] is further accelerating context-specific protein engineering through model-guided
  exploration and iterative optimization" (p. 4).
- The stated gain is in rounds, not in hit rate: [[active-learning]] "identifies experiments expected to
  yield maximal information gain and enables the generation of highly active mutants with minimal
  evolutionary cycles" (p. 4). No cycle count or activity value is given `(ingest observation)`.
- The same idea is applied to DNA, with the evolutionary regime itself simulated: predictive DL-guided
  in silico evolution of yeast promoters was extended "by simulating evolutionary regimes such as random
  genetic drift, directional adaptation, and stabilizing selection, providing a design framework for
  promoters with targeted expression levels and evolutionary properties" (p. 7).

### In [[lu-2026-microbial-proteins]] (§2.5.3, p. 12)

- The review mentions directed evolution once, and as a downstream beneficiary rather than a method
  it reports: the *Candida antarctica* lipase B expression system in [[escherichia-coli]] Origami B,
  "validated in both shake flask and microtiter plate scales, establishes a robust platform for
  high-throughput screening applications, including directed evolution experiments" (§2.5.3, p. 12).
- No campaign, library, round count or variant is described anywhere in this source, which engineers
  hosts and processes rather than protein sequences (ingest observation). See [[lipase]].

## Relationships

- **contrasts-with** [[rational-design]], [[consensus-sequence-design]], [[de-novo-protein-design]]
- **predecessor-of** [[rational-design]] in the review's historical account
- **part-of** combined workflows after [[ancestral-sequence-reconstruction]]

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §1, pp. 1–2; §2, p. 2; §2.2, p. 4;
  §4, p. 11; §6, p. 14
- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): pp. 4, 7
- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §2.5.3, p. 12
