---
title: "Evo"
type: entity
category: computational-model
aliases: []
sources: [kim-2026-genai-synbio, shi-2026-ai-enzyme-engineering]
model_class: [GenAI]
validation: both
code_or_weights_available: Not stated
created: 2026-10-22
updated: 2026-10-26
---

# Evo

**Definition:** A generative [[genomic-foundation-model]] "pre-trained on extensive collections of
prokaryotic and phage genomes, achieving a context length of 131 kb", which generated contiguous DNA
"exceeding 1 megabase (Mb)" and produced synthetic minimal bacterial genomes of ∼580 kb in silico
([[kim-2026-genai-synbio]] p. 9).

## Profile

| Field | Value |
|---|---|
| Architecture | not stated by [[kim-2026-genai-synbio]]; described only as a generative genomic foundation model, i.e. a genomic language model (p. 9). (ingest observation) that perspective's Evo reference is also one of the three references cited for the "Hyena and StripedHyena" long-context architectures, but the text never says which architecture Evo uses (p. 9). [[shi-2026-ai-enzyme-engineering]] names it as "a long-context convolutional architecture" (§4.2, p. 9) |
| Task | genome-scale sequence modelling and de novo genome design; also cross-modal prediction across DNA, RNA and protein levels ([[kim-2026-genai-synbio]] p. 9). [[shi-2026-ai-enzyme-engineering]] frames the same capability from the enzyme side: it "extends this to the genome scale … to model the interplay between DNA, RNA, and proteins", enabling "the design of not just individual enzymes, but entire metabolic pathways and regulatory circuits" (§4.2, p. 9; §5.3, p. 11) |
| Inputs | DNA sequence at single-nucleotide resolution, up to a 131 kb context; no explicit coding-sequence annotations were supplied (p. 9) |
| Outputs | contiguous DNA sequences exceeding 1 Mb, including synthetic minimal bacterial genomes of ∼580 kb (p. 9); fine-tuned, also phage genome designs of ∼5.4 kb (p. 9) |
| Training data | "extensive collections of prokaryotic and phage genomes"; no dataset names or sizes are given (p. 9) |
| Performance | generated genomes "recapitulated large-scale organization, coding density, and sequence patterns comparable to natural genomes in silico", but "lacked fine-grained regulatory features, such as conserved marker genes and rRNA operons" (p. 9). Cross-modal predictive performance across DNA, RNA and protein is asserted but not quantified (p. 9) |
| Validation details | mixed. In silico only for the genome-generation result: the sequences "remain to be experimentally validated" (p. 9). Experimental for the phage work: "Evo and Evo 2 were recently fine-tuned on bacteriophage templates to design phage genomes (∼5.4 kb). Experimental validation confirmed successful synthesis and assembly of 285 of 302 designed genomes, with 16 novel phages exhibiting viability and distinct host specificities in E. coli." (p. 9); the perspective attributes that result to Evo and [[evo-2]] jointly and states no conditions or replicate counts |
| Code or weights | not stated in either source |
| Source wording | "Evo was pre-trained on extensive collections of prokaryotic and phage genomes, achieving a context length of 131 kb. Without explicit coding-sequence annotations, Evo demonstrated cross-modal predictive performance across DNA, RNA, and protein levels, extending these capabilities to de novo genome design. The model generated contiguous DNA sequences exceeding 1 megabase (Mb), producing synthetic minimal bacterial genomes (∼580 kb) that recapitulated large-scale organization, coding density, and sequence patterns comparable to natural genomes in silico. … the resulting sequences lacked fine-grained regulatory features, such as conserved marker genes and rRNA operons, and remain to be experimentally validated." (p. 9; quoted with the superscript reference markers removed) |
| Classification rationale | `GenAI`: a pre-trained generative sequence model that samples new genome-length DNA ([[kim-2026-genai-synbio]] p. 9); [[shi-2026-ai-enzyme-engineering]] likewise groups it with the milestone generative PLMs (§4.2, p. 9). `both`: the genome-scale generation is in silico only — the perspective states those sequences "remain to be experimentally validated" (p. 9) — while the phage genomes designed by Evo and [[evo-2]] fine-tuned on bacteriophage templates were experimentally synthesized, assembled and tested for viability in E. coli (p. 9). The phage result is attributed to both models jointly, so it counts for this page as well (ingest inference on scope of the `validation` value) |
| Sources reviewed | [[kim-2026-genai-synbio]], [[shi-2026-ai-enzyme-engineering]] |

## Key Details

### In [[kim-2026-genai-synbio]] (§AI-guided design of synthetic genomes, p. 9)

- The perspective lists Evo and [[evo-2]] as its representative examples of generative genomic
  foundation models, which it presents as "a major advance for synthetic biology by enabling the de novo
  construction of genomes with coherent architecture and functional potential"
  ([[kim-2026-genai-synbio]] p. 9).
- Context: it says most GFMs "adopt transformer-based BERT architectures trained with MLM objectives"
  (see [[transformer]]) and focus on predictive and annotation tasks rather than generative objectives;
  generative GFMs are set apart from those (p. 9).
- No coding-sequence annotations were needed: from raw sequence alone, Evo is reported to show
  cross-modal predictive performance across DNA, RNA and protein levels, which the perspective says it
  extended into de novo genome design (p. 9).
- The genome-scale result is a milestone with a stated gap: large-scale organization, coding density and
  sequence patterns are reproduced, but conserved marker genes and rRNA operons are missing, and the
  sequences are unvalidated experimentally (p. 9).
- **Phage genomes (jointly with [[evo-2]]).** "Evo and Evo 2 were recently fine-tuned on bacteriophage
  templates to design phage genomes (∼5.4 kb). Experimental validation confirmed successful synthesis and
  assembly of 285 of 302 designed genomes, with 16 novel phages exhibiting viability and distinct host
  specificities in E. coli." (p. 9; superscript reference marker removed). The perspective does not say
  which model produced which design.
- Later in the same section: "While short synthetic bacteriophage genomes have been successfully designed
  and validated, … comparable success with larger and more complex prokaryotic or eukaryotic genomes has
  yet to be achieved" (p. 10).
- All of the above is reported second-hand: this is a Perspective citing primary studies, and it gives no
  experimental conditions and no replicate counts for any of these results (pp. 9–10).

> [!contradiction] Figure 4B genome-design scope versus text
> Figure 4B lines up eight host types under a "Genome-scale DNA" arrow with no mark separating designed
> from undesigned ([[kim-2026-genai-synbio]] Fig. 4B, p. 8; image), while the text confines validated
> success to short phage genomes and calls the in silico bacterial genomes unvalidated (pp. 9–10).
> See [[contradictions#figure-4b-genome-design-scope-versus-text]].

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Context length | 131 | kb | n/a (model) | in silico | pre-trained on prokaryotic and phage genomes; no dataset size stated | [[kim-2026-genai-synbio]] p. 9 |
| Longest contiguous DNA sequence generated | exceeding 1 | Mb | n/a (model) | in silico | no experimental validation | [[kim-2026-genai-synbio]] p. 9 |
| Size of generated synthetic minimal bacterial genomes | ∼580 | kb | not stated (bacterial) | in silico | recapitulated large-scale organization, coding density and sequence patterns; lacked conserved marker genes and rRNA operons | [[kim-2026-genai-synbio]] p. 9 |
| Size of designed phage genomes (Evo and [[evo-2]] fine-tuned on bacteriophage templates) | ∼5.4 | kb | bacteriophage; host [[escherichia-coli]] | not stated | fine-tuning data, design count per model and assembly method not stated | [[kim-2026-genai-synbio]] p. 9 |
| Designed phage genomes successfully synthesized and assembled | 285 of 302 | genomes | bacteriophage; host [[escherichia-coli]] | not stated | assembly method and success criteria not stated | [[kim-2026-genai-synbio]] p. 9 |
| Viable novel phages obtained | 16 | phages | bacteriophage; host [[escherichia-coli]] | not stated | "distinct host specificities"; not further quantified | [[kim-2026-genai-synbio]] p. 9 |

Every value above is second-hand: the perspective reports it from a cited primary study and states no
experimental conditions.

## Agreements & Contradictions

Register entries that involve this page:

- [[contradictions#figure-4b-genome-design-scope-versus-text]]: contradiction (within one source)
  (minor); status open

### In [[shi-2026-ai-enzyme-engineering]] (§4.2, p. 9; §5.3, p. 11)

- **Named with ESM3 as a milestone PLM**, and given the architecture the earlier source left open: "Evo
  extends this to the genome scale, using a long-context convolutional architecture to model the
  interplay between DNA, RNA, and proteins" (§4.2, p. 9). See [[convolutional-neural-network]].
- **Why an enzyme review cares about a genome model:** it is the route from single catalysts to
  pathways — "the expansion of modeling to the genomic scale with tools like Evo enables the design of
  not just individual enzymes, but entire metabolic pathways and regulatory circuits" (§5.3, p. 11),
  which the review ties to its [[virtual-cell]] outlook.
- No genome-design result, context length or validation is reported here; the review cites Evo only for
  the capability (ingest observation).

## Relationships

- **is-a** [[genomic-foundation-model]]
- **predecessor-of** [[evo-2]]
- **produces** [[synthetic-genome]]s (minimal bacterial genomes; fine-tuned, phage genomes)
- **trained-on** prokaryotic and phage genome collections (datasets not named)
- **uses** [[generative-ai]] at genome scale
- **used-in-process** genome-scale design in [[synthetic-biology]]
- **validated-by** phage synthesis, assembly and viability testing in [[escherichia-coli]]
  (jointly attributed with [[evo-2]], p. 9)

## Sources

- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): §AI-guided design of synthetic genomes, pp. 9–10
- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §4.2, p. 9; §5.3, p. 11
