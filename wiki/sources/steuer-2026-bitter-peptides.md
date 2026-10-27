---
title: "De novo design and experimental characterization of bitter peptides"
type: source
source_type: paper
aliases: ["Steuer et al. 2026", "bitter peptide design"]
sources: [steuer-2026-bitter-peptides]
raw_file: "de novo bitter peptides.pdf"
authors: [Alexandra Steuer, Francesco Ferri, Laura Eckrich, Julia Heidenkampf, Verena Karolin Mittermeier-Klessinger, Silvia Schaefer, Maik Behrens, Noelia Ferruz, Corinna Dawid, Antonella Di Pizio]
year: 2026
venue: "npj Science of Food 10:200"
doi: "10.1038/s41538-026-00942-0"
article_type: "Article"
created: 2026-10-20
updated: 2026-10-26
---

# De novo design and experimental characterization of bitter peptides

**One-line summary:** A generative protein language model ([[zymctrl]]) and a graph-based classifier
([[bitterpep-gcn]]) were combined to design short peptides with targeted bitter or non-bitter taste, and 31
of them were tested on a human [[sensory-panel]], 25 of which were classified correctly
(§Abstract, p. 1; Fig. 3, p. 5).

**Extraction:** [[extracted/steuer-2026-bitter-peptides/fulltext.md|full text]] ·
[[extracted/steuer-2026-bitter-peptides/audit.md|audit]] ·
[[extracted/steuer-2026-bitter-peptides/gaps.md|gaps]]

## Overview

Bitterness is described as a quality defect that limits consumer acceptance of protein hydrolysates and
plant-based proteins, and the sequence-to-taste relationship for [[bitter-peptide]]s is called an unresolved
problem (§Introduction, p. 1). The paper builds two peptide libraries — one by exhaustively decomposing
longer peptides from the [[bps-1000|BPS-1000]] database into tripeptides, one generated from scratch by a fine-tuned
[[zymctrl]] — classifies both with [[bitterpep-gcn]], then buys the selected peptides and measures their
taste on a trained human panel using [[duo-trio-test]]s (§Results and discussion, pp. 2–4;
§Methods, pp. 5–6). The reported outcome is 15 confirmed bitter and 10 confirmed non-bitter peptides out of
31 tested, an accuracy of 80 %, a precision of 93 % and an F1-score of 0.83 (§Results and discussion, p. 5;
Fig. 3, p. 5).

The whole 7-page article was read, text and images. The supplementary file (Table S1, Figs. S1–S4) is cited
but is not in `raw/`, and the GitHub repository and the BPS-1000 database behind the sequence lists were not
retrieved, so the underlying sequences are present in the wiki only for the 30 peptides printed in Table 2
([[extracted/steuer-2026-bitter-peptides/gaps.md|gaps]] items 1–2).

## Key Contributions

- A pipeline that goes from generation to human sensory validation, which the paper frames as shifting
  "the focus from prediction to peptide design" (§Results and discussion, p. 5).
- A targeted tripeptide library: 480 unique tripeptides obtained by sliding-window decomposition of
  BPS-1000 peptides of length ≥ 4, of which [[bitterpep-gcn]] predicted 191 bitter and 289 non-bitter
  (§Results and discussion, p. 2; §Methods, p. 5).
- A de novo library: [[zymctrl]], fine-tuned on sensory-validated bitter peptides under an arbitrary
  synthetic EC number, generated 1504 sequences that were filtered to 161 unique peptides, predicted as 89
  bitter and 72 non-bitter (§Methods, p. 5; §Results and discussion, p. 4).
- Sensory thresholds for 27 peptides (5 in Table 1, 22 in Table 2), including novel bitter sequences
  generated de novo ([[extracted/steuer-2026-bitter-peptides/tables/table-1.md|Table 1]], p. 2;
  [[extracted/steuer-2026-bitter-peptides/tables/table-2.md|Table 2]], p. 4).
- Human confirmation of five previously receptor-identified [[tas2r]] agonists, with WWW the most potent at
  a threshold of 4.13 µmol/L ([[extracted/steuer-2026-bitter-peptides/tables/table-1.md|Table 1]], p. 2).

## Experimental System

- **Organisms and strains:** n/a (no organism is used; the biological test system is a panel of 12 human
  assessors, §Methods, p. 6)
- **Enzymes and proteins:** [[tas2r]] (the receptor family the paper's hypothesis rests on; not assayed
  here, taken from earlier receptor studies, §Results and discussion, p. 2)
- **Computational models:** [[bitterpep-gcn]] (classifier, the model under test); [[zymctrl]] (generator,
  fine-tuned here); [[graph-convolutional-network]] (the classifier's architecture);
  [[protein-language-model]] (the class ZymCTRL belongs to)
- **Substrates and products:** the designed peptides themselves, as aqueous solutions for tasting; bottled
  mineral water (Evian) adjusted to pH 5.5, or pH 6.1 for GDFF, as the matrix (§Methods, p. 6)
- **Reference tastants** used to train the panel: caffeine (bitter), NaCl (salty), D sucrose (sweet),
  L-lactic acid (sour), monosodium L glutamate (umami), tannic acid (astringent), model broth with reduced
  glutathione (kokumi) (§Methods, p. 6)

## Conditions & Scale

- **Computation** (library generation, classification, descriptors): `in silico`. ZymCTRL fine-tuning used
  a 50 % / 50 % train/evaluation split, 28 training epochs and a learning rate of 0.8e−04, conditioned on
  the synthetic EC number 1.2.3.16; the pipeline ran in a KNIME workflow with RDKit descriptors
  (§Methods, p. 5).
- **Sensory testing:** scale `human sensory`. Conditions as given: single sensory booths, an
  air-conditioned room at 22–25 °C, 12 trained assessors aged 23–49 years (11 for RQPF and VAEQ), nose
  clips worn, mouths rinsed with low-mineral bottled water between samples (§Methods, p. 6).
- **Threshold determination:** duo-trio tests on a 1:2 dilution series in bottled water at pH 5.5 with
  trace formic acid, against a blank of the same water; GDFF was insoluble at pH 5.5 and was tested at
  pH 6.1 instead. Each panelist's threshold is defined as the geometric mean of the lowest missed and the lowest
  correctly identified concentration, and the reported value is the geometric mean over panelists (§Methods, p. 6).
- Ethics: approved by the ethics commission of the Technical University of Munich, Faculty for Medicine
  (reference number 449/20 S-EB), conducted per the Declaration of Helsinki (§Methods, p. 6).

## Methods

1. **Tripeptide library.** Every BPS-1000 peptide of length ≥ 4 residues was cut into overlapping
   three-residue fragments with a sliding window of size 3, giving 480 tripeptides not previously reported
   or tested (§Methods, p. 5; §Results and discussion, p. 2).
2. **De novo library.** [[zymctrl]], a conditional language model built for generating artificial enzymes
   by EC class, was fine-tuned on bitter peptides curated from BPS-1000 (accessed 21.09.2024), after
   excluding peptides with inconsistent or mixed taste reports. All bitter sequences were tagged with the
   unassigned EC number 1.2.3.16 so that generation could be conditioned on "bitter"
   (§Methods, p. 5). This is the paper's use of [[transfer-learning]]: pre-training on large protein
   databases, then fine-tuning on the small taste-specific set (§Results and discussion, p. 2).
3. **Classification.** [[bitterpep-gcn]], a [[graph-convolutional-network]] with residues as nodes and
   peptide bonds as edges, trained originally on the BTP640 benchmark with default hyperparameters, scored
   both libraries (§Methods, p. 5).
4. **Selection and purity.** High-confidence predictions were chosen, with attention to motifs occurring in
   BPS-1000 and to calculated physicochemical properties including solubility ([[logp]] and
   [[molecular-weight]] from RDKit, solubility from PepCalc); the purchased peptides were checked by
   UHPLC-ToF-MS and qHNMR (§Results and discussion, p. 4; §Methods, pp. 5–6).
5. **Sensory validation.** [[sensory-panel]] evaluation of taste quality, then [[duo-trio-test]]s for the
   [[taste-recognition-threshold]] (§Methods, p. 6).

The classification rule used for the sensory outcome: bitter if the bitter taste was detected by at least 7
of 12 panelists (n ≥ 7), non-bitter if by no more than 4 (n ≤ 4), inconclusive in between
(§Results and discussion, p. 4).

## Results

- All five known [[tas2r]] agonists (FW, WF, WL, WP, WWW) were confirmed bitter by the panel, which the
  paper reads as establishing the biological relevance of the earlier receptor data; WWW was the most
  potent (§Results and discussion, p. 2; Table 1, p. 2).
- In the chemical space defined by [[logp]] against [[molecular-weight]], the tripeptides form a narrow
  band at the low-mass edge of the BPS-1000 cloud, and predicted bitter and non-bitter tripeptides are not
  separated on these two descriptors (§Results and discussion, p. 2; Fig. 1, p. 3).
- The generated peptides fall entirely inside the known bitter chemical space, are enriched in tripeptides,
  and share the amino acid composition of the BPS-1000 bitter set, with P, G and F most frequent in both
  (§Results and discussion, p. 4; Fig. 2, p. 3). Among the generated set, predicted bitter peptides sit at
  higher LogP and predicted non-bitter ones at lower LogP and higher molecular weight
  (§Results and discussion, p. 4; Fig. 2B, p. 3).
- Sensory testing confirmed 15 bitter and (as reported) 11 non-bitter peptides, with four called
  inconclusive (LDL, RPY, KALPQ, KI) (§Results and discussion, p. 4).
- Four confirmed bitter peptides (EVF, FPE, LEQ, PEV) also tasted sour at higher concentrations, which the
  paper attributes to their glutamic acid residue and to the slightly acidic test pH
  (§Results and discussion, p. 5).
- Model performance on the 31 externally tested peptides: 25 correct, accuracy 80 %, precision 93 %,
  F1 0.83 (§Results and discussion, p. 5; Fig. 3, p. 5).

> [!contradiction] Text and Table 2 disagree on the selected peptides and their predictions
> The body text says the 30 selected peptides comprise 14 predicted bitter and 16 candidate non-bitter, and
> names WGG among the bitter ones (§Results and discussion, p. 4). Table 2's prediction column gives 18
> bitter and 12 non-bitter, contains no WGG, and contains TAEQ, which appears in neither text list; RPL,
> RAPF, RQPF, KLP and KI are "candidate non-bitter" in the text but "bitter" in the table (Table 2, p. 4).
> See [[contradictions#selection-lists-versus-table-2-predictions]].

> [!contradiction] The non-bitter count does not follow from the paper's own criterion
> The paper defines non-bitter as n ≤ 4 panelists detecting bitterness and inconclusive as 5–6, then reports
> 11 non-bitter peptides and four inconclusive (§Results and discussion, p. 4). Applying that rule to
> Table 2 gives 10 non-bitter and five inconclusive, the extra one being QPE with 5 panelists (Table 2,
> p. 4; ingest observation). Fig. 3's 11 true non-bitter peptides follow the text, not the rule.
> See [[contradictions#non-bitter-count-versus-stated-criterion]].

> [!uncertain] The two threshold units disagree for ten peptides
> Dividing the mg/L threshold by the µmol/L threshold implies a molar mass, which matches the peptide for 16
> of the 26 peptides carrying both values across Tables 1 and 2 (all 5 in Table 1; 11 of 21 in Table 2) but
> deviates by more than 5 % for FRP, RPL, RAPF, RQPF, GDFF, GPPG, TAEQ,
> LDL, RPY and KALPQ — by +105 % for KALPQ (Table 2, p. 4; ingest observation, using standard residue
> masses, background, not from sources). The source offers no explanation, so for these ten it cannot be
> determined which printed value is intended. See [[contradictions#threshold-unit-mismatch-in-table-2]].

## Quantitative Results

All thresholds are geometric means over the panel, measured in bottled water at pH 5.5 (GDFF: pH 6.1), room
at 22–25 °C, 12 assessors unless noted. Scale is `human sensory` throughout for the panel work; the paper
states no process scale beyond the booth, so none is implied by that value.

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Bitter taste threshold of FW | 623 | µmol/L | n/a (human sensory panel) | human sensory | pH 5.5; 22–25 °C; 12 panelists; duo-trio, 1:2 dilution series | [[steuer-2026-bitter-peptides]] Table 1, p. 2 |
| Bitter taste threshold of WF | 102 | µmol/L | n/a (human sensory panel) | human sensory | pH 5.5; 22–25 °C; 12 panelists; duo-trio, 1:2 dilution series | [[steuer-2026-bitter-peptides]] Table 1, p. 2 |
| Bitter taste threshold of WL | 403 | µmol/L | n/a (human sensory panel) | human sensory | pH 5.5; 22–25 °C; 12 panelists; duo-trio, 1:2 dilution series | [[steuer-2026-bitter-peptides]] Table 1, p. 2 |
| Bitter taste threshold of WP | 519 | µmol/L | n/a (human sensory panel) | human sensory | pH 5.5; 22–25 °C; 12 panelists; duo-trio, 1:2 dilution series | [[steuer-2026-bitter-peptides]] Table 1, p. 2 |
| Bitter taste threshold of WWW | 4.13 | µmol/L | n/a (human sensory panel) | human sensory | pH 5.5; 22–25 °C; 12 panelists; the lowest threshold in the study | [[steuer-2026-bitter-peptides]] Table 1, p. 2 |
| Bitter taste threshold of WWW (mass basis) | 2.38 | mg/L | n/a (human sensory panel) | human sensory | as above | [[steuer-2026-bitter-peptides]] Table 1, p. 2 |
| Bitter taste threshold of EVF | 259 | µmol/L | n/a (human sensory panel) | human sensory | pH 5.5; 22–25 °C; 12 panelists; also sour at higher concentration | [[steuer-2026-bitter-peptides]] Table 2, p. 4 |
| Bitter taste threshold of FFR | 105 | µmol/L | n/a (human sensory panel) | human sensory | pH 5.5; 22–25 °C; 12 panelists | [[steuer-2026-bitter-peptides]] Table 2, p. 4 |
| Bitter taste threshold of FPE | 851 | µmol/L | n/a (human sensory panel) | human sensory | pH 5.5; 22–25 °C; 12 panelists; also sour at higher concentration | [[steuer-2026-bitter-peptides]] Table 2, p. 4 |
| Bitter taste threshold of FRP | 285 | µmol/L | n/a (human sensory panel) | human sensory | pH 5.5; 22–25 °C; 12 panelists | [[steuer-2026-bitter-peptides]] Table 2, p. 4 |
| Bitter taste threshold of LEQ | 237 | µmol/L | n/a (human sensory panel) | human sensory | pH 5.5; 22–25 °C; 12 panelists; also sour at higher concentration | [[steuer-2026-bitter-peptides]] Table 2, p. 4 |
| Bitter taste threshold of PEV | 153 | µmol/L | n/a (human sensory panel) | human sensory | pH 5.5; 22–25 °C; 12 panelists; also sour at higher concentration | [[steuer-2026-bitter-peptides]] Table 2, p. 4 |
| Bitter taste threshold of PNS | 342 | µmol/L | n/a (human sensory panel) | human sensory | pH 5.5; 22–25 °C; 12 panelists | [[steuer-2026-bitter-peptides]] Table 2, p. 4 |
| Bitter taste threshold of RPP | 297 | µmol/L | n/a (human sensory panel) | human sensory | pH 5.5; 22–25 °C; 12 panelists | [[steuer-2026-bitter-peptides]] Table 2, p. 4 |
| Bitter taste threshold of RRP | 340 | µmol/L | n/a (human sensory panel) | human sensory | pH 5.5; 22–25 °C; 12 panelists | [[steuer-2026-bitter-peptides]] Table 2, p. 4 |
| Bitter taste threshold of RPL | 499 | µmol/L | n/a (human sensory panel) | human sensory | pH 5.5; 22–25 °C; 12 panelists; mg/L value inconsistent with the molar value | [[steuer-2026-bitter-peptides]] Table 2, p. 4 |
| Bitter taste threshold of RAPF | 397 | µmol/L | n/a (human sensory panel) | human sensory | pH 5.5; 22–25 °C; 12 panelists; de novo generated; mg/L value inconsistent | [[steuer-2026-bitter-peptides]] Table 2, p. 4 |
| Bitter taste threshold of RQPF | 1093 | µmol/L | n/a (human sensory panel) | human sensory | pH 5.5; 22–25 °C; 11 panelists; de novo generated; mg/L value inconsistent | [[steuer-2026-bitter-peptides]] Table 2, p. 4 |
| Bitter taste threshold of KAP | 793 | µmol/L | n/a (human sensory panel) | human sensory | pH 5.5; 22–25 °C; 12 panelists; de novo generated; confirmed non-bitter | [[steuer-2026-bitter-peptides]] Table 2, p. 4 |
| Bitter taste threshold of KLP | 435 | µmol/L | n/a (human sensory panel) | human sensory | pH 5.5; 22–25 °C; 12 panelists; de novo generated | [[steuer-2026-bitter-peptides]] Table 2, p. 4 |
| Bitter taste threshold of GDFF | 435 | µmol/L | n/a (human sensory panel) | human sensory | pH 6.1 (insoluble at pH 5.5); 22–25 °C; 12 panelists; bitter detected by only 4 panelists | [[steuer-2026-bitter-peptides]] Table 2, p. 4 |
| Bitter taste threshold of GPPG | 547 | µmol/L | n/a (human sensory panel) | human sensory | pH 5.5; 22–25 °C; 12 panelists; de novo generated; mg/L value inconsistent | [[steuer-2026-bitter-peptides]] Table 2, p. 4 |
| Bitter taste threshold of VAEQ | 1059 | µmol/L | n/a (human sensory panel) | human sensory | pH 5.5; 22–25 °C; 11 panelists; no mg/L value printed | [[steuer-2026-bitter-peptides]] Table 2, p. 4 |
| Bitter taste threshold of TAEQ | 688 | µmol/L | n/a (human sensory panel) | human sensory | pH 5.5; 22–25 °C; 12 panelists; predicted non-bitter, detected bitter by 7 | [[steuer-2026-bitter-peptides]] Table 2, p. 4 |
| Bitter taste threshold of LDL | 546 | µmol/L | n/a (human sensory panel) | human sensory | pH 5.5; 22–25 °C; 12 panelists; inconclusive (5 panelists) | [[steuer-2026-bitter-peptides]] Table 2, p. 4 |
| Bitter taste threshold of RPY | 818 | µmol/L | n/a (human sensory panel) | human sensory | pH 5.5; 22–25 °C; 12 panelists; inconclusive (5 panelists) | [[steuer-2026-bitter-peptides]] Table 2, p. 4 |
| Bitter taste threshold of KALPQ | 515 | µmol/L | n/a (human sensory panel) | human sensory | pH 5.5; 22–25 °C; 12 panelists; inconclusive (5 panelists); mg/L value inconsistent | [[steuer-2026-bitter-peptides]] Table 2, p. 4 |
| Bitter taste threshold of KI | 533 | µmol/L | n/a (human sensory panel) | human sensory | pH 5.5; 22–25 °C; 12 panelists; inconclusive (6 panelists) | [[steuer-2026-bitter-peptides]] Table 2, p. 4 |
| Tripeptides generated by decomposition | 480 | peptides | n/a (computational) | in silico | sliding window of 3 over BPS-1000 peptides of length ≥ 4 | [[steuer-2026-bitter-peptides]] §Results and discussion, p. 2 |
| Tripeptides predicted bitter | 191 | peptides | n/a (computational) | in silico | BitterPep-GCN on the 480 tripeptides | [[steuer-2026-bitter-peptides]] §Results and discussion, p. 2 |
| Tripeptides predicted non-bitter | 289 | peptides | n/a (computational) | in silico | BitterPep-GCN on the 480 tripeptides | [[steuer-2026-bitter-peptides]] §Results and discussion, p. 2 |
| Sequences generated by ZymCTRL | 1504 | sequences | n/a (computational) | in silico | fine-tuned ZymCTRL conditioned on EC 1.2.3.16 | [[steuer-2026-bitter-peptides]] §Methods, p. 5 |
| Unique peptides after filtering | 161 | peptides | n/a (computational) | in silico | novelty and duplicate filters on the 1504 sequences | [[steuer-2026-bitter-peptides]] §Results and discussion, p. 2 |
| Generated peptides predicted bitter | 89 | peptides | n/a (computational) | in silico | BitterPep-GCN on the 161 generated peptides | [[steuer-2026-bitter-peptides]] §Results and discussion, p. 4 |
| Generated peptides predicted non-bitter | 72 | peptides | n/a (computational) | in silico | BitterPep-GCN on the 161 generated peptides | [[steuer-2026-bitter-peptides]] §Results and discussion, p. 4 |
| Lowest tripeptide molecular weight (VGG) | 231 | Da | n/a (computational) | in silico | RDKit descriptor over the tripeptide library | [[steuer-2026-bitter-peptides]] §Results and discussion, p. 2 |
| Highest tripeptide molecular weight (WYY) | 530 | Da | n/a (computational) | in silico | RDKit descriptor over the tripeptide library | [[steuer-2026-bitter-peptides]] §Results and discussion, p. 2 |
| LogP range of the tripeptide library | approximately −5 to 0 | dimensionless | n/a (computational) | in silico | RDKit SLogP; stated as approximate | [[steuer-2026-bitter-peptides]] §Results and discussion, p. 2 |
| Peptides tested on the panel | 31 | peptides | n/a (human sensory panel) | human sensory | 26 from Table 2 plus the 5 Table 1 agonists | [[steuer-2026-bitter-peptides]] Fig. 3, p. 5; image |
| Peptides correctly classified | 25 | peptides | n/a (human sensory panel) | human sensory | of 31 tested | [[steuer-2026-bitter-peptides]] §Results and discussion, p. 5 |
| True bitter, predicted bitter | 15 | peptides | n/a (human sensory panel) | human sensory | confusion matrix cell | [[steuer-2026-bitter-peptides]] Fig. 3, p. 5; image |
| True bitter, predicted non-bitter | 5 | peptides | n/a (human sensory panel) | human sensory | confusion matrix cell | [[steuer-2026-bitter-peptides]] Fig. 3, p. 5; image |
| True non-bitter, predicted bitter | 1 | peptides | n/a (human sensory panel) | human sensory | confusion matrix cell | [[steuer-2026-bitter-peptides]] Fig. 3, p. 5; image |
| True non-bitter, predicted non-bitter | 10 | peptides | n/a (human sensory panel) | human sensory | confusion matrix cell | [[steuer-2026-bitter-peptides]] Fig. 3, p. 5; image |
| Predictive accuracy | 80 | % | n/a (human sensory panel) | human sensory | on the 31 externally tested peptides | [[steuer-2026-bitter-peptides]] §Results and discussion, p. 5 |
| Precision | 93 | % | n/a (human sensory panel) | human sensory | on the 31 externally tested peptides | [[steuer-2026-bitter-peptides]] §Results and discussion, p. 5 |
| F1-score | 0.83 | dimensionless | n/a (human sensory panel) | human sensory | on the 31 externally tested peptides | [[steuer-2026-bitter-peptides]] §Results and discussion, p. 5 |
| Bitter peptides in BPS-1000 | 570 | peptides | n/a (database) | in silico | database contents as described | [[steuer-2026-bitter-peptides]] §Introduction, p. 1 |
| Non-bitter peptides in BPS-1000 | 423 | peptides | n/a (database) | in silico | database contents as described | [[steuer-2026-bitter-peptides]] §Introduction, p. 1 |
| ZymCTRL fine-tuning epochs | 28 | epochs | n/a (computational) | in silico | hyperparameters from the Huggingface proposal | [[steuer-2026-bitter-peptides]] §Methods, p. 5 |
| ZymCTRL fine-tuning learning rate | 0.8e−04 | dimensionless | n/a (computational) | in silico | hyperparameters from the Huggingface proposal | [[steuer-2026-bitter-peptides]] §Methods, p. 5 |
| Sensory panel size | 12 | assessors | n/a (human sensory panel) | human sensory | aged 23–49 years; 11 for RQPF and VAEQ | [[steuer-2026-bitter-peptides]] §Methods, p. 6 |
| Sensory booth temperature | 22–25 | °C | n/a (human sensory panel) | human sensory | air-conditioned room, single booths | [[steuer-2026-bitter-peptides]] §Methods, p. 6 |

## Figures & Tables

- **Fig. 1** (p. 3): the tripeptide library projected on the BPS-1000 chemical space (LogP vs. molecular
  weight), coloured by database class and by prediction. Read via: visual, text-layer. No values printed on
  the plot. → [[extracted/steuer-2026-bitter-peptides/figures/fig-1.md|description]]
- **Fig. 2** (p. 3): four panels — the de novo peptides in BPS-1000 space, the same coloured by prediction,
  a peptide-length histogram, and radar charts of amino acid composition. Read via: visual, text-layer. No
  values printed. → [[extracted/steuer-2026-bitter-peptides/figures/fig-2.md|description]]
- **Fig. 3** (p. 5): the confusion matrix, the only one of the article's figures carrying printed
  numbers (15, 5, 1, 10; ingest observation). Read
  via: visual (vector art, no text layer).
  → [[extracted/steuer-2026-bitter-peptides/figures/fig-3.md|description]]

![[extracted/steuer-2026-bitter-peptides/figures/fig-3.png]]

- **Table 1** (p. 2): taste qualities and bitter thresholds of the five TAS2R agonists. Read via:
  text-layer, visual. → [[extracted/steuer-2026-bitter-peptides/tables/table-1.md|table]]
- **Table 2** (p. 4): the 30 selected peptides with dataset of origin, prediction, panel taste qualities and
  thresholds. Read via: text-layer, visual.
  → [[extracted/steuer-2026-bitter-peptides/tables/table-2.md|table]]
- **Equations:** none in this source.

## Limitations & Open Questions

Stated by the paper:
- The available bitter-taste dataset is small, which is why transfer learning was used (§Results and
  discussion, p. 2).
- Four peptides (LDL, RPY, KALPQ and KI) were "inconclusive" (§Results and discussion, p. 4), and the
  paper notes that "treating the four inconclusive peptides as incorrect predictions" still leaves the model
  reliable — but refers that case to Fig. S4, which is not in `raw/` (§Results and discussion, p. 5). By the
  printed n ≤ 4 rule, QPE (bitter detected by 5 panelists, Table 2, p. 4) would be a fifth inconclusive
  peptide (ingest observation; see [[contradictions#non-bitter-count-versus-stated-criterion]]).
- Non-bitter attributes reported by up to 6 panelists were "not deemed statistically significant", without
  a test being named (§Results and discussion, p. 5).

Found during ingest:
- The three internal inconsistencies called out above (selection lists vs. Table 2; the non-bitter count vs.
  the stated criterion; the two threshold units), all in the register.
- The paper reports accuracy, precision and F1 but no recall, and 5 of 20 true bitter peptides were missed
  (Fig. 3, p. 5) — a recall of 75 % that the text does not state (ingest observation).
- The validation set is small (n = 31) and the two libraries are tested together, so no separate performance
  figure is given for the de novo peptides alone (ingest observation).
- The database is called "BPT-1000" once and "BPS-1000" elsewhere
  ([[extracted/steuer-2026-bitter-peptides/gaps.md|gaps]] item 9).
- ZymCTRL was conditioned on an EC number chosen arbitrarily for being unassigned, so the conditioning tag
  carries no enzymatic meaning; the paper does not discuss what this implies for the generator's learned
  association (ingest observation).

- **Within-source problems** (ingest observation), all in
  [[extracted/steuer-2026-bitter-peptides/gaps.md|gaps]]: both threshold column headers of Table 1 carry
  a superscript "1" whose footnote text is printed nowhere in the article (item 3); VAEQ has a µmol/L
  threshold of 1059 in Table 2 but an empty mg/L cell, confirmed legible at 300 dpi, with no reason given
  (item 4); and reference 17, for [[zymctrl]], is printed without a year or page numbers (item 11).

## Entities

- [[bitterpep-gcn]]: computational-model, the classifier under test, applied to both libraries
- [[zymctrl]]: computational-model, fine-tuned here to generate the de novo library
- [[graph-convolutional-network]]: computational-model, the architecture of BitterPep-GCN
- [[protein-language-model]]: computational-model, the class ZymCTRL belongs to
- [[transfer-learning]]: concept, the pre-training/fine-tuning strategy the paper relies on
- [[bitter-peptide]]: concept, the object of study
- [[tas2r]]: gene-protein, the receptor family behind the motif hypothesis
- [[sensory-panel]]: analytical-method, the validation instrument
- [[duo-trio-test]]: analytical-method, used for threshold determination
- [[taste-recognition-threshold]]: metric, the quantity reported for every peptide
- [[logp]]: metric, one axis of the chemical space
- [[molecular-weight]]: metric, the other axis
- [[de-novo-protein-design]]: engineering-method, the design paradigm extended here to peptides
- [[bps-1000]]: dataset, the bitter peptide database both libraries derive from
- [[generative-ai]]: concept, discussed at §Results and discussion, pp. 2, 4
- [[machine-learning]]: concept, discussed at §Results and discussion, p. 2; p. 5
- [[transformer]]: computational-model, discussed at §Results and discussion, p. 2

Mentioned without a page: BTP640, BRENDA, KNIME, RDKit, PepCalc
Peptide Solubility Calculator, Huggingface, UHPLC-ToF-MS, qHNMR, Bitter-RF, iBitter-SCM, caffeine, NaCl,
D sucrose, L-lactic acid, monosodium L glutamate, tannic acid, glutathione, formic acid, Evian water,
glutamic acid, protein hydrolysates, plant-based proteins, Leibniz Institute for Food Systems Biology,
Technical University of Munich, Centre for Genomic Regulation, Deutsche Forschungsgemeinschaft, and the
individual peptide sequences listed in Tables 1 and 2.

## Relation to Other Sources

- [[wu-2026-food-enzymes]] reviews AI-driven design of food **enzymes**; this paper applies the same family
  of tools to short **taste-active peptides**. Both treat generative sequence models as the step beyond
  prediction, and both insist on experimental validation: the review's standard is catalytic performance
  (§4, p. 12 there), this paper's is human sensory perception (Fig. 3, p. 5 here).
- The two sources agree that a protein language model's value lies in capturing sequence motifs through
  attention ([[wu-2026-food-enzymes]] §2.3.2, p. 6; [[steuer-2026-bitter-peptides]] §Results and
  discussion, p. 2), and this paper is a second, independent source for [[protein-language-model]] and
  [[de-novo-protein-design]], which until now rested on the review alone.
- No numeric comparison is possible between the two sources: the review's numbers are catalytic and thermal
  properties of enzymes, this paper's are human taste thresholds; the quantities, systems and scales do not
  overlap (§7.7).
- A difference in framing rather than fact: the review treats experimental validation of generated
  sequences as the field's main bottleneck and reports rates of functional designs
  ([[wu-2026-food-enzymes]] §4, p. 12), whereas this paper validates every selected design and reports a
  single pipeline accuracy; it does not report how many generated sequences were discarded before the 30
  were chosen (ingest observation).
- [[xiao-2025-ml-omics]] (2025), a review of ML with omics in food and nutrition, cites a milk bitter-peptide
  classifier with 90.3 % accuracy "in independent tests" ([[xiao-2025-ml-omics]] §5.3, p. 13). This paper's
  80 % comes from a prospective human panel on newly designed peptides (Fig. 3, p. 5 here); different models,
  peptide populations and validation, so not comparable ([[contradictions#bitter-peptide-classifier-accuracy]]).
  The review places this kind of work under [[flavor-prediction]] and agrees with this paper that
  [[transfer-learning]] is the way to use small food datasets (Table 4, p. 17 there).
- **Register entries involving this source:** [[contradictions#selection-lists-versus-table-2-predictions]],
  [[contradictions#non-bitter-count-versus-stated-criterion]],
  [[contradictions#threshold-unit-mismatch-in-table-2]],
  [[contradictions#allergenicity-prediction-for-de-novo-enzymes]],
  [[contradictions#bitter-peptide-classifier-accuracy]]

## Sources

- [[steuer-2026-bitter-peptides]] (`de novo bitter peptides.pdf`): §Abstract, p. 1; §Introduction, p. 1;
  §Results and discussion, pp. 2, 4, 5; §Methods, pp. 5–6; Table 1, p. 2; Table 2, p. 4; Figs. 1–2, p. 3;
  Fig. 3, p. 5
