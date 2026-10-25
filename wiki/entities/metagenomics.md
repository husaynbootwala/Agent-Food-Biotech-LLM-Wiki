---
title: "Metagenomics"
type: entity
category: analytical-method
aliases: ["metagenomic sequencing"]
sources: [xiao-2025-ml-omics, lu-2026-microbial-proteins]
created: 2026-10-22
updated: 2026-10-23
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

## Relationships

- **measured-by** — complemented by [[transcriptomics]] and [[proteomics]] for activity
- **contrasts-with** [[16s-rrna-gene-sequencing]] (whole-community vs. marker-gene profiling; both named
  in §7.1)
- **part-of** [[multiomics-integration]], [[nutriomics]]

## Sources

- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §1, p. 2; §2.2, p. 4; §5.1, p. 10; §7.1, p. 17;
  Table 3, p. 11
- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §4.4, p. 20
