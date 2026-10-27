---
title: "Dynamic regulation"
type: entity
category: engineering-method
aliases: ["dynamic regulatory circuit", "autoregulatory system"]
sources: [li-2024-phenolic-acids, chen-2020-terpenoid-flavor]
created: 2026-10-25
updated: 2026-10-27
---

# Dynamic regulation

**Definition:** Circuits that "precisely tune the metabolic flux between cell growth and product
synthesis" during a fermentation, instead of fixing expression at the start: "Dynamic regulatory
strategies, including those at the transcriptional, post-transcriptional, translational, and
post-translational levels" ([[li-2024-phenolic-acids]] §7, p. 9).

## Key Details

### The problem it solves ([[li-2024-phenolic-acids]] §7, pp. 9–10)

- Static engineering — "genetic knockout, knockdown, and overexpression" — causes "arrest of
  microorganism growth, accumulation of toxic metabolic intermediates, and reduction of fermentation
  yield" when energy and flux are unbalanced.
- With [[phenolic-acid]]s the imbalance is acute because the products are cytotoxic: "By employing
  dynamic regulatory strategies, the optimal balance between cell growth and production biosynthesis can
  be achieved through 'just-in-time transcription' of key genes."

### The two worked examples

- **A substrate-responsive biosensor (the authors' own).** "Our lab developed an autoregulatory platform
  by constructing a high-performance p-CA-responsive biosensor with high fluorescence output and dynamic
  range to enhance PCA production." The PadR regulator senses [[p-coumaric-acid]] and activates the
  P_padC [[promoter]] driving pobA, vanAB^opt and the transporter hcnK, so
  [[4-hydroxybenzoate-hydroxylase]] and its partners are made only when substrate is present. Strain
  KT17 gave 12.7 g/L [[protocatechuic-acid]] in a 5 L reactor from mixed p-CA and
  [[ferulic-acid]] (§4.2, p. 6; §7, p. 10; Fig. 3, p. 9).
- **A cell-density switch.** An Esa [[quorum-sensing]] system from *Pantoea stewartii* controls the
  fused gene aro10_6D5-TIGR-feaB_2E1: the repressor EsaR_I70V keeps it off "to prompt a rapid growth
  during the phase of growth", and once enough 3-oxohexanoyl-homoserine lactone has accumulated it binds
  the repressor and turns transcription on, "resulting in an efficient product synthesis". The circuit
  alone raised [[4-hydroxyphenylacetic-acid]] by 46.4 % (§7, p. 10; Fig. 4, p. 10).

### Other parts and the outlook

Earlier circuit work cited: a fatty-acid/acyl-CoA biosensor giving a 3-fold yield gain for biodiesel, and
Esa circuits splitting flux between glycolysis and the [[shikimate-pathway]] that raised myo-inositol
5.5-fold and glucaric acid 4-fold. Other parts named are metabolite biosensors, thermosensors,
phase-dependent promoters and CRISPR-dCas9 ([[crispr-cas9]]). The review notes "there are relatively few
reports on the application of dynamic regulation strategies for the biosynthesis of phenolic acids", and
points to "multilevel circuits" integrating DNA-, RNA- and protein-level tools as the next step (§7,
pp. 9–10).


### In [[chen-2020-terpenoid-flavor]]

- **The problem it solves is combinatorial cost.** Static promoters "often require constructing many
  combinations of gene constructs to identify the optimal transcription levels. An intelligent way is to
  design dynamic promoters that respond to an intracellular metabolic state" (§Transcriptional Control,
  p. 5).
- **The intermediate is the signal.** Using a whole-genome transcript assay, Dahl and co-workers
  "identified FPP-responsive promoters, PrstA and PgadE, that would enhance or suppress gene expressions
  with FPP accumulation, respectively. When the upstream mevalonate pathway enzymes are controlled by
  PgadE and the downstream sesquiterpene synthase is controlled by PrstA, the biosynthetic pathway was
  seen to be well balanced with no FPP detected" (§Transcriptional Control, p. 6). See
  [[farnesyl-pyrophosphate]].
- **The transferred result**: "by using a similar strategy, [[zeaxanthin]] concentration produced by
  *E. coli* was increased 2-fold" (p. 5), and Table 2 credits its 722.46 mg/L zeaxanthin row to
  "dynamic promoter control" (p. 3).
- **A second dynamic mechanism is named**: ergosterol-repressed promoters in
  [[saccharomyces-cerevisiae]] that "repress gene expression when ergosterol accumulates. It creates a
  feed-back control loop at transcriptional level" (p. 6). See [[feedback-inhibition]].
- **And a light-driven one**: the blue-light transcription factor EL222, drawn in Fig. 3 switching
  between a dark and a blue-light state on DNA (Fig. 3, p. 4).
- The absence of detected FPP is the review's criterion for a balanced pathway — a negative measurement
  rather than a titer (ingest observation).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Protocatechuic acid titer under the p-CA-responsive circuit | 12.7 | g/L | [[pseudomonas-putida]] KT17 | bench | 5 L reactor; mixed p-CA and FA | [[li-2024-phenolic-acids]] §7, p. 10 |
| 4-HPA increase from the Esa quorum-sensing circuit | 46.4 | % | [[escherichia-coli]] | not stated | dynamic control by cell density | [[li-2024-phenolic-acids]] §7, p. 10 |
| Biodiesel yield gain from a fatty-acid/acyl-CoA biosensor circuit | 3 | -fold | not stated | not stated | transcriptional activation and inhibition | [[li-2024-phenolic-acids]] §7, p. 9 |
| myo-Inositol; glucaric acid increase from Esa circuits | 5.5; 4 | -fold | not stated | not stated | flux split between glycolysis and the shikimate pathway | [[li-2024-phenolic-acids]] §7, p. 9 |
| Zeaxanthin increase from FPP-responsive dynamic promoters | 2 | -fold | [[escherichia-coli]]; strain not stated | not stated | PrstA and PgadE on down- and upstream modules | [[chen-2020-terpenoid-flavor]] §Transcriptional Control, p. 5 |

## Relationships

- **uses** [[quorum-sensing]], [[promoter]]s, biosensors, [[crispr-cas9]] (as dCas9)
- **improves** titres of toxic products such as [[protocatechuic-acid]] and
  [[4-hydroxyphenylacetic-acid]]
- **part-of** [[metabolic-engineering]] and [[synthetic-biology]]
- **used-by** [[pseudomonas-putida]] KT17, [[escherichia-coli]]
- **contrasts-with** static overexpression and knockout, which cannot separate growth from production

## Sources

- [[li-2024-phenolic-acids]] (`08 metabolic engineering phenolic acids.pdf`): §4.2, p. 6; §6.2, p. 9;
  §7, pp. 9–10; Fig. 3, p. 9; Fig. 4, p. 10
- [[chen-2020-terpenoid-flavor]] (`12 terpenoid flavor and fragrance.pdf`): §Transcriptional Control, p. 5; Table 2, p. 3; Fig. 3, p. 4
