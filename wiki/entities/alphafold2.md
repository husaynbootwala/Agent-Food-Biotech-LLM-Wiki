---
title: "AlphaFold2"
type: entity
category: computational-model
aliases: ["AlphaFold"]
sources: [wu-2026-food-enzymes, xiao-2025-ml-omics, kim-2026-genai-synbio]
model_class: [Deep Learning]
validation: both
code_or_weights_available: Not stated
created: 2026-10-16
updated: 2026-10-23
---

# AlphaFold2

**Definition:** A structure prediction model that infers protein tertiary structure from primary sequence with
near-experimental accuracy; the review calls such models the cornerstone of food enzyme design and
optimisation ([[wu-2026-food-enzymes]] §3.3.1, p. 9).

## Profile

| Field | Value |
|---|---|
| Architecture | not stated in any of the three sources. [[wu-2026-food-enzymes]] names it as a structure prediction model without describing its architecture (§3.3.1, p. 9); [[xiao-2025-ml-omics]] calls it a "DL-assisted molecular docking" tool (§2.2, p. 4); [[kim-2026-genai-synbio]] calls it a "structure prediction algorithm" (p. 2) |
| Task | predict 3D structure from sequence, as the starting point for design and for MD ([[wu-2026-food-enzymes]] §3.3.1, p. 9); predict "nutrient-receptor binding affinities" in support of food-formulation design ([[xiao-2025-ml-omics]] §2.2, p. 4); enable "reliable prediction of three-dimensional (3D) structures and broader biomolecular interactions" as an enabler of generative design ([[kim-2026-genai-synbio]] p. 2) |
| Inputs | amino acid sequence ([[wu-2026-food-enzymes]] Fig. 6a, p. 10). [[xiao-2025-ml-omics]] and [[kim-2026-genai-synbio]] state no inputs |
| Outputs | predicted protein structure ([[wu-2026-food-enzymes]] Fig. 6a, p. 10); predicted nutrient-receptor binding affinities ([[xiao-2025-ml-omics]] §2.2, p. 4); 3D structures and biomolecular interactions ([[kim-2026-genai-synbio]] p. 2) |
| Training data | not stated in any of the three sources |
| Performance | "near-experimental accuracy", unquantified ([[wu-2026-food-enzymes]] §3.3.1, p. 9); "reliable prediction", unquantified ([[kim-2026-genai-synbio]] p. 2); no accuracy or affinity value in [[xiao-2025-ml-omics]] (§2.2, p. 4) |
| Validation details | [[wu-2026-food-enzymes]] cites cases with experimental results built on its predictions: protease M84, 85 → 92 °C (Table 1, p. 2); pectin lyase S514D/S538E (Table 1, p. 2); α-galactosidase mutants E429I, N380L, T64P (§3.3.1, p. 9). [[xiao-2025-ml-omics]] names nanoscale encapsulation of hydrophobic vitamins as the exemplifying application but reports no validation data (§2.2, p. 4). [[kim-2026-genai-synbio]] reports none (p. 2) |
| Code or weights | not stated in any of the three sources |
| Source wording | "Representative models include AlphaFold2, RoseTTAFold, ESMFold, and OmegaFold"; "AlphaFold2 has been extensively used to predict the structures of various food enzymes" ([[wu-2026-food-enzymes]] §3.3.1, p. 9). "DL-assisted molecular docking tools like AlphaFold2 offer predictions of nutrient-receptor binding affinities" ([[xiao-2025-ml-omics]] §2.2, p. 4). "Landmark developments in structure prediction algorithms, such as AlphaFold, trRosetta, and RoseTTAFold, now enable reliable prediction of three-dimensional (3D) structures and broader biomolecular interactions" ([[kim-2026-genai-synbio]] p. 2) |
| Classification rationale | `Deep Learning`: all three sources treat it as a trained predictive network, not a generative model; [[wu-2026-food-enzymes]] separates it from the generative class in Fig. 6b (p. 10) and [[kim-2026-genai-synbio]] treats structure prediction as an enabler of generative design rather than generation itself (p. 2). `validation: both` because [[wu-2026-food-enzymes]] cites designs built on its predictions that were tested experimentally, while the model's own accuracy is reported only computationally and the other two sources report no validation data (ingest inference). `code_or_weights_available: Not stated` because no source mentions code, weights or a server (synthesis of the citations above) |
| Sources reviewed | [[wu-2026-food-enzymes]], [[xiao-2025-ml-omics]], [[kim-2026-genai-synbio]] |

## Key Details

### In [[wu-2026-food-enzymes]] (§3.3.1, p. 9; Fig. 6a, p. 10)

- Applications named in food enzymes: 4,6-α-glucanotransferase, [[amidase]] and complex synthases
  (§3.3.1, p. 9).
- It is the structure source for two of the five Table 1 cases, [[protease]] M84 and [[pectin-lyase]]
  S514D/S538E (Table 1, p. 2).
- The review's qualification: static prediction often fails to capture cryptic binding pockets or the
  conformational flexibility needed for substrate entry, so predicted structures are best used as starting
  points for [[molecular-dynamics]] (§3.3.1, p. 9).
- [[residpo]] uses AlphaFold-derived predicted local distance difference test scores as its reward signal,
  making AlphaFold2 a source of structural confidence metrics as well as structures (§2.3.3, p. 6).

### In [[xiao-2025-ml-omics]] (§2.2, p. 4)

- One sentence: "Beyond correlation, DL-assisted molecular docking tools like AlphaFold2 offer predictions of
  nutrient-receptor binding affinities, supporting the rational design of novel food formulations. This is
  exemplified by nanoscale encapsulation strategies that enhance the bioaccessibility of hydrophobic
  vitamins." No study, receptor or affinity value is given beyond reference 48.

> [!tension] Structure predictor or docking tool?
> [[wu-2026-food-enzymes]] describes AlphaFold2 as a model that infers tertiary structure from sequence
> (§3.3.1, p. 9) and assigns docking and binding affinity to other tools — molecular docking (§3, p. 6) and
> QM/MM (§3.2.1, p. 9). [[xiao-2025-ml-omics]] calls it a "DL-assisted molecular docking" tool that predicts
> "nutrient-receptor binding affinities" (§2.2, p. 4). See [[contradictions#alphafold2-docking-and-affinity-claim]].


### In [[kim-2026-genai-synbio]] (p. 2)

- A third source, and the first that treats structure prediction purely as an *enabler* of generative
  design rather than as a design tool itself: "Landmark developments in structure prediction algorithms,
  such as AlphaFold, trRosetta, and RoseTTAFold, now enable reliable prediction of three-dimensional (3D)
  structures and broader biomolecular interactions, catalyzing rapid progress in the field" (p. 2).
- The sentence cites three references together (51–53), which are the AlphaFold2 paper, a 2024 study of
  alternative conformations, and the AlphaFold3 paper, so the claim covers [[alphafold2]] and
  [[alphafold3]] jointly; the article never distinguishes the versions `(ingest observation)`.
- It makes no claim about [[molecular-docking|docking]] or binding-affinity prediction, so it neither supports nor resolves
  [[contradictions#alphafold2-docking-and-affinity-claim]].
- Structure prediction also appears downstream, as a filter and as a component: [[rfdiffusion]]
  "fine-tunes RoseTTAFold as a denoising network" (p. 3), and RNA design uses "DL-predicted tertiary
  structures" the same way (p. 5).

## Agreements & Contradictions

Register entries that involve this page:
- [[contradictions#alphafold2-docking-and-affinity-claim]]: tension; status open

## Relationships

- **used-by** [[protease]], [[pectin-lyase]], [[alpha-galactosidase]], [[amidase]]
- **extends** structure prediction toward design when combined with [[molecular-dynamics]]
- **predecessor-of** [[alphafold3]]
- **contrasts-with** [[rosettafold]] (its counterpart for large proteins and multi-domain complexes)

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §2.3.3, p. 6; §3.3.1, p. 9;
  Table 1, p. 2; Fig. 6, p. 10
- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §2.2, p. 4
- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): p. 2
