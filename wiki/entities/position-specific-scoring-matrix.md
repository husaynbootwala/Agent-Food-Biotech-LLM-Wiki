---
title: "Position-specific scoring matrix"
type: entity
category: computational-model
aliases: ["PSSM", "PFM", "positional frequency matrix", "position frequency matrix"]
sources: [du-2024-synthetic-promoter, wu-2026-food-enzymes, du-2024-plm4alg]
model_class: [Statistical]
validation: computational only
code_or_weights_available: Not stated
created: 2026-10-27
updated: 2026-10-27
---

# Position-specific scoring matrix

**Definition:** A matrix giving, for every position of an aligned sequence set, a score or frequency
per residue or base. It is the oldest way to say what a motif *is*, and in the sources here it is used
three ways: as a representation of a motif to scan for, as a generative null model to sample from, and
as a feature vector for a classifier.

## Profile

| Field | Value |
|---|---|
| Architecture | a *L* × *k* table of per-position residue or base frequencies (a positional frequency matrix) or log-odds scores (a scoring matrix), built from an alignment. No source here describes it beyond that ([[du-2024-synthetic-promoter]] §Analysis of inter-motif distance, p. 13; [[wu-2026-food-enzymes]] §2.1, p. 3) |
| Task | three distinct ones. (1) **Scan**: locate the −10 and −35 motifs in a promoter, using published PFMs ([[du-2024-synthetic-promoter]] p. 13). (2) **Generate**: sample sequences from the PSSM of a natural set as the negative control against which generative models are judged ([[du-2024-synthetic-promoter]] p. 4). (3) **Represent**: supply a feature embedding for a classifier, as in AlgPred 2.0's k-NN model ([[du-2024-plm4alg]], see [[algpred]]). [[wu-2026-food-enzymes]] uses it for conserved-site analysis in [[consensus-sequence-design]] (§2.1, p. 3) |
| Inputs | an aligned set of sequences to build the matrix, then a query sequence to score. Here: the 14,098-sequence 50 bp *E. coli* benchmark for the control PSSM, and the published −10/−35 PFMs from Wang et al. for the scan ([[du-2024-synthetic-promoter]] pp. 4, 13) |
| Outputs | per-position scores; as a generator, sampled sequences — 14,098 of them, matched to the natural set ([[du-2024-synthetic-promoter]] p. 13) |
| Training data | whatever alignment it is built from; no training in the machine-learning sense. In [[du-2024-synthetic-promoter]] that is the natural benchmark itself (p. 4) |
| Performance | as a generator it is the control that shows what a position-independent model can and cannot do: it **keeps GC content well** but fails on fragments — "although PSSM sampling can maintain a high level of GC content, it lacks the ability to capture significant fragments" ([[du-2024-synthetic-promoter]] §Comparisons of k-mer frequency, p. 14). Its 6-mer [[pearson-correlation-coefficient]] bar is at or near the bottom of its group in three of the four benchmarks (comparison of the four bars within each group of Fig. 2E, which labels no value; ingest observation) (Fig. 2E, p. 5) |
| Validation details | computational only everywhere on this page. No PSSM-sampled sequence was built in [[du-2024-synthetic-promoter]] (ingest observation) |
| Code or weights | not stated. [[du-2024-synthetic-promoter]] scans with "Python package Bio" (Biopython) and takes the −10/−35 PFMs from a cited paper (p. 13) |
| Source wording | "We also sampled from the position-specific scoring matrix (PSSM) of natural sequences to establish a control group"; "The original positional frequency matrices (PFM) of −10 and −35 motifs are from Wang et al." ([[du-2024-synthetic-promoter]] p. 4; p. 13). "Psi-BLAST can easily generate multiple sequence alignments and position-specific scoring matrices" ([[wu-2026-food-enzymes]] §2.1, p. 3) |
| Classification rationale | `Statistical`: a PSSM is an independent per-position frequency or log-odds model, with no learned parameters beyond counts and no nonlinearity (unambiguous). `validation: computational only` because no source here tests a PSSM-derived sequence or prediction experimentally (ingest inference) |
| Sources reviewed | [[du-2024-synthetic-promoter]], [[wu-2026-food-enzymes]], [[du-2024-plm4alg]] |

## Key Details

### As the control a generative model has to beat ([[du-2024-synthetic-promoter]])

This is the most informative use on the page, because it isolates what the deep models add
([[du-2024-synthetic-promoter]] p. 4; ingest observation).

- **The setup.** "We also sampled from the position-specific scoring matrix (PSSM) of natural sequences
  to establish a control group" (p. 4); the control set is matched in size, 14,098 sequences generated
  from the PSSM of the 14,098 natural ones (§Analysis of inter-motif distance, p. 13).
- **What it gets right.** GC content: a per-position base-frequency model reproduces the overall base
  composition almost by construction, and the paper says so — "although PSSM sampling can maintain a
  high level of GC content, it lacks the ability to capture significant fragments"
  (§Comparisons of k-mer frequency, p. 14).
- **What it gets wrong.** 6-mer frequency, because positions are drawn independently and a 6-mer is a
  joint event. This is exactly the division the paper's two data-driven metrics are designed to expose:
  [[gc-content]] is a marginal statistic and [[k-mer-frequency]] is a joint one (ingest inference, from
  the two metric definitions on p. 14 read together with the PSSM result).
- **In the spacing comparison** its curve sits between the diffusion models and [[promodiff]], peaking
  slightly later and lower than natural (Fig. 2B, p. 5) — a per-position model has no way to enforce a
  17 bp gap between two motifs (ingest inference).

### As a motif representation ([[du-2024-synthetic-promoter]] §Analysis of inter-motif distance, p. 13)

- The −10 and −35 motifs were located with published PFMs through Biopython, with the background base
  distribution set to T 0.291, C 0.218, G 0.225, A 0.266 and "the threshold for defining the occurrence
  is set to −1,000 to avoid false negatives" — a very permissive threshold, chosen so that the spacer
  distribution is built from as many sequences as possible rather than from confident hits only.
- The spacer distances were then smoothed with a Gaussian kernel from SciPy at covariance factor 0.5.

### As a feature and as a conservation tool (other sources)

- [[du-2024-plm4alg]] records AlgPred 2.0 using PSSM embeddings alongside amino-acid composition in a
  k-NN model ([[du-2024-plm4alg]] §Comparison…, p. 6; see [[algpred]]) — a PSSM as input features
  rather than as a generator.
- [[wu-2026-food-enzymes]] lists position-specific scoring matrices among the tools of
  [[consensus-sequence-design]], used to "analyse conserved sites" before choosing stabilising
  mutations (§2.1, p. 3).
- **These are the same object in three jobs, and the pages differ only in which job they need**
  (ingest observation).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Sequences sampled from the natural PSSM as the control set | 14,098 | sequences | *Escherichia coli* K12 MG1655; 50 bp σ70 promoter benchmark | in silico | matched to the 14,098 natural sequences of the benchmark | [[du-2024-synthetic-promoter]] §Analysis of inter-motif distance, p. 13 |
| Motif-detection threshold used with the −10 and −35 PFMs | −1,000 | score | *Escherichia coli* K12 MG1655; 50 bp σ70 promoter benchmark | in silico | Biopython scan; set low "to avoid false negatives" | [[du-2024-synthetic-promoter]] p. 13 |
| Background base distribution assumed for the scan | T 0.291, C 0.218, G 0.225, A 0.266 | fraction | *Escherichia coli* K12 MG1655; 50 bp σ70 promoter benchmark | in silico | as printed; used by the Biopython motif scan | [[du-2024-synthetic-promoter]] p. 13 |

## Relationships

- **contrasts-with** [[multinomial-diffusion-model]] (as the position-independent null it is measured against)
- **used-in-process** motif detection in [[promoter]] sequences
- **used-by** [[algpred]] (as a feature embedding)
- **used-in-process** [[consensus-sequence-design]]
- **measured-by** [[gc-content]], [[k-mer-frequency]]

## Sources

- [[du-2024-synthetic-promoter]] (`15 synthetic promoter e.coli.pdf`): §MDM generates sequences capturing essential biological features of high quality, p. 4; §Analysis of inter-motif distance, p. 13; §Comparisons of k-mer frequency, p. 14; Figs 2B and 2E, p. 5
- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §2.1, p. 3
- [[du-2024-plm4alg]] (`14 pLM4alg allergenic proteins.pdf`): AlgPred 2.0's feature set, via [[algpred]]
