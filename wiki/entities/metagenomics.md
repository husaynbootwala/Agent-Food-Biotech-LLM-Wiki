---
title: "Metagenomics"
type: entity
category: analytical-method
aliases: ["metagenomic sequencing"]
sources: [xiao-2025-ml-omics, lu-2026-microbial-proteins, ullah-2026-enzyme-engineering, khan-2026-water-kefir]
created: 2026-10-22
updated: 2026-10-27
---

# Metagenomics

**Definition:** Sequencing of the genetic material of a whole microbial community; in the review it
"identifies taxonomic and functional potential" but "does not directly measure microbial activity"
([[xiao-2025-ml-omics]] §2.2, p. 4).

## Key Details

### In [[xiao-2025-ml-omics]]

- "Metagenomic studies have been crucial in unraveling the complex interactions between diet and gut
  microbiota", and metagenomics "has helped link microbial dysbiosis to metabolic diseases such as obesity and
  diabetes" (§2.2, p. 4) ([[gut-microbiota]]).
- A metagenomic sequencing study of faecal microbiota from 2320 healthy and diseased individuals used ML for
  disease classification (§1, p. 2).
- In yogurt, genomics and metagenomics track microbial community changes during fermentation (§5.1, p. 10).
- Integrated with metabolomics in LSTM frameworks for nutrient biotransformation (§2.2, p. 4) and in
  ensemble learning for metabolome–metagenome fusion (Table 3, p. 11).
- Limits: "challenges related to taxonomic resolution and data interpretation, primarily due to
  high-dimensional sparsity" (§7.1, p. 17).

### In [[lu-2026-microbial-proteins]] (§4.4, p. 20)

- Named as the backstop of environmental monitoring for released or escaped production organisms:
  "For environmental monitoring, event-specific colony PCR, dPCR, and qPCR offer high-sensitivity
  detection, complemented by metagenomic surveillance" (§4.4, p. 20).
- The concern it is meant to detect is [[horizontal-gene-transfer]] of exogenous or
  antibiotic-resistance genes into natural microbial populations, and disruption of soil microbiomes
  by unintended release (§4.4, p. 20). See [[genetically-modified-microorganism]],
  [[production-strain-safety]].
- No method, depth, target or detection limit is given (ingest observation).

### In [[ullah-2026-enzyme-engineering]] (Table 1, p. 4)

- **It is one of the six engineering strategies**, not merely a discovery method: "Metagenomics& Natural
  Diversity Mining", which "Exploits the vast sequence diversity of uncultured microorganisms or
  functional screening of environmental DNA (eDNA) libraries to discover enzymes with intrinsically
  desired properties" (Table 1, p. 4). The ampersand is printed without a space.
- **The largest library of the six strategies Table 1 compares** (against 10⁶−10⁹ for directed
  evolution and under 100 for rational design; count over Table 1, ingest observation)**:** "Very large (eDNA: 10⁸−10¹⁰ sequences accessed)",
  at "Low (no structural knowledge needed for initial discovery)" prior knowledge (Table 1, p. 4).
- **Its named advantage is that evolution did the work:** "Access to natural evolutionary solutions;
  discovers thermostable/extremophilic enzymes; complements directed evolution" (Table 1, p. 4).
- **Its limitations are downstream:** "Identified enzymes may still require engineering for industrial
  conditions; bioinformatic assembly challenges; difficult heterologous expression" (Table 1, p. 4).
- **Representative applications:** "Novel PETases from environmental metagenomes; thermophilic glycoside
  hydrolases from hot-spring eDNA; new amine oxidases" (Table 1, p. 4). See [[pet-hydrolase]].


### In [[khan-2026-water-kefir]]

- **It is the layer with the longest record for this food.** "The first shotgun metagenomics study of
  WK was conducted in 2019, which analysed microbial composition in both the liquid and grain
  fractions at 24-h and 72-h timepoints of fermentation"; since then it has been used for comparative
  bacterial and fungal composition, temporal dynamics, and the discovery of novel species "some of
  which were subsequently isolated through targeted cultivation" (§Insights from omics studies,
  p. 2). Five of the nine studies in Table 1 use it (count of Table 1 rows; ingest observation).
- **Its functional analysis produced the review's two most useful ecological findings**: that "most
  WK-associated species are auxotrophic for at least one essential amino acid, indicating a high
  potential for metabolic [[cross-feeding]]", and the species-to-metabolite links for [[mannitol]]
  and glycerol (§Insights from omics studies, p. 2).
- **Its standing weakness is what it counts.** It "can overestimate taxa due to the detection of DNA
  from dead cells", and it measures relative rather than absolute abundance unless combined with
  qPCR, plate counts, flow cytometry or a synthetic DNA spike-in (§Key challenges…, pp. 4–5).
- **It is the input to the design workflow**: candidate strains are isolated from the grains and
  sequenced, and MAGs from metagenomes "can guide the targeted isolation of newly discovered
  strains" (§Challenges…, p. 13; Fig. 2, p. 12). See [[metagenome-assembled-genome]].

## Relationships

- **contrasts-with** [[directed-evolution]] and [[de-novo-protein-design]] as the third way of
  obtaining a starting sequence — find it rather than make it
  ([[ullah-2026-enzyme-engineering]] Table 1, p. 4)

- **measured-by** — complemented by [[transcriptomics]] and [[proteomics]] for activity
- **contrasts-with** [[16s-rrna-gene-sequencing]] (whole-community vs. marker-gene profiling; both named
  in §7.1)
- **part-of** [[multiomics-integration]], [[nutriomics]]

## Sources

- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §1, p. 2; §2.2, p. 4; §5.1, p. 10; §7.1, p. 17;
  Table 3, p. 11
- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §4.4, p. 20
- [[ullah-2026-enzyme-engineering]] (`10 AI driven biocatalyst design.pdf`): Table 1, p. 4
- [[khan-2026-water-kefir]] (`13 water kefir multi omics.pdf`): §Insights from omics studies, p. 2; §Key challenges…, pp. 4–5; §Challenges…, p. 13; Table 1, p. 3; Figs. 1–2, pp. 5, 12
