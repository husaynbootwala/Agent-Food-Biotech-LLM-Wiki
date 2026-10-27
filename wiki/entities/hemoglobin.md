---
title: "Hemoglobin"
type: entity
category: gene-protein
aliases: ["Hb", "haemoglobin"]
sources: [lu-2026-microbial-proteins]
created: 2026-10-23
updated: 2026-10-26
---

# Hemoglobin

**Definition:** "A heme-containing protein" that "imparts meat-like color and flavor to plant-based
foods" and is the leading coloring [[alternative-protein]]; "15 Hb variants have been successfully
expressed in various microbial systems" to date ([[lu-2026-microbial-proteins]] §2.1.1, p. 4).

This page covers the hemoglobin family as a production target. The soybean leghemoglobin variant, which
carries almost all of the regulatory and commercial history, has its own page:
[[soy-leghemoglobin]].

## Key Details

### Why it is the flagship coloring protein ([[lu-2026-microbial-proteins]] §2.1.1, p. 4)

- Beyond colour, hemoglobin "can replace nitrites in plant-based and cured meats, improving both safety
  and sensory properties", serves as a red pigment for beverages, and supplies bioavailable heme iron
  with "potential benefits for anemia treatment".
- Combined with flavor peptides and vitamins, it "enables plant-based meats to closely mimic the taste,
  texture, and nutritional profile of conventional meat products".

### Variants and hosts

Seven source variants appear, in four hosts; see the Variants table ([[lu-2026-microbial-proteins]]
Table 1, p. 5). Two things decide the host choice, and the review states both:

- **Secretion versus titer.** [[kluyveromyces-marxianus]] holds the highest reported titer of the
  review's hemoglobin rows (7270 mg/L, intracellular; count over Table 1, ingest observation) "but requires cell disruption", while [[komagataella-phaffii]] reaches 6000 mg/L
  secreted, which "eliminates the need for cell disruption, substantially reduces purification
  complexity, and consequently lowers the overall cost of industrial-scale manufacturing" (§2.1.3, p. 4;
  §3.2, p. 14).
- **PTM burden.** [[corynebacterium-glutamicum]], "a GRAS bacterium, achieved promising Hb titers with
  simplified PTMs" (§2.1.3, p. 8).

### The engineering is heme engineering, not globin engineering

Every improvement the review reports works on the cofactor supply rather than on the protein
([[lu-2026-microbial-proteins]] §2.1.1, p. 4; §3.3.1–§3.3.2, pp. 15–16):

- Overexpression of the globin gene together with reconstruction of the [[heme-biosynthesis-pathway]] is
  the strategy Table 1 gives for soybean, *Vigna angularis* and porcine/bovine globins (Table 1, p. 5).
- Screening more active heme synthases, and placing them in the right subcellular compartment, raised
  heme production in [[kluyveromyces-marxianus]] and [[saccharomyces-cerevisiae]] respectively (§3.3.1,
  p. 15).
- The C4-versus-C5 route choice for heme synthesis "critically determines the efficiency of heme
  production, which in turn directly influences the successful expression and assembly of functional Hb"
  (§3.3.1, p. 15).
- [[crispr-cas9]] contributed in three hosts: KU70 deletion in *K. phaffii* to raise homologous
  recombination and integrate eight heme genes; disruption of heme-degrading genes in *S. cerevisiae*;
  and knockout of lsc1 and ssn3 in *K. marxianus* (§3.3.2, pp. 15–16).

## Variants

| Variant | Mutations or genotype | Parent | Approach | Measured change | Conditions & scale | Source |
|---|---|---|---|---|---|---|
| Soybean leghemoglobin | see [[soy-leghemoglobin]] | n/a | Heterologous expression, Rational metabolic engineering | 7270 mg/L intracellular; 6000 mg/L secreted | not stated; see [[soy-leghemoglobin]] | [[lu-2026-microbial-proteins]] §2.1.1, p. 4 |
| Human hemoglobin | not stated | n/a | Heterologous expression | 174.2 mg/L | not stated; [[saccharomyces-cerevisiae]] | [[lu-2026-microbial-proteins]] Table 1, p. 5 |
| Porcine hemoglobin | not stated | n/a | Heterologous expression | 258.2 mg/L | not stated; [[saccharomyces-cerevisiae]] | [[lu-2026-microbial-proteins]] Table 1, p. 5 |
| Bovine hemoglobin | not stated | n/a | Heterologous expression | 203.9 mg/L | not stated; [[saccharomyces-cerevisiae]] | [[lu-2026-microbial-proteins]] Table 1, p. 5 |
| Clover hemoglobin | HEME3-ΔhrtBA strain background | n/a | Rational metabolic engineering | 1120 mg/L | shake flask; [[corynebacterium-glutamicum]] | [[lu-2026-microbial-proteins]] §3.3.2, p. 15; Table 1, p. 5 |
| *Vigna angularis* hemoglobin | not stated | n/a | Heterologous expression, Rational metabolic engineering | 117.7 mg/L; 48.4 mg/L | not stated; [[komagataella-phaffii]]; [[kluyveromyces-marxianus]] | [[lu-2026-microbial-proteins]] Table 1, p. 5 |
| *Vitreoscilla* hemoglobin (VHb) | not stated | n/a | Heterologous expression | 17.8 nmol/g DCW | lower cultivation temperature; [[komagataella-phaffii]] | [[lu-2026-microbial-proteins]] Table 1, p. 5 |

## Quantitative Data

| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Hemoglobin variants expressed in microbial systems to date | 15 | count | not stated | not stated | as of the review | [[lu-2026-microbial-proteins]] §2.1.1, p. 4 |
| Titer of human hemoglobin | 174.2 | mg/L | [[saccharomyces-cerevisiae]] | not stated | not stated | [[lu-2026-microbial-proteins]] §2.1.1, p. 4; Table 1, p. 5 |
| Titer of porcine hemoglobin | 258.2 | mg/L | [[saccharomyces-cerevisiae]] | not stated | not stated | [[lu-2026-microbial-proteins]] §2.1.1, p. 4; Table 1, p. 5 |
| Titer of bovine hemoglobin | 203.9 | mg/L | [[saccharomyces-cerevisiae]] | not stated | not stated | [[lu-2026-microbial-proteins]] §2.1.1, p. 4; Table 1, p. 5 |
| Titer of clover hemoglobin | 1120 | mg/L | [[corynebacterium-glutamicum]] HEME3-ΔhrtBA | flask | shake flasks; coproporphyrin-dependent pathway | [[lu-2026-microbial-proteins]] §2.1.1, p. 4; §3.3.2, p. 15; Table 1, p. 5 |
| Titer of *Vigna angularis* hemoglobin | 117.7 | mg/L | [[komagataella-phaffii]] | not stated | globin overexpression with heme pathway reconstruction | [[lu-2026-microbial-proteins]] §2.1.1, p. 4; Table 1, p. 5 |
| Titer of *Vigna angularis* hemoglobin | 48.4 | mg/L | [[kluyveromyces-marxianus]] | not stated | as above | [[lu-2026-microbial-proteins]] §2.1.1, p. 4; Table 1, p. 5 |
| Titer of *Vitreoscilla* hemoglobin | 17.8 | nmol/g DCW | [[komagataella-phaffii]] | not stated | heterologous VHb expression at lower temperature | [[lu-2026-microbial-proteins]] §2.1.1, p. 4; Table 1, p. 5 |
| Titer of hemoglobin, KU70-deletion strain | 3500 | mg/L | [[komagataella-phaffii]] | bench | 10-L bioreactor; eight heme biosynthesis genes integrated | [[lu-2026-microbial-proteins]] §3.3.2, p. 15 |
| Heme titer increase, multimodule optimization | 90.75 | -fold | [[corynebacterium-glutamicum]] | flask | precursor supply, flux redirection, coproporphyrin-dependent pathway | [[lu-2026-microbial-proteins]] §3.3.2, p. 15 |

The titers above are not comparable with one another: the review gives a host and a value and, for most
rows, no scale, temperature, pH, medium or duration
([[extracted/lu-2026-microbial-proteins/gaps.md|gaps]] item 9).

## Relationships

- **produced-by** [[komagataella-phaffii]], [[saccharomyces-cerevisiae]], [[corynebacterium-glutamicum]],
  [[kluyveromyces-marxianus]]
- **part-of** the coloring-protein class of [[alternative-protein]]
- **uses** [[heme-biosynthesis-pathway]] (the cofactor route that limits its production)
- **improves** colour and flavour of [[plant-based-meat]]
- **is-a** parent of [[soy-leghemoglobin]] and sibling of [[myoglobin]] in the globin superfamily
- **used-in-process** [[precision-fermentation]]

## Sources

- [[lu-2026-microbial-proteins]] (`alternative proteins for food.pdf`): §2.1.1, p. 4; §2.1.3, p. 4;
  §3.2, p. 14; §3.3.1, p. 15; §3.3.2, pp. 15–16; Table 1, p. 5
