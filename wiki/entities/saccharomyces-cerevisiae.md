---
title: "Saccharomyces cerevisiae"
type: entity
category: organism-strain
aliases: ["S. cerevisiae", "baker's yeast"]
sources: [xiao-2025-ml-omics, kim-2026-genai-synbio, guo-2026-milk-proteins]
engineering_approach: [Heterologous expression, CRISPR/genome editing, Computational/ML-guided]
created: 2026-10-22
updated: 2026-10-23
---

# Saccharomyces cerevisiae

**Definition:** Baker's yeast; a eukaryotic expression host and model organism across three sources: the
organism of a fed-batch fermentation whose feeding was optimised by [[deep-learning|deep learning]]
([[xiao-2025-ml-omics]] §3, p. 5), one of the two standard hosts for validating AI-designed regulatory DNA
([[kim-2026-genai-synbio]] p. 7), and a milk protein chassis with an established promoter and secretion
toolkit ([[guo-2026-milk-proteins]] §3.1, p. 7).

## Profile

| Field | Value |
|---|---|
| Species | *Saccharomyces cerevisiae*, the binomial used by [[guo-2026-milk-proteins]] (§3.1, p. 7) and [[kim-2026-genai-synbio]] (p. 7). [[xiao-2025-ml-omics]] prints only "baker's yeast" (§3, p. 5), and reading that as this species is background, not from sources |
| Food role | production organism for yeast biomass by fed-batch fermentation ([[xiao-2025-ml-omics]] §3, p. 5); host chassis for heterologous milk and food proteins, with heterologous expression reaching "49.3% (w/w) of its native protein content" ([[guo-2026-milk-proteins]] §3.1, p. 7); host for designed promoters and regulatory architectures ([[kim-2026-genai-synbio]] pp. 6–8) |
| Parent strain | not stated in any of the three sources ([[xiao-2025-ml-omics]] §3, p. 5; [[kim-2026-genai-synbio]] p. 7; [[guo-2026-milk-proteins]] §3.1, p. 7) |
| Genetic modifications | none in [[xiao-2025-ml-omics]], where the work changes the process, not the strain (§3, p. 5); designed promoters, UTRs and terminators introduced in [[kim-2026-genai-synbio]] (pp. 6–7); in [[guo-2026-milk-proteins]], expression-cassette engineering with the constitutive TEF1, PGK1 and GPD promoters, the galactose-inducible GAL1/GAL10 promoter and the α-factor secretion signal, plus CRISPR-Cas as "the most widely used genome editing tool" in this species for overexpression, knockout, silencing and pathway integration (§3.1, p. 7) |
| Products | yeast biomass, with ethanol as a byproduct that the optimisation reduced ([[xiao-2025-ml-omics]] §3, p. 5); therapeutic and food proteins, α-amylase in the secretion-engineering studies ([[guo-2026-milk-proteins]] §3.1, p. 7; §3.2, p. 9); no product in [[kim-2026-genai-synbio]], where expression itself is the readout (p. 7) |
| Approach combination | no strain engineering in [[xiao-2025-ml-omics]]: the process was optimised by deep learning, by deep reinforcement learning per the reference title (§3, p. 5; reference 56, p. 22). In [[kim-2026-genai-synbio]] the design is computational and the yeast is the test host (p. 7). In [[guo-2026-milk-proteins]] host-side engineering is layered: promoter and signal-peptide choice, then constraint-model-guided tuning of central metabolic nodes (pcSecYeast: LPD1, MDH1, ACS1), then chaperone and [[unfolded-protein-response]] engineering (§3.1, p. 7; §3.2, p. 9) |
| Source wording | "DL has been applied to optimize fed-batch fermentation processes for baker's yeast" ([[xiao-2025-ml-omics]] §3, p. 5); "high-activity yeast promoters through screening, in silico evolution, and gradient-based optimization" ([[kim-2026-genai-synbio]] p. 7); "a proteomic constraint model, pcSecYeast, based on *Saccharomyces cerevisiae* protein secretion" ([[guo-2026-milk-proteins]] §3.2, p. 9) |
| Classification rationale | `Heterologous expression` from [[guo-2026-milk-proteins]], which treats the species as a host for foreign proteins (§3.1, p. 7); `CRISPR/genome editing` from the same source's account of CRISPR-Cas as the species' standard editing toolkit (§3.1, p. 7); `Computational/ML-guided` from [[kim-2026-genai-synbio]]'s DL-designed promoters tested in yeast (p. 7) and from the constraint-model-guided metabolic tuning in [[guo-2026-milk-proteins]] (§3.2, p. 9). [[xiao-2025-ml-omics]] supports no organism-level engineering value, only process optimisation (§3, p. 5) (ingest inference) |
| Sources reviewed | [[xiao-2025-ml-omics]], [[kim-2026-genai-synbio]], [[guo-2026-milk-proteins]] |

## Key Details

### In [[xiao-2025-ml-omics]]

- "By dynamically adjusting feeding strategies in response to real-time metabolic cues, the system achieved a
  25.66% increase in yeast yield and significantly reduced ethanol byproduct formation" (§3, p. 5). No scale,
  medium, temperature or time is given. Details are on [[fed-batch-fermentation]].


### In [[kim-2026-genai-synbio]] (pp. 7, 8)

- A second source, in which yeast is one of the two standard hosts for validating AI-designed regulatory
  DNA:
  - "A foundational study by Kotopka and Smolke established sequence-to-expression predictive DL-guided
    iterative design frameworks for high-activity yeast promoters through screening, in silico evolution,
    and gradient-based optimization" (p. 7);
  - related work extended this "by simulating evolutionary regimes such as random genetic drift,
    directional adaptation, and stabilizing selection, providing a design framework for promoters with
    targeted expression levels and evolutionary properties" (p. 7);
  - models trained on native yeast genomic sequences and fine-tuned across the full transcriptional
    dynamic range "enabled the de novo synthesis of multi-component regulatory architectures comprising
    promoters, UTRs, and terminators" (p. 6);
  - [[promodgde]] designed promoters in *S. cerevisiae* as well as [[escherichia-coli]], "achieving over
    60% experimental success" (p. 7);
  - at circuit level, "a supervised DL framework to characterize the combinatorial regulatory effects of
    chromatin regulator pairs on transcriptional activity in yeast" (p. 8).
- [[evo-2]]-generated "entire yeast chromosomes (∼330 kb)" are in silico only, and the species is not
  stated (p. 9).
- No strain, medium or culture condition is given anywhere `(ingest observation)`.


### In [[guo-2026-milk-proteins]] (§3.1, p. 7; §3.2, p. 9)

- A third source, which assesses this yeast as a milk protein chassis rather than as a model organism:
  promoters TEF1, PGK1 and GPD (constitutive) and GAL1/GAL10 (galactose-inducible), with α-factor as the
  universal secretion signal; heterologous protein expression "can reach 49.3% (w/w) of its native
  protein content" (§3.1, p. 7).
- It keeps the conserved intracellular modification machinery, including phosphorylation, but "its
  N-glycosylation is characterized by excessive mannose, which differs significantly from that of
  mammals" — the same limit this source records for [[komagataella-phaffii]] (§3.1, p. 7). See
  [[glycosylation]].
- It is named for the proteomic constraint model pcSecYeast, "based on *Saccharomyces cerevisiae*
  protein secretion", used to enhance α-amylase secretion by fine-tuning the central metabolic nodes
  LPD1, MDH1 and ACS1 (§3.2, p. 9).
- The [[unfolded-protein-response]] results in the same section are reported in yeast (species not
  stated): HAC1 coexpressed with the folding enzyme PDI1 increased secretion by "approximately 2.2
  times", and full UPR-cascade engineering improved secretion of α-amylase and human serum albumin by
  "approximately 3.3-fold and 15.3-fold, respectively, outperforming single HAC1 overexpression"
  (§3.2, p. 9). The source introduces the cascade with "In yeast, this process is primarily mediated by
  HAC1" and names no species for either study (ingest observation).
- FDA GRAS status and the absence of endotoxins are given as its biosafety advantages (§3.1, p. 7). See
  [[gras]].

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Increase in yeast yield from DL-optimised feeding | 25.66 | % | [[saccharomyces-cerevisiae]] (baker's yeast; strain not stated) | not stated | fed-batch; feeding adjusted to real-time metabolic cues; medium, temperature, time not stated | [[xiao-2025-ml-omics]] §3, p. 5 |

## Relationships

- **used-in-process** [[fed-batch-fermentation]]
- **produces** yeast biomass; ethanol (byproduct)

## Sources

- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §3, p. 5; reference 56, p. 22
- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): pp. 7, 8
- [[guo-2026-milk-proteins]] (`rational design milk proteins.pdf`): §3.1, p. 7; §3.2, p. 9
