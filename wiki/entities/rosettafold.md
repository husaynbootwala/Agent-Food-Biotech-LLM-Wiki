---
title: "RoseTTAFold"
type: entity
category: computational-model
aliases: ["RoseTTAFold2"]
sources: [wu-2026-food-enzymes, kim-2026-genai-synbio]
model_class: [Deep Learning]
validation: computational only
code_or_weights_available: Not stated
created: 2026-10-16
updated: 2026-10-23
---

# RoseTTAFold

**Definition:** A structure prediction model that the review singles out for large proteins and multi-domain
complexes ([[wu-2026-food-enzymes]] §3.3.1, p. 9).

## Profile

| Field | Value |
|---|---|
| Architecture | not stated in either source ([[wu-2026-food-enzymes]] §3.3.1, p. 9; [[kim-2026-genai-synbio]] pp. 2–3) |
| Task | predict tertiary structure from sequence, especially for large proteins and multi-domain complexes ([[wu-2026-food-enzymes]] §3.3.1, p. 9), and validate designed sequences as a filter in de novo pipelines (§4, p. 12). In [[kim-2026-genai-synbio]] it has a second task: fine-tuned, it serves as the denoising network inside [[rfdiffusion]] (p. 3) |
| Inputs | amino acid sequence ([[wu-2026-food-enzymes]] Fig. 6a, p. 10); as [[rfdiffusion]]'s denoiser, "randomized residue frames", optionally steered toward symmetries, binding sites or functional motifs ([[kim-2026-genai-synbio]] p. 3) |
| Outputs | predicted protein structure ([[wu-2026-food-enzymes]] Fig. 6a, p. 10); iteratively reconstructed protein backbones when used as a denoiser ([[kim-2026-genai-synbio]] p. 3) |
| Training data | not stated in either source |
| Performance | not quantified in either source; "excels in modeling large proteins and multi-domain complexes" ([[wu-2026-food-enzymes]] §3.3.1, p. 9) and enables "reliable prediction" as part of the landmark group ([[kim-2026-genai-synbio]] p. 2) |
| Validation details | mixed. [[wu-2026-food-enzymes]] gives one applied case with no measured values: it provided the structural framework for a wine-making protease, identifying a sandwich fold critical for thermal stability under harsh operating conditions (§3.3.1, p. 9). [[kim-2026-genai-synbio]] reports experimental validation for the model it powers rather than for RoseTTAFold itself — [[rfdiffusion]] designs with "in vitro validated folding and binding" (p. 3) |
| Code or weights | not stated in either source |
| Source wording | "Similarly, RoseTTAFold excels in modeling large proteins and multi-domain complexes … It successfully provided a structural framework for a wine-making protease, identifying a sandwich fold critical for thermal stability" ([[wu-2026-food-enzymes]] §3.3.1, p. 9). "RFdiffusion fine-tunes RoseTTAFold as a denoising network to iteratively reconstruct protein backbones from randomized residue frames" ([[kim-2026-genai-synbio]] p. 3) |
| Classification rationale | `Deep Learning`: a trained predictive network, grouped by [[wu-2026-food-enzymes]] with AlphaFold2, ESMFold and OmegaFold (§3.3.1, p. 9) and listed by [[kim-2026-genai-synbio]] among the structure prediction algorithms that enable generative design (p. 2). Its reuse as a diffusion denoiser is [[rfdiffusion]]'s `GenAI` classification, not RoseTTAFold's own (ingest inference). `validation: computational only` because neither source reports an experiment testing RoseTTAFold's own predictions: the wine-making protease case is a structural interpretation with no measured values and the in vitro results belong to [[rfdiffusion]] (ingest inference) |
| Sources reviewed | [[wu-2026-food-enzymes]], [[kim-2026-genai-synbio]] |

## Key Details

### In [[wu-2026-food-enzymes]] (§3.3.1, p. 9)

- The wine-making protease case is the review's only structural-insight example where the finding is a fold
  rather than a mutation: the sandwich fold explains thermal stability (§3.3.1, p. 9).
- It is also named as a filter in de novo pipelines: structure prediction models validate designed sequences
  before synthesis (§4, p. 12).
- It appears in Fig. 1's outer ring as one end of the structure-side "AI-driven design" arc, with
  [[alphafold2]] at the other (Fig. 1, p. 3).


### In [[kim-2026-genai-synbio]] (pp. 2–3)

- Named with AlphaFold and trRosetta among the "Landmark developments in structure prediction algorithms"
  that "now enable reliable prediction of three-dimensional (3D) structures and broader biomolecular
  interactions, catalyzing rapid progress in the field" (p. 2).
- Its more consequential role here is as a component of a generative model: [[rfdiffusion]]
  "fine-tunes RoseTTAFold as a denoising network to iteratively reconstruct protein backbones from
  randomized residue frames, either unconditionally or steered toward desired symmetries, binding sites,
  or functional motifs" (p. 3). A structure predictor is thus repurposed as the denoiser of a
  [[diffusion-model]] (synthesis of the citations above).

## Relationships

- **contrasts-with** [[alphafold2]] (large complexes versus general prediction)
- **used-by** [[protease]] (wine-making protease structural framework)
- **part-of** the de novo validation stage — see [[de-novo-protein-design]]

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §3.3.1, p. 9; §4, p. 12; Fig. 1, p. 3
- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): pp. 2–3
