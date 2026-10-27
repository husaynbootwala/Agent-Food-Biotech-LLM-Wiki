---
title: "ProGen2"
type: entity
category: computational-model
aliases: []
sources: [kim-2026-genai-synbio, ullah-2026-enzyme-engineering, ren-2026-protein-generation]
model_class: [GenAI, Deep Learning]
validation: experimentally validated
code_or_weights_available: Not stated
created: 2026-10-22
updated: 2026-10-26
---

# ProGen2

**Definition:** An autoregressive [[protein-language-model]]; fine-tuned on CRISPR operons it generated
Cas9-like effector proteins that functioned in human cells, of which the article singles out
[[opencrispr-1]]
([[kim-2026-genai-synbio]] pp. 4, 8).

The source's exemplar of [[generative-pre-trained-transformer]]-style protein design is the broader
"ProGen family", cited to refs 92–94, of which ProGen2 is only ref. 92 (pp. 3–4; refs 92–94, p. 13).
The family is a different, wider object than this page, so it is kept as plain text and is not an alias
here `(ingest observation)`.

## Profile

| Field | Value |
|---|---|
| Architecture | autoregressive [[protein-language-model]]; the source places the ProGen family (refs 92–94) among PLMs "based on generative pre-trained transformer (GPT) architectures" that "sequentially predict amino acids", with no further detail (pp. 3–4) |
| Task | generation of coherent, functional protein sequences; after fine-tuning, de novo design of CRISPR systems — Cas9-like effector proteins (pp. 4, 8) |
| Inputs | amino acid sequences; for the CRISPR work, "a curated dataset of CRISPR operons mined from assembled genomes and metagenomes" as the fine-tuning set (p. 8) |
| Outputs | protein sequences, sequentially predicted amino acid by amino acid; in the CRISPR application, "diverse Cas9-like effector proteins" (pp. 4, 8) |
| Training data | [[ullah-2026-enzyme-engineering]] gives the pretraining set: "trained on 280 M protein sequences with taxonomy conditioning" (Table 2, p. 11). In [[kim-2026-genai-synbio]] the pretraining data are not stated; PLMs in general are described as pretrained "on massive unlabeled datasets" (p. 3). Fine-tuning data: a curated dataset of CRISPR operons mined from assembled genomes and metagenomes (p. 8) |
| Performance | [[ullah-2026-enzyme-engineering]]: no metric, but "up to 6.4B params" and functional proteins "validated for lysozyme and chorismate mutase activity" (Table 2, p. 11). [[kim-2026-genai-synbio]]: not quantified: the generated effectors "functioned effectively in human cells", and the top variant [[opencrispr-1]] "demonstrated enhanced activity and specificity compared with the native *Streptococcus pyogenes* Cas9" — no numbers are reproduced (p. 8). [[ren-2026-protein-generation]] is the only source that benchmarks it against rivals (ingest observation), and it comes fourth of five on both similarity and conditional consistency: MMD 0.048, MRR 0.394 (Table 1, p. 10) |
| Validation details | experimental, in human cells, for the fine-tuned CRISPR application ([[kim-2026-genai-synbio]] ref. 228, p. 17); cell line, assay and editing-efficiency values are not given (p. 8). [[ullah-2026-enzyme-engineering]] reports activity validation for lysozyme and chorismate mutase without naming an assay (Table 2, p. 11) |
| Code or weights | not stated by any of the three sources |
| Source wording | "Autoregressive PLMs, such as those based on generative pre-trained transformer (GPT) architectures, sequentially predict amino acids to produce coherent, functional sequences, … exemplified by the ProGen family." (pp. 3–4); "the ProGen2 PLM … was fine-tuned on a curated dataset of CRISPR operons mined from assembled genomes and metagenomes, generating diverse Cas9-like effector proteins that functioned effectively in human cells." (p. 8) |
| Classification rationale | `GenAI`: an autoregressive generator that samples new sequences; `Deep Learning`: a transformer-family language model ([[kim-2026-genai-synbio]] pp. 3–4) (ingest inference). [[ullah-2026-enzyme-engineering]] agrees, filing it under "Protein Language Model" with an autoregressive architecture (Table 2, p. 11) |
| Sources reviewed | [[kim-2026-genai-synbio]], [[ullah-2026-enzyme-engineering]], [[ren-2026-protein-generation]] |

## Key Details

### In [[kim-2026-genai-synbio]] (pp. 3–4, 8)

- **As a model class (pp. 3–4).** The ProGen family — plain text; refs 92–94, of which ProGen2 is ref. 92
  — is the source's named example of autoregressive PLMs, contrasted with BERT-style
  masked-language-model PLMs such as the [[esm]] series and with discrete diffusion-based PLMs (EvoDiff,
  DPLM) (pp. 3–4; refs 92–94, p. 13). The article names ProGen2 itself only in the CRISPR application
  (p. 8).
- The generative mechanism given is sequential amino acid prediction "to produce coherent, functional
  sequences" (p. 4).
- The source notes that PLM application to synthetic biological systems "remains limited", while PLMs
  are becoming increasingly important for biologically grounded and functionally integrated protein
  design (p. 4).
- **As a gene-editing module designer (p. 8).** De novo CRISPR system design "has been achieved using a
  PLM": ProGen2 was fine-tuned on a curated dataset of CRISPR operons mined from assembled genomes and
  metagenomes, and generated diverse Cas9-like effector proteins that functioned effectively in human
  cells (p. 8; ref. 228 = Ruffolo et al. 2025, p. 17).
- The top-performing variant was [[opencrispr-1]], reported with enhanced activity and specificity
  compared with the native *Streptococcus pyogenes* Cas9 (p. 8).
- This is placed as the sequence-model counterpart to a diffusion-based framework that designed
  structurally constrained single guide RNAs for [[crispr-cas9]], base editing and prime editing,
  validated in human cells (p. 8).
- (ingest observation) The CRISPR work is cited to ref. 228 while the model itself is cited to ref. 92
  (Nijkamp et al. 2023, ProGen2), so the generative model and the application come from different
  primary papers (p. 8; refs. 92 and 228, pp. 13, 17).

### In [[ullah-2026-enzyme-engineering]] (Table 1, p. 4; Table 2, p. 11)

- **Scale and training set, stated:** an "Autoregressive language model (up to 6.4B params); trained on
  280 M protein sequences with taxonomy conditioning" (Table 2, p. 11). This is the only source in the
  wiki that gives either figure for this model (scan of the pages citing it; ingest observation).
- **Its application is family-conditioned enzyme design:** "Generating novel enzyme sequences with
  desired functional properties; exploring vast sequence space beyond natural evolution; enzyme family
  conditioned design" (Table 2, p. 11).
- **Experimental validation named:** it "generates functional proteins validated for lysozyme and
  chorismate mutase activity" (Table 2, p. 11), and Table 1 repeats the case as "ProGen for lysozyme and
  chorismate mutase" among the representative ML-guided applications (p. 4). See [[lysozyme]].
- The review writes the tool as "ProGen/ProGen2" and does not distinguish the two generations; the
  parameter count and training set are given for the pair (ingest observation).

### In [[ren-2026-protein-generation]] (§Comparative analysis, pp. 7–8; Table 1, p. 10)

- **Here it is a baseline, and a modified one.** "ProGen is a language model leveraging a
  state-of-the-art Transformer architecture. Conditional information is integrated by prefixing label
  tokens to the sequence. We scaled down the model size and retrained it using our dataset"
  (§Comparative analysis, pp. 7–8). The figures below therefore describe a scaled-down, retrained
  ProGen, not the published model (ingest observation).
- **How conditioning is done differs from the other baselines:** label tokens are prefixed to the
  sequence, where [[proteogan]] "takes discrete labels as input rather than representations" and
  [[proteinrg]] conditions on a learned representation (§Comparative analysis, pp. 7–8).
- **Benchmark result:** MMD 0.048 and MRR 0.394 on 157 890 sequences with 50 GO labels — fourth of the
  five models compared on both measures, ahead only of the CVAE on each
  (Table 1, p. 10). See [[maximum-mean-discrepancy]], [[mean-reciprocal-rank]].
- **Diversity is judged too low:** the authors group it with the GAN baselines as methods that "produce
  sequences with significantly lower diversity (OpLGAN, ProGen, ProteoGan)", its average entropy
  difference being −0.156 (§Comparative analysis, p. 8; Table 1, p. 10).
- The paper cites ProGen as the earlier work that "developed an LLM capable of generating amino acid
  sequences based on specific keywords for various protein families", and names the limitation it set
  out to avoid: "the reliance on keywords presents a challenge, as they are not always available or
  complete in the UniProtKB database" (§Introduction, p. 2). See [[uniprot]], [[gene-ontology]].

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| MMD (similarity); MRR (conditional consistency) | 0.048; 0.394 | dimensionless | n/a (sequence datasets) | in silico | scaled-down ProGen retrained on 157 890 sequences, 50 GO labels; lower MMD and higher MRR are better | [[ren-2026-protein-generation]] Table 1, p. 10 |
| AED (diversity); distance | −0.156; 0.037 | dimensionless | n/a (sequence datasets) | in silico | as above; negative AED indicates lower diversity than real sequences | [[ren-2026-protein-generation]] Table 1, p. 10 |

## Relationships

- **trained-on** 280 M protein sequences with taxonomy conditioning
  ([[ullah-2026-enzyme-engineering]] Table 2, p. 11)
- **produces** sequences validated for [[lysozyme]] and chorismate mutase activity in that source
- **is-a** autoregressive [[protein-language-model]]
- **is-a** [[generative-pre-trained-transformer]]-style model
- **produces** [[opencrispr-1]] and other Cas9-like effector proteins
- **used-by** [[crispr-cas9]] system design (de novo generation of gene-editing modules)
- **trained-on** a curated dataset of CRISPR operons from assembled genomes and metagenomes
  (fine-tuning)
- **contrasts-with** [[esm]] (autoregressive generation versus masked-language-model pretraining)
- **used-by** [[de-novo-protein-design]] on its sequence-based side
- **uses** [[transfer-learning]] in the form of task-specific fine-tuning
- **contrasts-with** [[proteinrg]], [[proteogan]] and [[oplgan]], the models it is benchmarked against
  in [[ren-2026-protein-generation]] (Table 1, p. 10)
- **measured-by** [[maximum-mean-discrepancy]] and [[mean-reciprocal-rank]] in that benchmark

## Sources

- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): pp. 3–4; p. 8; refs 92–94, p. 13; ref. 228, p. 17
- [[ullah-2026-enzyme-engineering]] (`10 AI driven biocatalyst design.pdf`): Table 1, p. 4; Table 2, p. 11
- [[ren-2026-protein-generation]] (`11 data scarcity in LLMs.pdf`): §Introduction, p. 2;
  §Comparative analysis, pp. 7–8; Table 1, p. 10
