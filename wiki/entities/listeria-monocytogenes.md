---
title: "Listeria monocytogenes"
type: entity
category: organism-strain
aliases: ["L. monocytogenes"]
sources: [xiao-2025-ml-omics, lu-2026-microbial-proteins]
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
| Food role | pathogen ([[xiao-2025-ml-omics]] §5.2, p. 11; [[lu-2026-microbial-proteins]] §4.3, p. 19) |
| Parent strain | not stated |
| Genetic modifications | none in either source: [[xiao-2025-ml-omics]] observed natural responses to lactic acid stress (§5.2, p. 11), and [[lu-2026-microbial-proteins]] observed growth in stored beverages (§4.3, p. 19) |
| Products | n/a |
| Approach combination | n/a (no engineering): studied by transcriptomics in [[xiao-2025-ml-omics]] (§5.2, p. 11), and by a comparative growth study in [[lu-2026-microbial-proteins]] (§4.3, p. 19) |
| Source wording | "a transcriptomic study of *Listeria monocytogenes* under lactic acid stress revealed significant gene expression alterations" ([[xiao-2025-ml-omics]] §5.2, p. 11); "these pathogens proliferated at higher rates in plant-based beverages at 8°C and 20°C compared to bovine milk, indicating potential risks for listeriosis and salmonellosis if products are stored improperly after opening" ([[lu-2026-microbial-proteins]] §4.3, p. 19) |
| Classification rationale | `Not stated`: no strain is named, and the review does not describe its origin (unambiguous) |
| Sources reviewed | [[xiao-2025-ml-omics]], [[lu-2026-microbial-proteins]] |

## Key Details

### In [[xiao-2025-ml-omics]] (§5.2, p. 11)

- Bacterial adaptive responses are "a key factor complicating traditional safety assurance"; the
  [[transcriptomics]] study above is the example.
- The review's general argument: ML models trained on omics data "can predict adaptive behaviors", e.g. a
  random forest forecasting antibiotic tolerance in Salmonella from temporal metabolomic profiles — but no ML
  model for Listeria itself is described (ingest observation).

### In [[lu-2026-microbial-proteins]] (§4.3, p. 19)

- The organism appears as a hazard of the product category rather than of the fermentation: "a
  comparative study on the growth of *Listeria monocytogenes*, *Salmonella enterica*,
  [[bacillus-subtilis]], and *Paenibacillus* in ultrahigh temperature processed bovine milk versus
  plant-based beverages (coconut, almond, cashew) found that these pathogens proliferated at higher
  rates in plant-based beverages at 8°C and 20°C compared to bovine milk, indicating potential
  risks for listeriosis and salmonellosis if products are stored improperly after opening" (§4.3,
  p. 19).
- No growth rate, count or inoculum is given, so the comparison is directional only (ingest
  observation). The two storage temperatures are among the few conditions the review states anywhere.
- It sits within the review's wider safety argument that plant-based products "are nutrient-rich and
  highly susceptible to bacterial contamination during storage" (§4.3, p. 19). See
  [[plant-based-meat]], [[shelf-life]].

## Relationships

- **measured-by** [[transcriptomics]]
- **contrasts-with** fermentation organisms such as [[lacticaseibacillus-paracasei]] (pathogen vs. starter)

## Sources

- [[xiao-2025-ml-omics]] (`ML with omics in Food.pdf`): §5.2, p. 11
- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §4.3, p. 19
