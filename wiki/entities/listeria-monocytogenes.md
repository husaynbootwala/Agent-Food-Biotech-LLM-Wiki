---
title: "Listeria monocytogenes"
type: entity
category: organism-strain
aliases: ["L. monocytogenes"]
sources: [xiao-2025-ml-omics]
engineering_approach: [Not stated]
created: 2026-10-22
updated: 2026-10-23
---

# Listeria monocytogenes

**Definition:** A foodborne pathogen; the review cites a transcriptomic study of it under lactic acid stress
as an example of bacterial adaptive responses that complicate food safety assurance
([[xiao-2025-ml-omics]] §5.2, p. 11).

## Profile

| Field | Value |
|---|---|
| Species | Listeria monocytogenes ([[xiao-2025-ml-omics]] §5.2, p. 11) |
| Food role | pathogen ([[xiao-2025-ml-omics]] §5.2, p. 11) |
| Parent strain | not stated |
| Genetic modifications | none; the study observed natural responses to lactic acid stress |
| Products | n/a |
| Approach combination | n/a (no engineering); studied by transcriptomics (§5.2, p. 11) |
| Source wording | "a transcriptomic study of Listeria monocytogenes under lactic acid stress revealed significant gene expression alterations, including the first-reported upregulation of plasmid-encoded genes under acidic conditions" (§5.2, p. 11) |
| Classification rationale | `Not stated`: no strain is named, and the review does not describe its origin (unambiguous) |

## Key Details

### In [[xiao-2025-ml-omics]] (§5.2, p. 11)

- Bacterial adaptive responses are "a key factor complicating traditional safety assurance"; the
  [[transcriptomics]] study above is the example.
- The review's general argument: ML models trained on omics data "can predict adaptive behaviors", e.g. a
  random forest forecasting antibiotic tolerance in Salmonella from temporal metabolomic profiles — but no ML
  model for Listeria itself is described (ingest observation).

## Relationships

- **measured-by** [[transcriptomics]]
- **contrasts-with** fermentation organisms such as [[lacticaseibacillus-paracasei]] (pathogen vs. starter)

## Sources

- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §5.2, p. 11
