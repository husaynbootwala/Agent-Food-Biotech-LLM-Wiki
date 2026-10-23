---
title: "Evo 2"
type: entity
category: computational-model
aliases: ["Evo2"]
sources: [kim-2026-genai-synbio]
model_class: [GenAI]
validation: both
code_or_weights_available: Not stated
created: 2026-10-22
updated: 2026-10-22
---

# Evo 2

**Definition:** A generative [[genomic-foundation-model]] that extends [[evo]] "through large-scale
pretraining across bacteria, archaea, phages, and diverse eukaryotes, with context lengths reaching one
million bases", generating genome- and chromosome-scale sequences and integrating regulatory and
epigenetic predictors ([[kim-2026-genai-synbio]] p. 9).

## Profile

| Field | Value |
|---|---|
| Architecture | not stated; described as a generative genomic foundation model extending [[evo]], with integrated regulatory and epigenetic predictors (p. 9) |
| Task | genome- and chromosome-scale de novo sequence design across prokaryotic and eukaryotic systems, with positional control of chromatin accessibility within regulatory regions (p. 9) |
| Inputs | DNA sequence at single-nucleotide resolution, with context lengths reaching one million bases; generation was "unconstrained" in the reported demonstrations (p. 9) |
| Outputs | complete human mitochondrial genomes (∼16 kb), minimal bacterial genomes (∼580 kb) and entire yeast chromosomes (∼330 kb) (p. 9); fine-tuned, also phage genome designs of ∼5.4 kb (p. 9) |
| Training data | genomes of bacteria, archaea, phages and diverse eukaryotes; no dataset names or sizes are given (p. 9) |
| Performance | the generated genomes and chromosomes each exhibit "in silico similarity to natural counterparts"; no similarity metric or value is given (p. 9) |
| Validation details | in silico for the genome- and chromosome-scale generation ("in silico similarity to natural counterparts", p. 9). Experimental for the phage work, where Evo and [[evo]] fine-tuned on bacteriophage templates yielded 285 of 302 genomes successfully synthesized and assembled and 16 viable novel phages with distinct host specificities in [[escherichia-coli]] (p. 9); the perspective attributes that result to both models jointly and states no conditions or replicate counts |
| Code or weights | not stated in this source |
| Source wording | "Evo 2 extends this framework through large-scale pretraining across bacteria, archaea, phages, and diverse eukaryotes, with context lengths reaching one million bases. … Demonstrations include unconstrained generation of complete human mitochondrial genomes (∼16 kb), minimal bacterial genomes (∼580 kb), and entire yeast chromosomes (∼330 kb), each exhibiting in silico similarity to natural counterparts. Evo 2 further integrates regulatory and epigenetic predictors, enabling positional control of chromatin accessibility within regulatory regions and illustrating the emerging potential of generative epigenetic modeling." (p. 9; quoted with the superscript reference markers removed) |
| Classification rationale | `GenAI`: a pre-trained generative sequence model that samples genome- and chromosome-length DNA (p. 9). `both`: the genome-scale demonstrations are in silico only, while the fine-tuned phage designs were experimentally synthesized, assembled and tested for viability (p. 9) (ingest inference on scope of the `validation` value) |

## Key Details

### In [[kim-2026-genai-synbio]] (§AI-guided design of synthetic genomes, p. 9)

- The perspective lists Evo 2 and [[evo]] as its representative examples of generative genomic
  foundation models, which it says enable "the de novo construction of genomes with coherent architecture
  and functional potential" ([[kim-2026-genai-synbio]] p. 9).
- The stated advance over Evo is breadth and length: pretraining across bacteria, archaea, phages and
  diverse eukaryotes, and context lengths reaching one million bases, which "broadens generative modeling
  from prokaryotic to eukaryotic systems" (p. 9).
- Three unconstrained generation demonstrations are reported — human mitochondrial genomes, minimal
  bacterial genomes and entire yeast chromosomes — each judged only by in silico similarity to natural
  counterparts (p. 9); see Quantitative Data.
- Beyond sequence, it "integrates regulatory and epigenetic predictors, … enabling positional control of
  chromatin accessibility within regulatory regions", which the perspective calls "the emerging potential
  of generative epigenetic modeling" (p. 9).
- **Phage genomes (jointly with [[evo]]).** "Evo and Evo 2 were recently fine-tuned on bacteriophage
  templates to design phage genomes (∼5.4 kb). Experimental validation confirmed successful synthesis and
  assembly of 285 of 302 designed genomes, with 16 novel phages exhibiting viability and distinct host
  specificities in E. coli." (p. 9; superscript reference marker removed). The perspective does not say
  which model produced which design.
- The perspective's own caveat for the field: current models have yet to reconcile fine-grained
  regulatory codes with long-range interactions, and "many synthetic sequences, while statistically
  coherent, still lack complete biological functionality"; validated success so far is limited to short
  phage genomes (pp. 9–10).
- All of the above is reported second-hand: this is a Perspective citing primary studies, and it gives no
  experimental conditions and no replicate counts for any of these results (pp. 9–10).

> [!contradiction] Figure 4B genome-design scope versus text
> Figure 4B lines up eight host types under a "Genome-scale DNA" arrow with no mark separating designed
> from undesigned ([[kim-2026-genai-synbio]] Fig. 4B, p. 8; image), while the text confines validated
> success to short phage genomes and calls the in silico genome- and chromosome-scale sequences
> similar to natural ones only in silico (pp. 9–10).
> See [[contradictions#figure-4b-genome-design-scope-versus-text]].

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Context length | one million | bases | n/a (model) | in silico | pre-trained across bacteria, archaea, phages and diverse eukaryotes; no dataset size stated | [[kim-2026-genai-synbio]] p. 9 |
| Size of generated complete mitochondrial genomes | ∼16 | kb | human (mitochondrial) | in silico | unconstrained generation; in silico similarity only, metric not stated | [[kim-2026-genai-synbio]] p. 9 |
| Size of generated minimal bacterial genomes | ∼580 | kb | not stated (bacterial) | in silico | unconstrained generation; in silico similarity only, metric not stated | [[kim-2026-genai-synbio]] p. 9 |
| Size of generated entire yeast chromosomes | ∼330 | kb | yeast; species not stated | in silico | unconstrained generation; in silico similarity only, metric not stated | [[kim-2026-genai-synbio]] p. 9 |
| Size of designed phage genomes (Evo 2 and [[evo]] fine-tuned on bacteriophage templates) | ∼5.4 | kb | bacteriophage; host [[escherichia-coli]] | not stated | fine-tuning data, design count per model and assembly method not stated | [[kim-2026-genai-synbio]] p. 9 |
| Designed phage genomes successfully synthesized and assembled | 285 of 302 | genomes | bacteriophage; host [[escherichia-coli]] | not stated | assembly method and success criteria not stated | [[kim-2026-genai-synbio]] p. 9 |
| Viable novel phages obtained | 16 | phages | bacteriophage; host [[escherichia-coli]] | not stated | "distinct host specificities"; not further quantified | [[kim-2026-genai-synbio]] p. 9 |

Every value above is second-hand: the perspective reports it from a cited primary study and states no
experimental conditions.

## Agreements & Contradictions

Register entries that involve this page:

- [[contradictions#figure-4b-genome-design-scope-versus-text]]: contradiction (within one source)
  (minor); status open

## Relationships

- **is-a** [[genomic-foundation-model]]
- **successor-of** [[evo]]
- **extends** [[evo]] (broader pretraining; context length from 131 kb to one million bases, p. 9)
- **produces** [[synthetic-genome]]s and chromosome-scale sequences (fine-tuned, also phage genomes)
- **trained-on** bacterial, archaeal, phage and eukaryotic genomes (datasets not named)
- **uses** [[generative-ai]] at genome scale, with integrated regulatory and epigenetic predictors
- **used-in-process** genome-scale design in [[synthetic-biology]]
- **validated-by** phage synthesis, assembly and viability testing in [[escherichia-coli]]
  (jointly attributed with [[evo]], p. 9)

## Sources

- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): §AI-guided design of synthetic genomes, pp. 9–10
