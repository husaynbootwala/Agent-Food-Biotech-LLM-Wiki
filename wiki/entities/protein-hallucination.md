---
title: "Protein hallucination"
type: entity
category: engineering-method
aliases: ["constrained hallucination"]
sources: [wu-2026-food-enzymes, kim-2026-genai-synbio, shi-2026-ai-enzyme-engineering]
created: 2026-10-16
updated: 2026-10-26
---

# Protein hallucination

**Definition:** A holistic design approach that integrates structural and sequence information, implicitly
coupling the two during generation to architect entirely novel proteins
([[wu-2026-food-enzymes]] §3.3.4, p. 11). [[shi-2026-ai-enzyme-engineering]] uses the word in the
opposite sense as well — for the failure mode in which "AI models produce structurally plausible
scaffolds that ultimately fail to fold or function in vitro" (§6.1, p. 12).

## Key Details

### In [[wu-2026-food-enzymes]] (§3.3.4, p. 11; §4, p. 12)

- Reported case: a simplified scaffold of an endo-α-N-acetylgalactosaminidase, designed with "trRosetta
  hallucination for backbone generation and ProteinMPNN for sequence design" (§3.3.4, p. 11). trRosetta
  is a separate deep-learning structure prediction server, not the physics-based [[rosetta]] suite:
  [[kim-2026-genai-synbio]] lists it alongside AlphaFold and RoseTTAFold with its own reference (p. 2,
  ref. 54) `(ingest observation)`. See [[proteinmpnn]] for the sequence step.
- "Constrained hallucination" is the variant used to generate novel scaffolds that strictly maintain desired
  functional geometries; Baker and colleagues used it to design the binding interface of programmed cell
  death protein 1 and enhance its affinity (§4, p. 12).
- The review suggests transferring that strategy to food enzymes, for example by optimising the binding
  sites of [[cellulase]] enzymes for cellulose to improve biomass degradation efficiency — a proposal, not
  a reported result (§4, p. 12; ingest observation).
- Its stated weakness is shared with other purely data-driven approaches: no explicit thermodynamic
  constraints, which matters for food enzymes in extreme processing environments. The remedy proposed is
  physics-informed frameworks such as [[emocpd]] and [[thermorl]] (§3.3.4, p. 11).


### In [[kim-2026-genai-synbio]] (pp. 2–3)

- A second source, which defines hallucination by contrast with its sibling technique: "Key developments
  include the generation of new protein backbones from minimal functional or geometric constraints
  (hallucination) and reconstruction of masked backbone regions around predefined motifs to create
  functional scaffolds (inpainting)" (p. 2). See [[protein-inpainting]].
- The validated human-cell binder result in the same paragraph is **not** attributed to hallucination:
  "Protein surface fingerprint-based frameworks complement backbone-centered strategies … These
  approaches have enabled the design of protein binders targeting complex molecules such as immune
  checkpoint receptors, with validated binding demonstrated in human cells" (pp. 2–3). "These
  approaches" and the trailing reference (60) are the surface fingerprint frameworks (refs 58–60), not
  hallucination or inpainting `(ingest observation)`.
- It is still in use inside current pipelines rather than superseded: "An automated one-shot protein
  binder design framework … integrat[es] two DL-based frameworks for hallucination-based backbone
  generation and optimization for enhanced stability and solubility", yielding binders "validated in
  vitro and in vivo" (p. 3). This is the result the article does attribute to hallucination.
  See [[protein-binder]].
- The article gives no success rate or structural metric for hallucination `(ingest observation)`.

### In [[shi-2026-ai-enzyme-engineering]] (§3.2.2, p. 6; §3.3, pp. 6–7; §6.1, p. 12)

- **Hallucination as a design method.** "this progress culminated in the design of artificial luciferases
  through family wide hallucination. By generating thousands of structures with diverse pocket shapes,
  researchers were able to find an idealized scaffold that perfectly matched a synthetic luciferin
  substrate" (§3.2.2, p. 6). The review contrasts it with [[rfdiffusion]], which "Unlike previous
  hallucination-based methods … can generate highly diverse and experimentally foldable scaffolds in a
  single forward pass" (§3.2.1, p. 6).
- **Hallucination as the central failure mode.** "A critical bottleneck in generative protein design is
  the “hallucination” effect, where AI models produce structurally plausible scaffolds that ultimately
  fail to fold or function in vitro. This discrepancy arises from an emphasis on geometric motifs rather
  than the underlying thermodynamic principles of protein folding" (§6.1, p. 12).
- **The proposed defence is filtering, not better generation:** "modern pipelines are increasingly
  incorporating “discriminative gatekeepers”, such as pLDDT confidence metrics and ProteinMPNN scoring,
  to ensure sequence-structure compatibility", with physics-based post-processing — molecular dynamics or
  Rosetta energy functions — "as a high-fidelity filter, effectively pruning nonviable designs before
  costly experimental validation" (§6.1, p. 12). See [[proteinmpnn]], [[molecular-dynamics]],
  [[rosetta]].
- The review uses one word for two opposite things — a deliberate generation technique and an unwanted
  failure — without distinguishing them (ingest observation).

## Relationships

- **uses** [[proteinmpnn]] for the sequence step, and trRosetta (plain text: a separate structure
  prediction server, not [[rosetta]]) for backbone generation in the one reported case
- **part-of** [[de-novo-protein-design]]
- **improves** scaffold novelty; limited by missing thermodynamic constraints — see [[emocpd]],
  [[thermorl]]

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §3.3.4, p. 11; §4, p. 12;
  Fig. 6, p. 10
- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): pp. 2–3
- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §3.2.1–§3.2.2, p. 6;
  §3.3, pp. 6–7; §6.1, p. 12
