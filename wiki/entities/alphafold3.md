---
title: "AlphaFold3"
type: entity
category: computational-model
aliases: []
sources: [wu-2026-food-enzymes, kim-2026-genai-synbio]
model_class: [GenAI, Deep Learning]
validation: computational only
code_or_weights_available: Not stated
created: 2026-10-16
updated: 2026-10-23
---

# AlphaFold3

**Definition:** A structure prediction model that adopts a diffusion-based architecture and extends
prediction to complexes of proteins with non-protein components
([[wu-2026-food-enzymes]] §3.3.1, p. 9).

## Profile

| Field | Value |
|---|---|
| Architecture | diffusion-based ([[wu-2026-food-enzymes]] §3.3.1, p. 9). [[kim-2026-genai-synbio]] states no architecture: it cites the AlphaFold3 paper only inside a group reference for "structure prediction algorithms" and never names the version (p. 2) |
| Task | model interactions between enzymes and non-protein components — ligands, ions and chemical modifications — to give insight into catalytic mechanisms ([[wu-2026-food-enzymes]] §3.3.1, p. 9). In [[kim-2026-genai-synbio]] the only task given for the group is "reliable prediction of three-dimensional (3D) structures and broader biomolecular interactions" (p. 2) |
| Inputs | amino acid sequence, plus DNA, RNA and small molecules ([[wu-2026-food-enzymes]] Fig. 6a, p. 10). Not stated in [[kim-2026-genai-synbio]] |
| Outputs | predicted complex structure ([[wu-2026-food-enzymes]] Fig. 6a, p. 10). Not stated in [[kim-2026-genai-synbio]] |
| Training data | not stated in either source |
| Performance | not quantified; described as showing "great potential" ([[wu-2026-food-enzymes]] §3.3.1, p. 9) and, for the group, as "reliable" ([[kim-2026-genai-synbio]] p. 2) |
| Validation details | no experimental validation is reported for this model in either source: [[wu-2026-food-enzymes]] states its promise prospectively and reports no food enzyme case using it (§3.3.1, p. 9), and [[kim-2026-genai-synbio]] reports none (p. 2) |
| Code or weights | not stated in either source |
| Source wording | "the recently released AlphaFold3 substantially extends these capabilities by adopting a diffusion-based architecture, showing great potential to accurately model interactions between enzymes and non-protein components" ([[wu-2026-food-enzymes]] §3.3.1, p. 9). "Landmark developments in structure prediction algorithms, such as AlphaFold, trRosetta, and RoseTTAFold, now enable reliable prediction of three-dimensional (3D) structures and broader biomolecular interactions" ([[kim-2026-genai-synbio]] p. 2; AlphaFold3 is one of the three references behind "AlphaFold") |
| Classification rationale | `GenAI` because [[wu-2026-food-enzymes]] states the architecture is diffusion-based (§3.3.1, p. 9), and `Deep Learning` because in both sources its task is prediction rather than open-ended generation; [[wu-2026-food-enzymes]] lists it among structure prediction models while noting its generative architecture, and [[kim-2026-genai-synbio]] groups it with structure prediction algorithms that enable generative design (p. 2) (ingest inference). `validation: computational only` because neither source reports an experiment using AlphaFold3 (synthesis of the citations above) |
| Sources reviewed | [[wu-2026-food-enzymes]], [[kim-2026-genai-synbio]] |

## Key Details

### In [[wu-2026-food-enzymes]] (§3.3.1, p. 9; Fig. 6a, p. 10)

- The review treats it as the bridge between prediction and generation: a prediction model built on a
  generative architecture (§3.3.1, p. 9; ingest observation).
- The food-relevant argument is about cofactors and ligands: catalytic mechanisms of complex food enzymes
  depend on non-protein partners that earlier models could not place (§3.3.1, p. 9).
- Fig. 6a draws it as a separate box from AlphaFold2/RoseTTAFold/ESMFold/OmegaFold, taking the extra input
  types (Fig. 6a, p. 10).
- No food enzyme case using AlphaFold3 is reported (ingest observation).


### In [[kim-2026-genai-synbio]] (p. 2)

- Cited only as part of the group reference for structure prediction: "Landmark developments in structure
  prediction algorithms, such as AlphaFold, trRosetta, and RoseTTAFold, now enable reliable prediction of
  three-dimensional (3D) structures and broader biomolecular interactions" (p. 2). The references behind
  "AlphaFold" (51–53) include the AlphaFold3 paper, but the article never names the version or discusses
  what AlphaFold3 adds `(ingest observation)`.
- The phrase "and broader biomolecular interactions" is the only hint of the multi-entity prediction that
  distinguishes AlphaFold3 from [[alphafold2]]; the article does not attribute it to a version.

## Relationships

- **successor-of** [[alphafold2]]
- **uses** diffusion modelling — see [[de-novo-protein-design]]
- **contrasts-with** [[rosettafold]]

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §3.3.1, p. 9; Fig. 6, p. 10
- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): p. 2
