---
title: "RFdiffusion"
type: entity
category: computational-model
aliases: []
sources: [kim-2026-genai-synbio, wu-2026-food-enzymes, shi-2026-ai-enzyme-engineering, ullah-2026-enzyme-engineering]
model_class: [GenAI, Deep Learning]
validation: experimentally validated
code_or_weights_available: Not stated
created: 2026-10-22
updated: 2026-10-26
---

# RFdiffusion

**Definition:** A generative [[diffusion-model]] framework for [[de-novo-protein-design]] that
"fine-tunes RoseTTAFold as a denoising network to iteratively reconstruct protein backbones from
randomized residue frames, either unconditionally or steered toward desired symmetries, binding sites,
or functional motifs" ([[kim-2026-genai-synbio]] p. 3).

## Profile

| Field | Value |
|---|---|
| Architecture | [[rosettafold]] fine-tuned as a denoising network, run iteratively over randomized residue frames; no layer-level or hyperparameter detail given ([[kim-2026-genai-synbio]] p. 3). [[wu-2026-food-enzymes]] names it only as a diffusion model among generative models (§4, p. 12) |
| Task | de novo generation of protein backbones, unconditionally or conditioned on symmetries, binding sites or functional motifs ([[kim-2026-genai-synbio]] p. 3). [[wu-2026-food-enzymes]] gives only the generic task of its list — expanding the design space "by learning from natural sequence–structure relationships" (§4, p. 12) |
| Inputs | randomized residue frames, plus optional steering constraints (desired symmetries, binding sites, functional motifs) ([[kim-2026-genai-synbio]] p. 3). Not stated in [[wu-2026-food-enzymes]] (§4, p. 12) |
| Outputs | protein backbones, including higher-order architectures with diverse symmetries, small-molecule-binding proteins and [[protein-binder]]s ([[kim-2026-genai-synbio]] p. 3); "novel protein scaffolds with predictable stability and potential catalytic function" ([[wu-2026-food-enzymes]] §4, p. 12) |
| Training data | not stated in any of the four sources; [[kim-2026-genai-synbio]] says only that the denoising network is a fine-tuned [[rosettafold]] (p. 3), and [[wu-2026-food-enzymes]] names only "natural sequence–structure relationships" (§4, p. 12) |
| Performance | [[ullah-2026-enzyme-engineering]] ranks scaffold generation last of three AI design categories by maturity: it "represents the latest frontier with the ability to generate structural diversity, but catalytic activity design is currently difficult", against predictive mutation ranking which is "well-developed and used broadly" (§4, pp. 8–9); its Table 1 prices the whole de novo strategy as "[l]ow initial catalytic efficiency (subsequent directed evolution often required); computationally demanding" (p. 4). [[kim-2026-genai-synbio]] reports "in vitro validated folding and binding" for designs from this class of framework (p. 3), and [[wu-2026-food-enzymes]] says such approaches "can generate novel protein scaffolds with predictable stability and potential catalytic function" (§4, p. 12), neither with a number. [[shi-2026-ai-enzyme-engineering]] is the first of the four sources to quantify it (ingest observation): in-silico success 42.5% for TIM barrels and 54.1% for NTF2 folds, 23 of 25 functional motif benchmarks solved, and experimental de novo binder success of 18−44% (Table 5, p. 11); see Quantitative Data |
| Validation details | [[ullah-2026-enzyme-engineering]] reports no experiment of its own, placing the tool as step 1 of a pipeline whose designs [[alphafold2]] then validates by pLDDT and RMSD (§4.2, p. 10). Otherwise in vitro validation of folding and binding for the designed architectures and binders; no assay, buffer, temperature or success rate given ([[kim-2026-genai-synbio]] p. 3). [[wu-2026-food-enzymes]] reports no validation and no food-enzyme application of RFdiffusion (§4, p. 12). [[shi-2026-ai-enzyme-engineering]] reports experimental binder success rates and "validated atomic accuracy for complex symmetric assemblies", while stressing that catalytic success is far rarer than folding success (Table 5, p. 11; §3.3, p. 6) |
| Code or weights | not stated in any of the four sources. [[shi-2026-ai-enzyme-engineering]] notes instead that cloud platforms let researchers "execute complex diffusion trajectories for RFdiffusion without local high-performance computing (HPC) infrastructure" (§4.6, p. 10) |
| Source wording | "A major technical leap has emerged with generative diffusion … and flow matching … frameworks such as RFdiffusion, … ProteinSGM, … and Chroma."; "RFdiffusion fine-tunes RoseTTAFold as a denoising network to iteratively reconstruct protein backbones from randomized residue frames, either unconditionally or steered toward desired symmetries, binding sites, or functional motifs." ([[kim-2026-genai-synbio]] p. 3). "AI-driven generative models, such as ProteinGAN …, ProtGPT2 …, and diffusion models (e.g., RFdiffusion) …, have further expanded the design space by learning from natural sequence–structure relationships" ([[wu-2026-food-enzymes]] §4, p. 12) |
| Classification rationale | `GenAI`: an iterative denoising generator that samples new backbones rather than scoring given ones; `Deep Learning`: the denoiser is a fine-tuned deep network ([[rosettafold]]) ([[kim-2026-genai-synbio]] p. 3). [[wu-2026-food-enzymes]] agrees on the class, listing it among "AI-driven generative models" and naming it as a diffusion model (§4, p. 12), and [[shi-2026-ai-enzyme-engineering]] files it under "design" with the core architecture "diffusion probabilistic" (Table 4, p. 10) (ingest inference). `validation: experimentally validated` now rests on two sources: [[kim-2026-genai-synbio]] (p. 3) and the experimental binder success rates of [[shi-2026-ai-enzyme-engineering]] (Table 5, p. 11); [[wu-2026-food-enzymes]] reports no result for it (§4, p. 12). `code_or_weights_available: Not stated` because no source mentions code, weights or a server (synthesis of the citations above) |
| Sources reviewed | [[kim-2026-genai-synbio]], [[wu-2026-food-enzymes]], [[shi-2026-ai-enzyme-engineering]], [[ullah-2026-enzyme-engineering]] |

## Key Details

### In [[kim-2026-genai-synbio]] (p. 3)

- It is presented as part of the "major technical leap" that generative [[diffusion-model]] and
  [[flow-matching]] frameworks brought to de novo protein design, alongside ProteinSGM and [[chroma]]
  (p. 3).
- The step that the source singles out is controllability: generation can be left unconditional or
  steered toward desired symmetries, binding sites or functional motifs (p. 3).
- What this makes possible: "the design of higher-order architectures with diverse symmetries, including
  small-molecule-binding proteins and protein binders with in vitro validated folding and binding"
  (p. 3).
- Continued fine-tuning has extended these frameworks to structurally and functionally complex proteins,
  including antibodies; the source attributes this to the framework class rather than to RFdiffusion
  specifically (p. 3).
- The wider framing: achieving de novo protein design "with higher degrees of controllability and
  programmability" is the critical next step for broader synthetic biological systems, and diffusion
  frameworks are the response to it (p. 3).

### In [[wu-2026-food-enzymes]] (§4, p. 12)

- The earlier review mentions it once, in a list of AI-driven generative models that "expanded the design
  space by learning from natural sequence–structure relationships", with [[proteingan]] and ProtGPT2
  (§4, p. 12).
- It is placed on the sequence-generation side of that review's two-strategy split for
  [[de-novo-protein-design]], not on the structure-based side (§4, pp. 11–12).
- No food-enzyme application of RFdiffusion is reported; the review's worked generative example is
  [[proteingan]] for [[malate-dehydrogenase]] (§4, p. 12).
- The two sources cite different primary work for it: [[wu-2026-food-enzymes]] attributes RFdiffusion to
  "(Anand and Achim, 2022)" (§4, p. 12), while [[kim-2026-genai-synbio]] cites Watson et al. 2023
  (ref. 65, p. 12), which also appears in the earlier review's reference list (ingest observation).

The two sources treat the model at very different depths: [[wu-2026-food-enzymes]] names RFdiffusion only
inside a list of generative models (§4, p. 12), while [[kim-2026-genai-synbio]] describes its mechanism,
conditioning modes and validated outputs (p. 3). This is a difference of focus, not a disagreement — the
earlier review's generative section is organized around sequence generation for food enzymes, the later
perspective around controllable structure generation — so it is recorded here rather than in the register
`(ingest observation)`.

### In [[shi-2026-ai-enzyme-engineering]] (§3.2.1, p. 6; §3.3, pp. 6–7; §4.3, p. 9; §4.6, p. 10; §6.1, p. 12; Table 4, p. 10; Table 5, p. 11)

- **The mechanism, stated a third way:** it "leverages a denoising diffusion probabilistic model to
  generate structures that satisfy complex functional constraints, such as binding to a specific target
  or scaffolding a catalytic motif", and "Unlike previous hallucination-based methods, RFdiffusion can
  generate highly diverse and experimentally foldable scaffolds in a single forward pass" (§3.2.1,
  p. 6). §4.3 restates it as working "by gradually removing noise from a disordered distribution of
  residues to converge on a stable protein structure" (p. 9).
- **The first benchmark numbers in this wiki for the tool** (no earlier source quantifies it;
  ingest observation) (Table 5, p. 11): in-silico success "42.5% for TIM
  barrels and 54.1% for NTF2 folds", solving "23 out of 25 functional motif benchmarking problems",
  generalization "extremely high", and experimental success "up to 18−44% for specific targets".
- **Folding success is not catalytic success.** "While de novo design platforms (e.g., RFdiffusion)
  achieve high success in generating foldable scaffolds (>60%), the frequency of attaining native-like
  catalytic efficiency remains substantially lower (<1−5%), necessitating postcomputational experimental
  directed evolution" (§3.3, p. 7). This is the review's central claim about generative design, and the
  reason it argues for a hybrid with [[evolvepro]]-style evolution rather than generation alone. The
  three success rates the review gives are not reconciled with one another — see the source page's
  callout and [[extracted/shi-2026-ai-enzyme-engineering/gaps.md|gaps]] item 3.
- **It is the generator inside [[grace]]**, the workflow that chains RFdiffusion, [[proteinmpnn]] and
  [[clean]] (§3.3, p. 7; §4.5, p. 9).
- **Hallucination remains its named risk:** "While generative models like RFdiffusion demonstrate high
  structural foldability, the success rate for engineering de novo enzymes with industrially relevant
  catalytic activity remains low, as models often struggle to capture the intricate nuances of
  transition-state stabilization and long-range dynamic flexibility" (§6.1, p. 12). See
  [[protein-hallucination]].
- **SCUBA-D is named as its refinement:** it "further refines this by incorporating adversarial losses to
  minimize data-out-of-distribution errors, enabling the generation of novel folds not observed in
  nature" (§4.3, p. 9). SCUBA-D has no page in this wiki. See [[out-of-distribution]].

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| In-silico success rate, TIM barrels; NTF2 folds | 42.5; 54.1 | % | n/a (model benchmark) | in silico | also solves 23 of 25 functional motif benchmarking problems | [[shi-2026-ai-enzyme-engineering]] Table 5, p. 11 |
| Experimental success rate, de novo binders | 18−44 | % | n/a (specific targets) | in vitro | targets not named; assay not stated | [[shi-2026-ai-enzyme-engineering]] Table 5, p. 11 |
| Foldable-scaffold success rate (de novo platforms generally) | >60 | % | n/a | in silico | attributed to platforms "e.g., RFdiffusion" | [[shi-2026-ai-enzyme-engineering]] §3.3, p. 7 |
| Frequency of native-like catalytic efficiency | <1−5 | % | n/a | in vitro | same sentence as the row above | [[shi-2026-ai-enzyme-engineering]] §3.3, p. 7 |

These rates are not mutually reconcilable from the review, which never states which measurement each
refers to (ingest observation).

### In [[ullah-2026-enzyme-engineering]] (§4, pp. 8–9; §4.2, p. 10; Table 1, p. 4; Table 2, p. 11)

- **Ranked last of three AI design categories by maturity.** "Scaffold generation (such as RFdiffusion)
  represents the latest frontier with the ability to generate structural diversity, but catalytic
  activity design is currently difficult, given the high computational expense involved and the
  necessity of a precise definition of the desired catalytic geometry" (§4, pp. 8–9). Predictive
  mutation ranking is called "well-developed and used broadly" by contrast.
- **Step 1 of the de novo pipeline:** it creates "a protein backbone scaffold … which incorporates the
  desired catalytic residue at the required geometry, employing diffusion modeling trained on
  RoseTTAFold" (§4.2, p. 10). See [[rosettafold]], [[proteinmpnn]], [[alphafold2]].
- **Capabilities tabulated:** "Diffusion model fine-tuned on RoseTTAFold; generates topology-constrained
  monomers, oligomers, and enzyme scaffolds with specified catalytic residues; outperforms hallucination
  approaches" (Table 2, p. 11). See [[protein-hallucination]].
- **Table 1 gives the cost of the whole de novo strategy** it belongs to: "Low initial catalytic
  efficiency (subsequent directed evolution often required); computationally demanding; limited accuracy
  for complex multistep reactions", against "Access to truly novel activities" (p. 4).

## Relationships

- **is-a** [[diffusion-model]] framework for [[de-novo-protein-design]]
- **part-of** [[grace]] ([[shi-2026-ai-enzyme-engineering]] §4.5, p. 9)
- **used-by** [[proteinmpnn]] downstream, which designs sequences for its backbones
- **extends** [[rosettafold]] (fine-tuned as the denoising network)
- **used-by** [[de-novo-protein-design]]
- **produces** [[protein-binder]]s and small-molecule-binding proteins
- **contrasts-with** [[chroma]] (same framework class; constraint-and-prompt control rather than
  frame-based steering)
- **contrasts-with** [[proteingan]] (sequence generation versus backbone generation)
- **uses** [[flow-matching]] only as a sibling framework class, not as its own mechanism

## Sources

- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): p. 3; ref. 65, p. 12
- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §4, pp. 11–12
- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §3.2.1, p. 6; §3.3, pp. 6–7;
  §4.3, p. 9; §4.5, p. 9; §4.6, p. 10; §6.1, p. 12; Table 4, p. 10; Table 5, p. 11
- [[ullah-2026-enzyme-engineering]] (`10 AI driven biocatalyst design.pdf`): §4, pp. 8–9; §4.2, p. 10; Table 1, p. 4; Table 2, p. 11
