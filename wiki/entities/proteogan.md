---
title: "ProteoGAN"
type: entity
category: computational-model
aliases: []
sources: [ren-2026-protein-generation]
model_class: [GenAI, Deep Learning]
validation: computational only
code_or_weights_available: Not stated
created: 2026-10-26
updated: 2026-10-26
---

# ProteoGAN

**Definition:** "A conditional GAN tailored for the functional design of proteins, utilizing
hierarchical GO annotations. Unlike other models, ProteoGAN takes discrete labels as input rather than
representations" ([[ren-2026-protein-generation]] §Comparative analysis, p. 8).

## Profile

| Field | Value |
|---|---|
| Architecture | a conditional [[generative-adversarial-network]]; the article gives no layer detail beyond the label-conditioning mechanism ([[ren-2026-protein-generation]] §Comparative analysis, p. 8) |
| Task | conditional generation of functional protein sequences from [[gene-ontology]] annotations (§Comparative analysis, p. 8); in this paper it serves as a baseline for [[proteinrg]] |
| Inputs | "discrete labels", specifically hierarchical GO annotations, rather than a learned representation (§Comparative analysis, p. 8) |
| Outputs | protein sequences for a given label (§Comparative analysis, p. 8) |
| Training data | the dataset it introduced, which this paper reuses for the comparison: "the protein sequence dataset included in [10], which consists of 157 890 protein sequences, each annotated with one of 50 distinct GO functions" (§Comparative analysis, p. 8) |
| Performance | as a baseline here: MMD 0.043, MRR 0.554, AED −0.010, distance 0.012 — second best on MMD and distance, behind [[proteinrg]] (Table 1, p. 10) |
| Validation details | computational only in this paper; the four metrics above are the whole of it. The article reports no experimental validation for any model it compares (ingest observation) |
| Code or weights | not stated |
| Source wording | "ProteoGAN [10]: A conditional GAN tailored for the functional design of proteins, utilizing hierarchical GO annotations. Unlike other models, ProteoGAN takes discrete labels as input rather than representations" (§Comparative analysis, p. 8) |
| Classification rationale | `GenAI` and `Deep Learning`: a generative adversarial network built to produce new sequences (ingest inference; the article does not label it) |

## Key Details

### In [[ren-2026-protein-generation]] (§Introduction, p. 1; §Comparative analysis, pp. 7–8; Table 1, p. 10)

- **It supplies the benchmark dataset.** The small lysozyme and MDH datasets are "too small for these
  existing methods to be effective", so the comparison was run on ProteoGAN's own 157 890-sequence,
  50-label set (§Comparative analysis, p. 8).
- **It is the architecture [[oplgan]] is built from.** The one-per-label baseline "consider[s] one
  instance of ProteoGAN for each label, omitting the conditioning mechanism (resulting in a total of 50
  models)" (§Comparative analysis, p. 8).
- **Its diversity is read as too low.** The authors read the AED column as showing that ProteoGAN, with
  [[oplgan]] and ProGen, "produce sequences with significantly lower diversity" than the real data
  (§Comparative analysis, p. 8; spelled "ProteoGan" in that sentence).
- **Earlier in the paper** it is described, without being named, as the work that "employed a conditional
  GAN to create different functional proteins based on given Gene Ontology (GO) annotations"
  (§Introduction, p. 1).
- **Not to be confused with [[proteingan]].** The same sentence first cites "[9] … an unconditional GAN
  for generating the malate dehydrogenase (MDH) enzyme" (§Introduction, p. 1), which is ProteinGAN (ref.
  9, p. 11; identified on that page). It is a different model, unconditional rather than label-conditioned,
  and it is not one of the baselines in Table 1 (p. 10).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| MMD (similarity) | 0.043 | dimensionless | n/a (sequence datasets) | in silico | 157 890 sequences, 50 GO labels; lower is better | [[ren-2026-protein-generation]] Table 1, p. 10 |
| MRR (conditional consistency) | 0.554 | dimensionless | n/a (sequence datasets) | in silico | as above; higher is better | [[ren-2026-protein-generation]] Table 1, p. 10 |
| AED (diversity) | −0.010 | dimensionless | n/a (sequence datasets) | in silico | as above; negative indicates lower diversity than the real sequences | [[ren-2026-protein-generation]] Table 1, p. 10 |
| Distance between distributions | 0.012 | dimensionless | n/a (sequence datasets) | in silico | as above | [[ren-2026-protein-generation]] Table 1, p. 10 |
| Dataset it supplies: sequences; GO labels | 157 890; 50 | sequences; labels | n/a | in silico | reused as the benchmark set | [[ren-2026-protein-generation]] §Comparative analysis, p. 8 |

## Agreements & Contradictions

Register entries that involve this page:
- [[contradictions#gan-limitations-versus-proteingan-success]]: tension (within one source); status open

## Relationships

- **is-a** conditional [[generative-adversarial-network]] for [[de-novo-protein-design]]
- **trained-on** [[gene-ontology]] annotated sequences
- **measured-by** [[maximum-mean-discrepancy]], [[mean-reciprocal-rank]]
- **contrasts-with** [[proteinrg]] (two-stage, representation-conditioned) and [[progen2]]
- **used-by** [[oplgan]], which instantiates it once per label without conditioning
- **contrasts-with** [[proteingan]] (a different model with a similar name: GO-label-conditioned versus
  unconditional GAN)

## Sources

- [[ren-2026-protein-generation]] (`11 data scarcity in LLMs.pdf`): §Introduction, p. 1;
  §Comparative analysis, pp. 7–8; Table 1, p. 10; ref. 9, p. 11
