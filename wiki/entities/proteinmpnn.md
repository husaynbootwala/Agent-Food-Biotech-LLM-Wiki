---
title: "ProteinMPNN"
type: entity
category: computational-model
aliases: []
sources: [wu-2026-food-enzymes, kim-2026-genai-synbio, guo-2026-milk-proteins]
model_class: [Deep Learning]
validation: experimentally validated
code_or_weights_available: Not stated
created: 2026-10-16
updated: 2026-10-23
---

# ProteinMPNN

**Definition:** A deep-learning [[inverse-folding]] model that predicts amino acid sequences compatible with a
given backbone; the review reports that its sequences express better than natural ones, which it ties
directly to industrial enzyme production ([[wu-2026-food-enzymes]] §3.3.3, pp. 10–11).

## Profile

| Field | Value |
|---|---|
| Architecture | not stated in any of the three sources. [[wu-2026-food-enzymes]] describes it as a deep-learning inverse folding model that treats sequence design as pattern recognition (§3.3.3, p. 11); [[kim-2026-genai-synbio]] calls it a "structure-to-sequence inverse folding framework" (p. 2); [[guo-2026-milk-proteins]] calls it "an inverse-folding neural network for protein sequence design" (Table 2, pp. 17–18) |
| Task | map a tertiary structure to compatible sequences, and supply the sequence step inside de novo and hallucination pipelines ([[wu-2026-food-enzymes]] §3.3.3, p. 11; §3.3.4, p. 11; §4, p. 12); support structure-centric de novo design frameworks ([[kim-2026-genai-synbio]] p. 2); recover "expression, stability, and function in poorly folding proteins", used for variant selection rather than wholesale redesign ([[guo-2026-milk-proteins]] §6.4, p. 19) |
| Inputs | protein backbone or tertiary structure, optionally with host-specific constraints such as codon usage ([[wu-2026-food-enzymes]] §3.3.3, p. 11; §4.1, p. 12). Not stated in [[kim-2026-genai-synbio]] (p. 2) or [[guo-2026-milk-proteins]] (§6.4, p. 19) |
| Outputs | amino acid sequences with high folding probability for that backbone ([[wu-2026-food-enzymes]] §4, p. 12); "protein sequences with improved expression, stability, and functional performance" ([[guo-2026-milk-proteins]] Table 2, pp. 17–18). Not stated in [[kim-2026-genai-synbio]] (p. 2) |
| Training data | not stated in any of the three sources; [[wu-2026-food-enzymes]] says only that such models work by "learning the statistical rules governing amino acid preferences within specific local geometric environments" (§3.3.3, p. 11) |
| Performance | not quantified in any of the three sources. [[wu-2026-food-enzymes]]: sequences "typically exhibit higher solubility and expression yields in heterologous systems compared with natural sequences" (§3.3.3, p. 11). [[guo-2026-milk-proteins]]: it "can recover expression, stability, and function in poorly folding proteins", with the gains "scored on activity or solubility rather than on milk-specific function" (§6.4, p. 19). [[kim-2026-genai-synbio]] gives no result (p. 2) |
| Validation details | experimental in the work cited by [[wu-2026-food-enzymes]] (solubility and expression yields in heterologous systems, §3.3.3, p. 11) and by [[guo-2026-milk-proteins]] (expression, stability and function recovered in poorly folding proteins, §6.4, p. 19; Table 2, pp. 17–18) — both citing Sumida et al. 2024 — but no numbers are reproduced in either. [[kim-2026-genai-synbio]] reports no validation (p. 2) |
| Code or weights | not stated in any of the three sources |
| Source wording | "deep learning–based inverse folding models, such as ProteinMPNN … and ESM-IF, treat this task as a pattern recognition problem"; "Sequences designed by ProteinMPNN typically exhibit higher solubility and expression yields" ([[wu-2026-food-enzymes]] §3.3.3, p. 11). "structure-to-sequence inverse folding frameworks such as ProteinMPNN and LigandMPNN" ([[kim-2026-genai-synbio]] p. 2). "Inverse-folding networks such as ProteinMPNN can recover expression, stability, and function in poorly folding proteins" ([[guo-2026-milk-proteins]] §6.4, p. 19) |
| Classification rationale | `Deep Learning`: a learned predictor of residue identities, not a sampler over structures. [[wu-2026-food-enzymes]] contrasts it with physics-based [[rosetta]] on the same task (§3.3.3, pp. 10–11), [[kim-2026-genai-synbio]] lists it among the DL frameworks supporting generative design rather than among its generative families (p. 2), and [[guo-2026-milk-proteins]] calls it a "neural network" (Table 2, pp. 17–18) (unambiguous). `validation: experimentally validated` because two sources report experimental expression and stability gains and neither reports a purely computational claim for the model itself (ingest inference). `code_or_weights_available: Not stated` because no source mentions code, weights or a server (synthesis of the citations above) |
| Sources reviewed | [[wu-2026-food-enzymes]], [[kim-2026-genai-synbio]], [[guo-2026-milk-proteins]] |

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

## Relationships

- **is-a** [[inverse-folding]] model
- **contrasts-with** [[rosetta]] (learned versus physics-based sequence design)
- **used-by** [[protein-hallucination]], [[de-novo-protein-design]]
- **improves** expression and solubility in [[escherichia-coli]], [[bacillus-subtilis]],
  [[komagataella-phaffii]]
- **validated-by** [[residpo]] (structural confidence as a regularisation signal)

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §3.3.3, pp. 10–11; §3.3.4, p. 11;
  §4, p. 12; §4.1, p. 12; Fig. 6, p. 10
- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): p. 2
- [[guo-2026-milk-proteins]] (`rational design milk proteins.pdf`): §6.4, p. 19; Table 2, pp. 17–18
