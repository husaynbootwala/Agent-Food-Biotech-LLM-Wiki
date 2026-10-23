---
title: "Protein hallucination"
type: entity
category: engineering-method
aliases: ["constrained hallucination"]
sources: [wu-2026-food-enzymes, kim-2026-genai-synbio]
created: 2026-10-16
updated: 2026-10-23
---

# Protein hallucination

**Definition:** A holistic design approach that integrates structural and sequence information, implicitly
coupling the two during generation to architect entirely novel proteins
([[wu-2026-food-enzymes]] §3.3.4, p. 11).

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
