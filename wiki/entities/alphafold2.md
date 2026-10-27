---
title: "AlphaFold2"
type: entity
category: computational-model
aliases: ["AlphaFold"]
sources: [wu-2026-food-enzymes, xiao-2025-ml-omics, kim-2026-genai-synbio, shi-2026-ai-enzyme-engineering, ullah-2026-enzyme-engineering, ren-2026-protein-generation]
model_class: [Deep Learning]
validation: both
code_or_weights_available: Not stated
created: 2026-10-16
updated: 2026-10-26
---

# AlphaFold2

**Definition:** A structure prediction model that infers protein tertiary structure from primary sequence with
near-experimental accuracy; the review calls such models the cornerstone of food enzyme design and
optimisation ([[wu-2026-food-enzymes]] §3.3.1, p. 9).

## Profile

| Field | Value |
|---|---|
| Architecture | the first source to describe it is [[shi-2026-ai-enzyme-engineering]]: "an end-to-end attention-based architecture" integrating evolutionary information and physical constraints (§2.1, p. 3), listed in Table 4 as "transformer/evoformer" (p. 10). Not stated in the other three: [[wu-2026-food-enzymes]] names it as a structure prediction model (§3.3.1, p. 9); [[xiao-2025-ml-omics]] calls it a "DL-assisted molecular docking" tool (§2.2, p. 4); [[kim-2026-genai-synbio]] calls it a "structure prediction algorithm" (p. 2) |
| Task | predict 3D structure from sequence, as the starting point for design and for MD; [[ullah-2026-enzyme-engineering]] puts it at the other end of the de novo pipeline instead, as the validation step that scores a designed sequence "by pLDDT score and RMSD from RFdiffusion targets" (§4.2, p. 10), and [[ren-2026-protein-generation]] uses it only as the 3D level of a three-level evaluation of generated sequences (§Results, p. 5) ([[wu-2026-food-enzymes]] §3.3.1, p. 9; [[shi-2026-ai-enzyme-engineering]] §2.1, p. 3); predict "nutrient-receptor binding affinities" in support of food-formulation design ([[xiao-2025-ml-omics]] §2.2, p. 4); enable "reliable prediction of three-dimensional (3D) structures and broader biomolecular interactions" as an enabler of generative design ([[kim-2026-genai-synbio]] p. 2). [[shi-2026-ai-enzyme-engineering]] adds two downstream uses: modelling uncharacterised metagenomic enzymes, and supplying the pLDDT confidence metric used as a design filter (§2.1, p. 3; §6.1, p. 12) |
| Inputs | amino acid sequence ([[wu-2026-food-enzymes]] Fig. 6a, p. 10); evolutionary information and physical constraints ([[shi-2026-ai-enzyme-engineering]] §2.1, p. 3). [[xiao-2025-ml-omics]] and [[kim-2026-genai-synbio]] state no inputs |
| Outputs | predicted protein structure ([[wu-2026-food-enzymes]] Fig. 6a, p. 10); predicted nutrient-receptor binding affinities ([[xiao-2025-ml-omics]] §2.2, p. 4); 3D structures and biomolecular interactions ([[kim-2026-genai-synbio]] p. 2); structures plus per-residue pLDDT confidence ([[shi-2026-ai-enzyme-engineering]] Table 5, p. 11; §6.1, p. 12) |
| Training data | not stated in any of the six sources |
| Performance | "near-experimental accuracy", unquantified ([[wu-2026-food-enzymes]] §3.3.1, p. 9); "reliable prediction", unquantified ([[kim-2026-genai-synbio]] p. 2); no accuracy or affinity value in [[xiao-2025-ml-omics]] (§2.2, p. 4). [[shi-2026-ai-enzyme-engineering]] is the first of the six sources to quantify it (ingest observation): pLDDT >90, "high confidence for 60−80% of residues", and a reported experimental success rate of ∼90% for soluble proteins (Table 5, p. 11); see Quantitative Data |
| Validation details | in [[ren-2026-protein-generation]] the comparison is prediction against prediction: both the natural and the generated structures are AlphaFold2 models, so no solved structure enters it (§Lysozyme sequences, p. 5; ingest observation). [[ullah-2026-enzyme-engineering]] reports no accuracy figure of its own, tabulating the capability as "enables rapid structural screening without crystallography" (Table 2, p. 11). [[wu-2026-food-enzymes]] cites cases with experimental results built on its predictions: protease M84, 85 → 92 °C (Table 1, p. 2); pectin lyase S514D/S538E (Table 1, p. 2); α-galactosidase mutants E429I, N380L, T64P (§3.3.1, p. 9). [[xiao-2025-ml-omics]] names nanoscale encapsulation of hydrophobic vitamins as the exemplifying application but reports no validation data (§2.2, p. 4). [[kim-2026-genai-synbio]] reports none (p. 2). [[shi-2026-ai-enzyme-engineering]] reports agreement against experiment twice: "high consistency with experimental X-ray structures" for unspecific peroxygenases (§2.1, p. 3), and the ∼90% experimental success rate of Table 5 (p. 11) |
| Code or weights | not stated in any of the six sources. [[shi-2026-ai-enzyme-engineering]] states the hardware instead: a 400-residue protein "typically requires a high-end consumer GPU (e.g., NVIDIA RTX 3090/4090 with 24 GB VRAM)", with cloud platforms as the alternative (§4.6, p. 10) |
| Source wording | "Representative models include AlphaFold2, RoseTTAFold, ESMFold, and OmegaFold"; "AlphaFold2 has been extensively used to predict the structures of various food enzymes" ([[wu-2026-food-enzymes]] §3.3.1, p. 9). "DL-assisted molecular docking tools like AlphaFold2 offer predictions of nutrient-receptor binding affinities" ([[xiao-2025-ml-omics]] §2.2, p. 4). "Landmark developments in structure prediction algorithms, such as AlphaFold, trRosetta, and RoseTTAFold, now enable reliable prediction of three-dimensional (3D) structures and broader biomolecular interactions" ([[kim-2026-genai-synbio]] p. 2). "The true paradigm shift occurred with AlphaFold2, which achieved atomic-level accuracy by integrating evolutionary information and physical constraints through an end-to-end attention-based architecture" ([[shi-2026-ai-enzyme-engineering]] §2.1, p. 3) |
| Classification rationale | `Deep Learning`: all four sources treat it as a trained predictive network, not a generative model; [[wu-2026-food-enzymes]] separates it from the generative class in Fig. 6b (p. 10), [[kim-2026-genai-synbio]] treats structure prediction as an enabler of generative design rather than generation itself (p. 2), and [[shi-2026-ai-enzyme-engineering]] files it under "structure" rather than "design" in its tool taxonomy (Table 4, p. 10). `validation: both` because [[wu-2026-food-enzymes]] cites designs built on its predictions that were tested experimentally and [[shi-2026-ai-enzyme-engineering]] reports agreement with X-ray structures and an experimental success rate, while the model's own accuracy is otherwise reported computationally (ingest inference). `code_or_weights_available: Not stated` because no source mentions code, weights or a server (synthesis of the citations above) |
| Sources reviewed | [[wu-2026-food-enzymes]], [[xiao-2025-ml-omics]], [[kim-2026-genai-synbio]], [[shi-2026-ai-enzyme-engineering]], [[ullah-2026-enzyme-engineering]], [[ren-2026-protein-generation]] |

## Key Details

### In [[wu-2026-food-enzymes]] (§3.3.1, p. 9; Fig. 6a, p. 10)

- Applications named in food enzymes: 4,6-α-glucanotransferase, [[amidase]] and complex synthases
  (§3.3.1, p. 9).
- It is the structure source for two of the five Table 1 cases (count over the table; ingest
  observation), [[protease]] M84 and [[pectin-lyase]]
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

- A third source, and the first of the six that treats structure prediction purely as an *enabler* of
  generative design rather than as a design tool itself (ingest observation): "Landmark developments in structure prediction algorithms,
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

### In [[shi-2026-ai-enzyme-engineering]] (§2.1, p. 3; §4.6, p. 10; §6.1, p. 12; Table 4, p. 10; Table 5, p. 11)

- **The first of the six sources to describe the architecture and to put numbers on it**
  (ingest observation). It is "an end-to-end
  attention-based architecture" that "achieved atomic-level accuracy by integrating evolutionary
  information and physical constraints" (§2.1, p. 3), tabulated as "transformer/evoformer" (Table 4,
  p. 10), with pLDDT >90 and ∼90% experimental success for soluble proteins (Table 5, p. 11).
- **Its stated use in industrial enzymes is metagenomic:** these tools "allow for the high-fidelity
  modeling of uncharacterized enzymes found in metagenomic databases, such as unspecific peroxygenases
  (UPOs), where AlphaFold2 has demonstrated high consistency with experimental X-ray structures"
  (§2.1, p. 3).
- **AlphaFold-Multimer extends it to assemblies,** "effective in predicting cross-kingdom interactions,
  such as those at the plant−pathogen interface, identifying novel inhibitors that obstruct the active
  sites of defense-related hydrolases" (§2.1, p. 3). The variant has no page of its own in this wiki.
- **AF2BIND reuses its internals:** it "leverage[s] the internal pair representation of AlphaFold2 to
  predict ligand-binding sites even in the absence of a cocrystallized small molecule" (§2.3, p. 4).
- **pLDDT as a gatekeeper.** Against [[protein-hallucination]], "modern pipelines are increasingly
  incorporating 'discriminative gatekeepers', such as pLDDT confidence metrics and ProteinMPNN scoring,
  to ensure sequence-structure compatibility" (§6.1, p. 12) — so the model serves as a filter on other
  models' output as well as a predictor. See [[proteinmpnn]].
- **It anchors the review's central claim.** Structure prediction is the mature half of the
  [[sequence-function-gap]]: "While structural prediction has been largely mastered by models like
  AlphaFold, the prediction of enzyme kinetic parameters remains hindered by a profound 'data desert'"
  (§2.2, p. 3).
- **Hardware is stated,** unusually for this wiki's sources: 24 GB VRAM for a 400-residue protein
  (§4.6, p. 10).

### In [[ullah-2026-enzyme-engineering]] (§2.1, p. 3; §4.2, p. 10; Table 2, p. 11)

- **Cast as the answer to a classical bottleneck:** "the structural data requirements of rational design
  motivated AlphaFold-enabled structure prediction" (§2.1, p. 3). See [[rational-design]].
- **Its place in the de novo pipeline is the validation step:** after [[rfdiffusion]] generates a
  backbone and [[proteinmpnn]] designs the sequence, "AlphaFold2 (or AlphaFold3 for protein−ligand
  complex) validates the designed sequence through validation by pLDDT score and RMSD from RFdiffusion
  targets" (§4.2, p. 10).
- **Capabilities as tabulated:** "Attention-based transformer trained on MSAs; pLDDT confidence scores;
  predicts atomic-level coordinates; enables rapid structural screening without crystallography", for
  "High-accuracy 3D structure prediction of wild-type and mutant enzymes; active-site geometry analysis;
  variant stability assessment" (Table 2, p. 11).
- It is also the reference point against which [[esmfold]] is measured in the same table — "∼60× faster
  than AF2; pLDDT comparable to AF2" (Table 2, p. 11).

### In [[ren-2026-protein-generation]] (§Results, p. 5; §Lysozyme sequences, p. 5; §Malate dehydrogenase sequences, p. 6)

- **Used only as an evaluation step**, the third level of a three-level protocol: generated sequences
  are assessed "at the 1D level using MSA, at the 2D level through t-SNE distribution analysis, and at
  the 3D level via AlphaFold2" (§Results, p. 5). See [[multiple-sequence-alignment]], [[t-sne]].
- **What it was asked to show** is resemblance, not accuracy: "Detailed 3D structure predictions by
  AlphaFold2 are shown in Fig. 4, where a visual comparison reveals a high degree of similarity between
  the generated and natural protein structures" (§Lysozyme sequences, p. 5). The same comparison is made
  for [[malate-dehydrogenase]] (§Malate dehydrogenase sequences, p. 6; Fig. 6, p. 9).
- **The comparison is prediction against prediction** (ingest observation): both the natural and the
  generated structures are AlphaFold2 models, so no solved structure enters the comparison anywhere in
  the paper.
- **A naming problem worth recording** (ingest observation): the per-position confidence plotted beside
  each structure is called "IDDT (Identification of Directly Determined Contacts [31])"
  (§Lysozyme sequences, p. 5), and the cited reference is a message-passing contact-prediction paper,
  although the quantity plotted is of the per-residue model-confidence kind that AlphaFold2 reports. The
  wiki records the expansion as printed and does not substitute another
  ([[extracted/ren-2026-protein-generation/gaps.md|gaps]] item 4).

## Agreements & Contradictions

Register entries that involve this page:
- [[contradictions#alphafold2-docking-and-affinity-claim]]: tension; status open

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| pLDDT of AlphaFold2/AlphaFold3 structures | >90 | dimensionless | n/a (model benchmark) | in silico | high confidence for 60−80% of residues | [[shi-2026-ai-enzyme-engineering]] Table 5, p. 11 |
| Experimental success rate | ∼90 | % | n/a (soluble proteins) | in silico | as reported in Table 5; method not stated | [[shi-2026-ai-enzyme-engineering]] Table 5, p. 11 |
| GPU memory to run it | 24 | GB VRAM | n/a (400-residue protein) | in silico | NVIDIA RTX 3090/4090 | [[shi-2026-ai-enzyme-engineering]] §4.6, p. 10 |

The Table 5 row covers AlphaFold2 and [[alphafold3]] together, so neither number is attributable to one
version alone (ingest observation).

## Relationships

- **contrasts-with** [[esmfold]], which drops the alignment and trades accuracy for speed
  ([[ullah-2026-enzyme-engineering]] Table 2, p. 11)

- **used-by** [[protease]], [[pectin-lyase]], [[alpha-galactosidase]], [[amidase]]
- **used-by** [[grace]] and other pipelines as a confidence filter, via pLDDT
  ([[shi-2026-ai-enzyme-engineering]] §6.1, p. 12)
- **extends** structure prediction toward design when combined with [[molecular-dynamics]]
- **predecessor-of** [[alphafold3]]
- **contrasts-with** [[rosettafold]] (its counterpart for large proteins and multi-domain complexes)
- **contrasts-with** [[dlkcat]] and [[clean]] — the structural task this model has largely solved against
  the functional tasks that remain open ([[shi-2026-ai-enzyme-engineering]] §4.6, p. 10)

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §2.3.3, p. 6; §3.3.1, p. 9;
  Table 1, p. 2; Fig. 6, p. 10
- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §2.2, p. 4
- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): p. 2
- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §2.1, p. 3; §2.2, p. 3; §2.3,
  p. 4; §4.6, p. 10; §6.1, p. 12; Table 4, p. 10; Table 5, p. 11
- [[ullah-2026-enzyme-engineering]] (`10 AI driven biocatalyst design.pdf`): §2.1, p. 3; §3.4, p. 7; §4.2, p. 10; Table 2, p. 11
- [[ren-2026-protein-generation]] (`11 data scarcity in LLMs.pdf`): §Results, p. 5;
  §Lysozyme sequences, p. 5; §Malate dehydrogenase sequences, p. 6; Fig. 4, p. 7; Fig. 6, p. 9
