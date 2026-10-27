---
title: "Saccharomyces cerevisiae"
type: entity
category: organism-strain
aliases: ["S. cerevisiae", "baker's yeast"]
sources: [xiao-2025-ml-omics, kim-2026-genai-synbio, guo-2026-milk-proteins, lu-2026-microbial-proteins, li-2024-phenolic-acids]
engineering_approach: [Heterologous expression, CRISPR/genome editing, Computational/ML-guided, Rational metabolic engineering]
created: 2026-10-22
updated: 2026-10-26
---

# Saccharomyces cerevisiae

**Definition:** Baker's yeast; a eukaryotic expression host and model organism across five sources: the
organism of a fed-batch fermentation whose feeding was optimised by [[deep-learning|deep learning]]
([[xiao-2025-ml-omics]] §3, p. 5), one of the two standard hosts for validating AI-designed regulatory DNA
([[kim-2026-genai-synbio]] p. 7), and a milk protein chassis with an established promoter and secretion
toolkit ([[guo-2026-milk-proteins]] §3.1, p. 7).

## Profile

| Field | Value |
|---|---|
| Species | *Saccharomyces cerevisiae*, the binomial used by [[guo-2026-milk-proteins]] (§3.1, p. 7) and [[kim-2026-genai-synbio]] (p. 7). [[xiao-2025-ml-omics]] prints only "baker's yeast" (§3, p. 5), and reading that as this species is background, not from sources |
| Food role | production organism for yeast biomass by fed-batch fermentation ([[xiao-2025-ml-omics]] §3, p. 5); host chassis for heterologous milk and food proteins ([[guo-2026-milk-proteins]] §3.1, p. 7); host for designed promoters and regulatory architectures ([[kim-2026-genai-synbio]] pp. 6–8); in [[lu-2026-microbial-proteins]] a food-grade host for coloring and sweet proteins, "benefit[ing] from extensive characterization" while "its nonmammalian glycosylation patterns may limit certain applications" (§3.2, p. 14). In [[li-2024-phenolic-acids]] it is a cell factory for aromatic metabolites, chosen because it "is highly robust against the toxicity of secondary metabolites and exhibits superior expression of membrane-bound cytochrome P450 oxidases" (§5.2, p. 8) |
| Parent strain | not stated in any source ([[xiao-2025-ml-omics]] §3, p. 5; [[kim-2026-genai-synbio]] p. 7; [[guo-2026-milk-proteins]] §3.1, p. 7); [[li-2024-phenolic-acids]] names strain RB209HU for caffeic acid without giving its parent (§5.3, p. 8) |
| Genetic modifications | none in [[xiao-2025-ml-omics]], where the process changes rather than the strain (§3, p. 5); designed promoters, UTRs and terminators in [[kim-2026-genai-synbio]] (pp. 6–7); TEF1, PGK1, GPD and GAL1/GAL10 cassettes, the α-factor secretion signal, and CRISPR-Cas as the species' standard editing tool in [[guo-2026-milk-proteins]] (§3.1, p. 7). [[lu-2026-microbial-proteins]] adds globin expression under the GAL1 promoter with δ-aminolevulinic acid supplementation and HEM1 overexpression, subcellular relocation of heme enzymes, and [[crispr-cas9]] disruption of heme-degrading genes (§2.1.2, p. 4; §3.3.1, p. 15; §3.3.2, p. 16). See [[heme-biosynthesis-pathway]]. [[li-2024-phenolic-acids]] adds pathway-level edits: a heterologous phosphoketolase with phosphotransacetylase to raise erythrose-4-phosphate, tyrosine ammonia lyase from two source organisms, and cofactor supply and recycling for caffeic acid (§3.2, p. 4; §5.2, p. 8; §5.3, p. 8) |
| Products | yeast biomass with ethanol as a byproduct ([[xiao-2025-ml-omics]] §3, p. 5); therapeutic and food proteins, α-amylase in the secretion studies ([[guo-2026-milk-proteins]] §3.1, p. 7; §3.2, p. 9); expression itself is the readout in [[kim-2026-genai-synbio]] (p. 7); human, porcine and bovine [[hemoglobin]], porcine and bovine [[myoglobin]], [[monellin]] and bovine [[beta-casein]] in [[lu-2026-microbial-proteins]] (Table 1, pp. 5–6); the metabolites [[p-coumaric-acid]] (12.5 g/L, the review's the highest p-CA titre the review reports, though not its highest phenolic-acid titre, which is 36.6 g/L 4-HBA in *P. putida*; ingest observation) and [[caffeic-acid]] (5.5 g/L) in [[li-2024-phenolic-acids]] (§5.2, p. 8; §5.3, p. 8). Titres in Quantitative Data |
| Approach combination | no strain engineering in [[xiao-2025-ml-omics]]: the process was optimised by deep learning, by deep reinforcement learning per the reference title (§3, p. 5; reference 56, p. 22). In [[kim-2026-genai-synbio]] the design is computational and the yeast is the test host (p. 7). In [[guo-2026-milk-proteins]] host-side engineering is layered: promoter and signal-peptide choice, then constraint-model-guided tuning of central metabolic nodes (pcSecYeast: LPD1, MDH1, ACS1), then chaperone and [[unfolded-protein-response]] engineering (§3.1, p. 7; §3.2, p. 9). In [[li-2024-phenolic-acids]] the host is picked for tolerance and P450 expression, then precursor supply is balanced through the [[pentose-phosphate-pathway]] and cofactors are recycled; no phosphotransferase-system edit is needed, since this species does not use one for glucose uptake (§3.1, p. 2; §3.2, p. 4; §5.2–5.3, p. 8) |
| Source wording | "DL has been applied to optimize fed-batch fermentation processes for baker's yeast" ([[xiao-2025-ml-omics]] §3, p. 5); "high-activity yeast promoters through screening, in silico evolution, and gradient-based optimization" ([[kim-2026-genai-synbio]] p. 7); "a proteomic constraint model, pcSecYeast, based on *Saccharomyces cerevisiae* protein secretion" ([[guo-2026-milk-proteins]] §3.2, p. 9); "The yeast *S. cerevisiae*, which is highly robust against the toxicity of secondary metabolites and exhibits superior expression of membrane-bound cytochrome P450 oxidases, is an attractive platform" ([[li-2024-phenolic-acids]] §5.2, p. 8) |
| Classification rationale | `Heterologous expression` from [[guo-2026-milk-proteins]], which treats the species as a host for foreign proteins (§3.1, p. 7); `CRISPR/genome editing` from the same source's account of CRISPR-Cas as the species' standard editing toolkit (§3.1, p. 7); `Computational/ML-guided` from [[kim-2026-genai-synbio]]'s DL-designed promoters tested in yeast (p. 7) and from the constraint-model-guided metabolic tuning in [[guo-2026-milk-proteins]] (§3.2, p. 9). [[xiao-2025-ml-omics]] supports no organism-level engineering value, only process optimisation (§3, p. 5) (ingest inference). `Rational metabolic engineering` is added for [[li-2024-phenolic-acids]], which describes targeted precursor-pathway and cofactor edits in this host (§3.2, p. 4; §5.2–5.3, p. 8) |
| Sources reviewed | [[xiao-2025-ml-omics]], [[kim-2026-genai-synbio]], [[guo-2026-milk-proteins]], [[lu-2026-microbial-proteins]], [[li-2024-phenolic-acids]] |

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

### In [[lu-2026-microbial-proteins]] (§2.1.1–§2.1.2, p. 4; §2.2.1, p. 8; §2.3.1, p. 9; §3.2, pp. 14–15; §3.3.1–§3.3.2, pp. 15–16; Table 1, pp. 5–6)

- **The host for globins that do not need to be secreted.** It carries human (174.2 mg/L), porcine
  (258.2 mg/L) and bovine (203.9 mg/L) [[hemoglobin]], and porcine (85.9 mg/L) and bovine
  (68.9 mg/L) [[myoglobin]] — roughly an order of magnitude below [[corynebacterium-glutamicum]] for
  the same myoglobins, which Table 1 gives as 1140 and 560 mg/L (ingest observation)
  (§2.1.1–§2.1.2, p. 4; Table 1, p. 5).
- **The myoglobin route is cofactor engineering:** "codon-optimized porcine and bovine myoglobin
  genes under the GAL1 promoter… accomplished through δ-aminolevulinic acid supplementation and HEM1
  gene overexpression to enhance heme biosynthesis. The recombinant proteins demonstrated functional
  oxygen-binding capacity and meat-like coloration properties" (§2.1.2, p. 4). CRISPR/Cas9 was later
  "employed to disrupt genes encoding heme-degrading proteins, thereby reducing heme turnover and
  further increasing Hb accumulation" (§3.3.2, p. 16), and "strategic subcellular localization of
  these enzymes significantly improved the efficiency of heme production" (§3.3.1, p. 15).
- **Food-grade status is why it is used for monellin:** "The development of a single-chain variant
  enabled efficient expression in food-grade *S. cerevisiae* (675 mg/L)" — against 2620–2710 mg/L for
  the same protein in [[komagataella-phaffii]] (§2.2.1, p. 8). It is also listed among the
  "GRAS-certified strains (*B. subtilis*, *S. cerevisiae*, *K. marxianus*)… preferred for food
  applications" (§3.2, p. 15).
- **Its stated limit matches [[guo-2026-milk-proteins]]:** "While *S. cerevisiae* benefits from
  extensive characterization, its nonmammalian glycosylation patterns may limit certain applications"
  (§3.2, p. 14). The β-casein result is the illustration: 10 mg/L with "O-glycosylation of about
  7 kDa", against 700–1000 mg/L in *P. pastoris* (§2.3.1, p. 9).

### In [[li-2024-phenolic-acids]] (§3.2, p. 4; §5.2–5.3, p. 8)

- **Chosen for tolerance, not for folding.** The reason given for using this yeast is the opposite of the
  protein sources' reason: it "is highly robust against the toxicity of secondary metabolites and
  exhibits superior expression of membrane-bound cytochrome P450 oxidases" (§5.2, p. 8) — the two
  properties that matter when the product is a cytotoxic small molecule made by a P450-dependent
  pathway. Its glycosylation, the limitation the protein sources dwell on, is irrelevant here (ingest
  observation).
- **The review's p-coumaric acid record.** 12.5 g/L at 154.9 mg/g glucose, from the phosphoketolase
  route of the [[pentose-phosphate-pathway]] with carbon distribution balanced between glycolysis and
  aromatic amino acid biosynthesis; the review says the study "laid the foundation for the industrial
  biosynthesis of p-CA" (§5.2, p. 8). An earlier strain with [[tyrosine-ammonia-lyase]] from
  *Flavobacterium johnsoniae* gave 1.93 g/L.
- **Caffeic acid by cofactor engineering.** Strain RB209HU reached 5.5 g/L "via enhancing the supply and
  recycling of cofactors" such as NADPH and FADH₂ (§5.3, p. 8).
- **No phosphotransferase edit needed:** unlike [[escherichia-coli]] and
  [[corynebacterium-glutamicum]], this species does not use that system for glucose uptake, "so it is
  unnecessary to engineer the system" (§3.1, p. 2).
- **A toxicity benchmark.** [[vanillin]] "significantly affected the growth of *S. cerevisiae* at
  0.5 g/L", while its β-D-glucoside "showed no effect on biomass up to 25 g/L" — the review's argument
  for glycosidation (§4.5, p. 7).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Titer of porcine hemoglobin | 258.2 | mg/L | *Saccharomyces cerevisiae*; strain not stated | not stated | not stated | [[lu-2026-microbial-proteins]] §2.1.1, p. 4; Table 1, p. 5 |
| Titer of bovine hemoglobin | 203.9 | mg/L | *Saccharomyces cerevisiae*; strain not stated | not stated | not stated | [[lu-2026-microbial-proteins]] §2.1.1, p. 4; Table 1, p. 5 |
| Titer of human hemoglobin | 174.2 | mg/L | *Saccharomyces cerevisiae*; strain not stated | not stated | not stated | [[lu-2026-microbial-proteins]] §2.1.1, p. 4; Table 1, p. 5 |
| Titer of porcine myoglobin | 85.9 | mg/L | *Saccharomyces cerevisiae*; strain not stated | not stated | GAL1 promoter; δ-aminolevulinic acid supplementation; HEM1 overexpression | [[lu-2026-microbial-proteins]] §2.1.2, p. 4; Table 1, p. 5 |
| Titer of bovine myoglobin | 68.9 | mg/L | *Saccharomyces cerevisiae*; strain not stated | not stated | as above | [[lu-2026-microbial-proteins]] §2.1.2, p. 4; Table 1, p. 5 |
| Titer of monellin, single-chain variant | 675 | mg/L | *Saccharomyces cerevisiae*; strain not stated | not stated | monellin gene overexpression; food-grade host | [[lu-2026-microbial-proteins]] §2.2.1, p. 8; Table 1, p. 5 |
| Titer of bovine β-casein | 10 | mg/L | *Saccharomyces cerevisiae*; strain not stated | not stated | wild-type β-casein; O-glycosylation of about 7 kDa observed | [[lu-2026-microbial-proteins]] §2.3.1, p. 9; Table 1, p. 6 |
| Increase in yeast yield from DL-optimised feeding | 25.66 | % | [[saccharomyces-cerevisiae]] (baker's yeast; strain not stated) | not stated | fed-batch; feeding adjusted to real-time metabolic cues; medium, temperature, time not stated | [[xiao-2025-ml-omics]] §3, p. 5 |
| Titer; yield of p-coumaric acid | 12.5; 154.9 | g/L; mg/g glucose | *Saccharomyces cerevisiae*; strain not stated | not stated | fed-batch; phosphoketolase pathway; E4P and PEP balanced | [[li-2024-phenolic-acids]] §5.2, p. 8; Table 2, p. 3 |
| Titer of p-coumaric acid, earlier strain | 1.93 | g/L | *Saccharomyces cerevisiae*; strain not stated | not stated | TAL from *F. johnsoniae* | [[li-2024-phenolic-acids]] §5.2, p. 8 |
| Titer of caffeic acid, strain RB209HU | 5.5 | g/L | *Saccharomyces cerevisiae* RB209HU | not stated | fed-batch; cofactor supply and recycling; yield 31.8 mg/g | [[li-2024-phenolic-acids]] §5.3, p. 8; Table 2, p. 3 |
| p-Coumaric acid improvement from phosphoketolase and phosphotransacetylase | >40 | % | *Saccharomyces cerevisiae*; strain not stated | not stated | heterologous PHK and PTA introduced | [[li-2024-phenolic-acids]] §3.2, p. 4 |
| Vanillin concentration significantly affecting growth; tolerated as the β-D-glucoside | 0.5; up to 25 | g/L | *Saccharomyces cerevisiae*; strain not stated | not stated | growth comparison; other conditions not stated | [[li-2024-phenolic-acids]] §4.5, p. 7 |

## Relationships

- **used-in-process** [[fed-batch-fermentation]]; [[metabolic-engineering]] of [[phenolic-acid]]s
- **produces** yeast biomass; ethanol (byproduct); [[p-coumaric-acid]] and [[caffeic-acid]]
- **uses** [[pentose-phosphate-pathway]] (phosphoketolase route) and the [[shikimate-pathway]]
- **contrasts-with** [[escherichia-coli]] and [[corynebacterium-glutamicum]], which need their glucose
  phosphotransferase system replaced to free phosphoenolpyruvate

## Sources

- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §3, p. 5; reference 56, p. 22
- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): pp. 7, 8
- [[guo-2026-milk-proteins]] (`rational design milk proteins.pdf`): §3.1, p. 7; §3.2, p. 9
- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §2.1.1, p. 4; §2.1.2, p. 4;
  §2.2.1, p. 8; §2.3.1, p. 9; §3.2, pp. 14–15; §3.3.1, p. 15; §3.3.2, p. 16; Table 1, pp. 5–6
- [[li-2024-phenolic-acids]] (`08 metabolic engineering phenolic acids.pdf`): §3.1, p. 2; §3.2, p. 4;
  §4.5, p. 7; §5.2, p. 8; §5.3, p. 8; Table 2, p. 3
