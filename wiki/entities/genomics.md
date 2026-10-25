---
title: "Genomics"
type: entity
category: analytical-method
aliases: []
sources: [xiao-2025-ml-omics]
created: 2026-10-22
updated: 2026-10-23
---

# Genomics

**Definition:** Study of whole genomes; listed first among the omics layers the review covers, used here for
genotype-dependent diet responses, raw-material information and microbial community tracking
([[xiao-2025-ml-omics]] Abstract, p. 1; §2.2, p. 4; §3, p. 5).

## Key Details

### In [[xiao-2025-ml-omics]]

- **Host genotype:** nutriomics can study genes such as the insulin receptor gene (INSR) "to determine which
  genotypes respond more effectively to low-carbohydrate or high-fiber diets" (§2.2, p. 4); APOA5 affects lipid
  metabolism and individual responses (§6.1, p. 14).
- **Food authentication:** SVMs trained on "genomic information on raw materials with metabolomic profiles of
  processed products" distinguish authentic from adulterated foods (§3, p. 5) ([[food-authentication]]).
- **Fermentation:** genomics and metagenomics track microbial communities in yogurt fermentation (§5.1,
  p. 10).
- **Cancer:** whole genome and whole exome sequencing data with DNNs and GNNs revealed unmarked tumour
  subtypes (Table 1, p. 6).

## Relationships

- **part-of** [[multiomics-integration]], [[foodomics]], [[nutriomics]]
- **used-by** [[support-vector-machine]], [[graph-neural-network]]
- **uses** [[whole-genome-sequencing]] — [[xiao-2025-ml-omics]] uses "whole genome and whole exome
  sequencing data" as an input to this layer (Table 1, p. 6). The aliases "whole genome sequencing"
  and "WGS" were moved to that page on 2026-10-23: they name the technique, not the omics layer, and
  an alias may belong to only one page

## Sources

- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): Abstract, p. 1; §2.2, p. 4; §3, p. 5; §5.1, p. 10;
  §6.1, p. 14; Table 1, p. 6
