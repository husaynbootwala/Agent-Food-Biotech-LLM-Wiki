---
title: "RoseTTAFold"
type: entity
category: computational-model
aliases: ["RoseTTAFold2"]
sources: [wu-2026-food-enzymes, kim-2026-genai-synbio, shi-2026-ai-enzyme-engineering, ullah-2026-enzyme-engineering]
model_class: [Deep Learning]
validation: computational only
code_or_weights_available: Not stated
created: 2026-10-16
updated: 2026-10-26
---

# RoseTTAFold

**Definition:** A structure prediction model that the review singles out for large proteins and multi-domain
complexes ([[wu-2026-food-enzymes]] §3.3.1, p. 9).

## Profile

| Field | Value |
|---|---|
| Architecture | [[ullah-2026-enzyme-engineering]] is the only source that describes it: a "[t]hree-track network processing 1D sequence, 2D distance, 3D coordinates simultaneously; backbone for RFdiffusion" (Table 2, p. 11). Not stated by [[wu-2026-food-enzymes]] (§3.3.1, p. 9) or [[kim-2026-genai-synbio]] (pp. 2–3). [[shi-2026-ai-enzyme-engineering]] describes RoseTTAFold2 as having "optimized the multitrack network architecture for simultaneous modeling of protein sequences, distances, and 3D coordinates" (§2.1, p. 3), tabulated as a "three-track architecture" (Table 4, p. 10) |
| Task | predict tertiary structure from sequence; [[ullah-2026-enzyme-engineering]] adds a use the others do not give it, stability prediction from its embeddings — "RoseTTAFold-structural embeddings work best in more complicated structural stability situations" — and pairs it with [[alphafold2]] for "rapid structural verification of AI-designed sequences" (§4.1, pp. 9–10; §4.2, p. 10). Especially for large proteins and multi-domain complexes ([[wu-2026-food-enzymes]] §3.3.1, p. 9), and validate designed sequences as a filter in de novo pipelines (§4, p. 12); "fast tertiary and complex modeling" with "superior computational efficiency for large-scale structural analysis" ([[shi-2026-ai-enzyme-engineering]] §2.1, p. 3; Table 4, p. 10). In [[kim-2026-genai-synbio]] it has a second task: fine-tuned, it serves as the denoising network inside [[rfdiffusion]] (p. 3); [[shi-2026-ai-enzyme-engineering]] reports the same reuse for inpainting (§3.2.2, p. 6) |
| Inputs | amino acid sequence ([[wu-2026-food-enzymes]] Fig. 6a, p. 10); as [[rfdiffusion]]'s denoiser, "randomized residue frames", optionally steered toward symmetries, binding sites or functional motifs ([[kim-2026-genai-synbio]] p. 3) |
| Outputs | predicted protein structure ([[wu-2026-food-enzymes]] Fig. 6a, p. 10); iteratively reconstructed protein backbones when used as a denoiser ([[kim-2026-genai-synbio]] p. 3) |
| Training data | not stated in any of the four sources |
| Performance | not quantified in any of the four sources; "excels in modeling large proteins and multi-domain complexes" ([[wu-2026-food-enzymes]] §3.3.1, p. 9), enables "reliable prediction" as part of the landmark group ([[kim-2026-genai-synbio]] p. 2), and offers "superior computational efficiency" ([[shi-2026-ai-enzyme-engineering]] §2.1, p. 3). It is absent from that review's benchmark table, which covers only AlphaFold2/3 for structure prediction (Table 5, p. 11; ingest observation) |
| Validation details | mixed. [[wu-2026-food-enzymes]] gives one applied case with no measured values: it provided the structural framework for a wine-making protease, identifying a sandwich fold critical for thermal stability under harsh operating conditions (§3.3.1, p. 9). [[kim-2026-genai-synbio]] reports experimental validation for the model it powers rather than for RoseTTAFold itself — [[rfdiffusion]] designs with "in vitro validated folding and binding" (p. 3) |
| Code or weights | not stated in any of the four sources |
| Source wording | "Similarly, RoseTTAFold excels in modeling large proteins and multi-domain complexes … It successfully provided a structural framework for a wine-making protease, identifying a sandwich fold critical for thermal stability" ([[wu-2026-food-enzymes]] §3.3.1, p. 9). "RFdiffusion fine-tunes RoseTTAFold as a denoising network to iteratively reconstruct protein backbones from randomized residue frames" ([[kim-2026-genai-synbio]] p. 3) |
| Classification rationale | `Deep Learning`: a trained predictive network, grouped by [[wu-2026-food-enzymes]] with AlphaFold2, ESMFold and OmegaFold (§3.3.1, p. 9), listed by [[kim-2026-genai-synbio]] among the structure prediction algorithms that enable generative design (p. 2), and filed under "structure" in [[shi-2026-ai-enzyme-engineering]]'s tool taxonomy (Table 4, p. 10). Its reuse as a diffusion denoiser is [[rfdiffusion]]'s `GenAI` classification, not RoseTTAFold's own (ingest inference). `validation: computational only` because no source reports an experiment testing RoseTTAFold's own predictions: the wine-making protease case is a structural interpretation with no measured values and the in vitro results belong to [[rfdiffusion]] (ingest inference) |
| Sources reviewed | [[wu-2026-food-enzymes]], [[kim-2026-genai-synbio]], [[shi-2026-ai-enzyme-engineering]], [[ullah-2026-enzyme-engineering]] |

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

### In [[shi-2026-ai-enzyme-engineering]] (§2.1, p. 3; §3.2.2, p. 6; Table 4, p. 10)

- **The first of the sources here to say what the architecture does** (ingest observation)**:** RoseTTAFold2 "optimized the multitrack network
  architecture for simultaneous modeling of protein sequences, distances, and 3D coordinates, offering
  superior computational efficiency for large-scale structural analysis" (§2.1, p. 3). Table 4 records
  it as a "three-track architecture" for "fast tertiary and complex modeling" (p. 10).
- **It is the network that inpainting fine-tunes:** "The inpainting method allows for the generation of
  missing structural segments around a fixed functional motif by fine-tuning the RoseTTAFold network.
  This was successfully used to design receptor traps and immunogens where the relative orientation of
  key residues was preserved with subangstrom precision" (§3.2.2, p. 6) — a second case, beside
  [[rfdiffusion]]'s denoiser in [[kim-2026-genai-synbio]], of a predictor repurposed for generation
  (ingest observation).
- **Version naming is loose across the wiki's sources** (ingest observation): this review writes
  "RoseTTAFold2" in the body and in Table 4 but cites a reference titled for RoseTTAFold, while
  [[wu-2026-food-enzymes]] and [[kim-2026-genai-synbio]] write "RoseTTAFold". The page covers both, as
  its alias records.

### In [[ullah-2026-enzyme-engineering]] (§4.1, pp. 9–10; §4.2, p. 10; Table 2, p. 11)

- **Described by its architecture and its downstream role:** a "Three-track network processing 1D
  sequence, 2D distance, 3D coordinates simultaneously; backbone for RFdiffusion; outperforms earlier ML
  methods" (Table 2, p. 11). See [[rfdiffusion]].
- **A use the other sources do not give it — stability prediction from its embeddings:**
  "RoseTTAFold-structural embeddings work best in more complicated structural stability situations",
  set against supervised regressors for single point mutations and [[zero-shot-prediction]] scores for
  cross-family stability (§4.1, pp. 9–10).
- Named with [[alphafold2]] as the tools that "facilitate rapid structural verification of AI-designed
  sequences, enabling screening for correct folding, the topological orientation of active sites, and
  the structure of substrate-binding pockets before laboratory synthesis" (§4.2, p. 10).

## Relationships

- **contrasts-with** [[alphafold2]] (large complexes versus general prediction)
- **used-by** [[protease]] (wine-making protease structural framework)
- **used-by** inpainting for functional-site placement ([[shi-2026-ai-enzyme-engineering]] §3.2.2, p. 6)
- **part-of** the de novo validation stage — see [[de-novo-protein-design]]

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §3.3.1, p. 9; §4, p. 12; Fig. 1, p. 3
- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): pp. 2–3
- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §2.1, p. 3; §3.2.2, p. 6;
  Table 4, p. 10
- [[ullah-2026-enzyme-engineering]] (`10 AI driven biocatalyst design.pdf`): §4.1, pp. 9–10; §4.2, p. 10; Table 2, p. 11
