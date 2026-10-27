---
title: "Generative adversarial network"
type: entity
category: computational-model
aliases: ["GAN", "GANs", "WGAN", "Wasserstein GAN", "conditional GAN"]
sources: [kim-2026-genai-synbio, wu-2026-food-enzymes, xiao-2025-ml-omics, shi-2026-ai-enzyme-engineering, ren-2026-protein-generation, du-2024-synthetic-promoter]
model_class: [GenAI, Deep Learning]
validation: both
code_or_weights_available: code only
created: 2026-10-22
updated: 2026-10-27
---

# Generative adversarial network

**Definition:** A deep generative model in which a generator maps a latent vector to a generated sample
and a discriminator is trained to tell generated samples from real ones, the two being optimized against
each other ([[kim-2026-genai-synbio]] Fig. 2, p. 3; image).

## Profile


| Field | Value |
|---|---|
| Architecture | generator + discriminator: a latent vector **Z** enters the "Generator", producing **X'**; the "Discriminator" receives a real sample **X** and the generated **X'** and outputs 0 / 1 ([[kim-2026-genai-synbio]] Fig. 2, p. 3; image), with Wasserstein and conditional variants (pp. 6, 8). Neither [[wu-2026-food-enzymes]] (§3.3.2, p. 10; §4, p. 12) nor [[xiao-2025-ml-omics]] (§5.2, p. 11) describes the architecture |
| Task | de novo design of [[promoter]]s, [[enhancer]]s, [[untranslated-region]] fragments, [[ribosome-binding-site]]s and [[rna-toehold-switch]]es ([[kim-2026-genai-synbio]] pp. 5, 6, 8); "active creation" of enzyme sequences as one of two dominant generative architectures ([[shi-2026-ai-enzyme-engineering]] §4.3, p. 9); conditional sequence generation both as benchmark baselines and as Module 3 of [[proteinrg]] ([[ren-2026-protein-generation]] §Method, p. 5; §Comparative analysis, pp. 7–8); generation of functional protein sequences, as in [[proteingan]], and (as a limitation) continuous-space protein structure generation ([[wu-2026-food-enzymes]] §3.3.2, p. 10; §4, p. 12); augmentation of food image data sets ([[xiao-2025-ml-omics]] §5.2, p. 11). [[du-2024-synthetic-promoter]] uses a WGAN for *de novo* *E. coli* [[promoter]] generation across four benchmarks at 50–1,000 bp (p. 4) |
| Inputs | a latent vector, and in conditional form user-defined seed elements such as transcription-factor binding sites ([[deepseed]], [[kim-2026-genai-synbio]] p. 6); natural protein sequence diversity ([[wu-2026-food-enzymes]] §4, p. 12); food images ([[xiao-2025-ml-omics]] §5.2, p. 11) |
| Outputs | nucleotide sequences ([[kim-2026-genai-synbio]] pp. 5, 6, 8); protein sequences ([[wu-2026-food-enzymes]] §4, p. 12); augmented food images ([[xiao-2025-ml-omics]] §5.2, p. 11) |
| Training data | native sequence sets — native [[escherichia-coli]] promoters (p. 6) and MPRA datasets paired with a CNN activity predictor (p. 5) ([[kim-2026-genai-synbio]]); "the diversity of natural protein sequences" ([[wu-2026-food-enzymes]] §4, p. 12); not stated in [[xiao-2025-ml-omics]] (§5.2, p. 11). [[du-2024-synthetic-promoter]] trains its WGAN on the same four promoter benchmarks as the diffusion models (pp. 3–4) |
| Performance | not quantified in [[kim-2026-genai-synbio]] (pp. 5–8). In [[wu-2026-food-enzymes]], "Twenty-four percent of the malate dehydrogenase variants produced by this model were soluble and showed malate dehydrogenase catalytic activity under in vitro test conditions, including highly mutated variants with up to 106 amino acid substitutions" (§4, p. 12). Not quantified in [[xiao-2025-ml-omics]] (§5.2, p. 11). [[du-2024-synthetic-promoter]] quantifies the GAN's *deficit* rather than its output: lowest of the compared models on [[gc-content]] divergence and on 6-mer [[k-mer-frequency]] correlation across all four benchmarks, lowest and least stable intra-sample [[edit-distance]] over 60 epochs, and beaten on 34 of 36 motif pairs in the signal-decoupling simulation (pp. 4–6; Figs 2D–2F, p. 5; Fig. 3A, p. 7) |
| Validation details | both; the two newest sources add no experiment — [[shi-2026-ai-enzyme-engineering]] restates the [[proteingan]] malate-dehydrogenase case without an assay (§3.2.3, p. 6) and [[ren-2026-protein-generation]] validates its GAN module by distributional metrics only (Table 1, p. 10). [[kim-2026-genai-synbio]]: GAN-designed promoters validated in [[escherichia-coli]] (p. 6), toehold switches "outperformed training-set sequences when tested in E. coli" (p. 8), 5′ UTR fragments "enhanced translation of a gene-editing enzyme in human cells" (p. 5), [[deepseed]] promoters validated in *E. coli* and human cells (p. 6). [[wu-2026-food-enzymes]]: [[proteingan]] variants tested in vitro (§4, p. 12). [[xiao-2025-ml-omics]]: no validation reported for its one GAN mention (§5.2, p. 11). [[du-2024-synthetic-promoter]] builds no WGAN design; its WGAN is evaluated computationally only, and the *in vivo* test went to the diffusion model instead (p. 7; ingest observation) |
| Code or weights | not stated in five of the six sources. [[du-2024-synthetic-promoter]] gives code for its WGAN at WangLabTHU/Deep_promoter and inside [[gpro]] (key resources table, p. 11) |
| Source wording | "A pioneering study employed a Wasserstein GAN (WGAN) trained on native E. coli promoters to generate synthetic variants with tunable expression strengths, which were validated in E. coli" ([[kim-2026-genai-synbio]] p. 6). "Early continuous-space generative models, such as generative adversarial networks struggled with this dual requirement due to mode collapse and the inherent difficulty of modeling high-dimensional physical constraints" ([[wu-2026-food-enzymes]] §3.3.2, p. 10). "advancements such as Generative Adversarial Networks (GANs) for augmenting food image data sets" ([[xiao-2025-ml-omics]] §5.2, p. 11). "existing GANs have many drawbacks, including difficulty in converging, mode collapse"; "we still encountered mode collapse during the training process, where every sequence resembled a same pattern like "AAA … AAA"" ([[du-2024-synthetic-promoter]] §INTRODUCTION, p. 2; p. 6) |
| Classification rationale | `GenAI` (adversarial sampling of new samples) and `Deep Learning` (both networks are neural). [[kim-2026-genai-synbio]] lists GANs as one of the four deep generative model families (Fig. 2, p. 3), [[wu-2026-food-enzymes]] calls them "continuous-space generative models" (§3.3.2, p. 10) and [[xiao-2025-ml-omics]] uses them generatively for data augmentation (§5.2, p. 11) (unambiguous). `validation: both` because designs from [[kim-2026-genai-synbio]] (pp. 5, 6, 8) and [[wu-2026-food-enzymes]] (§4, p. 12) were tested experimentally while much of the reported work is model performance only (ingest inference). `code_or_weights_available: code only` since [[du-2024-synthetic-promoter]] gives its WGAN at WangLabTHU/Deep_promoter and inside [[gpro]] (key resources table, p. 11); the five earlier sources mention none (synthesis of the citations above). [[du-2024-synthetic-promoter]] does not change the classification; it supplies the first measured account on this page of the mode collapse the other sources assert (ingest observation) |
| Sources reviewed | [[kim-2026-genai-synbio]], [[wu-2026-food-enzymes]], [[xiao-2025-ml-omics]], [[shi-2026-ai-enzyme-engineering]], [[ren-2026-protein-generation]], [[du-2024-synthetic-promoter]] |

## Key Details

Six sources, and they divide sharply: one review credits GANs with most of its own experimentally
validated designs ([[kim-2026-genai-synbio]] pp. 5–8), while the one source that built and measured
one reports it collapsing ([[du-2024-synthetic-promoter]] p. 6). Grouped by theme rather than by
source (§6.3); every bullet cites the source it comes from.

### Experimentally validated designs

- GANs carry most of [[kim-2026-genai-synbio]]'s *experimentally validated* nucleic-acid design results
  (pp. 5–8):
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
  elements and was validated in *E. coli* and human cells ([[kim-2026-genai-synbio]] p. 6).

### For protein sequences, not structures

- **The objective, named:** [[proteingan]] "employs a self-attention-based GAN to learn the diversity of
  natural protein sequences. By playing a 'minimax game' between a generator and a discriminator, it
  creates new, highly diverse sequence variants that maintain the physical properties required for
  folding" ([[shi-2026-ai-enzyme-engineering]] §4.3, p. 9).
- **Its niche there is sequence, not structure:** the GAN subsection is titled "Expanding Sequence Space
  with Generative Adversarial Networks" ([[shi-2026-ai-enzyme-engineering]] §3.2.3, p. 6), and Table 4
  gives ProteinGAN the application "sequence space expansion" (p. 10) — consistent with
  [[wu-2026-food-enzymes]]'s placement of GANs on the sequence side and its reservations about
  continuous-space structure generation (ingest observation).
- The earliest work [[ren-2026-protein-generation]] cites for generative protein design is also a GAN:
  an "unconditional GAN for generating the malate dehydrogenase (MDH) enzyme" (§Introduction, p. 1).
  See [[malate-dehydrogenase]], [[proteingan]].
- **Two of that paper's four baselines are GANs**, and both are benchmarked rather than described
  approvingly: [[proteogan]], "A conditional GAN tailored for the functional design of proteins,
  utilizing hierarchical GO annotations", and [[oplgan]], an unconditional one-per-label design
  ([[ren-2026-protein-generation]] §Comparative analysis, pp. 7–8). See [[gene-ontology]].
- **The one-per-label experiment tests conditioning itself:** training 50 separate unconditional GANs
  "allows us to evaluate whether training 50 distinct models could be an alternative to employing a
  conditioning mechanism" ([[ren-2026-protein-generation]] §Comparative analysis, p. 7). It came second
  of five on both headline metrics, close behind ProteinRG (Table 1, p. 10).

### Mode collapse, instability and diversity loss

[[du-2024-synthetic-promoter]] is the wiki's only first-hand account of a GAN failing, written by the
group that built it. Citations below are to that source (pp. 2, 4, 6, 14).

- **The GAN in question is the one [[kim-2026-genai-synbio]] calls "a pioneering study"** — a WGAN
  trained on native *E. coli* promoters (that review, p. 6). This source is by the same laboratory and
  cites that work as its own reference 6; its whole premise is that the WGAN approach has a defect the
  review's one-line summary does not carry (ingest observation).
- **The defect, stated plainly:** "existing GANs have many drawbacks, including difficulty in
  converging, mode collapse" and "unstable generation performance. These bring challenges in
  practical application, without determining relevant parameters through series of pre-experiments,
  promoters generated by GANs may not have the desired functionality and performance"
  (§INTRODUCTION, p. 2). See [[mode-collapse]].
- **The standard remedies were already in place and did not hold.** "Previous promoter generation
  approach with WGAN employed Wasserstein distance, gradient penalty, and residual block to address
  this issue, but we still encountered mode collapse during the training process, where every sequence
  resembled a same pattern like "AAA … AAA"" (p. 6).
- **The practical consequence is visible in the experimental design.** WGAN is trained for **12**
  epochs here against 100 for both diffusion models, "since higher training epochs might lead to mode
  collapse and unstable output" (p. 4) — the comparison is run with the GAN deliberately stopped
  early, which is itself the finding (ingest observation).
- **Measured, not asserted.** Across a 60-epoch sweep WGAN's intra-sample [[edit-distance]] starts far
  below the diffusion models, climbs steeply to about epoch 6, then oscillates and never catches up;
  "WGAN sometimes even suffers from significant diversity loss, which is strongly attributed to
  intrinsic mode collapse in GAN models" (p. 6; Fig. 3A, p. 7). It also loses the [[gc-content]]
  comparison at every length and badly at 1,000 bp, and the 6-mer [[k-mer-frequency]] comparison at
  all four (Figs 2D–2E, p. 5), and it is beaten on 34 of 36 motif pairs in the decoupling simulation
  (p. 6).
- **It is still a working baseline.** Despite all of the above, the WGAN was trained, sampled and
  scored on all four benchmarks and is implemented in the same package as the winner (p. 4;
  [[gpro]]). The claim is that it is unreliable, not that it does not work (ingest observation).
- **An independent benchmark finds the same weakness in proteins.** OpLGAN and ProteoGAN are grouped
  with ProGen as methods that "produce sequences with significantly lower diversity", with average
  entropy differences of −0.062 and −0.010 against real sequences ([[ren-2026-protein-generation]]
  §Comparative analysis, p. 8; Table 1, p. 10).
- [[wu-2026-food-enzymes]] criticises GANs for *structure* generation (mode collapse, high-dimensional
  physical constraints) while its strongest generative evidence, [[proteingan]], is a GAN generating
  *sequences*. [[kim-2026-genai-synbio]] adds a fourth task to the picture — nucleic-acid regulatory
  element design — with experimental validation, and again says nothing about structure generation.
  See [[contradictions#gan-limitations-versus-proteingan-success]].

### Superseded in architecture, embedded in practice

- [[kim-2026-genai-synbio]]'s assessment of the early GAN work is that it "established the feasibility
  of generative AI-guided synthetic CRE variant designs but remained confined to functional
  plausibility within isolated elements without capturing long-range or combinatorial dependencies"
  (p. 6).
- It positions GANs as superseded in architecture but not in results: diffusion and flow-matching
  frameworks are "a significant architectural advance", yet "most remain primarily computationally
  validated" ([[kim-2026-genai-synbio]] p. 7), while the GAN work above was tested in cells
  (ingest observation).
- **A second review declines to call them superseded at all.** They are one of "Two primary
  architectures [that] dominate this space", with [[diffusion-model]]s, under the heading of moving
  "beyond screening natural libraries toward 'active creation'" ([[shi-2026-ai-enzyme-engineering]]
  §4.3, p. 9); that review does not repeat [[wu-2026-food-enzymes]]'s verdict that diffusion displaced
  GANs, but presents them as parallel options (ingest observation).
- **The adversarial objective outlives the architecture:** SCUBA-D, a diffusion model,
  "incorporat[es] adversarial losses to minimize data-out-of-distribution errors"
  ([[shi-2026-ai-enzyme-engineering]] §4.3, p. 9).
- **And a GAN sits inside the model that wins its own benchmark.** Module 3 of [[proteinrg]] "use[s] a
  Conditional Wasserstein Generative Adversarial Network (CWGAN) with Gradient Penalty (CWGAN-GP) … in
  the generation of protein sequences", extended with "an auxiliary discriminative classifier capable
  of handling multiple classes" to raise conditional consistency and intra-class diversity
  ([[ren-2026-protein-generation]] §Method, p. 5). The adversarial objective is therefore not displaced
  there but embedded as the final stage of a hierarchy (ingest observation).

### Outside sequence design

- [[xiao-2025-ml-omics]] mentions GANs once, for food-image augmentation — the page's only
  non-sequence use (scan of the six sources on this page; ingest observation).

## Quantitative Data


| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Length of GAN-designed 5′ UTR fragments | 25 or 50 | nt | not stated (human cells) | not stated | MPRA training data; CNN activity predictor in an iterative GAN framework; no other conditions stated | [[kim-2026-genai-synbio]] p. 5 |
| Soluble and catalytically active fraction of [[proteingan]]-generated malate dehydrogenase variants | Twenty-four | % | not stated (host not given) | in vitro | "under in vitro test conditions"; temperature, pH, substrate and time not stated; includes variants with up to 106 amino acid substitutions | [[wu-2026-food-enzymes]] §4, p. 12 |

## Agreements & Contradictions


Register entries that involve this page:

- [[contradictions#gan-limitations-versus-proteingan-success]]: tension; status open

## Relationships


- **is-a** deep generative model, alongside [[variational-autoencoder]], [[diffusion-model]] and
  autoregressive [[transformer]] models
- **used-by** [[deepseed]], [[promodgde]], [[proteingan]]
- **uses** [[convolutional-neural-network]] activity predictors as the fitness signal (pp. 5, 6)
- **contrasts-with** [[diffusion-model]] (said to have overcome GAN mode collapse for structure
  generation)
- **produces** [[promoter]]s, [[enhancer]]s, [[ribosome-binding-site]]s, [[rna-toehold-switch]]es
- **used-by** [[proteinrg]] as its third module (CWGAN-GP), and instantiated as [[proteogan]] and
  [[oplgan]] ([[ren-2026-protein-generation]] §Method, p. 5; §Comparative analysis, pp. 7–8)

## Sources


- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): pp. 5, 6, 7, 8; Fig. 2, p. 3
- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §3.2.3, p. 6; §4.3, p. 9;
  Table 4, p. 10
- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §3.3.2, p. 10; §4, p. 12
- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §5.2, p. 11
- [[ren-2026-protein-generation]] (`11 data scarcity in LLMs.pdf`): §Introduction, p. 1; §Method, p. 5;
  §Comparative analysis, pp. 7–8; Table 1, p. 10
- [[du-2024-synthetic-promoter]] (`15 synthetic promoter e.coli.pdf`): §INTRODUCTION, p. 2; §MDM generates sequences capturing essential biological features of high quality, pp. 4–5; §MDM ensures robustness in sequence generation, p. 6; §MDM decouples the weak signal mixing, p. 6; key resources table, p. 11; §Comparisons of data diversity, p. 14; Figs 2–3, pp. 5, 7
