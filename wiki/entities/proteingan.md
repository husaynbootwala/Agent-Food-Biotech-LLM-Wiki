---
title: "ProteinGAN"
type: entity
category: computational-model
aliases: []
sources: [wu-2026-food-enzymes, shi-2026-ai-enzyme-engineering, ren-2026-protein-generation]
model_class: [GenAI]
validation: both
code_or_weights_available: Not stated
created: 2026-10-16
updated: 2026-10-26
---

# ProteinGAN

**Definition:** A generative adversarial model that learns the diversity of natural protein sequences and
generates functional ones; the review's main experimentally validated case of generative sequence design
([[wu-2026-food-enzymes]] §4, p. 12).

## Profile

| Field | Value |
|---|---|
| Architecture | generative adversarial network: a generator produces sequences from random vectors and a discriminator judges them against natural sequences ([[wu-2026-food-enzymes]] §4, p. 12; Fig. 7, p. 11). [[shi-2026-ai-enzyme-engineering]] adds the attention mechanism and the training game: it "employs a self-attention-based GAN" that works "By playing a 'minimax game' between a generator and a discriminator" (§4.3, p. 9), tabulated as a "self-attention GAN" (Table 4, p. 10) |
| Task | generate functional protein sequences; used in food enzyme design ([[wu-2026-food-enzymes]] §4, p. 12); "sequence space expansion", creating "variants that are far from natural sequences but maintain similar physical properties" ([[shi-2026-ai-enzyme-engineering]] §3.2.3, p. 6; Table 4, p. 10) |
| Inputs | random vectors, with natural protein sequences as the training distribution ([[wu-2026-food-enzymes]] Fig. 7, p. 11); "the multidimensional amino-acid sequence space" ([[shi-2026-ai-enzyme-engineering]] §3.2.3, p. 6) |
| Outputs | generated protein sequences ([[wu-2026-food-enzymes]] Fig. 7, p. 11; [[shi-2026-ai-enzyme-engineering]] §3.2.3, p. 6) |
| Training data | natural protein sequences; the specific dataset is not stated in any of the three sources ([[wu-2026-food-enzymes]] §4, p. 12; [[shi-2026-ai-enzyme-engineering]] §3.2.3, p. 6) |
| Performance | 24% of generated [[malate-dehydrogenase]] variants were soluble and catalytically active, including variants with up to 106 substitutions ([[wu-2026-food-enzymes]] §4, p. 12). [[shi-2026-ai-enzyme-engineering]] reports the same MDH work differently: active variants "with nearly 100 mutations relative to the closest natural homologue", with no success rate (§3.2.3, p. 6) |
| Validation details | in vitro testing of solubility and catalytic activity of generated variants ([[wu-2026-food-enzymes]] §4, p. 12); [[shi-2026-ai-enzyme-engineering]] states only that the variants were active, with no assay or conditions (§3.2.3, p. 6) |
| Code or weights | not stated in any of the three sources; [[ren-2026-protein-generation]] cites the work only by reference and describes no implementation (§Introduction, p. 1; ref. 9, p. 11) |
| Source wording | "ProteinGAN has been successfully used in the design of food enzymes, by learning the diversity of natural protein sequences and generating functional protein sequences" ([[wu-2026-food-enzymes]] §4, p. 12). "ProteinGAN learns the multidimensional amino-acid sequence space and generates variants that are far from natural sequences but maintain similar physical properties" ([[shi-2026-ai-enzyme-engineering]] §3.2.3, p. 6) |
| Classification rationale | `GenAI`: an adversarial generative model producing novel sequences, which [[wu-2026-food-enzymes]] groups with ProtGPT2 and diffusion models (§4, p. 12) and [[shi-2026-ai-enzyme-engineering]] files under "design" beside [[rfdiffusion]] and [[proteinmpnn]] (Table 4, p. 10) (unambiguous) |
| Sources reviewed | [[wu-2026-food-enzymes]], [[shi-2026-ai-enzyme-engineering]], [[ren-2026-protein-generation]] (cites it, adds no Profile detail) |

## Key Details

### In [[wu-2026-food-enzymes]] (§4, p. 12; Fig. 7, p. 11)

- The review's point is that generated sequences can be genuinely functional, not merely plausible: a quarter
  of the variants worked, some of them far from any natural sequence (§4, p. 12).
- It belongs to the sequence-based branch of de novo design, opposite the structure-based theozyme-matching
  branch (Fig. 7, p. 11).
- The review places GANs historically before diffusion models, which it says overcame GANs' mode collapse and
  difficulty with high-dimensional physical constraints — although that criticism is made of GANs for
  structure generation, not for the sequence generation that ProteinGAN does
  (§3.3.2, p. 10; §4, p. 12; ingest observation).

### In [[shi-2026-ai-enzyme-engineering]] (§3.2.3, p. 6; §4.3, p. 9; Table 4, p. 10)

- **The mechanism, in that review's words:** it "employs a self-attention-based GAN to learn the
  diversity of natural protein sequences. By playing a 'minimax game' between a generator and a
  discriminator, it creates new, highly diverse sequence variants that maintain the physical properties
  required for folding" (§4.3, p. 9). See [[generative-adversarial-network]], [[transformer]].
- **The same malate dehydrogenase case, read as an evolutionary claim:** ProteinGAN "generated active
  variants with nearly 100 mutations relative to the closest natural homologue, effectively simulating
  millions of years of evolution in a single computational step" (§3.2.3, p. 6).
- **Its role in the review's taxonomy** is the alternative to diffusion: it opens the subsection "Expanding
  Sequence Space with Generative Adversarial Networks", set against [[rfdiffusion]]'s backbone
  generation (§3.2.3, p. 6; Table 4, p. 10).
- This review reports none of the limitations [[wu-2026-food-enzymes]] attributes to GANs — mode
  collapse and high-dimensional physical constraints — so it neither supports nor resolves the tension
  recorded below (ingest observation).

### In [[ren-2026-protein-generation]] (§Introduction, p. 1; ref. 9, p. 11)

- **Cited, but not named or benchmarked.** The introduction says "[9] introduced an unconditional GAN
  for generating the malate dehydrogenase (MDH) enzyme" (§Introduction, p. 1). Reference 9 is Repecka
  et al., "Expanding functional protein sequence spaces using generative adversarial networks", *Nat
  Mach Intell* 2021 (p. 11), the paper [[wu-2026-food-enzymes]] cites for ProteinGAN (§4, p. 12; References,
  p. 18), so the unnamed GAN is ProteinGAN (synthesis of the citations above).
- **Not to be confused with [[proteogan]].** The same sentence goes on: "[10] employed a conditional GAN to
  create different functional proteins based on given Gene Ontology (GO) annotations" (§Introduction,
  p. 1). That is ProteoGAN, a different, label-conditioned model, and the one ren-2026 actually benchmarks
  against [[proteinrg]] (§Comparative analysis, p. 8). ProteinGAN is unconditional and is not in that
  comparison (Table 1, p. 10).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Generated variants soluble and catalytically active | 24 | % | n/a (designed sequences) | in vitro | in vitro test conditions; not stated | [[wu-2026-food-enzymes]] §4, p. 12 |
| Substitutions tolerated in active variants | up to 106 | substitutions | n/a (designed sequences) | in vitro | the substituted variants were among those "soluble and showed malate dehydrogenase catalytic activity under in vitro test conditions"; conditions not stated | [[wu-2026-food-enzymes]] §4, p. 12 |
| Mutations in active variants, relative to the closest natural homologue | nearly 100 | mutations | n/a (designed sequences) | in vitro | same malate dehydrogenase work, reported without a success rate | [[shi-2026-ai-enzyme-engineering]] §3.2.3, p. 6 |

The last two rows describe the same study at different precision: [[wu-2026-food-enzymes]] prints "up to
106 substitutions", [[shi-2026-ai-enzyme-engineering]] "nearly 100 mutations relative to the closest
natural homologue". Neither states the other's framing, so both are recorded as printed (ingest
observation).

> [!tension] GAN limitations versus ProteinGAN's success
> [[wu-2026-food-enzymes]] says generative adversarial networks struggled with mode collapse and
> high-dimensional physical constraints (§3.3.2, p. 10), yet presents ProteinGAN as its strongest
> generative result (§4, p. 12). The two claims concern structure and sequence generation
> respectively. See [[contradictions#gan-limitations-versus-proteingan-success]].


## Agreements & Contradictions

Register entries that involve this page:
- [[contradictions#gan-limitations-versus-proteingan-success]]: tension (within one source); status open
- [[contradictions#maturity-of-de-novo-protein-design]]: tension; status open

## Relationships

- **produces** [[malate-dehydrogenase]] variants
- **is-a** generative model used in [[de-novo-protein-design]]
- **is-a** [[generative-adversarial-network]], self-attention-based
  ([[shi-2026-ai-enzyme-engineering]] §4.3, p. 9)
- **contrasts-with** [[rfdiffusion]] (sequence-space expansion versus backbone generation)
- **contrasts-with** [[adaptive-protein-tokenizer]] (sequence generation versus structure tokenisation)
- **contrasts-with** [[proteogan]] (a different model with a similar name: unconditional versus
  GO-label-conditioned GAN)

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §3.3.2, p. 10; §4, p. 12; Fig. 7, p. 11;
  References, p. 18
- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §3.2.3, p. 6; §4.3, p. 9;
  Table 4, p. 10
- [[ren-2026-protein-generation]] (`11 data scarcity in LLMs.pdf`): §Introduction, p. 1; §Comparative
  analysis, p. 8; Table 1, p. 10; ref. 9, p. 11
