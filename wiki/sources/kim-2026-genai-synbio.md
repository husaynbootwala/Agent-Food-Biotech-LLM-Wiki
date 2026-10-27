---
title: "Generative AI for synthetic biology: Designing biological parts, circuits, and genomes"
type: source
source_type: paper
aliases: ["Kim et al. 2026", "GenAI for synbio"]
sources: [kim-2026-genai-synbio]
raw_file: "GenAI for synbio.pdf"
authors: [Nayoung Kim, Giuliano De Carluccio, Kehan Zhang, James J. Collins]
year: 2026
venue: "Cell Systems 17, 101533 (February 18, 2026)"
doi: "10.1016/j.cels.2026.101533"
article_type: "Perspective"
created: 2026-10-22
updated: 2026-10-26
---

# Generative AI for synthetic biology: Designing biological parts, circuits, and genomes

**One-line summary:** A perspective arguing that [[generative-ai]] has moved [[synthetic-biology]] from
rule-based design to data-driven forward design, surveyed level by level — de novo proteins
([[rfdiffusion]], [[chroma]], [[progen2]], [[evolvepro]]), RNA elements ([[rhodesign]], [[raptgen]],
[[utr-lm]], [[gemorna]]), DNA regulatory elements ([[deepseed]], [[coda]], [[promodgde]]),
[[synthetic-gene-circuit]]s and [[synthetic-genome]]s ([[evo]], [[evo-2]]) — and concluding that data,
biological context and experimental validation, not model architecture, are the binding constraints
(§Summary, p. 1; §Concluding remarks, p. 10).

**Extraction:** [[extracted/kim-2026-genai-synbio/fulltext.md|full text]] ·
[[extracted/kim-2026-genai-synbio/audit.md|audit]] ·
[[extracted/kim-2026-genai-synbio/gaps.md|gaps]]

## Overview

The perspective's premise is that AI in synthetic biology has shifted "from inference toward creation":
earlier work used supervised models to uncover regulatory logic, whereas deep generative models now learn
latent design principles from high-dimensional data and emit new designs (§Introduction, p. 1). The
article names [[deep-learning]] as the strand of AI it considers "especially transformative" for the
field (§Introduction, p. 1). The
authors frame this as a change of design framework, from the [[design-build-test-learn-cycle]] to a
learn-design-build-test paradigm, "transforming the process from rule-based to data-driven design"
(§Introduction, p. 1). The stated scope is deliberately narrow: AI used "not merely to analyze or predict
but to forward-engineer and create de novo biological parts and systems", with metabolic engineering,
pathway design and retrobiosynthesis explicitly excluded (§Introduction, p. 1).

Five sections then walk up the scale of biological organization — proteins (pp. 2–5), RNA elements
(pp. 5–6), DNA elements (pp. 6–7), modules and circuits (pp. 7–9), genomes (pp. 9–10) — each ending with
an assessment of what is not yet possible. A closing section argues that the field's bottlenecks are
data with functional annotation, models that carry biological context, and scalable experimental
validation (§Next frontiers, p. 10).

The whole 19-page article was read: body text, all four figures label by label, and the reference entries
needed to identify the models the text describes without naming. No supplementary material is cited, and
the article has no data- or code-availability statement
([[extracted/kim-2026-genai-synbio/gaps.md|gaps]] item 5). Every quantitative value in it is second-hand,
reported from a cited primary study without conditions, replicates or validation design.

**Relevance to this wiki's topic.** This is the first source here with no food-biotechnology content of
its own (scan of the source pages; ingest observation): it contains no food, no fermentation and no
food-safety material, and its worked examples are
largely therapeutic. It is in scope through `TOPIC`'s "synthetic biology for food" and "computational and
AI-driven biodesign" clauses — it is the methods-level account of the generative design techniques that
the food-facing sources in this wiki apply to enzymes and peptides. Every page it touches therefore
records it as a methods source, and no claim in it is transferred to a food context that it does not
itself make `(ingest observation)`.

## Key Contributions

- A single framework for generative design across five levels of biological organization — proteins, RNA
  elements, DNA elements, modules and circuits, genomes — organized by
  "sequence-structure-composition-function principles" rather than by model architecture
  (§Summary, p. 1; Fig. 1, p. 2).
- The claim that the field's design framework is shifting from the
  [[design-build-test-learn-cycle]] to learn-design-build-test (§Introduction, p. 1).
- A taxonomy of the generative architectures in use — [[variational-autoencoder]]s,
  [[generative-adversarial-network]]s, autoregressive [[transformer]]s, [[diffusion-model]]s and
  [[flow-matching]] — and of the [[biological-foundation-model]]s built on them
  ([[protein-language-model]]s, [[rna-foundation-model]]s, [[genomic-foundation-model]]s) (Fig. 2, p. 3).
- A level-by-level assessment of maturity: protein design is furthest along, RNA design "comparatively
  underexplored", DNA element design limited by cis-regulatory complexity, circuit-level generative
  design "an ambition not yet fully realized", and genome design validated only for short phage genomes
  (pp. 4, 5, 7, 8, 10).
- The argument that synthetic biology is not only a consumer of generative AI but its supplier of
  training data and validation platforms — "a bidirectional opportunity" (§Next frontiers, p. 10).

## Experimental System

This is a perspective: it reports others' results and performs no experiments. What follows is what it
discusses substantively.

- **Organisms and strains:** [[escherichia-coli]] (the host in which designed promoters, toehold
  switches, transcriptional regulators and phages were validated, pp. 3, 6, 7, 8, 9);
  [[saccharomyces-cerevisiae]] (designed promoters and chromatin-regulator work, pp. 7, 8); human cells
  and mice as validation systems (pp. 3, 4, 5, 6, 8). *Streptococcus pyogenes* is named once, as the
  source of the native Cas9 that [[opencrispr-1]] is compared with (p. 8).
- **Enzymes and proteins:** [[opencrispr-1]] (the named Cas9-like effector generated by a fine-tuned
  [[progen2]], p. 8); [[protein-binder]]s and minibinders generally (pp. 2–4). Lysozyme and RNA
  polymerase appear only as labels inside Fig. 3A and nowhere in the text
  ([[extracted/kim-2026-genai-synbio/gaps.md|gaps]] item 4).
- **Computational models:** [[rfdiffusion]], [[chroma]], [[progen2]], [[esm]], [[evolvepro]],
  [[rhodesign]], [[ribodiffusion]], [[raptgen]], [[utr-lm]], [[gemorna]], [[deepseed]], [[coda]],
  [[promodgde]], [[evo]], [[evo-2]], [[cello]], plus [[proteinmpnn]], [[rosettafold]], [[alphafold2]],
  [[alphafold3]] and [[rosetta]] as supporting tools.
- **Biological parts designed:** [[promoter]]s, [[enhancer]]s, [[cis-regulatory-element]]s,
  [[untranslated-region]]s, [[ribosome-binding-site]]s, [[aptamer]]s, [[ribozyme]]s,
  [[messenger-rna]]s, [[rna-toehold-switch]]es, guide RNAs and whole [[synthetic-genome]]s.

## Conditions & Scale

The article gives no experimental conditions of its own, and almost none for the work it cites: no
temperature, pH, medium, time or replicate count appears anywhere. The scales it does state, per claim:

| Claim | Scale | Conditions as stated |
|---|---|---|
| Protein backbone and binder generation ([[rfdiffusion]], [[chroma]]) | `in silico` then `in vitro` | "in vitro validated folding and binding"; no assay, buffer or temperature given (p. 3) |
| Binder design against immune checkpoint receptors (protein surface fingerprint-based frameworks, refs 58–60) | `not stated` (human cells) | "validated binding demonstrated in human cells" (pp. 2–3) |
| One-shot binder framework ([[protein-binder]]) | `in vitro`, plus animal work | "validated in vitro and in vivo"; species not stated for every example (p. 3) |
| [[evolvepro]] optimization of nucleases, antibodies, RNA polymerases | `not stated` (human cells, mice) | "validated in human cells and mice"; no conditions (p. 4) |
| [[rhodesign]] fluorescent aptamers | `in vitro` | "experimental validation confirming activity"; no assay stated (p. 5) |
| [[ribodiffusion]] regulatory RNAs | `in silico` | "validation is currently limited to in silico folding analyses" (p. 5) |
| [[raptgen]] aptamers | `in vitro` | "retaining high target affinity in vitro"; target not stated (p. 5) |
| [[utr-lm]] 5′ UTRs | `not stated` (human cells) | "modulation of protein expression in human cells" (p. 5) |
| [[gemorna]] mRNAs | `not stated` (mice; cells) | "robust antibody responses in mice vaccinated with COVID-19 mRNAs"; dose, schedule and n not stated (p. 6) |
| [[deepseed]] inducible promoters | `not stated` (E. coli; human cells) | "validated in E. coli and human cells"; inducer not stated (p. 6) |
| [[coda]] cell-type-specific enhancers | `not stated` (human cell lines) | "across multiple human cell lines"; lines not named (p. 7) |
| [[promodgde]] promoters | `not stated` (E. coli; S. cerevisiae) | "over 60% experimental success"; success criterion not defined (p. 7) |
| Cell-type-specific regulatory DNA in DNase I hypersensitive sites | `in silico` | "Validated primarily in silico" (p. 7) |
| [[rna-toehold-switch]] generative design | `not stated` (E. coli) and cell-free | "tested in E. coli"; earlier transfer-learning work "in cell-free assays" (p. 8) |
| [[opencrispr-1]] | `not stated` (human cells) | "functioned effectively in human cells"; "enhanced activity and specificity" not quantified (p. 8) |
| [[evo]] and [[evo-2]] genome generation | `in silico` | sequence generation and in silico similarity only; "remain to be experimentally validated" (p. 9) |
| Phage genome design | `not stated` (E. coli) | "successful synthesis and assembly of 285 of 302 designed genomes, with 16 novel phages exhibiting viability and distinct host specificities in E. coli" (p. 9) |

## Scope & Structure

- **Proteins (pp. 2–5).** Structure-centric design first, all defined in one paragraph on p. 2 that runs
  over onto p. 3: [[inverse-folding]] frameworks ([[proteinmpnn]], LigandMPNN), backbone generation from
  minimal constraints ([[protein-hallucination]]), motif-conditioned reconstruction
  ([[protein-inpainting]]) and surface fingerprint methods, whose binders carry the "validated binding
  demonstrated in human cells" result that closes the paragraph on p. 3 (pp. 2–3). Then
  [[diffusion-model]] and [[flow-matching]] frameworks ([[rfdiffusion]],
  ProteinSGM, [[chroma]], p. 3). Then sequence-centric design through [[protein-language-model]]s
  ([[esm]], [[progen2]], EvoDiff, DPLM) and their use inside in-silico evolution platforms
  ([[evolvepro]]).
- **RNA elements (pp. 5–6).** Why RNA lags proteins (small alphabet, degeneracy, structural flexibility,
  scarce functional data), then structure-driven ([[rhodesign]], [[ribodiffusion]]), sequence-centric
  ([[raptgen]]) and function-guided design, then [[rna-foundation-model]]s ([[utr-lm]], [[gemorna]],
  and the unnamed diffusion-based guide-RNA model its reference entry titles [[rnagenesis]],
  ref. 160, p. 15).
- **DNA elements (pp. 6–7).** [[cis-regulatory-element]] design: early [[generative-adversarial-network]]
  promoter and enhancer work, conditional GANs ([[deepseed]]), discrete diffusion for cell-type-specific
  sequences, predictive-model-guided optimization ([[coda]]) and generation coupled to optimization
  ([[promodgde]]).
- **Modules and circuits (pp. 7–9).** Rule-based automation first ([[cello]], GenoCAD, iBioSim), then
  AI-designed modules ([[rna-toehold-switch]]es, protein switches, gene-editing modules including
  [[opencrispr-1]]), then the gap: circuit-level generative design is "largely unexplored".
- **Genomes (pp. 9–10).** [[genomic-foundation-model]]s from DNABERT-style predictors to generative
  models ([[evo]], [[evo-2]]) and their phage-genome application.
- **Training resources.** Protein design is credited to "large-scale repositories such as
  [[uniprot]] and the Protein Data Bank ([[protein-data-bank]])" (p. 2); RNA work draws on RNAcentral and
  Rfam (p. 5), DNA work on GenBank, RefSeq, the Sequence Read Archive, ENCODE and Roadmap Epigenomics
  (p. 6), and genome work on NCBI-Genome, ENCODE and the Genome Taxonomy Database (p. 9). Fig. 1's box 1
  lists "Public databases and repositories" with the label "e.g., Uniprot, PDB, RNAcentral, NCBI" (Fig. 1, p. 2; image).
- **Next frontiers (p. 10).** Data, models, validation.

## Main Claims

- Generative AI has changed the *kind* of design being done, not just its speed: models "extract design
  principles from large-scale datasets, capturing implicit constraints that govern protein foldability
  and function", beyond rule-based knowledge (p. 2).
- Protein design is the mature case but still narrow: "much work remains focused on model sophistication
  for a limited set of proteins", "High-performing de novo designs remain rare, and experimental
  validation continues to be a bottleneck, often limited to computational or in vitro assessments of
  protein folding, stability, or binding" (p. 4).
- RNA generative design is "comparatively underexplored" and limited to "a few well-characterized
  contexts, such as bacterial RBSs and human UTRs"; data scarcity is "a central bottleneck" (pp. 5, 6).
- For DNA, abundance of data has not translated into scope: current frameworks leave "much of the vast
  regulatory landscapes, spanning a million annotated elements across human and mouse genomes, largely
  unexplored" (p. 6). Predictive-model-guided optimization, "although not explicitly generative", remains
  the most widely adopted effective approach for context-specific regulatory DNA (p. 7).
- Circuits are the clearest gap: "Although current generative AI efforts have enabled the design of
  engineered modules such as sensors and gene-editing systems, circuit-level design remains largely
  unexplored", and generative design of executable circuits is "an ambition not yet fully realized"
  (pp. 7, 8).
- At genome scale, statistical coherence is outrunning biological function: sequences "lacked
  fine-grained regulatory features, such as conserved marker genes and rRNA operons", and "many synthetic
  sequences, while statistically coherent, still lack complete biological functionality" (pp. 9, 10).
- The decisive limit is validation, not generation: "high model scores often correlate poorly with
  in vitro or in vivo performance in biological contexts" and "the absence of ground truths for de novo
  designs complicates assessment through standardized metrics or benchmarking frameworks" (p. 10).

## Quantitative Results

Every value below is reported second-hand from a cited primary study. The article states no organism,
scale or conditions for most of them; `not stated` is used wherever it gives nothing
([[extracted/kim-2026-genai-synbio/gaps.md|gaps]] item 6).

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Length of designed 5′ UTR fragments ([[untranslated-region]]) | 25 or 50 | nt | not stated (human cells) | not stated | MPRA-derived training data; gene-editing enzyme as reporter; no other conditions stated | [[kim-2026-genai-synbio]] p. 5 |
| Experimental success rate of [[promodgde]]-designed [[promoter]]s | over 60 | % | [[escherichia-coli]]; [[saccharomyces-cerevisiae]] | not stated | success criterion, target expression strength and n not stated | [[kim-2026-genai-synbio]] p. 7 |
| Range over which enhancers, repressors and insulators influence expression | up to 100 | kb | not stated | not stated | "vary across environmental conditions, developmental stages, and cell types" | [[kim-2026-genai-synbio]] p. 9 |
| Annotated regulatory elements in human and mouse genomes | a million | elements | human; mouse | not stated | ENCODE and Roadmap Epigenomics consortia | [[kim-2026-genai-synbio]] p. 6 |
| [[evo]] context length | 131 | kb | n/a (model) | in silico | pre-trained on prokaryotic and phage genomes | [[kim-2026-genai-synbio]] p. 9 |
| Longest contiguous DNA generated by [[evo]] | exceeding 1 | Mb | n/a (model) | in silico | no experimental validation | [[kim-2026-genai-synbio]] p. 9 |
| Size of [[evo]]-generated synthetic minimal bacterial genomes | ∼580 | kb | not stated (bacterial) | in silico | recapitulated organization, coding density and sequence patterns; lacked conserved marker genes and rRNA operons | [[kim-2026-genai-synbio]] p. 9 |
| [[evo-2]] context length | one million | bases | n/a (model) | in silico | pre-trained across bacteria, archaea, phages and eukaryotes | [[kim-2026-genai-synbio]] p. 9 |
| Size of [[evo-2]]-generated human mitochondrial genomes | ∼16 | kb | human (mitochondrial) | in silico | unconstrained generation; in silico similarity only | [[kim-2026-genai-synbio]] p. 9 |
| Size of [[evo-2]]-generated minimal bacterial genomes | ∼580 | kb | not stated (bacterial) | in silico | in silico similarity only | [[kim-2026-genai-synbio]] p. 9 |
| Size of [[evo-2]]-generated yeast chromosomes | ∼330 | kb | yeast; species not stated | in silico | in silico similarity only | [[kim-2026-genai-synbio]] p. 9 |
| Size of designed phage genomes | ∼5.4 | kb | bacteriophage; host [[escherichia-coli]] | not stated | [[evo]] and [[evo-2]] fine-tuned on bacteriophage templates | [[kim-2026-genai-synbio]] p. 9 |
| Designed phage genomes successfully synthesized and assembled | 285 of 302 | genomes | bacteriophage; host [[escherichia-coli]] | not stated | assembly method and criteria not stated | [[kim-2026-genai-synbio]] p. 9 |
| Viable novel phages obtained | 16 | phages | bacteriophage; host [[escherichia-coli]] | not stated | "distinct host specificities"; not quantified | [[kim-2026-genai-synbio]] p. 9 |

## Figures & Tables

The article has **no tables** and **no display equations**. All four figures are schematics; none plots
data, so none carries a measured value.

- **Fig. 1** (p. 2): the datasets → generative AI → generative design pipeline, with the
  sequence-structure-composition-function cycle at its centre. Read via: visual, text-layer. →
  [[extracted/kim-2026-genai-synbio/figures/fig-1.md|description]]
- **Fig. 2** (p. 3): architecture schematics for VAEs, GANs, seq2seq encoder-decoder transformers,
  diffusion models and GPTs. Read via: visual, text-layer. →
  [[extracted/kim-2026-genai-synbio/figures/fig-2.md|description]]
- **Fig. 3** (p. 4): the part types being designed — proteins (A), RNA elements (B), DNA elements (C).
  Read via: visual, text-layer. → [[extracted/kim-2026-genai-synbio/figures/fig-3.md|description]]
- **Fig. 4** (p. 8): higher-order systems — modules and circuits (A), synthetic genomes (B). Read via:
  visual, text-layer. → [[extracted/kim-2026-genai-synbio/figures/fig-4.md|description]]

![[extracted/kim-2026-genai-synbio/figures/fig-1.png]]

## Limitations & Open Questions

Stated by the article:

- Data: functionally annotated datasets are scarce, imbalanced and biased; genomic corpora are biased
  "toward reference species and overrepresentation of non-coding or repetitive regions" (pp. 9, 10).
- Models: the explored design space "is still narrow, with many de novo designs showing restricted
  functional performance and limited awareness of biological context" (p. 10).
- Validation: no ground truth for de novo designs, poor correlation between model scores and biological
  performance, and validation that is "indispensable" but not scalable (p. 10).
- Circuits and genomes specifically remain open: joint optimization of circuit topology and module
  assignment is unsolved (p. 9), and genome design is validated only for short phage genomes (p. 10).

Found during ingest:

- The article carries no data- or code-availability statement, so none of its numbers can be traced
  beyond the cited primary paper `(ingest observation)`.
- Fig. 4B lines up eight host types from bacteriophage to humans under "Synthetic genomes" without
  marking which have been achieved; read apart from the text it overstates the field, which states only
  short phage genomes are validated `(ingest observation)`; see
  [[extracted/kim-2026-genai-synbio/gaps.md|gaps]] item 7.
- Four names — ELAVL1, SRSF1, lysozyme and RNA polymerase — appear only inside Fig. 3 and nowhere in the
  text, so the article gives no claim or citation for them `(ingest observation)`.
- The expansion of SELEX on p. 5 is misprinted as "eponential" enrichment; confirmed against a 400 dpi
  rendering, so it is the article's own error and is reproduced verbatim in the extraction
  `(ingest observation)`.

- **Within-source problems** (ingest observation), all in
  [[extracted/kim-2026-genai-synbio/gaps.md|gaps]]: the PDF outline disagrees with the printed headings,
  three bookmarks naming sections differently (item 1); SELEX is expanded with "eponential" for
  "exponential" on p. 5, the slip noted above (item 2); and ELAVL1 and SRSF1 appear only inside Fig. 3B,
  with no context, citation or claim anywhere in the body or caption (item 3).

## Entities

- [[generative-ai]]: concept, the subject of the perspective
- [[synthetic-biology]]: concept, the field being reshaped
- [[design-build-test-learn-cycle]]: concept, the design framework said to be giving way to LDBT
- [[biological-foundation-model]]: concept, pre-trained models providing priors for generative design
- [[rna-foundation-model]]: concept, the RNA case
- [[genomic-foundation-model]]: concept, the genome case
- [[synthetic-gene-circuit]]: concept, the module/circuit level
- [[synthetic-genome]]: concept, the genome level
- [[protein-binder]]: concept, the most-validated class of designed protein
- [[cis-regulatory-element]]: gene-protein, the DNA design target class
- [[variational-autoencoder]], [[generative-adversarial-network]], [[diffusion-model]],
  [[flow-matching]], [[transformer]], [[generative-pre-trained-transformer]]: computational-model, the
  architecture taxonomy of Fig. 2
- [[active-learning]]: computational-model, used to prioritize experiments
- [[rfdiffusion]], [[chroma]], [[progen2]], [[esm]], [[evolvepro]]: computational-model, protein design
- [[rhodesign]], [[ribodiffusion]], [[raptgen]], [[utr-lm]], [[gemorna]]: computational-model, RNA design
- [[rnagenesis]]: computational-model, the diffusion-based RNA foundation model that designed guide RNAs
  validated in human cells; named only in its reference entry (p. 8; ref. 160, p. 15)
- [[uniprot]]: dataset, one of the two "large-scale repositories" credited with driving AI integration in
  protein design (p. 2; Fig. 1 box 1, p. 2)
- [[protein-data-bank]]: dataset, the structural repository credited alongside UniProt, and the training
  resource behind [[rhodesign]]'s "large-scale structural datasets" (pp. 2, 5)
- [[cell-free-protein-synthesis]]: process, named as a scalable validation platform and as the assay
  format in which transfer learning improved [[rna-toehold-switch]] performance (pp. 8, 10)
- [[deep-learning]]: concept, the strand of AI the article calls "especially transformative" and the basis
  of every architecture it surveys (p. 1)
- [[deepseed]], [[coda]], [[promodgde]]: computational-model, DNA regulatory design
- [[evo]], [[evo-2]]: computational-model, genome-scale design
- [[cello]]: computational-model, rule-based circuit design automation (the pre-AI baseline)
- [[promoter]], [[enhancer]], [[untranslated-region]], [[ribosome-binding-site]], [[aptamer]],
  [[ribozyme]], [[messenger-rna]], [[rna-toehold-switch]]: gene-protein, the parts designed
- [[opencrispr-1]]: gene-protein, a named AI-generated Cas9-like effector
- [[crispr-cas9]]: engineering-method, the gene-editing system being optimized and generated
- [[protein-inpainting]]: engineering-method, motif-conditioned backbone reconstruction
- [[massively-parallel-reporter-assay]]: analytical-method, the data source for UTR and enhancer design
- [[protein-hallucination]], [[inverse-folding]], [[de-novo-protein-design]],
  [[protein-language-model]], [[proteinmpnn]], [[rosettafold]], [[alphafold2]], [[alphafold3]],
  [[rosetta]], [[transfer-learning]], [[directed-evolution]], [[machine-learning]],
  [[convolutional-neural-network]], [[autoencoder]], [[escherichia-coli]],
  [[saccharomyces-cerevisiae]]: existing pages this source adds to
- [[artificial-neural-network]]: computational-model, discussed at §AI-guided design of synthetic biological modules and circuits, p. 8

Mentioned without a page: trRosetta, ProteinSGM, LigandMPNN, EvoDiff, DPLM, EndoTags, DNABERT,
Enformer, Hyena, StripedHyena, Mamba, GenoCAD, iBioSim, Cello 2.0, EvoFlow-RNA
(ref. 163), Addgene, RNAcentral, Rfam, GenBank, RefSeq, Sequence Read
Archive, NCBI-Genome, ENCODE, Roadmap Epigenomics, Genome Taxonomy Database, genetic toggle switch,
repressilator, DNase I hypersensitive site, insulator, silencer, terminator, transfer RNA, ribosomal RNA,
internal ribosome entry site, long non-coding RNA, pre-mRNA, guide RNA, base editing, prime editing,
adeno-associated virus, HER2, PD-L1, ELAVL1, SRSF1, *Streptococcus pyogenes*, Verilog, ProGen family
(refs 92–94), hinge proteins, pseudocyclic binders.

## Relation to Other Sources

This source sits one level below the wiki's food-facing sources: it describes the generative design
methods that [[wu-2026-food-enzymes]] and [[steuer-2026-bitter-peptides]] apply to food problems, and it
shares no experimental system with any of them.

- **[[wu-2026-food-enzymes]]** covers the same protein-design toolkit for food enzymes — both discuss
  [[de-novo-protein-design]], [[protein-hallucination]], [[inverse-folding]] with [[proteinmpnn]],
  [[protein-language-model]]s and [[alphafold2]]. They agree on the shape of the pipeline and on the
  validation bottleneck. They differ in framing: Wu et al. treat generative models as one stage inside an
  enzyme-engineering workflow that ends in a food process, whereas Kim et al. treat de novo creation of
  parts as the goal and exclude metabolic engineering explicitly (§Introduction, p. 1). Recorded as a
  tension, not a contradiction: see [[contradictions#scope-of-generative-design-parts-versus-pathways]].
- **[[steuer-2026-bitter-peptides]]** is an instance of exactly the loop Kim et al. describe — generate
  candidate sequences with a generative model, score them, then test a small set experimentally — applied
  to [[bitter-peptide]]s rather than to the parts classes surveyed here. Kim et al.'s claim that
  "experimental validation continues to be a bottleneck" (p. 4) is consistent with Steuer et al.
  validating only a small designed subset.
- **[[xiao-2025-ml-omics]]** sits on the other side of the inference/creation line that Kim et al. draw:
  it surveys ML used to *predict* from omics data, which Kim et al. characterize as the earlier,
  supervised phase ("Early applications of AI in synthetic biology focused on supervised predictive
  modeling", p. 1). The two are complementary and make no overlapping empirical claims.
- On [[alphafold2]]: this source cites AlphaFold as a structure-prediction enabler of generative design
  (p. 2, refs. 51–53, which are AlphaFold2, a 2024 study of alternative conformations, and AlphaFold3).
  It makes no claim about docking or affinity prediction, so it neither supports nor contradicts the
  tension already recorded between [[wu-2026-food-enzymes]] and [[xiao-2025-ml-omics]] on that point.
- **Register entries involving this source:**
  [[contradictions#data-versus-architecture-remedy-divergence]], [[contradictions#scope-of-generative-design-parts-versus-pathways]],
  [[contradictions#maturity-of-de-novo-protein-design]],
  [[contradictions#figure-4b-genome-design-scope-versus-text]],
  [[contradictions#gan-limitations-versus-proteingan-success]],
  [[contradictions#inverse-folding-redesign-versus-molecular-identity]]   (auto-maintained, §8.1 step 8)
