---
title: "Directed evolution"
type: entity
category: engineering-method
aliases: ["DE"]
sources: [wu-2026-food-enzymes, kim-2026-genai-synbio, lu-2026-microbial-proteins, shi-2026-ai-enzyme-engineering, ullah-2026-enzyme-engineering, chen-2020-terpenoid-flavor]
created: 2026-10-16
updated: 2026-10-27
---

# Directed evolution

**Definition:** Engineering enzymes by iterative mutagenesis and high-throughput screening, without needing
structural knowledge; the review treats it as the historical starting point that rational and AI-driven
design were developed to overcome ([[wu-2026-food-enzymes]] §1, pp. 1–2).

## Key Details

### In [[wu-2026-food-enzymes]] (§1, pp. 1–2)

- Stated strengths and limits: it does not require structural knowledge, but is labour-intensive and
  "often constrained by the local fitness landscape, making it difficult to reach global optima in the
  vastness of sequence space" (§1, p. 1).
- This limitation is the review's stated reason for the emergence of semi-rational and rational design
  strategies (§1, p. 1).
- The contrast is repeated when sequence-based design is introduced: compared with directed evolution, which
  relies on random mutation screening, sequence-based rational design analyses evolutionary signals to find
  variants already optimised by natural selection (§2, p. 2).
- The conclusion frames the whole field as having "shifted from the stochastic exploration of directed
  evolution toward a systematic investigation of sequence–structure–function relationships" (§6, p. 14).
- It is not dismissed: the review notes that an ancestral scaffold with stability and plasticity lays a
  foundation "for subsequent design and directed molecular evolution", so the two are presented as
  complementary (§2.2, p. 4).
- [[de-novo-protein-design]] is contrasted with it as well: de novo design enables atomic-level planning of
  backbone and sequence, which directed evolution cannot do (§4, p. 11).


### In [[kim-2026-genai-synbio]] (pp. 4, 7)

- A third source, which reports the method being moved in silico rather than performed in the laboratory:
  "Integration of PLM-based generative models into in silico directed evolution platforms such as
  [[evolvepro]] is further accelerating context-specific protein engineering through model-guided
  exploration and iterative optimization" (p. 4).
- The stated gain is in rounds, not in hit rate: [[active-learning]] "identifies experiments expected to
  yield maximal information gain and enables the generation of highly active mutants with minimal
  evolutionary cycles" (p. 4). No cycle count or activity value is given `(ingest observation)`.
- The same idea is applied to DNA, with the evolutionary regime itself simulated: predictive DL-guided
  in silico evolution of yeast promoters was extended "by simulating evolutionary regimes such as random
  genetic drift, directional adaptation, and stabilizing selection, providing a design framework for
  promoters with targeted expression levels and evolutionary properties" (p. 7).

### In [[lu-2026-microbial-proteins]] (§2.5.3, p. 12)

- The review mentions directed evolution once, and as a downstream beneficiary rather than a method
  it reports: the *Candida antarctica* lipase B expression system in [[escherichia-coli]] Origami B,
  "validated in both shake flask and microtiter plate scales, establishes a robust platform for
  high-throughput screening applications, including directed evolution experiments" (§2.5.3, p. 12).
- No campaign, library, round count or variant is described anywhere in this source, which engineers
  hosts and processes rather than protein sequences (ingest observation). See [[lipase]].

### In [[shi-2026-ai-enzyme-engineering]] (§1, pp. 1–3; §3.3, pp. 6–7; §4.2, p. 9; Table 1, p. 6)

- **Defined as the historical baseline:** "This iterative “design-test-learn” cycle mimics natural
  selection by performing random mutagenesis and high-throughput screening to identify variants with
  improved traits" (§1, pp. 1–3). See [[design-build-test-learn-cycle]].
- **Its two stated limits.** First the "curse of dimensionality": for a 200-residue protein the sequence
  space is 20²⁰⁰, "a number that exceeds the estimated number of atoms in the observable universe", of
  which evolution and laboratory work have sampled "only an infinitesimal fraction" (§1, pp. 1–3).
  Second, "DE is inherently reactive rather than proactive; it optimizes existing scaffolds but rarely
  identifies entirely novel structural solutions for challenging chemical transformations" (§1,
  pp. 1–3).
- **Cost scaling is given as the practical objection:** "Traditional methods often involve a massive
  consumptive force, where the cost of experimental characterization increases linearly or exponentially
  with the desired level of optimization, leading to diminishing returns in catalytic efficiency and
  selectivity" (§1, pp. 1–3).
- **But it is not displaced — it is moved downstream.** De novo design reaches foldable scaffolds far more
  often than catalytically useful ones, "necessitating postcomputational experimental directed
  evolution"; Table 1 records that de novo catalytic efficiency is "moderate, often requires laboratory
  DE" (§3.3, pp. 6–7; Table 1, p. 6).
- **And it is being absorbed into the models:** [[evolvepro]] "utilizes PLMs to perform rapid in silico
  directed evolution, nominating high-fitness variants by navigating the complex fitness landscape of
  enzymes like T7 RNA polymerase" (§4.2, p. 9).
- This source's framing matches [[kim-2026-genai-synbio]]'s: generation does not replace evolution, it
  supplies its starting point (ingest observation).

### In [[ullah-2026-enzyme-engineering]] (§2.2, pp. 3–5; §2.5, p. 5; Table 1, p. 4)

- **The per-round yield is quantified**, which no other source in the wiki does: "The efficiency per
  round of evolution is often low (typically 0.1−1% of beneficial mutations per round), requiring
  multiple iterations" (§2.2, p. 5).
- **Its methods are named individually:** "random mutagenesis use[s] error-prone PCR to introduce
  mutations throughout the enzyme's structure. DNA shuffling generates a greater variety of enzymes by
  combining multiple desirable mutations into a single nucleic acid sequence", with "automated testing
  systems" screening each cycle and the best clones becoming the next template (§2.2, pp. 3–5). See
  [[error-prone-pcr]], [[dna-shuffling]], [[high-throughput-screening]]. Table 1 adds StEP, SCHEMA
  recombination, FACS and droplet microfluidics as further tools (p. 4).
- **Library size, stated:** "Very large (10⁶−10⁹)", against "Small (<100 variants)" for
  [[rational-design]] and "Medium (10²−10⁵)" for [[semi-rational-design]] (Table 1, p. 4).
- **What it buys and what it costs.** Advantages tabulated: "Applicable to any enzyme; no mechanistic
  knowledge required; Nobel Prize-validated; effective for non-natural activities"; limitations:
  "Labor-intensive; requires robust HTS assay; risk of epistasis; low frequency of beneficial mutations
  per round" (Table 1, p. 4). The body adds that the outcome "heavily depends on the availability of
  robust assays capable of pointing out improved variants at a rapid rate" (§2.2, p. 5).
- **Its distinctive strength is finding what design would not look for:** it "often discovers unexpected
  mutations that give rise to their beneficial effects by mechanisms like improved kinetics of folding,
  enhanced conformational flexibility, or optimized dynamics of proteins" (§2.2, p. 5).
- **Still current:** it "remains a cornerstone of classical enzyme engineering and is widely used today
  in both academic research and industrial enzyme development" (§2.2, p. 5).

The 0.1−1 % per-round figure and [[shi-2026-ai-enzyme-engineering]]'s 20²⁰⁰ sequence-space argument are
not competing numbers: one measures the hit rate of a round, the other the size of the space being
sampled (ingest observation).


### In [[chen-2020-terpenoid-flavor]]

- **Drawn as a tool, named nowhere in the text.** Figure 3's "Enzyme engineering and screening" panel
  shows protein structures around a circular arrow labelled `Directed evolution` (Fig. 3, p. 4), but no
  body paragraph describes a directed-evolution campaign, library or selection on any terpenoid enzyme
  (ingest observation).
- **What the text does instead is screen natural diversity and make single designed substitutions**:
  9 geraniol synthases compared across hosts, CrtE/CrtB/CrtI homologues from 9, 5 and 7 hosts, and the
  point mutations ispA S81F, ClLimS H570Y and SpSabS H561F (§Translational and Post-Translational
  Control…, p. 6). See [[terpene-synthase]] and [[prenyltransferase]].
- **At strain level the equivalent is [[adaptive-laboratory-evolution]]**, which the review does
  describe in full — 200 generations under limonene, with the causal mutation found by sequencing
  afterwards (§Genomic…, p. 7). The division is consistent: evolution for whole-cell properties such
  as tolerance, design for single enzymes (ingest inference).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Beneficial mutations per round | 0.1−1 | % | n/a | in vitro | stated as typical; multiple iterations required | [[ullah-2026-enzyme-engineering]] §2.2, p. 5 |
| Library size | Very large (10⁶−10⁹) | variants | n/a | in vitro | as tabulated; prior knowledge "Low (no structure required)" | [[ullah-2026-enzyme-engineering]] Table 1, p. 4 |

## Relationships

- **contrasts-with** [[rational-design]], [[consensus-sequence-design]], [[de-novo-protein-design]]
- **uses** [[error-prone-pcr]], [[dna-shuffling]], [[high-throughput-screening]]
  ([[ullah-2026-enzyme-engineering]] §2.2, pp. 3–5)
- **contrasts-with** [[semi-rational-design]] and [[mlde]], which narrow the library it randomises
- **predecessor-of** [[rational-design]] in the review's historical account
- **part-of** combined workflows after [[ancestral-sequence-reconstruction]]

## Sources

- [[wu-2026-food-enzymes]] (`From evolution to rational design.pdf`): §1, pp. 1–2; §2, p. 2; §2.2, p. 4;
  §4, p. 11; §6, p. 14
- [[kim-2026-genai-synbio]] (`GenAI for synbio.pdf`): pp. 4, 7
- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §2.5.3, p. 12
- [[shi-2026-ai-enzyme-engineering]] (`09 structural to de novo.pdf`): §1, pp. 1–3; §3.3, pp. 6–7;
  §4.2, p. 9; Table 1, p. 6
- [[ullah-2026-enzyme-engineering]] (`10 AI driven biocatalyst design.pdf`): §2.2, pp. 3–5; §2.5, p. 5;
  Table 1, p. 4
- [[chen-2020-terpenoid-flavor]] (`12 terpenoid flavor and fragrance.pdf`): §Translational and Post-Translational Control…, p. 6; §Genomic and Strain Optimization, p. 7; Fig. 3, p. 4
