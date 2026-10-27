---
title: "Bacillus megaterium"
type: entity
category: organism-strain
aliases: ["B. megaterium"]
sources: [lu-2026-microbial-proteins]
engineering_approach: [Heterologous expression]
created: 2026-10-23
updated: 2026-10-26
---

# Bacillus megaterium

**Definition:** A bacterial production host named in the review for secretory production of
recombinant spider silk, where "secretion… mitigate[s] silk protein toxicity and enhance[s] host
performance" ([[lu-2026-microbial-proteins]] §2.6.1, p. 12).

## Profile

| Field | Value |
|---|---|
| Species | *Bacillus megaterium*; the review writes it in full once and *B. megaterium* in Table 1 ([[lu-2026-microbial-proteins]] §2.6.1, p. 12; Table 1, p. 8) |
| Food role | production host for a special functional protein ([[silk-protein]]); no food-grade or GRAS status is claimed for it in this review (§2.6.1, p. 12) |
| Parent strain | not stated (Table 1, p. 8) |
| Genetic modifications | expression of the recombinant spider silk gene with a Sec-pathway signal sequence; "signal sequence selection identified as critical for successful extracellular localization" (§2.6.1, p. 12) |
| Products | recombinant spider silk, approximately 100 mg/L in flask culture, secreted (§2.6.1, p. 12; Table 1, p. 8) |
| Approach combination | two levers, both outside the genome: pick the signal sequence that gets the protein out through the Sec pathway, then feed the shortfall — "targeted amino-acid supplementation in minimal media dramatically increased production by 135%… potentially by alleviating metabolic bottlenecks in ATP and NADPH regeneration" (§2.6.1, p. 12) |
| Source wording | "In *Bacillus megaterium*, secretory production of recombinant spider silk was achieved via the Sec secretion pathway, with signal sequence selection identified as critical for successful extracellular localization" ([[lu-2026-microbial-proteins]] §2.6.1, p. 12) |
| Classification rationale | `Heterologous expression`: a foreign gene expressed in an otherwise unmodified host, with gains from the signal sequence and the medium (ingest inference) |

## Key Details

- **Secretion here solves toxicity, not purification.** Elsewhere in the review secretion is argued for
  on downstream-cost grounds (§3.2, p. 14); for silk in this host it also "mitigate[s] silk protein
  toxicity and enhance[s] host performance in glucose-based media" (§2.6.1, p. 12). That makes it the
  review's one case where getting the product out of the cell is what lets the cell keep working
  (ingest observation).
- **The medium did more than the genetics.** Amino-acid supplementation raised production by 135% —
  the largest gain the review attributes to medium alone, the other titre increases in §2 each
  involving a genetic or process change as well (§2.6.1, p. 12; scan of §2, ingest observation).
- **Low titer, by design of the comparison.** At ~100 mg/L it is an order of magnitude below the
  [[escherichia-coli]] spidroin figures (up to 1112.2 mg/L, reached in 5-L fermenters with metal-ion
  supplementation and feeding optimisation; the flask-scale *E. coli* figure in the same study is
  218.9 mg/L, so the scales differ, §7.7; ingest observation), and the review's summary accepts the
  split: "*E. coli* offers superior titers for structural proteins, while… *B. megaterium* enabled
  secretory production (100 mg/L) with reduced toxicity, simplifying downstream processing" (§2.6.2,
  p. 13).

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Titer of recombinant spider silk | ~100 | mg/L | [[bacillus-megaterium]] | flask | minimal medium with targeted amino-acid supplementation; Sec secretion pathway | [[lu-2026-microbial-proteins]] §2.6.1, p. 12; Table 1, p. 8 |
| Production increase from amino-acid supplementation | 135 | % | [[bacillus-megaterium]] | flask | minimal media; baseline not stated | [[lu-2026-microbial-proteins]] §2.6.1, p. 12 |

## Relationships

- **produces** [[silk-protein]]
- **uses** [[signal-peptide]] (Sec pathway)
- **used-in-process** [[precision-fermentation]]
- **contrasts-with** [[escherichia-coli]] (ten times the silk titer, without secretion)
- **is-a** *Bacillus* production host, with [[bacillus-subtilis]]

## Sources

- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §2.6.1, p. 12; §2.6.2, p. 13;
  Table 1, p. 8
