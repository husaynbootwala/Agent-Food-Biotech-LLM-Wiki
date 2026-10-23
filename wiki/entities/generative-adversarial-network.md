---
title: "Generative adversarial network"
type: entity
category: computational-model
aliases: ["GAN", "GANs", "WGAN", "Wasserstein GAN", "conditional GAN"]
sources: [kim-2026-genai-synbio, wu-2026-food-enzymes, xiao-2025-ml-omics]
model_class: [GenAI, Deep Learning]
validation: both
code_or_weights_available: Not stated
created: 2026-10-22
updated: 2026-10-23
---

# Generative adversarial network

**Definition:** A deep generative model in which a generator maps a latent vector to a generated sample
and a discriminator is trained to tell generated samples from real ones, the two being optimized against
each other ([[kim-2026-genai-synbio]] Fig. 2, p. 3; image).

## Profile

| Field | Value |
|---|---|
| Architecture | generator + discriminator: a latent vector **Z** enters the "Generator", producing **X'**; the "Discriminator" receives a real sample **X** and the generated **X'** and outputs 0 / 1 ([[kim-2026-genai-synbio]] Fig. 2, p. 3; image), with Wasserstein and conditional variants (pp. 6, 8). Neither [[wu-2026-food-enzymes]] (§3.3.2, p. 10; §4, p. 12) nor [[xiao-2025-ml-omics]] (§5.2, p. 11) describes the architecture |
| Task | de novo design of [[promoter]]s, [[enhancer]]s, [[untranslated-region]] fragments, [[ribosome-binding-site]]s and [[rna-toehold-switch]]es ([[kim-2026-genai-synbio]] pp. 5, 6, 8); generation of functional protein sequences, as in [[proteingan]], and (as a limitation) continuous-space protein structure generation ([[wu-2026-food-enzymes]] §3.3.2, p. 10; §4, p. 12); augmentation of food image data sets ([[xiao-2025-ml-omics]] §5.2, p. 11) |
| Inputs | a latent vector, and in conditional form user-defined seed elements such as transcription-factor binding sites ([[deepseed]], [[kim-2026-genai-synbio]] p. 6); natural protein sequence diversity ([[wu-2026-food-enzymes]] §4, p. 12); food images ([[xiao-2025-ml-omics]] §5.2, p. 11) |
| Outputs | nucleotide sequences ([[kim-2026-genai-synbio]] pp. 5, 6, 8); protein sequences ([[wu-2026-food-enzymes]] §4, p. 12); augmented food images ([[xiao-2025-ml-omics]] §5.2, p. 11) |
| Training data | native sequence sets — native [[escherichia-coli]] promoters (p. 6) and MPRA datasets paired with a CNN activity predictor (p. 5) ([[kim-2026-genai-synbio]]); "the diversity of natural protein sequences" ([[wu-2026-food-enzymes]] §4, p. 12); not stated in [[xiao-2025-ml-omics]] (§5.2, p. 11) |
| Performance | not quantified in [[kim-2026-genai-synbio]] (pp. 5–8). In [[wu-2026-food-enzymes]], "Twenty-four percent of the malate dehydrogenase variants produced by this model were soluble and showed malate dehydrogenase catalytic activity under in vitro test conditions, including highly mutated variants with up to 106 amino acid substitutions" (§4, p. 12). Not quantified in [[xiao-2025-ml-omics]] (§5.2, p. 11) |
| Validation details | both. [[kim-2026-genai-synbio]]: GAN-designed promoters validated in [[escherichia-coli]] (p. 6), toehold switches "outperformed training-set sequences when tested in E. coli" (p. 8), 5′ UTR fragments "enhanced translation of a gene-editing enzyme in human cells" (p. 5), [[deepseed]] promoters validated in *E. coli* and human cells (p. 6). [[wu-2026-food-enzymes]]: [[proteingan]] variants tested in vitro (§4, p. 12). [[xiao-2025-ml-omics]]: no validation reported for its one GAN mention (§5.2, p. 11) |
| Code or weights | not stated in any of the three sources |
| Source wording | "A pioneering study employed a Wasserstein GAN (WGAN) trained on native E. coli promoters to generate synthetic variants with tunable expression strengths, which were validated in E. coli" ([[kim-2026-genai-synbio]] p. 6). "Early continuous-space generative models, such as generative adversarial networks struggled with this dual requirement due to mode collapse and the inherent difficulty of modeling high-dimensional physical constraints" ([[wu-2026-food-enzymes]] §3.3.2, p. 10). "advancements such as Generative Adversarial Networks (GANs) for augmenting food image data sets" ([[xiao-2025-ml-omics]] §5.2, p. 11) |
| Classification rationale | `GenAI` (adversarial sampling of new samples) and `Deep Learning` (both networks are neural). [[kim-2026-genai-synbio]] lists GANs as one of the four deep generative model families (Fig. 2, p. 3), [[wu-2026-food-enzymes]] calls them "continuous-space generative models" (§3.3.2, p. 10) and [[xiao-2025-ml-omics]] uses them generatively for data augmentation (§5.2, p. 11) (unambiguous). `validation: both` because designs from [[kim-2026-genai-synbio]] (pp. 5, 6, 8) and [[wu-2026-food-enzymes]] (§4, p. 12) were tested experimentally while much of the reported work is model performance only (ingest inference). `code_or_weights_available: Not stated` because no source mentions code, weights or a server (synthesis of the citations above) |
| Sources reviewed | [[kim-2026-genai-synbio]], [[wu-2026-food-enzymes]], [[xiao-2025-ml-omics]] |

## Key Details

### In [[kim-2026-genai-synbio]] (pp. 5–8)

- GANs carry most of the article's *experimentally validated* nucleic-acid design results:
  - a WGAN trained on native [[escherichia-coli]] promoters produced synthetic variants with tunable
    expression strengths, validated in *E. coli* (p. 6);
  - a "GAN-based activation-maximizing framework that coupled a fitness predictor and a similarity
    comparator to jointly optimize regulatory activity and sequence diversity" designed [[enhancer]]s
    (p. 6);
  - a CNN activity predictor coupled to a GAN generator designed bacterial [[ribosome-binding-site]]s
    "that achieved targeted experimental outputs" (p. 5);
  - the same pairing on [[massively-parallel-reporter-assay]] data produced 25 or 50 nt fragments within
    5′ [[untranslated-region]]s that enhanced translation in human cells (p. 5);
  - a WGAN-based framework produced de novo [[rna-toehold-switch]]es that "outperformed training-set
    sequences when tested in E. coli" (p. 8).
- [[deepseed]] is the conditional-GAN step beyond plausible variants: it conditions on user-defined seed
  elements and was validated in *E. coli* and human cells (p. 6).
- The article's own assessment of the early GAN work is that it "established the feasibility of generative
  AI-guided synthetic CRE variant designs but remained confined to functional plausibility within isolated
  elements without capturing long-range or combinatorial dependencies" (p. 6).
- It positions GANs as superseded in architecture but not in results: diffusion and flow-matching
  frameworks are "a significant architectural advance", yet "most remain primarily computationally
  validated" (p. 7), while the GAN work above was tested in cells `(ingest observation)`.

### Relation to the earlier sources

- [[wu-2026-food-enzymes]] criticises GANs for *structure* generation (mode collapse, high-dimensional
  physical constraints) while its strongest generative evidence, [[proteingan]], is a GAN generating
  *sequences*; [[xiao-2025-ml-omics]] mentions GANs once, for food-image augmentation. This source adds a
  fourth task — nucleic-acid regulatory element design — with experimental validation, and again says
  nothing about structure generation. See
  [[contradictions#gan-limitations-versus-proteingan-success]].

## Agreements & Contradictions

Register entries that involve this page:

- [[contradictions#gan-limitations-versus-proteingan-success]]: tension; status open

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Length of GAN-designed 5′ UTR fragments | 25 or 50 | nt | not stated (human cells) | not stated | MPRA training data; CNN activity predictor in an iterative GAN framework; no other conditions stated | [[kim-2026-genai-synbio]] p. 5 |
| Soluble and catalytically active fraction of [[proteingan]]-generated malate dehydrogenase variants | Twenty-four | % | not stated (host not given) | in vitro | "under in vitro test conditions"; temperature, pH, substrate and time not stated; includes variants with up to 106 amino acid substitutions | [[wu-2026-food-enzymes]] §4, p. 12 |

## Relationships

- **is-a** deep generative model, alongside [[variational-autoencoder]], [[diffusion-model]] and
  autoregressive [[transformer]] models
- **used-by** [[deepseed]], [[promodgde]], [[proteingan]]
- **uses** [[convolutional-neural-network]] activity predictors as the fitness signal (pp. 5, 6)
- **contrasts-with** [[diffusion-model]] (said to have overcome GAN mode collapse for structure
  generation)
- **produces** [[promoter]]s, [[enhancer]]s, [[ribosome-binding-site]]s, [[rna-toehold-switch]]es

## Sources

- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): pp. 5, 6, 7, 8; Fig. 2, p. 3
- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §3.3.2, p. 10; §4, p. 12
- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §5.2, p. 11
