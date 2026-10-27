---
title: "Fed-batch fermentation"
type: entity
category: process
aliases: ["fed-batch", "fed-batch culture"]
sources: [xiao-2025-ml-omics, guo-2026-milk-proteins, lu-2026-microbial-proteins, chen-2020-terpenoid-flavor]
approach: [ML-guided, DoE/RSM]
created: 2026-10-22
updated: 2026-10-27
---

# Fed-batch fermentation

**Definition:** A fermentation process in which substrate is fed during the run; the review's example is
baker's yeast production, where [[deep-learning|deep learning]] adjusted "feeding strategies in response to real-time metabolic
cues" ([[xiao-2025-ml-omics]] §3, p. 5).

## Profile

| Field | Value |
|---|---|
| Steps or unit operations | not described beyond feeding during fermentation ([[xiao-2025-ml-omics]] §3, p. 5; and in [[chen-2020-terpenoid-flavor]], where no feed profile, rate or composition is given for any of its four fed-batch results, §Genomic…, pp. 7–8); in [[guo-2026-milk-proteins]], closed-loop feeding driven by on-line monitoring of a substrate, and feeding strategies optimized alongside carbon-source concentrations (§3.3, p. 10; §6.3, p. 19) |
| Key parameters | duration is the only one [[chen-2020-terpenoid-flavor]] supplies, for one run (5 days for the lycopene fed-batch, §Genomic…, p. 8). Otherwise growth rate where it is controlled at all: [[lu-2026-microbial-proteins]] reports 13,600 mg/L [[collagen]] at 0.15 h⁻¹ and 570 mg/L/h, with 0.1 and 0.25 h⁻¹ both giving lower yields and more acetate, and elsewhere gives only a feeding strategy such as methanol/glycerol 4:1 (§2.3.2, p. 9; §2.4.1, p. 10); "high-cell-density" qualifies most of its rows without a density ever being defined (ingest observation). Otherwise feeding strategy, adjusted dynamically to real-time metabolic cues; outputs yeast yield and ethanol byproduct ([[xiao-2025-ml-omics]] §3, p. 5); substrate concentration held in an optimal range, plus temperature, pH and dissolved oxygen as the industrial-scale heterogeneities, and glutathione concentration and pH as the transfer-learning extension ([[guo-2026-milk-proteins]] §3.3, pp. 9–10; §6.3, p. 19) |
| Scale | not stated in [[xiao-2025-ml-omics]] (§3, p. 5) or in [[chen-2020-terpenoid-flavor]], which names the mode for four results and a vessel for none of them (§Transcriptional Control, p. 5; §Genomic…, pp. 7–8); in [[lu-2026-microbial-proteins]] it is the default mode behind the review's larger titers, named in six Table 1 rows (pp. 6–8) whose vessels are mostly unstated; `bench` for the one Table 1 row that names the mode, a 12-L fed-batch fermentation ([[guo-2026-milk-proteins]] Table 1, p. 11); `industrial` for the fed-batch soft-sensor work (§6.4, p. 19) |
| Approach combination | deep learning controlled the feeding, by deep reinforcement learning per the cited study's title ([[xiao-2025-ml-omics]] §3, p. 5; reference 56, p. 22). In [[guo-2026-milk-proteins]] two further routes are given: biosensor- or spectroscopy-based closed-loop control (§3.3, p. 10), and Bayesian optimization of carbon source and feeding in [[komagataella-phaffii]], extended by transfer learning (§6.3, p. 19) |
| Source wording | "DL has been applied to optimize fed-batch fermentation processes for baker's yeast" ([[xiao-2025-ml-omics]] §3, p. 5); "the optimized strain produced 2.0 g/L β-carotene in a fed-batch process" and "∼2.4 g/L lycopene in a 5-day fed-batch process" ([[chen-2020-terpenoid-flavor]] §Genomic…, pp. 7–8); "12-L fed-batch fermentation 56.9 mg/L" ([[guo-2026-milk-proteins]] Table 1, p. 11); "maintaining substrate concentrations within the optimal range through closed-loop fed-batch feeding" ([[guo-2026-milk-proteins]] §3.3, p. 10) |
| Classification rationale | `ML-guided` for the learned feeding policy in [[xiao-2025-ml-omics]] (§3, p. 5) and the Bayesian-optimization and model-predictive-control work in [[guo-2026-milk-proteins]] (§6.3, p. 19). `DoE/RSM` is added because the same source reports Bayesian optimization replacing and extending conventional design of experiments for the feeding design space, with DoE as the stated baseline (§6.3, p. 19) (ingest inference). [[chen-2020-terpenoid-flavor]] describes no optimization of the feeding at all — the mode is stated and the strain is what was engineered — so it supports neither value (§Genomic…, pp. 7–8) |
| Sources reviewed | [[xiao-2025-ml-omics]], [[guo-2026-milk-proteins]], [[lu-2026-microbial-proteins]], [[chen-2020-terpenoid-flavor]] |

## Key Details

### In [[xiao-2025-ml-omics]] (§3, p. 5)

- Result: "a 25.66% increase in yeast yield and significantly reduced ethanol byproduct formation,
  significantly enhancing process efficiency and product quality" ([[saccharomyces-cerevisiae]]).
- The review gives no baseline, scale, medium or run conditions.
- Related process work in the review: [[genome-scale-metabolic-model]]s with reinforcement learning for
  polysaccharide supplementation in kefir fermentation (§2.2, p. 4), and RNNs predicting how pH and
  temperature affect product quality during fermentation (§4.2, p. 8).


### In [[guo-2026-milk-proteins]] (§3.3, pp. 9–10; §6.3, p. 19; §6.4, p. 19; Table 1, pp. 11–12)

- A second source, in which exactly one Table 1 row names the mode: the 12-L fed-batch run of
  genome-reduced [[bacillus-subtilis]] producing bovine αs1-casein at 56.9 mg/L. The other rows give a
  bioreactor or fermenter size without a fermentation mode (Table 1, pp. 11–12).
- It is also where this source locates the scale-up problem: industrial vessels show "persistent
  heterogeneities in temperature, pH, substrate gradients, and dissolved oxygen (DO), compelling
  microorganisms to continuously reprogram their metabolic pathways and triggering metabolic drift"
  (§3.3, p. 9). See [[fermentation-scale-up]].
- Feeding is one of the control handles AI is applied to: closed-loop fed-batch feeding held
  glucosamine-6-phosphate in range using near-infrared and Raman monitoring (§3.3, p. 10), and Bayesian
  optimization tuned carbon-source concentrations and feeding strategies for [[komagataella-phaffii]] in
  90 experiments, 3- to 30-fold fewer than conventional DoE (§6.3, p. 19). See
  [[bayesian-optimization]]. See also [[near-infrared-spectroscopy]].
- Interpretable soft sensors (printed "socaiwuft sensors") "can estimate hard-to-measure states in
  industrial fed-batch fermentation without extra sampling" (§6.4, p. 19), the only `industrial`-scale
  statement this source makes about the mode (scan of its fed-batch mentions; ingest observation).

### In [[lu-2026-microbial-proteins]] (§2.2.2, p. 9; §2.3.1–§2.3.3, pp. 9–10; §2.4.1, p. 10; §2.6.1, p. 12)

- It is the default mode for the review's larger titers, named in six Table 1 rows: the
  [[beefy-meaty-peptide]] at 3160 mg/L, bovine αS1-casein at 56.9 mg/L from a genome-reduced
  [[bacillus-subtilis]] strain, [[collagen]] at 13,600 mg/L, [[elastin-like-polypeptide]] above
  5000 mg/L, human [[lactoferrin]] at 1200 mg/L, and [[silk-protein]] at 1112.2 mg/L (Table 1,
  pp. 6–8).
- **The one case with a controlled rate** is the collagen fed-batch: 13,600 mg/L "at a growth rate of
  0.15 h⁻¹, with a corresponding productivity of 570 mg/L/h, while both lower (0.1 h⁻¹) and higher
  (0.25 h⁻¹) rates resulted in reduced yields and increased acetate accumulation" (§2.3.2, p. 9).
  Elsewhere the review gives a feeding strategy without rates — "a methanol/glycerol (4:1) feeding
  strategy" for human lactoferrin (§2.4.1, p. 10), "metal ion supplementation and feeding strategy
  optimization" for spidroin (§2.6.1, p. 12).
- "High-cell-density" is the qualifier the review attaches to the mode in most of these rows, without
  defining a cell density anywhere (ingest observation).


### In [[chen-2020-terpenoid-flavor]]

- **It appears only in the body text, never in the results table.** Table 2 states no process mode for
  any of its 34 rows; the text supplies fed-batch for four results — 722 mg/L [[zeaxanthin]]
  (§Transcriptional Control, p. 5), 2.0 g/L [[beta-carotene]] (§Genomic…, p. 7), "∼2.4 g/L lycopene in
  a 5-day fed-batch process" (§Genomic…, p. 8), and by implication the 200 000 L
  [[beta-farnesene]] campaign (§Genomic…, p. 7) (ingest observation).
- **Where both modes are reported for one product, the gap is nearly tenfold**: β-carotene reached
  212 mg/L in batch processes and 2.0 g/L in fed-batch, in the same strain-engineering programme
  (§Genomic…, p. 7). The review draws no conclusion from this, but it is the clearest batch/fed-batch
  comparison it contains (ingest observation).
- **No feeding profile, rate or duration is given** for any of these, except the "5-day" figure for the
  lycopene run (ingest observation).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Collagen titer at a controlled specific growth rate | 13,600 | mg/L | [[escherichia-coli]] BL21 | not stated | 0.15 h⁻¹; 570 mg/L/h; 0.1 and 0.25 h⁻¹ gave lower yields and more acetate | [[lu-2026-microbial-proteins]] §2.3.2, p. 9 |
| Increase in yeast yield | 25.66 | % | [[saccharomyces-cerevisiae]] (baker's yeast) | not stated | DL-adjusted feeding; baseline not stated | [[xiao-2025-ml-omics]] §3, p. 5 |
| Titer of bovine αs1-casein in fed-batch | 56.9 | mg/L | [[bacillus-subtilis]], genome-reduced strain | bench | 12-L fed-batch fermentation; no temperature, pH, medium or time stated | [[guo-2026-milk-proteins]] Table 1, p. 11 |
| Experiments needed for Bayesian optimization of carbon source and feeding | 90 | experiments | [[komagataella-phaffii]] | not stated | 3- to 30-fold fewer than conventional DoE; vessel not stated | [[guo-2026-milk-proteins]] §6.3, p. 19 |
| β-Carotene titer, batch vs. fed-batch in one programme | 212 mg/L; 2.0 g/L | mg/L; g/L | [[escherichia-coli]]; strain not stated | not stated | iterative CRISPR-Cas9 strain engineering; no feed profile or duration stated | [[chen-2020-terpenoid-flavor]] §Genomic…, p. 7 |

## Relationships

- **uses** [[saccharomyces-cerevisiae]]
- **uses** [[machine-learning]] (deep reinforcement learning, per the reference)
- **produces** yeast biomass

## Sources

- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §2.2, p. 4; §3, p. 5; §4.2, p. 8; reference 56, p. 22
- [[guo-2026-milk-proteins]] (`rational design milk proteins.pdf`): §3.3, pp. 9–10; §6.3, p. 19;
  §6.4, p. 19; Table 1, pp. 11–12
- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §2.2.2, p. 9; §2.3.1, p. 9; §2.3.2,
  p. 9; §2.3.3, p. 10; §2.4.1, p. 10; §2.6.1, p. 12; Table 1, pp. 6–8
- [[chen-2020-terpenoid-flavor]] (`12 terpenoid flavor and fragrance.pdf`): §Transcriptional Control, p. 5; §Genomic and Strain Optimization, pp. 7–8
