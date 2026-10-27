---
title: "ProteinMPNN"
type: entity
category: computational-model
aliases: []
sources: [wu-2026-food-enzymes, kim-2026-genai-synbio, guo-2026-milk-proteins, shi-2026-ai-enzyme-engineering, ullah-2026-enzyme-engineering]
model_class: [Deep Learning]
validation: experimentally validated
code_or_weights_available: Not stated
created: 2026-10-16
updated: 2026-10-26
---

# ProteinMPNN

**Definition:** A deep-learning [[inverse-folding]] model that predicts amino acid sequences compatible with a
given backbone; the review reports that its sequences express better than natural ones, which it ties
directly to industrial enzyme production ([[wu-2026-food-enzymes]] §3.3.3, pp. 10–11).

## Profile

| Field | Value |
|---|---|
| Architecture | the first source to name it is [[shi-2026-ai-enzyme-engineering]]: it works "By treating protein residues as nodes in a graph and using message-passing neural networks" (§3.2.1, p. 6), tabulated as a "message passing GNN" (Table 4, p. 10). Not stated by the others: [[wu-2026-food-enzymes]] describes it as a deep-learning inverse folding model that treats sequence design as pattern recognition (§3.3.3, p. 11); [[kim-2026-genai-synbio]] calls it a "structure-to-sequence inverse folding framework" (p. 2); [[guo-2026-milk-proteins]] calls it "an inverse-folding neural network for protein sequence design" (Table 2, pp. 17–18) |
| Task | map a tertiary structure to compatible sequences, and supply the sequence step inside de novo and hallucination pipelines; [[ullah-2026-enzyme-engineering]] places the task mid-way in its maturity ranking — "structurally viable designs" are granted, but "experimental functional verification still needs to occur, and a known or computed target backbone structure is essential" (§4, pp. 8–9) ([[wu-2026-food-enzymes]] §3.3.3, p. 11; §3.3.4, p. 11; §4, p. 12); support structure-centric de novo design frameworks ([[kim-2026-genai-synbio]] p. 2); recover "expression, stability, and function in poorly folding proteins", used for variant selection rather than wholesale redesign ([[guo-2026-milk-proteins]] §6.4, p. 19) |
| Inputs | protein backbone or tertiary structure, optionally with host-specific constraints such as codon usage ([[wu-2026-food-enzymes]] §3.3.3, p. 11; §4.1, p. 12). Not stated in [[kim-2026-genai-synbio]] (p. 2) or [[guo-2026-milk-proteins]] (§6.4, p. 19) |
| Outputs | amino acid sequences with high folding probability for that backbone ([[wu-2026-food-enzymes]] §4, p. 12); "protein sequences with improved expression, stability, and functional performance" ([[guo-2026-milk-proteins]] Table 2, pp. 17–18). Not stated in [[kim-2026-genai-synbio]] (p. 2) |
| Training data | not stated in any of the five sources; [[wu-2026-food-enzymes]] says only that such models work by "learning the statistical rules governing amino acid preferences within specific local geometric environments" (§3.3.3, p. 11) |
| Performance | [[wu-2026-food-enzymes]]: sequences "typically exhibit higher solubility and expression yields in heterologous systems compared with natural sequences" (§3.3.3, p. 11). [[guo-2026-milk-proteins]]: it "can recover expression, stability, and function in poorly folding proteins", with the gains "scored on activity or solubility rather than on milk-specific function" (§6.4, p. 19). [[kim-2026-genai-synbio]] gives no result (p. 2). [[shi-2026-ai-enzyme-engineering]] supplies the first number any source here puts on it (ingest observation): "sequence recovery: 52.4% on native backbones (significantly higher than Rosetta's 32.9%)" (Table 5, p. 11); see Quantitative Data |
| Validation details | experimental in the work cited by [[wu-2026-food-enzymes]] (solubility and expression yields in heterologous systems, §3.3.3, p. 11) and by [[guo-2026-milk-proteins]] (expression, stability and function recovered in poorly folding proteins, §6.4, p. 19; Table 2, pp. 17–18) — both citing Sumida et al. 2024 — but no numbers are reproduced in either. [[kim-2026-genai-synbio]] reports no validation (p. 2). [[shi-2026-ai-enzyme-engineering]] adds structural validation of its designs, "successfully verified via X-ray crystallography and cryo-EM for monomers, nanoparticles, and oligomers with high structural fidelity" (Table 5, p. 11) |
| Code or weights | not stated in any of the five sources |
| Source wording | "deep learning–based inverse folding models, such as ProteinMPNN … and ESM-IF, treat this task as a pattern recognition problem"; "Sequences designed by ProteinMPNN typically exhibit higher solubility and expression yields" ([[wu-2026-food-enzymes]] §3.3.3, p. 11). "structure-to-sequence inverse folding frameworks such as ProteinMPNN and LigandMPNN" ([[kim-2026-genai-synbio]] p. 2). "Inverse-folding networks such as ProteinMPNN can recover expression, stability, and function in poorly folding proteins" ([[guo-2026-milk-proteins]] §6.4, p. 19) |
| Classification rationale | `Deep Learning`: a learned predictor of residue identities, not a sampler over structures. [[wu-2026-food-enzymes]] contrasts it with physics-based [[rosetta]] on the same task (§3.3.3, pp. 10–11), [[kim-2026-genai-synbio]] lists it among the DL frameworks supporting generative design rather than among its generative families (p. 2), and [[guo-2026-milk-proteins]] calls it a "neural network" (Table 2, pp. 17–18) (unambiguous). `validation: experimentally validated` because two sources report experimental expression and stability gains and neither reports a purely computational claim for the model itself (ingest inference). `code_or_weights_available: Not stated` because no source mentions code, weights or a server (synthesis of the citations above) |
| Sources reviewed | [[wu-2026-food-enzymes]], [[kim-2026-genai-synbio]], [[guo-2026-milk-proteins]], [[shi-2026-ai-enzyme-engineering]], [[ullah-2026-enzyme-engineering]] |

## Key Details

### In [[wu-2026-food-enzymes]] (§3.3.3, pp. 10–11; §4, p. 12; §4.1, p. 12)

- The stated mechanism for better expression: the model prefers consensus robust residues, which optimises
  the folding funnel and reduces inclusion body formation, a common problem in industrial enzyme production
  (§3.3.3, p. 11).
- The review contrasts it with [[rosetta]], which finds lowest-energy sequences but needs extensive
  computation and can become trapped in local energy minima (§3.3.3, pp. 10–11; Fig. 6c, p. 10).
- Remaining failure mode: inverse folding models can produce sequences that look backbone-compatible in
  silico but fail to fold in vitro, which is why [[residpo]]-style preference optimisation is applied as a
  regularisation step (§3.3.3, p. 11).
- For industrial translation, it can be conditioned on the host's translational machinery and codon usage
  bias, for hosts such as [[escherichia-coli]], [[bacillus-subtilis]] or [[komagataella-phaffii]]
  (§4.1, p. 12).
- It is also the sequence-design stage in a hallucination pipeline that produced a simplified
  endo-α-N-acetylgalactosaminidase scaffold (§3.3.4, p. 11).


### In [[kim-2026-genai-synbio]] (p. 2)

- A second source, which places the model in the same role but in a synthetic-biology rather than a
  food-enzyme pipeline: early structure-centric design frameworks "were supported by DL-based
  sequence-to-structure prediction models and structure-to-sequence inverse folding frameworks such as
  ProteinMPNN and LigandMPNN" (p. 2). LigandMPNN is named only here and has no page.
- The two sources agree on the function ([[inverse-folding]] for de novo design) and differ in
  consequence: [[wu-2026-food-enzymes]] stresses expression and solubility gains for industrial enzyme
  production, while this source stresses enabling "structurally complex and functionally robust proteins"
  for use in biological circuits (p. 2) (synthesis of the citations above).
- No number, benchmark or validation result for the model is given in this source.

### In [[guo-2026-milk-proteins]] (§6.4, p. 19; Table 2, pp. 17–18)

- A third source, which puts the model among the AI tools answering a named bottleneck in recombinant
  milk protein production — "Designed or native proteins often express, fold, or solubilize poorly" —
  and reports that it "Generated protein sequences with improved expression, stability, and functional
  performance" (Table 2, pp. 17–18).
- In the text: "Inverse-folding networks such as ProteinMPNN can recover expression, stability, and
  function in poorly folding proteins" (§6.4, p. 19), which the review calls "attractive for the
  multidisulfide folding of lactoferrin".
- Two stated limits, both specific to milk proteins: "the gains were scored on activity or solubility
  rather than on milk-specific function", and "inverse-folding redesign alters the sequence, which
  conflicts with the goal of bovine-identical products; their use here lies in variant selection rather
  than wholesale redesign" (§6.4, p. 19).
- This is the same primary study [[wu-2026-food-enzymes]] cites for the expression and solubility gains
  (Sumida et al. 2024), read for a different purpose: an industrial advantage there, a constraint on
  molecular identity here (synthesis of the citations above).

> [!tension] Redesign versus molecular identity
> [[wu-2026-food-enzymes]] presents ProteinMPNN sequence redesign as an industrial advantage, because the
> designed sequences express and fold better than natural ones (§3.3.3, p. 11).
> [[guo-2026-milk-proteins]] accepts the same gains but says "inverse-folding redesign alters the sequence,
> which conflicts with the goal of bovine-identical products" (§6.4, p. 19).
> See [[contradictions#inverse-folding-redesign-versus-molecular-identity]].

## Agreements & Contradictions

Register entries that involve this page:

- [[contradictions#inverse-folding-redesign-versus-molecular-identity]]: tension; status open

### In [[shi-2026-ai-enzyme-engineering]] (§3.2.1, p. 6; §4.5, p. 9; §6.1, p. 12; Table 4, p. 10; Table 5, p. 11)

- **The architecture, named at last:** "By treating protein residues as nodes in a graph and using
  message-passing neural networks, ProteinMPNN can predict sequences that maximize the stability of a
  given backbone" (§3.2.1, p. 6). See [[graph-neural-network]].
- **The comparison with [[rosetta]] is quantified here for the first time in this wiki**
  (ingest observation)**:** sequence recovery of 52.4% on
  native backbones against Rosetta's 32.9% (Table 5, p. 11), alongside the qualitative claim that its
  sequences "exhibit far higher success rates in folding and expression compared to traditional
  physics-based models like Rosetta" (§3.2.1, p. 6).
- **It is also a rescue tool:** Table 5 calls it "effective for rescuing failed designs from other
  tools", and supports "single-chain or multichain coupling" (p. 11).
- **Its score is used as a filter, not only as a generator.** Against [[protein-hallucination]], modern
  pipelines incorporate "'discriminative gatekeepers', such as pLDDT confidence metrics and ProteinMPNN
  scoring, to ensure sequence-structure compatibility" (§6.1, p. 12) — the same dual role
  [[alphafold2]] plays through pLDDT (ingest observation).
- **It is the sequence step of [[grace]]**, which "uses RFdiffusion for backbone generation, ProteinMPNN
  for sequence design, and CLEAN for functional verification, followed by molecular dynamics (MD)
  simulations to assess stability" (§4.5, p. 9).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Sequence recovery on native backbones | 52.4 | % | n/a (model benchmark) | in silico | against Rosetta's 32.9% on the same task | [[shi-2026-ai-enzyme-engineering]] Table 5, p. 11 |

### In [[ullah-2026-enzyme-engineering]] (§4, pp. 8–9; §4.2, p. 10; Table 2, p. 11)

- **Placed in the middle of the maturity ranking:** "Inverse folding and sequence design (such as
  ProteinMPNN) has been shown to produce structurally viable designs; however, experimental functional
  verification still needs to occur, and a known or computed target backbone structure is essential"
  (§4, pp. 8–9). Structural viability is granted; function is not.
- **Step 2 of the de novo pipeline:** it performs "inverse folding that designs the amino acid sequence
  for adopting the backbone scaffold while maximizing the thermodynamic stability through the usage of
  graph neural networks on protein backbone coordinates" (§4.2, p. 10). See [[graph-neural-network]].
- **Capabilities tabulated**, including a use the other sources do not name — repair: "Inverse folding
  for de novo enzyme sequence design; rescuing failed designs; generating diverse sequences for a fixed
  backbone", by a "Graph neural network over protein backbone coordinates; message-passing framework"
  and "used with AF2 for design validation pipelines" (Table 2, p. 11).

## Relationships

- **is-a** [[inverse-folding]] model
- **contrasts-with** [[rosetta]] (learned versus physics-based sequence design; 52.4% against 32.9%
  sequence recovery in [[shi-2026-ai-enzyme-engineering]] Table 5, p. 11)
- **is-a** [[graph-neural-network]] application ([[shi-2026-ai-enzyme-engineering]] §3.2.1, p. 6)
- **part-of** [[grace]] ([[shi-2026-ai-enzyme-engineering]] §4.5, p. 9)
- **used-by** [[rfdiffusion]] pipelines, which it supplies with sequences for generated backbones
- **used-by** [[protein-hallucination]], [[de-novo-protein-design]]
- **improves** expression and solubility in [[escherichia-coli]], [[bacillus-subtilis]],
  [[komagataella-phaffii]]
- **validated-by** [[residpo]] (structural confidence as a regularisation signal)

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §3.3.3, pp. 10–11; §3.3.4, p. 11;
  §4, p. 12; §4.1, p. 12; Fig. 6, p. 10
- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): p. 2
- [[guo-2026-milk-proteins]] (`rational design milk proteins.pdf`): §6.4, p. 19; Table 2, pp. 17–18
- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §3.2.1, p. 6; §4.5, p. 9;
  §6.1, p. 12; Table 4, p. 10; Table 5, p. 11
- [[ullah-2026-enzyme-engineering]] (`10 AI driven biocatalyst design.pdf`): §4, pp. 8–9; §4.2, p. 10; Table 1, p. 4; Table 2, p. 11
