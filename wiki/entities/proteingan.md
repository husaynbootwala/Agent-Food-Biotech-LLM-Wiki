---
title: "ProteinGAN"
type: entity
category: computational-model
aliases: []
sources: [wu-2026-food-enzymes]
model_class: [GenAI]
validation: both
code_or_weights_available: Not stated
created: 2026-10-16
updated: 2026-10-23
---

# ProteinGAN

**Definition:** A generative adversarial model that learns the diversity of natural protein sequences and
generates functional ones; the review's main experimentally validated case of generative sequence design
([[wu-2026-food-enzymes]] §4, p. 12).

## Profile

| Field | Value |
|---|---|
| Architecture | generative adversarial network: a generator produces sequences from random vectors and a discriminator judges them against natural sequences (§4, p. 12; Fig. 7, p. 11) |
| Task | generate functional protein sequences; used in food enzyme design (§4, p. 12) |
| Inputs | random vectors, with natural protein sequences as the training distribution (Fig. 7, p. 11) |
| Outputs | generated protein sequences (Fig. 7, p. 11) |
| Training data | natural protein sequences; the specific dataset is not stated (§4, p. 12) |
| Performance | 24% of generated [[malate-dehydrogenase]] variants were soluble and catalytically active, including variants with up to 106 substitutions (§4, p. 12) |
| Validation details | in vitro testing of solubility and catalytic activity of generated variants (§4, p. 12) |
| Code or weights | not stated in this source |
| Source wording | "ProteinGAN has been successfully used in the design of food enzymes, by learning the diversity of natural protein sequences and generating functional protein sequences" (§4, p. 12) |
| Classification rationale | `GenAI`: an adversarial generative model producing novel sequences, which the review groups with ProtGPT2 and diffusion models (§4, p. 12) |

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

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Generated variants soluble and catalytically active | 24 | % | n/a (designed sequences) | in vitro | in vitro test conditions; not stated | [[wu-2026-food-enzymes]] §4, p. 12 |
| Substitutions tolerated in active variants | up to 106 | substitutions | n/a (designed sequences) | in vitro | the substituted variants were among those "soluble and showed malate dehydrogenase catalytic activity under in vitro test conditions"; conditions not stated | [[wu-2026-food-enzymes]] §4, p. 12 |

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
- **contrasts-with** [[adaptive-protein-tokenizer]] (sequence generation versus structure tokenisation)

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §3.3.2, p. 10; §4, p. 12; Fig. 7, p. 11
