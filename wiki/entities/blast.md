---
title: "BLAST"
type: entity
category: computational-model
aliases: ["Basic Local Alignment Search Tool", "blastn", "BLASTn", "BLASTp", "nucleotide BLAST"]
sources: [du-2024-synthetic-promoter, shi-2026-ai-enzyme-engineering, li-2026-baijiu-yeasts, du-2024-plm4alg]
model_class: [Statistical, Other]
validation: Not stated
code_or_weights_available: web server or API only
created: 2026-10-27
updated: 2026-10-27
---

# BLAST

**Definition:** The Basic Local Alignment Search Tool: a heuristic local-alignment search that scores a
query sequence against a database and reports hits with an expect value (E-value). Across this wiki's
sources it plays three different parts — an identification step, a homology filter, and the baseline a
learned representation is argued past — and in [[du-2024-synthetic-promoter]] a fourth, unusual one:
proving that designed sequences are *not* similar to anything natural
(§Analysis of BLAST search outcomes, p. 14).

## Profile

| Field | Value |
|---|---|
| Architecture | not described by any source here; BLAST is used as a service, through the NCBI web interface ([[du-2024-synthetic-promoter]] p. 14) or as one step inside a larger workflow ([[li-2026-baijiu-yeasts]] §2.5, p. 3; [[du-2024-plm4alg]]) |
| Task | sequence similarity search, put to four uses: a dissimilarity check on *de novo* designs ([[du-2024-synthetic-promoter]] p. 14); species identification from a marker gene ([[li-2026-baijiu-yeasts]] §2.5, p. 3); a component of a hybrid allergenicity predictor ([[du-2024-plm4alg]]); and the incumbent whose failure motivates learned embeddings ([[shi-2026-ai-enzyme-engineering]] §2.4, p. 4) |
| Inputs | a nucleotide or protein query plus a database. 10,000 sequences each from the *E. coli* benchmark, from MDM output and from a random set, against the "nucleotide collection" ([[du-2024-synthetic-promoter]] p. 14); the sequenced D1/D2 domain of the LSU rRNA gene, against GenBank ([[li-2026-baijiu-yeasts]] §2.5, p. 3) |
| Outputs | alignments with E-values. [[du-2024-synthetic-promoter]] plots "the distribution of all the E-values" (p. 14); [[li-2026-baijiu-yeasts]] takes the top hit as the species call (§2.5, p. 3) |
| Training data | n/a (not a trained model; a search over a database) |
| Performance | not quantified by any source here. [[du-2024-synthetic-promoter]] reports only a separation of distributions — "The e-value of random and MDM-generated sequences are at the same level (Figure 2C), indicating that no significant matches occurred" (p. 4). [[shi-2026-ai-enzyme-engineering]] reports its *failure* qualitatively: "Traditional methods like BLASTp often fail when sequence identity is low or when enzymes exhibit catalytic promiscuity" (§2.4, p. 4) |
| Validation details | not stated by any source here |
| Code or weights | web server or API only, as used: https://blast.ncbi.nlm.nih.gov/Blast.cgi, credited to the National Library of Medicine ([[du-2024-synthetic-promoter]] key resources table, p. 11). Standalone distributions exist but no source on this page uses one (ingest observation) |
| Source wording | "We measure the similarity levels of de novo designed sequences to the natural *E. coli* genome using the basic local alignment search tool (BLAST) webpage" ([[du-2024-synthetic-promoter]] §Analysis of BLAST search outcomes, p. 14); "Traditional BLAST-based methods [that] rely on global similarity" ([[shi-2026-ai-enzyme-engineering]] §4.4, p. 9) |
| Classification rationale | `Statistical` because the E-value is a statistical significance estimate over alignment scores, and `Other` because BLAST is a search heuristic, not a model fitted to data (ingest inference). `validation` and `code_or_weights_available` describe how the four sources here use it, not everything NCBI distributes |
| Sources reviewed | [[du-2024-synthetic-promoter]], [[shi-2026-ai-enzyme-engineering]], [[li-2026-baijiu-yeasts]], [[du-2024-plm4alg]] |

## Key Details

### As a dissimilarity test for generated DNA ([[du-2024-synthetic-promoter]])

This is the unusual use, and it is worth stating plainly: the paper wants a *negative* result
([[du-2024-synthetic-promoter]] p. 4).

- **Why.** "despite having the ability to mimic biological features of natural promoters, MDM-generated
  promoters shall be distinct from natural promoters as high level of sequence resemblance will
  increase the likelihood of homologous recombination" (p. 4). A synthetic promoter that looks too much
  like a genomic one is a liability in the host, not a success.
- **How the search was set up**, in full: the standard nucleotide BLAST program; the "nucleotide
  collection" database; organism *Escherichia coli* MG1655; program "somewhat similar sequences"
  (blastn); **expect threshold 1,000**, deliberately loose, because "Since the de novo designed
  sequences are highly dissimilar to natural ones, a small threshold might lead to no results"; 10,000
  sequences each from the benchmark, from MDM and from a random set
  (§Analysis of BLAST search outcomes, p. 14).
- **The organism is identified two different ways.** Results give taxid:83333, the *E. coli* K-12
  species-level identifier; STAR Methods give taxid:511145, the MG1655 strain identifier (p. 4 against
  p. 14). The two are not the same search and nothing in the article says which was run (ingest
  observation; [[extracted/du-2024-synthetic-promoter/gaps.md|gaps]] item 10).
- **The reading.** Designed and random sequences land in the same E-value range, natural promoters far
  below it, so "the de novo designed sequences are highly dissimilar to natural sequences, indicating a
  low risk of false homologous recombination" (p. 14). The figure labels no value, so the separation is
  described, not measured
  ([[extracted/du-2024-synthetic-promoter/figures/fig-2.md|Fig. 2C description]]).

### As the baseline a learned representation is argued past ([[shi-2026-ai-enzyme-engineering]], [[du-2024-plm4alg]])

- The review's objection is about where alignment stops working: "Traditional methods like BLASTp often
  fail when sequence identity is low or when enzymes exhibit catalytic promiscuity" (§2.4, p. 4), and
  again, "Traditional BLAST-based methods [that] rely on global similarity" (§4.4, p. 9). That is the
  motivation given for [[clean]] and for embedding-based annotation generally.
- [[du-2024-plm4alg]] shows the other response to the same limit: rather than replacing BLAST, the
  AlgPred 2.0 predictor **adds** it, combining a k-nearest-neighbours model on composition and PSSM
  features with BLAST searching and MERCI motif mapping ([[du-2024-plm4alg]] §Comparison…, p. 6;
  see [[algpred]]).
- **The two readings are compatible, not in tension:** one says alignment alone is insufficient, the
  other keeps it as one signal among several (ingest observation).

### As an identification step ([[li-2026-baijiu-yeasts]])

- Yeast isolates were identified by PCR of the D1/D2 domain of the LSU rRNA gene with primers NL1/NL4,
  bidirectional sequencing, and BLASTn against GenBank (§2.5, p. 3). This is BLAST used for what it was
  built for, and no source on this page questions it in that role.

## Relationships

- **used-in-process** *de novo* sequence design, as the dissimilarity check ([[du-2024-synthetic-promoter]])
- **used-in-process** strain identification from marker genes ([[li-2026-baijiu-yeasts]])
- **contrasts-with** [[clean]] (embedding-based annotation, proposed where alignment fails)
- **contrasts-with** [[protein-language-model]] (learned representation against alignment search)
- **used-by** [[algpred]] (as one component of its hybrid predictor)
- **used-by** [[multinomial-diffusion-model]] (as one of the six criteria applied to its output)

## Sources

- [[du-2024-synthetic-promoter]] (`15 synthetic promoter e.coli.pdf`): §MDM generates sequences capturing essential biological features of high quality, p. 4; key resources table, p. 11; §Analysis of BLAST search outcomes, p. 14; Fig. 2C, p. 5
- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §2.4, p. 4; §4.4, p. 9
- [[li-2026-baijiu-yeasts]] (`07 Fengxiang Taibai Baijiu Fermentation.pdf`): §2.5, p. 3
- [[du-2024-plm4alg]] (`14 pLM4alg allergenic proteins.pdf`): as a component of the AlgPred 2.0 hybrid, via [[algpred]]
