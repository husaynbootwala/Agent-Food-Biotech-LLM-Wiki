---
title: "16S rRNA gene sequencing"
type: entity
category: analytical-method
aliases: ["16S rRNA sequencing", "16S rRNA amplicon sequencing"]
sources: [xiao-2025-ml-omics]
created: 2026-10-22
updated: 2026-10-22
---

# 16S rRNA gene sequencing

**Definition:** A microbial profiling technique that, in the review, offers "valuable insights into the
diversity and relative abundance of intestinal microorganisms" ([[xiao-2025-ml-omics]] §6.2, p. 15).

## Key Details

### In [[xiao-2025-ml-omics]]

- Named in Fig. 2 as the example of data collection in the ML workflow ("Data collection such as 16S rRNA
  sequencing data", p. 5).
- Combined with individual dietary intake data (sources and amounts of fibre, fat, protein) in RF models that
  predict changes in microbiota diversity (§6.2, p. 16) ([[random-forest]], [[gut-microbiota]]).
- Limits shared with metagenomic sequencing: "challenges related to taxonomic resolution and data
  interpretation, primarily due to high-dimensional sparsity" (§7.1, p. 17); pseudo-count methods address
  the sparsity (§7.1, p. 17).

## Relationships

- **measured-by** — it measures the [[gut-microbiota]]
- **contrasts-with** [[metagenomics]]
- **used-by** [[random-forest]]

## Sources

- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §6.2, pp. 15–16; §7.1, p. 17; Fig. 2, p. 5
