---
title: "Inverse folding"
type: entity
category: computational-model
aliases: ["inverse folding models"]
sources: [wu-2026-food-enzymes, kim-2026-genai-synbio, guo-2026-milk-proteins]
model_class: [Deep Learning]
validation: both
code_or_weights_available: Not stated
created: 2026-10-16
updated: 2026-10-26
---

# Inverse folding

**Definition:** The class of models that predict amino acid sequences compatible with a given tertiary
structure, which the review frames as the step that turns a designed backbone into something a microbial host
can actually express ([[wu-2026-food-enzymes]] §3.3.3, pp. 10–11).

## Profile

| Field | Value |
|---|---|
| Architecture | [[wu-2026-food-enzymes]] distinguishes two kinds: physics-based energy search ([[rosetta]]) and deep-learning pattern recognition ([[proteinmpnn]], ESM-IF) (§3.3.3, pp. 10–11). [[kim-2026-genai-synbio]] calls them "structure-to-sequence inverse folding frameworks" without describing the architecture (p. 2). [[guo-2026-milk-proteins]] calls them "inverse-folding networks" (§6.4, p. 19) |
| Task | map a structure to sequences that fold into it ([[wu-2026-food-enzymes]] §3.3.3, p. 11; Fig. 6c, p. 10); support structure-centric de novo protein design, and, for RNA, the direct analogue "tertiary structure-based RNA inverse folding" ([[kim-2026-genai-synbio]] p. 2; ref. 144, p. 15); recover expression, stability and function in poorly folding heterologous proteins, as a tool for variant selection ([[guo-2026-milk-proteins]] §6.4, p. 19) |
| Inputs | a protein backbone or tertiary structure ([[wu-2026-food-enzymes]] §3.3.3, p. 11); tertiary structure for the RNA analogue ([[kim-2026-genai-synbio]] ref. 144, p. 15). Not stated in [[guo-2026-milk-proteins]] (§6.4, p. 19) |
| Outputs | candidate sequences, ranked by compatibility with the local geometric environment ([[wu-2026-food-enzymes]] §3.3.3, p. 11); redesigned sequences with improved expression, stability and function ([[guo-2026-milk-proteins]] §6.4, p. 19). Not stated in [[kim-2026-genai-synbio]] (p. 2) |
| Training data | not stated in any of the three sources; [[wu-2026-food-enzymes]] says the learned models capture "statistical rules governing amino acid preferences within specific local geometric environments" (§3.3.3, p. 11) |
| Performance | not quantified in any of the three sources. The reported advantage is higher solubility and expression yield than natural sequences ([[wu-2026-food-enzymes]] §3.3.3, p. 11) and recovery of "expression, stability, and function in poorly folding proteins" ([[guo-2026-milk-proteins]] §6.4, p. 19) |
| Validation details | both. Expression and solubility results are experimental in [[wu-2026-food-enzymes]] (§3.3.3, p. 11) and [[guo-2026-milk-proteins]] (§6.4, p. 19), while the failure mode [[wu-2026-food-enzymes]] highlights — sequences that look compatible in silico but do not fold in vitro — is identified computationally (§3.3.3, p. 11). [[guo-2026-milk-proteins]] adds that the gains "were scored on activity or solubility rather than on milk-specific function" (§6.4, p. 19). [[kim-2026-genai-synbio]] reports no validation (p. 2) |
| Code or weights | not stated in any of the three sources |
| Source wording | "Inverse folding models predict optimal amino acid sequences compatible with a given tertiary structure" ([[wu-2026-food-enzymes]] §3.3.3, p. 10). "structure-to-sequence inverse folding frameworks such as ProteinMPNN and LigandMPNN" ([[kim-2026-genai-synbio]] p. 2). "Inverse-folding networks such as ProteinMPNN can recover expression, stability, and function in poorly folding proteins"; "inverse-folding redesign alters the sequence, which conflicts with the goal of bovine-identical products" ([[guo-2026-milk-proteins]] §6.4, p. 19) |
| Classification rationale | `Deep Learning`: all three sources' accounts centre on the learned models — [[wu-2026-food-enzymes]] treats physics-based [[rosetta]] as the contrasting baseline that DL replaced (§3.3.3, pp. 10–11), [[kim-2026-genai-synbio]] groups the frameworks with DL-based design modules (p. 2) and [[guo-2026-milk-proteins]] calls them networks (§6.4, p. 19) (ingest inference). `validation: both` because expression and stability gains are experimental in two of the three sources while the in-silico-to-in-vitro failure mode is computational (ingest inference). `code_or_weights_available: Not stated` because no source mentions code, weights or a server (synthesis of the citations above) |
| Sources reviewed | [[wu-2026-food-enzymes]], [[kim-2026-genai-synbio]], [[guo-2026-milk-proteins]] |

## Key Details

### In [[wu-2026-food-enzymes]] (§3.3.3, pp. 10–11; Fig. 6c, p. 10)

- The industrial argument: inverse folding is where "industrial robustness" is decided, because the chosen
  sequence determines solubility, expression yield and inclusion body formation in the production host
  (§3.3.3, p. 11).
- The persistent challenge: models may generate sequences that appear backbone-compatible in silico but fail
  to fold correctly in vitro, so preference optimisation such as [[residpo]] is applied as a regularisation
  step (§3.3.3, p. 11).
- The regularisation is targeted rather than global: it preserves the core scaffold's foldability while
  allowing changes near active sites, where functional improvements often destabilise (§3.3.3, p. 11).
- In the de novo pipeline, inverse folding is the stage that follows backbone generation and precedes
  structure-prediction validation (§4, p. 12; Fig. 7, p. 11).


### In [[kim-2026-genai-synbio]] (p. 2)

- A second source, naming the same task and the same two-model pairing: structure-centric design was
  "supported by DL-based sequence-to-structure prediction models and structure-to-sequence inverse folding
  frameworks such as [[proteinmpnn]] and LigandMPNN" (p. 2).
- It also applies the term outside proteins: the reference entry for [[ribodiffusion]] titles that model
  "tertiary structure-based RNA inverse folding with generative diffusion models" (ref. 144), making RNA
  inverse folding the direct analogue of the protein task (p. 5 and ref. 144, p. 15).

### In [[guo-2026-milk-proteins]] (§6.4, p. 19)

- A third source, which treats inverse folding as one answer to a named production bottleneck —
  "Designed or native proteins often express, fold, or solubilize poorly" — and reports that
  "Inverse-folding networks such as [[proteinmpnn]] can recover expression, stability, and function in
  poorly folding proteins" (§6.4, p. 19; Table 2, pp. 17–18).
- It is the first source in the wiki to state a reason *not* to use it (scan of the earlier sources; ingest observation): "inverse-folding redesign alters the sequence,
  which conflicts with the goal of bovine-identical products; their use here lies in variant selection
  rather than wholesale redesign" (§6.4, p. 19).
- It also qualifies the evidence: the gains "were scored on activity or solubility rather than on
  milk-specific function", and the whole area "remain[s] less mature for milk protein workflows"
  (§6.4, p. 19).
- Where [[wu-2026-food-enzymes]] reads sequence change as the industrial advantage of the method
  (§3.3.3, p. 11), this source reads the same sequence change as a constraint on product identity
  (§6.4, p. 19) (synthesis of the citations above).

> [!tension] Redesign versus molecular identity
> [[wu-2026-food-enzymes]] presents inverse-folding redesign as the step that secures industrial
> robustness, because the designed sequence sets solubility and expression yield (§3.3.3, p. 11).
> [[guo-2026-milk-proteins]] says the same redesign "alters the sequence, which conflicts with the goal of
> bovine-identical products" (§6.4, p. 19).
> See [[contradictions#inverse-folding-redesign-versus-molecular-identity]].

## Agreements & Contradictions

Register entries that involve this page:

- [[contradictions#inverse-folding-redesign-versus-molecular-identity]]: tension; status open

## Relationships

- **part-of** [[de-novo-protein-design]]
- **uses** [[proteinmpnn]], [[rosetta]]
- **validated-by** [[residpo]] and structure prediction models such as [[alphafold2]]
- **improves** expression in production hosts — see [[komagataella-phaffii]], [[escherichia-coli]]

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §3.3.3, pp. 10–11; §4, p. 12;
  Fig. 6, p. 10; Fig. 7, p. 11
- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): p. 2; ref. 144, p. 15
- [[guo-2026-milk-proteins]] (`rational design milk proteins.pdf`): §6.4, p. 19; Table 2, pp. 17–18
