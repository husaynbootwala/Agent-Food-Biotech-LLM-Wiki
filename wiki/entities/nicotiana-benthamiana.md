---
title: "Nicotiana benthamiana"
type: entity
category: organism-strain
aliases: ["N. benthamiana"]
sources: [guo-2026-milk-proteins]
engineering_approach: [Heterologous expression]
created: 2026-10-22
updated: 2026-10-23
---

# Nicotiana benthamiana

**Definition:** A plant host used for recombinant milk-protein production, described in the review's
survey as one of the higher plants that "function as 'green bioreactors'"
([[guo-2026-milk-proteins]] Table 1, pp. 11–12) and grouped with the lower-yielding nonmicrobial
routes to precision-fermented milk proteins (§4.1, p. 12).

## Profile

| Field | Value |
|---|---|
| Species | *Nicotiana benthamiana*; no cultivar or line is given ([[guo-2026-milk-proteins]] Table 1, pp. 11–12) |
| Food role | plant production host ("green bioreactor") for recombinant human [[lactoferrin]] (Table 1, pp. 11–12) |
| Parent strain | not stated (Table 1, pp. 11–12) |
| Genetic modifications | not stated; the table names the platform concept rather than any construct, promoter or integration site (Table 1, pp. 11–12) |
| Products | human [[lactoferrin]], with antibacterial activity confirmed (Table 1, pp. 11–12) |
| Approach combination | expression of a single milk protein in plant tissue; no second engineering approach is described for this host (Table 1, pp. 11–12) |
| Source wording | "Higher plants function as 'green bioreactors'"; "Nonmicrobial routes—plant chloroplasts, *Nicotiana benthamiana*, and transgenic silkworm—remain lower yielding alternatives" (Table 1, pp. 11–12; §4.1, p. 12) |
| Classification rationale | `Heterologous expression`: the review reports only the expression of a foreign (human) milk protein in this plant host, with no metabolic or genome-editing work described (ingest inference) |

## Key Details

### Reported expression ([[guo-2026-milk-proteins]] Table 1, pp. 11–12)

- Human [[lactoferrin]] was expressed in *N. benthamiana* under the heading that higher plants
  function as "green bioreactors"; the reported expression level is 40 µg/g and antibacterial
  activity was confirmed (Table 1, pp. 11–12; see the Quantitative Data table).
- The table prints the value as µg/g, not per litre of broth, and does not say what the gram refers to,
  so it is not directly comparable with the bioreactor titers of the microbial hosts
  (ingest observation).

### Position among the platforms (§4.1, p. 12; §3.1.1, p. 8)

- In the review's critical synthesis, nonmicrobial routes — plant chloroplasts,
  *Nicotiana benthamiana* and transgenic silkworm — "remain lower yielding alternatives", against
  yeast and filamentous fungi as the leading high-titer chassis (§4.1, p. 12).
- The plant route in general is treated under [[molecular-farming]], which the review credits with
  low-cost, scalable, pathogen-free biomass but charges with low titers and plant-specific
  N-glycans that remain concerns for [[glycosylation]] fidelity and allergenicity (§3.1.1, p. 8).
- Lactoferrin is the milk protein the review judges most constraining, requiring tertiary folding,
  disulfide bonds and near-native N-glycosylation in combination, which "generally points away from
  prokaryotes and toward a glycoengineerable secretory eukaryote" (§3.1.1, p. 8). The review does
  not state how the plant-expressed lactoferrin is glycosylated (ingest observation).

## Quantitative Data

The value below is reported by the review second-hand from a cited primary study; the review
measured nothing itself (Table 1, pp. 11–12, which carries a References column)
(ingest observation).

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Expression level of human lactoferrin | 40 | µg/g | [[nicotiana-benthamiana]] | not stated | expressed in plant tissue, not a bioreactor; no working volume, temperature, medium or time printed; antibacterial activity confirmed | [[guo-2026-milk-proteins]] Table 1, pp. 11–12 |

## Relationships

- **is-a** plant production host used in [[molecular-farming]]
- **produces** human [[lactoferrin]]
- **used-in-process** [[precision-fermentation]] of milk proteins (as a nonmicrobial alternative)
- **contrasts-with** [[nicotiana-tabacum]] (the chloroplast-expression plant host in the same table)
- **contrasts-with** [[komagataella-phaffii]], [[trichoderma-reesei]] and [[aspergillus-niger]]
  (the higher-yielding microbial lactoferrin platforms)

## Sources

- [[guo-2026-milk-proteins]] (`rational design milk proteins.pdf`): §3.1.1, p. 8; §4.1, p. 12;
  Table 1, pp. 11–12
