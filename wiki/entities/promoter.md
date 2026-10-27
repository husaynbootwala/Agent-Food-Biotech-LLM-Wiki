---
title: "Promoter"
type: entity
category: gene-protein
aliases: ["promoters", "synthetic promoter"]
sources: [kim-2026-genai-synbio, guo-2026-milk-proteins, lu-2026-microbial-proteins, chen-2020-terpenoid-flavor, du-2024-synthetic-promoter]
created: 2026-10-22
updated: 2026-10-27
---

# Promoter

**Definition:** A cis-regulatory DNA element governing transcription of the gene downstream of it. The
article counts promoters among the [[cis-regulatory-element]]s that "govern spatiotemporal gene
expression and form the foundation of synthetic gene circuit design"
([[kim-2026-genai-synbio]] p. 6); Fig. 3C draws one as two adjacent boxes labelled "Proximal" and
"Core" with a bent transcription-start arrow (Fig. 3C, p. 4; image).

## Key Details

### In [[kim-2026-genai-synbio]] (pp. 4, 6–7)

The promoter is the DNA part the article reports most design work on. It groups that work into four
kinds of framework.

- **Unconditional generation (GAN).** "A pioneering study employed a Wasserstein GAN (WGAN) trained on
  native *E. coli* promoters to generate synthetic variants with tunable expression strengths, which
  were validated in *E. coli*" (p. 6). The article's verdict on this first wave is that it
  "established the feasibility of generative AI-guided synthetic CRE variant designs but remained
  confined to functional plausibility within isolated elements without capturing long-range or
  combinatorial dependencies" (p. 6). See [[generative-adversarial-network]], [[escherichia-coli]].
- **Conditional generation.** [[deepseed]] "designs synthetic promoters by optimizing flanking
  sequences around transcription factor binding sites conditioned on user-defined seed elements";
  the approach "captures promoter regulatory grammar and enables the design of prokaryotic and
  eukaryotic small-molecule-inducible synthetic promoters, validated in *E. coli* and human cells"
  (p. 6).
- **Predictive-DL-guided optimization.** A foundational study established "sequence-to-expression
  predictive DL-guided iterative design frameworks for high-activity yeast promoters through
  screening, in silico evolution, and gradient-based optimization" (p. 7). Related work extended
  predictive-DL-guided in silico evolution of yeast promoters by simulating evolutionary regimes —
  "random genetic drift, directional adaptation, and stabilizing selection" — giving "a design
  framework for promoters with targeted expression levels and evolutionary properties" (p. 7). The
  article notes that such methods are "not explicitly generative" yet remain "one of the most widely
  adopted approaches for context-specific regulatory DNA design in synthetic biology" (p. 7). See
  [[saccharomyces-cerevisiae]].
- **Generation coupled to optimization.** [[promodgde]] "exemplifies this approach, combining
  diffusion-GAN-based generation with reinforcement learning and evolutionary optimization", and
  "enabled the design of promoters with targeted expression strengths in *E. coli* and *Saccharomyces
  cerevisiae*, achieving over 60% experimental success" (p. 7; see the table below).

Further points the article makes about promoters specifically:

- **Multi-component design.** Models trained on native yeast genomic sequences and "fine-tuned across
  the full transcriptional dynamic range" enabled "the de novo synthesis of multi-component
  regulatory architectures comprising promoters, UTRs, and terminators, paving the way for more
  programmable and reliable gene regulation in synthetic biology" (p. 6). See
  [[untranslated-region]].
- **What constrains promoter design.** The difficulty is attributed to "the intrinsic complexity of
  cis-regulatory logic, governed by chromatin state, transcription factor binding, epigenetic
  landscapes, and higher-order architectural features that vary across biological contexts" (p. 6).
- **Promoters as the target of enhancers.** Fig. 3C shows the looped enhancer fibre bringing a yellow
  [[enhancer]] box into contact with a grey "Promoter" box, with a cluster of transcription factors
  (Fig. 3C, p. 4; image).
- The article gives no promoter sequences, lengths, expression values or induction ratios; for every
  framework above, the strength of the "tunable", "targeted" or "high-activity" result is not stated
  `(ingest observation)`.
- [[coda]] is the mammalian counterpart of this line of work but is applied to [[enhancer]]s rather
  than promoters (p. 7).

### In [[guo-2026-milk-proteins]] (§3.1, pp. 5–8; Table 1, p. 11)

- A second source, which treats promoters not as design targets but as the per-host toolkit a milk
  protein chassis is chosen and built with, naming them host by host as printed:
  - [[trichoderma-reesei]]: the system has moved from reliance on "the strong cbh1 promoter to a
    diversified promoter library that includes various inducible promoters (cbh2, egl1, egl2, and
    xyn2) and constitutive promoters (cdna1, pdc1, and gpd1)" (§3.1, p. 5);
  - [[komagataella-phaffii]]: "commonly used promoters including the methanol-inducible PAOX1 and the
    constitutive PGAP", where the first "enables high-level induced expression but relies on a
    methanol-based process" and the second "requires no induction, offering more stable expression and
    better scalability" (§3.1, p. 6);
  - [[saccharomyces-cerevisiae]]: "commonly used promoters including the strong constitutive TEF1,
    PGK1, and GPD, as well as the galactose-inducible GAL1/GAL10 promoter" (§3.1, p. 7);
  - [[escherichia-coli]]: "strong promoters such as T7-lac to drive the expression of foreign genes"
    (§3.1, p. 8);
  - [[bacillus-subtilis]]: "the combination of strong constitutive promoters (P43, Pveg) and inducible
    promoters (PxylA, Pspac)" (§3.1, p. 8).
- Promoter strength is one of the handles it lists for fine-tuned regulation of foreign gene
  expression, alongside plasmid copy number and genomic integration (§3.1, p. 8).
- Promoter screening is a reported route to titer: one Table 1 entry reached 122.04 µg/mL of human
  [[alpha-lactalbumin]] in *B. subtilis* by "Screening of promoters and signal peptides"
  (Table 1, p. 11). See [[signal-peptide]], [[titer]].
- Chassis engineering goals named for the two yeasts are promoter-level: methanol-independent strong
  promoter systems for *K. phaffii* (§3.1, p. 7) and cellulose-independent strong promoter systems for
  *T. reesei* (§3.1, p. 6).


### In [[chen-2020-terpenoid-flavor]]

- **Three kinds of promoter, drawn as three distinct tools**: a library of static promoters of graded
  strength, transcription-factor control (the blue-light-responsive EL222 system), and dynamic
  promoters that respond to a metabolite (Fig. 3, top row, p. 4).
- **The case against static libraries is combinatorial.** They "often require constructing many
  combinations of gene constructs to identify the optimal transcription levels", and the pathways here
  run to a dozen enzymatic steps, so "it is nearly impossible to fine-tune all the genes
  simultaneously with high resolution" (§Transcriptional Control, p. 5). See
  [[multidimensional-heuristic-process]].
- **The dynamic answer, with its numbers**: the FPP-responsive PrstA and PgadE pair, which balanced a
  sesquiterpene pathway until "no FPP detected" and raised [[zeaxanthin]] 2-fold
  (§Transcriptional Control, p. 5). See [[dynamic-regulation]].
- **Ergosterol-repressed promoters** are the yeast example of the same idea, creating "a feed-back
  control loop at transcriptional level" (p. 5).
- Table 2 attributes three results to promoter-level control: 722.46 mg/L zeaxanthin by "dynamic
  promoter control", and the two *S. cerevisiae* rows combining an orthogonal NPP pathway with a
  "dynamic promoter" (Table 2, p. 3).

### In [[lu-2026-microbial-proteins]] (§2.1.1, p. 4; §2.2.2, p. 9; §2.4.1, p. 10; §2.5.1, p. 11; §2.5.3, p. 12; §3.3.1, p. 15)

- **Promoter choice is the lever the review pulls most often**, and in this source it is usually
  about avoiding methanol rather than raising strength. In [[komagataella-phaffii]]: the
  methanol-inducible PAOX1 is the default (soy leghemoglobin, beefy–meaty peptide at the alcohol
  oxidase 1 locus, bovine β-casein, Lip2 lipase); the constitutive glycolytic PTEF, PGAP and PPGK
  replaced it for [[chymosin]], "with the PTEF-driven system achiev[ing] superior production
  compared to PAOX1"; and a glucose-inducible G1 promoter gave 2800 mg/L porcine [[lactoferrin]]
  (§2.3.1, p. 9; §2.4.1, p. 10; §2.5.1, p. 11; §2.5.3, p. 12).
- Other promoters named: the self-inducible PsrfA for multicopy [[beefy-meaty-peptide]] expression in
  [[bacillus-subtilis]] (§2.2.2, p. 9); GAL1 for myoglobin in [[saccharomyces-cerevisiae]] (§2.1.2,
  p. 4); the cold-shock cspA promoter for cytoplasmic CalB in [[escherichia-coli]] (§2.5.3, p. 12);
  and PFLD1 as the alternative compared against PAOX1 (§2.5.3, p. 12).
- **Designed promoters:** "using an ML-driven promoter design tool, researchers optimized a
  five-gene tryptophan biosynthesis pathway, increasing production by 106%" (§3.3.1, p. 15), and
  serine recombinase-assisted engineering "facilit[ated] the screening of 95 heterologous promoters"
  in non-model bacteria (§3.3.1, p. 15). See [[machine-learning]].
- The review lists promoters first among the "core genetic parts" of genetic module engineering,
  with ribosome binding sites, untranslated regions, terminators and regulatory proteins (§3.3.1,
  p. 15).

### In [[du-2024-synthetic-promoter]]

The wiki's first primary study of promoter design — the earlier sources are reviews that cite such
work, and this one is a piece of it, by the group whose WGAN [[kim-2026-genai-synbio]] calls "a
pioneering study" (p. 6).

- **What a designed promoter has to get right, as six measurable things.** The paper proposes "a
  structured set of criteria for effectively comparing the performance of generative models"
  (Abstract, p. 2), and they divide cleanly: three knowledge-based — conserved −10 and −35 motifs
  ([[sequence-logo]]), an inter-motif spacing near 17 bp, and dissimilarity from the host genome
  ([[blast]]) — and three data-driven — [[gc-content]], [[k-mer-frequency]] and [[edit-distance]]
  diversity. The first three encode what is known about *E. coli* promoters; the last three ask only
  that the generated distribution match the natural one.
- **The −10 and −35 motifs are the structure everything turns on.** "The core motifs in the −10 and
  −35 regions are known to be the most significant features", with TATAAT at −10, and "the inter
  motif distance between the −10 and −35 regions is typically around 17 bp for better RNA polymerase
  binding" (p. 4). A generated promoter that reproduces the motifs but not the spacing has not
  reproduced the part that matters.
- **A designed promoter should *not* resemble a natural one.** "MDM-generated promoters shall be
  distinct from natural promoters as high level of sequence resemblance will increase the likelihood
  of homologous recombination" (p. 4) — so similarity to the host genome is a defect, checked by
  [[blast]] and found absent (Fig. 2C, p. 5).
- **The design target was 50 bp**, with 80, 165 and 1,000 bp benchmarks used only computationally
  (p. 4). The *in vivo* work is entirely at 50 bp.
- **Result:** 24 [[multinomial-diffusion-model]] designs built, 24 functional, and the paper reports 119%
  of [[bba-j23119]] for its strongest design (p. 7). It is the one result on this page where every designed sequence was
  measured and the reported success rate is complete rather than "over 60%"
  ([[kim-2026-genai-synbio]] p. 7 gives the 60% figure with no denominator; ingest observation).
- **What the construct around the promoter had to control for.** A gene insulator, RiboJ, was placed
  between promoter and ribosome binding site "to ensure that 5′ end of every transcript are identical
  regardless the nature and effect of synthetic promoter", and a DT5 terminator upstream "to prevent
  the influence of upstream components"; the vector is low-copy (p15A) "to ensure that the expression
  level of the reporter gene is not masked by the effect of gene copy numbers" (p. 7). Promoter
  strength measured without those controls is partly a property of the context, not the promoter
  (ingest inference, from the three stated reasons).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Experimental success rate of [[promodgde]]-designed promoters | over 60 | % | [[escherichia-coli]]; [[saccharomyces-cerevisiae]] | not stated | success criterion, target expression strength and n not stated | [[kim-2026-genai-synbio]] p. 7 |
| Titer of human α-lactalbumin from promoter and signal-peptide screening | 122.04 | µg/mL | [[bacillus-subtilis]]; strain not stated | not stated | promoter and signal-peptide screening; no vessel, temperature, pH or time stated | [[guo-2026-milk-proteins]] Table 1, p. 11 |
| Highest activity of a de-novo-generated promoter, relative to [[bba-j23119]] | 119 | % | [[escherichia-coli]] NEB 5-alpha; sfGFP on pMDM-P15A-DT5-RiboJ-B0034-SFGFP-B0015 | microplate | LB + 50 µg/mL chloramphenicol, 1:100 dilution, 8 h, 200 µl/well, triplicates, 485/510 nm over OD₆₀₀; temperature not stated | [[du-2024-synthetic-promoter]] p. 7 |
| Functional fraction of generated promoters selected for testing | 24 / 24 (100) | % | as above | microplate | designs pre-selected by a CNN expression predictor; "functional" = above a random control at 50% GC | [[du-2024-synthetic-promoter]] p. 7 |
| Optimal inter-motif distance between the −10 and −35 regions | around 17 | bp | [[escherichia-coli]] | not stated | background value from the cited literature (refs 29, 30), not measured here; MDM output enriched at 16–18 bp | [[du-2024-synthetic-promoter]] p. 4 |

## Agreements & Contradictions

Register entries that involve this page:

- [[contradictions#gan-limitations-versus-proteingan-success]]: tension (within one source); status open

## Relationships

- **is-a** [[cis-regulatory-element]]
- **part-of** [[synthetic-gene-circuit]] design — promoters "form the foundation" of it (p. 6)
- **used-by** [[deepseed]], [[promodgde]] — frameworks whose design target it is
- **contrasts-with** [[enhancer]], the other CRE class with its own page here
- **validated-by** reporter experiments in [[escherichia-coli]], [[saccharomyces-cerevisiae]] and
  human cells (pp. 6–7)
- **part-of** multi-component regulatory architectures together with [[untranslated-region]]s and
  terminators (p. 6)
- **uses** [[generative-adversarial-network]] and [[diffusion-model]] architectures in the frameworks
  that design it (pp. 6–7)

## Sources

- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): Fig. 3C, p. 4; pp. 6–7
- [[guo-2026-milk-proteins]] (`rational design milk proteins.pdf`): §3.1, pp. 5–8; Table 1, p. 11
- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §2.1.1, p. 4; §2.1.2, p. 4; §2.2.2, p. 9;
  §2.3.1, p. 9; §2.4.1, p. 10; §2.5.1, p. 11; §2.5.3, p. 12; §3.3.1, p. 15
- [[chen-2020-terpenoid-flavor]] (`12 terpenoid flavor and fragrance.pdf`): §Transcriptional Control, p. 5; Table 2, p. 3; Fig. 3, p. 4
- [[du-2024-synthetic-promoter]] (`15 synthetic promoter e.coli.pdf`): Abstract, p. 2; §MDM generates sequences capturing essential biological features of high quality, pp. 4–5; §MDM-generated promoters show high in vivo validation rate, p. 7; §Analysis of sequence logos and §Analysis of inter-motif distance, p. 13; §Analysis of BLAST search outcomes, p. 14; Figs 2–4, pp. 5, 7, 8
