---
title: "Enzyme Engineering: From Classical Strategies to AI-Driven Biocatalyst Design"
type: source
source_type: paper
aliases: ["Ullah et al. 2026", "classical to AI-driven enzyme engineering review"]
sources: [ullah-2026-enzyme-engineering]
raw_file: "10 AI driven biocatalyst design.pdf"
authors: [Mati Ullah, Muhammad Rizwan, Vivian Andoh, Ali Raza, Muhammad Naeem, Muhammad Ihtesham Waheed, Yong Chen]
year: 2026
venue: "Journal of Agricultural and Food Chemistry 74, 24761−24780"
doi: "10.1021/acs.jafc.6c04272"
article_type: "Review"
created: 2026-10-26
updated: 2026-10-26
---

# Enzyme Engineering: From Classical Strategies to AI-Driven Biocatalyst Design

**One-line summary:** A review that places the classical methods — [[rational-design]],
[[directed-evolution]], [[semi-rational-design]] — beside the AI ones and argues that the
[[design-build-test-learn-cycle]] is "the conceptual and practical bridge" between them, while insisting
on "the gap between AI tool capabilities and current claims" (§1, p. 2).

**Extraction:** [[extracted/ullah-2026-enzyme-engineering/fulltext.md|full text]] ·
[[extracted/ullah-2026-enzyme-engineering/audit.md|audit]] ·
[[extracted/ullah-2026-enzyme-engineering/gaps.md|gaps]]

## Overview

The review states three aims: to "map the transition between these paradigms and evaluate their
comparative maturity"; to "critically assesses the gap between AI tool capabilities and current claims";
and to position closed-loop DBTL workflows "as the conceptual and practical bridge between classical and
AI-assisted enzyme engineering" (§1, p. 2). It is explicit about separating "established, experimentally
validated capabilities from emerging and aspirational approaches, with particular attention to data
quality and validation constraints as key rate-limiting factors" (§1, p. 2).

Its distinctive move is to tie each AI method to the classical limitation that produced it: "the
mechanistic opacity of directed evolution motivated ML-guided fitness landscape modeling; the structural
data requirements of rational design motivated AlphaFold-enabled structure prediction; and the
experimental bottleneck of both approaches motivated DBTL automation" (§2.1, p. 3).

The whole 20-page article was read, text, both tables and all six figures. It cites no supplementary
material, and nothing it refers to is missing from the PDF
([[extracted/ullah-2026-enzyme-engineering/gaps.md|gaps]]).

## Key Contributions

- **A six-strategy comparison** — rational design, directed evolution, semirational design, de novo
  computational design, ML-guided engineering and metagenomic mining — with library size, prior
  knowledge required, advantages, limitations and a representative application for each
  ([[extracted/ullah-2026-enzyme-engineering/tables/table-1.md|Table 1]], p. 4).
- **A twelve-tool table** with capabilities and parameter counts, which is where this review's hard
  numbers live ([[extracted/ullah-2026-enzyme-engineering/tables/table-2.md|Table 2]], p. 11).
- **Two autonomous DBTL case studies with their search budgets:** the SAMPLE platform improving a
  glycoside hydrolase over 20 iterations "while investigating less than 2% of the sequence space", and
  BO-EVO reaching a 4.8-fold specificity gain on RhlA "while examining only 1% of the potential
  variants" (§3.5, p. 8). See [[biofoundry]], [[bayesian-optimization]].
- **A maturity ranking of the AI design categories** by data requirement and validation difficulty, from
  predictive mutation ranking (established, 100−1000 labeled sequences, no structure needed) through
  inverse folding to scaffold generation, "the latest frontier … but catalytic activity design is
  currently difficult" (§4, p. 8).
- **The food and agriculture constraints spelled out** (§5, p. 12): GRAS-equivalent compliance with
  toxicity and allergen testing, a working window of 4−50 °C and moderate pH, and heterogeneous food
  matrices whose components "may be inhibitors for enzymes" — against laboratory testing on pure
  substrates. See [[food-matrix-effects]], [[gras]].

## Experimental System

A review; it reports others' results and runs no experiments.

- **Enzymes named with a case:** *Candida antarctica* [[lipase]] B, whose enantioselectivity in "ester
  flavor creation" was improved by [[bayesian-optimization]]; [[pectinase]], improved by deep learning
  "in tobacco processing"; [[phytase]], semirationally engineered "for improving phosphate liberation in
  the application of phytases in animal feed"; a glycoside hydrolase (SAMPLE) and RhlA (BO-EVO) (§2.3,
  p. 5; §3.5, p. 8; §4, p. 8).
- **Computational models:** [[alphafold2]], [[esmfold]], [[rosettafold]], [[rfdiffusion]],
  [[proteinmpnn]], [[progen2]], [[mlde]], [[bayesian-optimization]],
  [[generative-adversarial-network]], [[variational-autoencoder]], zero-shot predictors
  ([[zero-shot-prediction]], EVmutation/ESM-1v), [[molecular-dynamics]] with [[qm-mm]], and
  [[rosetta]]/RosettaEnzDes (Table 2, p. 11).
- **Architectures:** [[convolutional-neural-network]], [[recurrent-neural-network]],
  [[graph-neural-network]], [[protein-language-model]], with [[random-forest]],
  [[support-vector-machine]] and [[gradient-boosting]] as the classical learners (§4.1, pp. 9–10;
  Fig. 4, p. 8).
- **Organisms, in the synthetic-biology section:** [[escherichia-coli]] (lycopene and isobutanol) and
  [[yarrowia-lipolytica]] (fatty acids) (§4.3, p. 12).

## Conditions & Scale

- **Scale:** `in silico` for the model work; `in vitro` for the enzyme cases; no fermentation titer,
  bioreactor volume or pilot run is reported anywhere (ingest observation).
- **The one process window the review gives is for food:** enzymes "need to work under moderate
  temperature ranges (4−50 °C), moderate pH, and in the presence of food-related components" (§5,
  p. 12).
- **Search budgets are given instead of conditions** for the DBTL cases: 20 iterations and under 2 % of
  sequence space (SAMPLE), 1 % of variants (BO-EVO) (§3.5, p. 8).
- No temperature, pH, buffer or substrate accompanies any fold-improvement in Table 2 (ingest
  observation).

## Scope & Structure

1. **Classical strategies (§2, pp. 2–6).** Rational design from X-ray, NMR and cryo-EM structures;
   directed evolution by [[error-prone-pcr]] and [[dna-shuffling]]; [[semi-rational-design]] by
   [[saturation-mutagenesis]] and consensus; the supporting tools — gene synthesis, modular cloning,
   robotic assembly, [[high-throughput-screening]], microfluidics, [[cell-free-protein-synthesis]].
2. **Transition to data-driven work (§3, pp. 6–8).** Data growth, bioinformatics, ML prediction,
   structure prediction with deep learning, and the closed-loop DBTL framework.
3. **AI-driven design (§4, pp. 8–12).** The design categories by maturity, ML and DL approaches, de novo
   design by the RFdiffusion → ProteinMPNN → AlphaFold pipeline, and integration with
   [[synthetic-biology]].
4. **Challenges (§5, p. 12).** Data quality and bias, validation, and the food-specific regulatory and
   matrix constraints.

## Main Claims

- **Classical methods are not obsolete:** they "remain just as valid today as they were many decades ago"
  and are "of paramount and continued importance", with knowledge of them "vital for understanding how
  this field has evolved" (§2, p. 3; §2.5, p. 5).
- **Directed evolution's cost is quantified:** "The efficiency per round of evolution is often low
  (typically 0.1−1% of beneficial mutations per round), requiring multiple iterations" (§2.2, p. 5).
- **Rational design misses what lies outside the active site,** because function "not only depends upon
  their structure but also upon their flexibility", so mutations at "computationally favorable sites"
  can still lose activity through conformational change, electrostatic disturbance or epistasis (§2.1,
  p. 3).
- **AI maturity is uneven and should be stated as such.** Predictive mutation ranking is "well-developed
  and used broadly"; inverse folding "has been shown to produce structurally viable designs; however,
  experimental functional verification still needs to occur"; scaffold generation is "the latest
  frontier" where "catalytic activity design is currently difficult" (§4, p. 8).
- **DBTL is the bridge,** and the autonomous platforms are the evidence: SAMPLE and BO-EVO reached their
  gains while sampling 1–2 % of the available space (§3.5, p. 8; §2.1, p. 3).
- **Food applications carry constraints the laboratory does not.** Beyond catalytic characterization,
  AI-designed food enzymes need "considerable testing for toxicity and allergen potential" to meet
  GRAS-equivalent criteria, and must work in heterogeneous matrices rather than on pure substrates
  (§5, p. 12).
- **Data, again, is the limit:** quality experimental data are lacking "especially for noncommon
  reactions, harsh conditions, or non-natural substrates", and "Many current data sets are skewed toward
  common enzyme families, hindering machine learning models' ability to make generalizable predictions"
  (§5, p. 12).

## Quantitative Results

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Beneficial mutations per round of directed evolution | 0.1−1 | % | n/a | in vitro | stated as typical | §2.2, p. 5 |
| Labeled sequences needed for predictive mutation ranking | 100−1000 | sequences | n/a | in silico | no structural information needed | §4, p. 8 |
| SAMPLE: iterations; sequence space investigated | 20; less than 2 | iterations; % | not stated (no host given) | in vitro | autonomous Gaussian-process agents with cloud laboratory automation | §3.5, p. 8 |
| BO-EVO: specificity increase; variants examined | 4.8-fold; only 1 | -fold; % | RhlA | in vitro | robotic experimentation with Bayesian optimization; rhamnolipid congener biosynthesis | §3.5, p. 8 |
| MLDE improvement in pharmaceutical synthesis | up to 42 | -fold | n/a | not stated | as stated in Table 2 | Table 2, p. 11 |
| ESMFold/ESM-2 parameters; speed vs. AlphaFold2 | 650M−15B; ∼60× faster | parameters; -fold | n/a | in silico | MSA-free folding; pLDDT comparable to AF2 | Table 2, p. 11 |
| ProGen/ProGen2 parameters; training sequences | 6.4B; 280 M | parameters; sequences | n/a | in silico | taxonomy conditioning; validated for lysozyme and chorismate mutase | Table 2, p. 11 |
| Working temperature window for food enzymes | 4−50 | °C | n/a (food processing) | industrial | with moderate pH and food-related components present | §5, p. 12 |

The review reports no reaction conditions with any of the fold-improvements above, so the rows are not
comparable with one another (§7.7; ingest observation).

## Figures & Tables

- **Fig. 1** (p. 2): chronological evolution from classical engineering to AI-driven DBTL workflows.
  → [[extracted/ullah-2026-enzyme-engineering/figures/fig-1.md|description]]
- **Fig. 2** (p. 3): the three classical strategies compared — rational, directed evolution,
  semirational hotspot mutagenesis.
  → [[extracted/ullah-2026-enzyme-engineering/figures/fig-2.md|description]]
- **Fig. 3** (p. 6): the data-driven pipeline.
  → [[extracted/ullah-2026-enzyme-engineering/figures/fig-3.md|description]]
- **Fig. 4** (p. 8): four model architectures and their roles.
  → [[extracted/ullah-2026-enzyme-engineering/figures/fig-4.md|description]]
- **Fig. 5** (p. 9): generative AI pipeline for de novo enzyme design.
  → [[extracted/ullah-2026-enzyme-engineering/figures/fig-5.md|description]]
- **Fig. 6** (p. 10): the AI-driven closed-loop DBTL system.
  → [[extracted/ullah-2026-enzyme-engineering/figures/fig-6.md|description]]
- **Table 1** (p. 4): six engineering strategies compared across ten columns, printed sideways.
  → [[extracted/ullah-2026-enzyme-engineering/tables/table-1.md|Table 1]]
- **Table 2** (p. 11): twelve AI tools with application and capabilities, printed sideways.
  → [[extracted/ullah-2026-enzyme-engineering/tables/table-2.md|Table 2]]
- No equations. All six figures are credited "Created with BioRender.com".

## Limitations & Open Questions

- **Stated by the authors** (§5, p. 12): scarce and skewed training data; validation of AI-designed
  enzymes still requires synthesis, expression and assay; and the food-specific regulatory, temperature
  and matrix constraints above.
- **The review's own claim-checking is asymmetric** (ingest observation): it promises to "critically
  assess the gap between AI tool capabilities and current claims" (§1, p. 2), and does so for the design
  categories of §4, but Table 2's capability column reports vendor-style claims without the validation
  status the text asks for elsewhere.
- **Citation quality** (ingest observation): several references do not support the claims they are
  attached to — references 3–5, on biocontrol of pear decay and a yeast–chitosan culture, are cited for
  the statement that enzymes "facilitate almost every chemical reaction that transpires in biological
  systems", and reference 264, on "Ethical and strategic challenges of AI weapons", is cited for the
  ethics of AI-assisted enzyme engineering ([[extracted/ullah-2026-enzyme-engineering/gaps.md|gaps]]
  item 5). Wiki pages do not lean on these citations as support.
- **Within-source problems** (ingest observation), in
  [[extracted/ullah-2026-enzyme-engineering/gaps.md|gaps]]: "Four different AI-powered enzymatic design
  categories" are announced and only three described (item 1); a malformed citation "111−117118"
  (item 2); reference 5 duplicating reference 4 with a different year (item 3); reference 21 incomplete
  (item 4); Fig. 4's drawing naming fewer architectures than its caption (item 6); Fig. 5's pipeline
  (VAE/GAN/diffusion → structure prediction → energy filtering) differing from §4.2's
  RFdiffusion → ProteinMPNN → AlphaFold pipeline, with no inverse-folding step (item 7); two sentences
  printed twice (item 10); AlphaFold and RaptorX joined into one subject in §3.4 (item 11); and §3.2
  calling directed evolution an in-silico technique (item 12).

- **Two further within-source problems** (ingest observation), in
  [[extracted/ullah-2026-enzyme-engineering/gaps.md|gaps]]: the era ranges of the field's history
  (1970s−1980s through 2015−present) are printed only inside Figure 1, with the text giving no dates for
  these transitions and citing nothing for them (item 8); and Table 2 classifies "GANs & Variational
  Autoencoders (VAEs)" as "ML/Fitness" although that row describes de novo sequence generation and the
  text groups both with generative models (item 9).

## Entities

- [[semi-rational-design]], [[site-directed-mutagenesis]], [[error-prone-pcr]], [[dna-shuffling]],
  [[saturation-mutagenesis]], [[high-throughput-screening]], [[mlde]]: engineering-method, the classical
  and hybrid methods this review brings into the wiki
- [[esmfold]]: computational-model, new here
- [[zero-shot-prediction]], [[digital-twin]]: concept, new here
- [[pectinase]]: enzyme, new here
- [[rational-design]], [[directed-evolution]], [[design-build-test-learn-cycle]],
  [[de-novo-protein-design]], [[bayesian-optimization]], [[active-learning]], [[transfer-learning]],
  [[metagenomics]], [[cell-free-protein-synthesis]], [[synthetic-biology]], [[food-matrix-effects]],
  [[gras]], [[lipase]], [[phytase]], [[escherichia-coli]], [[yarrowia-lipolytica]],
  [[genome-scale-metabolic-model]], [[crispr-cas9]]: extended here
- [[alphafold2]], [[rosettafold]], [[rfdiffusion]], [[proteinmpnn]], [[progen2]], [[rosetta]],
  [[esm]], [[molecular-dynamics]], [[qm-mm]], [[random-forest]], [[support-vector-machine]],
  [[gradient-boosting]], [[variational-autoencoder]], [[generative-adversarial-network]],
  [[diffusion-model]], [[convolutional-neural-network]], [[recurrent-neural-network]],
  [[graph-neural-network]], [[protein-language-model]], [[machine-learning]], [[deep-learning]]:
  computational-model pages extended here

Mentioned without a page: EVmutation, ESM-1v, RosettaEnzDes, RaptorX, SAMPLE, BO-EVO, RhlA,
theozymes, microfluidics, modular cloning, robotic DNA assembly, X-ray crystallography, cryo-electron
microscopy, flux balance analysis, reinforcement learning, multiomic training data, lycopene,
isobutanol, rhamnolipid, carbon−silicon bond formation, stereoselective carbon−carbon coupling,
fluorescence reporter systems, automated liquid handling.

## Relation to Other Sources

- **It is the third AI-enzyme-engineering review in this wiki**, after [[wu-2026-food-enzymes]] and
  [[shi-2026-ai-enzyme-engineering]], and the three agree on the diagnosis — data quality and
  experimental validation, not model architecture, are the limit — while dividing the ground
  differently. This one is the only one that treats the classical methods as a subject in their own
  right, which is why the wiki's pages for [[error-prone-pcr]], [[dna-shuffling]],
  [[saturation-mutagenesis]], [[site-directed-mutagenesis]] and [[high-throughput-screening]] come from
  here rather than from the earlier two (ingest observation).
- **Its DBTL numbers complement [[shi-2026-ai-enzyme-engineering]]'s benchmark table.** Where that
  review reports how often a design folds or works, this one reports how little of the space had to be
  searched: 1–2 % in the two autonomous platforms (§3.5, p. 8). Neither number contradicts the other;
  they measure different things (§7.7).
- **The food constraints connect it to [[wu-2026-food-enzymes]]**, which carries the wiki's safety and
  regulatory material for food enzymes; this review restates the requirement — GRAS-equivalent
  approval, toxicity and allergen testing — and adds the process window of 4−50 °C and the
  food-matrix problem that [[food-matrix-effects]] records.
- **Overlapping tool coverage, slightly different emphasis.** Where
  [[shi-2026-ai-enzyme-engineering]] gives [[alphafold2]] and [[rfdiffusion]] benchmark metrics, this
  review gives parameter counts and speed for [[esmfold]] and [[progen2]] (Table 2, p. 11) — the two
  tables are complementary rather than competing.
- **Register entries involving this source:**
  [[contradictions#maturity-of-de-novo-protein-design]],
  [[contradictions#alphafold2-docking-and-affinity-claim]],
  [[contradictions#data-versus-architecture-remedy-divergence]].
