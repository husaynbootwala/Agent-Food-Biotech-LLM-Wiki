---
title: "Bioreactor"
type: entity
category: equipment
aliases: ["fermenter", "fermentor"]
sources: [guo-2026-milk-proteins, chen-2020-terpenoid-flavor]
created: 2026-10-22
updated: 2026-10-27
---

# Bioreactor

**Definition:** The vessel in which a [[precision-fermentation]] process is run, and in the review
the locus of the scale-up problem: laboratory-stage chassis strains are cultivated under tightly
controlled conditions, whereas "industrial-scale bioreactors exhibit persistent heterogeneities in
temperature, pH, substrate gradients, and dissolved oxygen (DO)"
([[guo-2026-milk-proteins]] §3.3, p. 9).

## Key Details

### The scale-up problem ([[guo-2026-milk-proteins]] §3.3, p. 9)

- Fermentation scale-up is the progression from laboratory through pilot to industrial production
  (§3.3, p. 9; [[fermentation-scale-up]]).
- The heterogeneities in temperature, pH, substrate gradients and dissolved oxygen compel
  microorganisms "to continuously reprogram their metabolic pathways", triggering metabolic drift
  (§3.3, p. 9).
- The cautionary case the review cites is Amyris's early farnesene scale-up, which "demonstrated
  that physicochemical complexity at large bioreactor scale caused widespread yeast cell death and
  critically low product titers", underscoring "the indispensability of dedicated scale-up studies
  to large-scale fermentation success" (§3.3, p. 9).
- In large-scale bioreactor fermentation, cells face a fundamental tension: irregular substrate
  gradients simultaneously impose metabolic burden and suppress growth (§3.3, p. 10).

### Process sensors and control (§3.3, p. 10)

- One of the two principal routes to dynamic regulation relies on physical process sensors embedded
  in the bioreactor: by continuously monitoring temperature, pH and DO in real time, these systems
  "dynamically adjust feeding rates, aeration, and agitation speed to sustain optimal growth
  conditions" (§3.3, p. 10).
- The complementary route is biosensor-based genetic feedback regulation inside the cell; both
  carry direct and practical implications for precision fermentation of dairy proteins
  (§3.3, p. 10).
- The review notes that scale-up has so far been reported for milk proteins in only a few cases,
  mainly the bioreactor-scale [[beta-lactoglobulin]] and [[lactoferrin]] processes of Section 4,
  and that dedicated scale-up studies for these targets are still scarce (§3.3, p. 10).

### Vessel requirements for gas fermentation (§3.1.1, p. 8)

- Autotrophic hydrogen-oxidizing bacteria fix CO2 using hydrogen from renewable electricity;
  gas fermentation is "already commercial for single-cell protein" and is being engineered toward
  secreted recombinant milk proteins, with β-lactoglobulin as a first target (§3.1.1, p. 8).
- "Low gas solubility and the explosion risk of H2/O2 mixtures demand specialized
  high-mass-transfer or pressurized bioreactors" (§3.1.1, p. 8).

### Modelling the vessel (§6.4, p. 19)

- CFD–metabolic modelling "has shown how impeller design relieves the oxygen and glucose gradients
  that limit a 156 m3 tank" (§6.4, p. 19).
- Interpretable soft sensors can estimate hard-to-measure states in industrial
  [[fed-batch-fermentation]] without extra sampling, and machine-learning process control has
  raised plasmid yield and product titer in the cases the review tabulates (§6.4, p. 19;
  [[machine-learning]], [[model-based-optimization]]).
- The review's caveat on all of these: almost all the results "were obtained on biomass, metabolites
  or plasmid DNA rather than secreted milk proteins, and depend on product-specific calibration data
  that such processes have not yet generated. They are best read as a transferable methodology
  rather than as demonstrated solutions" (§6.4, p. 19).

### Scales reported for milk proteins (Table 1, pp. 11–12; Table 2, pp. 17–18; §4.2, p. 13)

- Every milk-protein expression level in Table 1 that names a vessel was obtained in a bioreactor or
  fermenter printed as 1 L to 12 L; the table gives the vessel size only, not a working volume
  (Table 1, pp. 11–12; see the Quantitative Data table).
- On the AI/ML side, batch [[bayesian-optimization]] in high-throughput microbioreactors beat
  design-of-experiments media optimization, with the advantage maintained at 2 L scale
  (Table 2, pp. 17–18).
- The review states that for milk proteins "validation beyond the hundred-liter scale is largely
  missing", and that conditions which work in the laboratory are hard to reproduce in an industrial
  reactor, where changes in mixing and mass-transfer efficiency cause quality losses (§4.2, p. 13).

The evidence and the claims sit at different scales, which the review itself points out rather than
glosses over: every reported milk-protein titer comes from a 1–12 L vessel
([[guo-2026-milk-proteins]] Table 1, pp. 11–12, which prints vessel size without a working volume),
while the determinants of commercial viability it names
are "performance in industrial-scale, gradient-rich bioreactors" (§4.1, p. 12), and validation beyond
roughly 100 L is "largely missing" (§4.2, p. 13). Bench titers in this wiki should therefore not be read
as industrial performance `(ingest observation)`. Because the article states the limitation itself, this
is recorded here rather than as a register entry.


### In [[chen-2020-terpenoid-flavor]]

- **The one vessel size in the review is also its largest result**: ">130 g/L β-farnesene production in
  200 000 L industrial bioreactors" (§Genomic and Strain Optimization, p. 7). No other result in the
  article names a volume, and Table 2 names none at all (ingest observation).
- **Bioreactors are where the review expects the next problem to appear**: "during scale-up, strain
  stability and heterogeneity often leads to significantly reduced productivity", and the proposed
  response is "population analysis and reverse engineering of robust evolved strains in the
  bioreactors" — treating the vessel as a selective environment rather than a container
  (§OUTLOOK, p. 8). See [[fermentation-scale-up]].
- **Cell-free systems are offered as the alternative to a reactor full of cells**: 27 purified enzymes
  producing >15 g/L monoterpenes in 5 days, which "completely decouple[s] cell growth from production"
  (§Genomic…, p. 8).

## Quantitative Data

Every value below is reported by the review second-hand from a cited primary study; the review
measured nothing itself (Table 1, pp. 11–12 and Table 2, pp. 17–18 both carry a References column)
(ingest observation).

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Vessel sizes of the reported milk-protein fermentations, as printed | 1–12 | L | [[escherichia-coli]], [[bacillus-subtilis]], [[komagataella-phaffii]], [[trichoderma-reesei]], [[aspergillus-niger]] | bench | vessels printed in the table as 1-L, 2-L, 3-L and 5-L bioreactors, a 5-L fermenter and a 12-L fed-batch fermentation; temperature, pH, substrate and time stated only for individual entries | [[guo-2026-milk-proteins]] Table 1, pp. 11–12 |
| Tank volume in the CFD–metabolic impeller-design study | 156 | m3 | not stated | not stated | CFD–metabolic modelling of impeller design to relieve oxygen and glucose gradients; no temperature, pH, substrate or time given | [[guo-2026-milk-proteins]] §6.4, p. 19 |
| Maximum biomass titer gain of Bayesian optimization over design of experiments | 28 | % higher | not stated | not stated | batch Bayesian optimization in high-throughput microbioreactors; the advantage was maintained at 2 L scale; no temperature, pH, substrate or time given | [[guo-2026-milk-proteins]] Table 2, pp. 17–18 |
| Plasmid-yield gain from machine-learning process control | 71 | % | not stated | not stated | machine-learning process control at 50 L; measured on plasmid DNA, not a secreted milk protein; no temperature, pH, substrate or time given | [[guo-2026-milk-proteins]] §6.4, p. 19 |
| Product-titer gain over two design–build–test–learn cycles | 68 | % | not stated | not stated | machine-learning process control; vessel volume not stated; measured on a non-milk-protein product; no temperature, pH, substrate or time given | [[guo-2026-milk-proteins]] §6.4, p. 19 |

> [!contradiction] Which study gave which number
> The 71% and 68% gains are credited to Moreno-Paz et al. 2024 and Z. Xu et al. 2024 respectively
> (§6.4, p. 19), but the reference titles point the other way: Xu et al. is the plasmid-DNA study in
> *E. coli* fed-batch fermentation and Moreno-Paz et al. the p-coumaric-acid study in yeast (reference
> list, pp. 22–23). Both numbers stay as printed, with no organism attached to either.
> See [[contradictions#guo-plasmid-yield-cited-to-p-coumaric-study]].

## Agreements & Contradictions

Register entries that involve this page:

- [[contradictions#guo-plasmid-yield-cited-to-p-coumaric-study]]: contradiction (within one source); status open
| Scale reached by commercial gas fermentation for single-cell protein | 20,000 | L | not stated (Solein single-cell protein; the organisms named for this route are *Cupriavidus necator* and *Xanthobacter* spp.) | not stated | autotrophic hydrogen-oxidizing bacteria fixing CO2 with hydrogen from renewable electricity; self-affirmed GRAS status; no temperature, pH, substrate or time given | [[guo-2026-milk-proteins]] §3.1.1, p. 8 |
| Scale beyond which milk-protein scale-up validation is missing | hundred-liter | L | not stated | not stated | stated as a gap, not a measurement: "validation beyond the hundred-liter scale is largely missing"; no conditions given | [[guo-2026-milk-proteins]] §4.2, p. 13 |

## Relationships

- **used-in-process** [[precision-fermentation]] and [[fed-batch-fermentation]]
- **part-of** [[fermentation-scale-up]]
- **measured-by** [[titer]] (the output quantity the review tracks per vessel)
- **used-by** [[komagataella-phaffii]], [[trichoderma-reesei]], [[escherichia-coli]],
  [[bacillus-subtilis]], [[aspergillus-niger]], [[saccharomyces-cerevisiae]]
- **contrasts-with** [[molecular-farming]] (plant biomass rather than a controlled vessel)
- **validated-by** CFD–metabolic modelling of impeller design and
  [[bayesian-optimization]]-driven process control (§6.4, p. 19)
- **uses** physical process sensors for temperature, pH and dissolved oxygen (§3.3, p. 10)

## Sources

- [[guo-2026-milk-proteins]] (`rational design milk proteins.pdf`): §3.1.1, p. 8; §3.3, pp. 9–10;
  §4.1, p. 12; §4.2, p. 13; §6.4, p. 19; Table 1, pp. 11–12; Table 2, pp. 17–18;
  reference list, pp. 22–23
- [[chen-2020-terpenoid-flavor]] (`12 terpenoid flavor and fragrance.pdf`): §Genomic and Strain Optimization, pp. 7–8; §OUTLOOK, p. 8
