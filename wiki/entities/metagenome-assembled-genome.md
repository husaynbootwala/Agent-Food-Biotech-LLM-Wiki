---
title: "Metagenome-assembled genome"
type: entity
category: concept
aliases: ["MAG", "MAGs"]
sources: [khan-2026-water-kefir]
created: 2026-10-27
updated: 2026-10-27
---

# Metagenome-assembled genome

**Definition:** A genome reconstructed by binning assembled contigs from a metagenome, without
isolating the organism. In [[khan-2026-water-kefir]] MAGs are the evidence standard for saying a
species is present, and the starting material when a strain cannot be cultured (Table 1, p. 3;
§Challenges…, p. 13).

## Key Details

### In [[khan-2026-water-kefir]]

- **They set the detection threshold in the pan study**: 96 species were counted as detected when
  "supported by either metagenome-assembled genomes (MAGs) or at least 35% genome breadth" (Table 1,
  p. 3). The alternative criterion matters because it admits species whose genomes could not be
  assembled.
- **They are a route to cultivation, not only a substitute for it.** "The advancement of metagenome
  sequencing and assembly can produce highly accurate microbial MAGs that can guide the targeted
  isolation of newly discovered strains", and several novel water-kefir species found this way "were
  subsequently isolated through targeted cultivation" (§Challenges…, p. 13; §Insights from omics
  studies, p. 2).
- **They are also where reconstruction quality degrades.** Graph-based GEM analysis is recommended
  partly because it suits "GSMNs reconstructed from draft genomes or MAGs" (§Step 3, p. 9), the
  implication being that constraint-based methods need better genomes than a MAG usually gives
  (ingest inference).
- **Annotation is the bottleneck behind them.** Many water-kefir microbes "remain to be characterised
  in terms of their genetic diversity as well as experimental validation of functional annotations.
  Consequently, genes can be misannotated and labelled as hypothetical proteins with unknown
  functions" (§Challenges…, p. 13).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Genome breadth accepted in place of a MAG | at least 35 | % | n/a (survey of 69 communities) | not stated | species-detection criterion | [[khan-2026-water-kefir]] Table 1, p. 3 |

## Relationships

- **produced-by** [[metagenomics]]
- **used-by** [[genome-scale-metabolic-model]] reconstruction, [[carveme]], [[gapseq]]
- **part-of** [[core-microbiome]] evidence
- **contrasts-with** isolate genome sequencing, which the review prefers where cultivation succeeds

## Sources

- [[khan-2026-water-kefir]] (`13 water kefir multi omics.pdf`): §Insights from omics studies, p. 2;
  §Step 3, p. 9; §Challenges…, p. 13; Table 1, p. 3
