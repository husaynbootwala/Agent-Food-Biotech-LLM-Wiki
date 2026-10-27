---
title: "Rosetta"
type: entity
category: computational-model
aliases: ["Rosetta Match"]
sources: [wu-2026-food-enzymes, kim-2026-genai-synbio, shi-2026-ai-enzyme-engineering, ullah-2026-enzyme-engineering]
model_class: [Physics-based/Molecular Simulation]
validation: both
code_or_weights_available: Not stated
created: 2026-10-16
updated: 2026-10-26
---

# Rosetta

**Definition:** A physics-based protein modelling suite whose energy functions quantify stability changes and
whose matching protocols embed catalytic geometries into scaffolds; the review treats it as the reference
point that learned models are compared against
([[wu-2026-food-enzymes]] §3.1.1, p. 7; §4, p. 11; §3.3.3, pp. 10–11).

## Profile

| Field | Value |
|---|---|
| Architecture | physics-based energy functions with fragment assembly and energy minimisation; [[ullah-2026-enzyme-engineering]] itemises the function as "combining van der Waals, electrostatics, and solvation terms; rotamer optimization" (Table 2, p. 11); protocols named are Match, Remodel and Fixbb ([[wu-2026-food-enzymes]] Fig. 1, p. 3) and Rosetta Match (§4, p. 11). [[kim-2026-genai-synbio]] gives no architecture, calling it only "physics-based Rosetta modeling" (p. 3) |
| Task | stability prediction, inverse folding by lowest-energy sequence search, and theozyme matching for de novo design ([[wu-2026-food-enzymes]] §3.1.1, p. 7; §3.3.3, p. 10; §4, p. 11); in [[kim-2026-genai-synbio]], one physics-based component of a multi-step workflow that created transcriptional repressors and activators (p. 3) |
| Inputs | protein structures, catalytic geometries (theozymes), scaffold libraries ([[wu-2026-food-enzymes]] §4, p. 11; Fig. 7, p. 11). Not stated in [[kim-2026-genai-synbio]] (p. 3) |
| Outputs | energy scores, designed sequences, matched scaffolds with embedded active sites ([[wu-2026-food-enzymes]] §4, p. 11). [[kim-2026-genai-synbio]] names only the end product of the combined workflow — transcriptional repressors and activators (p. 3) |
| Training data | n/a (not a learned model in any of the four sources) |
| Performance | [[wu-2026-food-enzymes]] assesses it comparatively — accurate but computationally demanding and prone to local energy minima (§3.3.3, p. 10); [[kim-2026-genai-synbio]] gives no number (p. 3). [[shi-2026-ai-enzyme-engineering]] supplies the one number in the wiki, as the baseline [[proteinmpnn]] beats: sequence recovery 32.9% against ProteinMPNN's 52.4% on native backbones (Table 5, p. 11) |
| Validation details | both. [[ullah-2026-enzyme-engineering]] names the benchmarks instead of a result: RosettaEnzDes is "validated in Kemp eliminase and retro-aldol enzyme design benchmarks" (Table 2, p. 11), with Table 1 adding Diels−Alderase and dating the cases to 2008 and 2010 (p. 4). [[wu-2026-food-enzymes]]: Rosetta Match was used to design hydrolytic enzymes by embedding catalytic dyads and oxyanion holes into inert scaffolds, and its use for [[pectin-lyase]] S514D/S538E has measured results (§4, p. 11; Table 1, p. 2). [[kim-2026-genai-synbio]]: the Rosetta-plus-DL repressors and activators were "experimentally validated in Escherichia coli" (p. 3). Its own energy accuracy is reported computationally in both |
| Code or weights | not stated in any of the four sources; [[wu-2026-food-enzymes]] Table 3 lists other tools' websites but not Rosetta's (Table 3, p. 7) |
| Source wording | "The contribution of non-covalent interactions to protein stability can be quantified by energy functions in tools such as Rosetta … and FoldX …"; "Rosetta Match was used to embed catalytic dyads and oxyanion holes into catalytically inert protein scaffolds" ([[wu-2026-food-enzymes]] §3.1.1, p. 7; §4, p. 11). "Glasscock et al. combined physics-based Rosetta modeling with diverse DL design modules to create transcriptional repressors and activators, experimentally validated in Escherichia coli" ([[kim-2026-genai-synbio]] p. 3) |
| Classification rationale | `Physics-based/Molecular Simulation`: energy functions and minimisation rather than learned parameters. [[wu-2026-food-enzymes]] explicitly contrasts it with deep-learning inverse folding (§3.3.3, pp. 10–11), [[kim-2026-genai-synbio]] calls it "physics-based" in contrast to the "DL design modules" it is combined with (p. 3), and [[shi-2026-ai-enzyme-engineering]] calls it one of the "traditional physics-based models" (§3.2.1, p. 6) (unambiguous). `validation: both` because designs using it were tested experimentally in two of the four sources while its energy accuracy is only computational (ingest inference) |
| Sources reviewed | [[wu-2026-food-enzymes]], [[kim-2026-genai-synbio]], [[shi-2026-ai-enzyme-engineering]], [[ullah-2026-enzyme-engineering]] |

## Key Details

### In [[wu-2026-food-enzymes]]

- As a stability tool it sits beside [[foldx]]: both assess the effect of mutations through energy
  prediction and mutation simulation (§3.1.1, p. 7).
- As an inverse folding tool it is the baseline [[proteinmpnn]] improves on: Rosetta identifies
  lowest-energy sequences but requires extensive computation and can be trapped in local minima
  (§3.3.3, pp. 10–11; Fig. 6c, p. 10).
- As a de novo tool it represents the physics-based era that preceded generative models, coupling fragment
  assembly with energy minimisation; the review describes the shift since as moving "from energy
  minimization to pattern generation" (§4, pp. 11–12).
- Not Rosetta: the endo-α-N-acetylgalactosaminidase scaffold design used "trRosetta hallucination for
  backbone generation and ProteinMPNN for sequence design" (§3.3.4, p. 11). trRosetta is a separate
  deep-learning structure prediction server, which [[kim-2026-genai-synbio]] lists alongside AlphaFold and
  RoseTTAFold and cites to its own paper (p. 2, ref. 54), not part of the physics-based Rosetta suite on
  this page. It is kept as plain text here and on [[protein-hallucination]] `(ingest observation)`.
- It is one of the three tools behind the [[pectin-lyase]] case in Table 1 (Table 1, p. 2).


### In [[kim-2026-genai-synbio]] (p. 3)

- This source reports physics-based Rosetta modelling being used *alongside* [[deep-learning|deep learning]] rather than
  being replaced by it: "Glasscock et al. combined physics-based Rosetta modeling with diverse DL design
  modules to create transcriptional repressors and activators, experimentally validated in Escherichia
  coli" (p. 3).
- The article presents such multi-step workflows as the way to get context-aware designs: they "integrate
  multiple DL-based and biophysics-informed models [to] generate proteins that are context-aware across
  sequence, structural, and functional levels" (p. 3).
- This is the only appearance of Rosetta in the article, and no energy function, protocol or number is
  given `(ingest observation)`.

### In [[shi-2026-ai-enzyme-engineering]] (§2.1, p. 3; §3.2.1, p. 6; §6.1, p. 12; Table 3, p. 8; Table 5, p. 11)

- **It is the benchmark the learned models are scored against,** and it loses: ProteinMPNN reaches
  "sequence recovery: 52.4% on native backbones (significantly higher than Rosetta's 32.9%)" (Table 5,
  p. 11), and "ProteinMPNN-designed sequences exhibit far higher success rates in folding and expression
  compared to traditional physics-based models like Rosetta" (§3.2.1, p. 6). This is the first
  quantified version of the comparison [[wu-2026-food-enzymes]] makes qualitatively (ingest
  observation).
- **But it survives as a filter.** Against [[protein-hallucination]], "the integration of physics-based
  postprocessing (e.g., Molecular Dynamics or Rosetta Energy Functions) acts as a high-fidelity filter,
  effectively pruning nonviable designs before costly experimental validation" (§6.1, p. 12) — the same
  complementary role [[kim-2026-genai-synbio]] reports, here applied downstream of generation rather than
  alongside it (ingest observation).
- **Table 3 pairs it with protein language models** as one methodology, "PLM/Rosetta", whose AI feature
  is "sequence-structure mapping", advantage "rapid hotspot identification" and limitation "limited by
  training set bias" (Table 3, p. 8) — an odd pairing, since training-set bias is a property of the
  learned half only (ingest observation).
- **A naming problem** (ingest observation). §2.1 (p. 3) credits "the introduction of Rosetta" with
  "using deep residual networks to predict interresidue orientations and distances from coevolutionary
  data" — a description of the trRosetta neural network rather than of the physics-based Rosetta suite
  this page covers. The review never distinguishes them, so the sentence is recorded here without being
  taken as a statement about the suite. The same conflation is noted on this page for
  [[wu-2026-food-enzymes]].
- **The inpainting method fine-tunes [[rosettafold]],** not Rosetta: "generation of missing structural
  segments around a fixed functional motif by fine-tuning the RoseTTAFold network" (§3.2.2, p. 6).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Sequence recovery on native backbones | 32.9 | % | n/a (model benchmark) | in silico | against ProteinMPNN's 52.4% on the same task | [[shi-2026-ai-enzyme-engineering]] Table 5, p. 11 |

### In [[ullah-2026-enzyme-engineering]] (Table 1, p. 4; Table 2, p. 11)

- **Listed as the physics-based alternative to the generative tools**, under "Generative Design" with
  RosettaEnzDes: "Physics-based enzyme redesign; active-site remodeling; de novo theozyme construction;
  enhancing thermostability via computational mutagenesis", by an "Energy function combining van der
  Waals, electrostatics, and solvation terms; rotamer optimization" (Table 2, p. 11).
- **Its benchmark cases are named:** "validated in Kemp eliminase and retro-aldol enzyme design
  benchmarks" (Table 2, p. 11), and Table 1 repeats them for de novo computational design as "Kemp
  eliminase (Röthlisberger et al., 2008); retro-aldolase; Diels−Alderase (Siegel et al., 2010)" (p. 4).
- **The theozyme route is described** as creating enzymes "from scratch using QM-derived
  transition-state models (theozymes) fitted into protein scaffolds", with "QM/MM theozyme modeling" and
  RosettaMatch among the tools (Table 1, p. 4). See [[qm-mm]], [[de-novo-protein-design]].

## Relationships

- **contrasts-with** [[proteinmpnn]] (physics-based versus learned inverse folding; quantified at
  32.9% against 52.4% sequence recovery in [[shi-2026-ai-enzyme-engineering]] Table 5, p. 11)
- **used-by** [[pectin-lyase]]
- **used-by** generative pipelines as a physics-based filter against [[protein-hallucination]]
  ([[shi-2026-ai-enzyme-engineering]] §6.1, p. 12)
- **part-of** [[de-novo-protein-design]] (theozyme matching)
- **measured-by** folding free energy — see [[foldx]]

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §3.1.1, p. 7; §3.3.3, pp. 10–11;
  §3.3.4, p. 11; §4, pp. 11–12; Table 1, p. 2; Fig. 1, p. 3; Fig. 7, p. 11
- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): p. 3
- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §2.1, p. 3; §3.2.1, p. 6;
  §3.2.2, p. 6; §6.1, p. 12; Table 3, p. 8; Table 5, p. 11
- [[ullah-2026-enzyme-engineering]] (`10 AI driven biocatalyst design.pdf`): Table 1, p. 4; Table 2, p. 11
